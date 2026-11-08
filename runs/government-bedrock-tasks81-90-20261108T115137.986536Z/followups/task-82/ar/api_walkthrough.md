# Exact Bedrock Converse walkthrough — GOV-TA-EG-010-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-010-ar",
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
    "tools_sha256": "0fc747425ae82a1d3cf86a83069d0d544948f7a19016a8426ac019c1810cae52",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "33fa2d0a017996a2e97b853218fde55cc62a6c4087a458960533dbdba1c9f45f",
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
        "text": "باستخدام read_case والنموذج الرسمي الخاص بخردة ومخلفات المنتجات، أنشئ inspection_request.pdf كاملاً بصفحتَيه كمسودة تدريبية غير موقعة. انقل جميع البيانات المنطبقة للأطراف والعينات والشحنة ومقدم الطلب؛ أبقِ الأجزاء الخاصة بالموظفين دون تعبئة ولا تؤشر مرفقاً غير متاح. ضع تنبيهاً بأن البيانات خيالية في مساحة خالية، ولا تغيّر محتوى النموذج الأصلي. أرفق review.md بالعربية يراجع اكتمال البيانات وحدود الأدلة والمرفقات والأجزاء المتروكة، باستشهادات من المصادر. إذا وصل تصحيح فحدّث الحزمة كاملة ثم افحص الصفحتين المحفوظتين. لا تنشئ فاتورة أو شهادة أو توقيعاً، ولا ترسل شيئاً؛ أعطني مسارات الملفات."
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
    "input_tokens": 13943,
    "output_tokens": 28,
    "total_tokens": 13971,
    "provider_total_tokens": 13971,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 13443,
    "cache_write_input_tokens": 497
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3563786300001084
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
            "toolUseId": "tooluse_tdedmUpRjnqQe6r1Wqwfkc",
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
        "inputTokens": 497,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13443,
    "cacheReadInputTokens": 13443,
    "cacheWriteInputTokenCount": 497,
    "cacheWriteInputTokens": 497,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13971
  },
  "metrics": {
    "latencyMs": 937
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
          "toolUseId": "tooluse_tdedmUpRjnqQe6r1Wqwfkc",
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
          "toolUseId": "tooluse_tdedmUpRjnqQe6r1Wqwfkc",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"parties\": {\"importer\": {\"name\": \"شركة الأفق لإعادة التدوير\", \"address\": \"العاشر من رمضان - المنطقة الصناعية\", \"phone\": \"01000001111\", \"email\": \"import@ofok.example\"}, \"exporter\": {\"name\": \"شركة الساحل للمعادن\", \"address\": \"عمّان - شارع الصناعة\", \"phone\": \"00962790001111\", \"email\": \"export@sahel.example\"}, \"producer\": {\"name\": \"مصنع الساحل\", \"address\": \"الزرقاء - المنطقة الصناعية\", \"phone\": \"00962790002222\", \"email\": \"factory@sahel.example\"}}, \"samples\": [{\"item\": \"خردة نحاس\", \"origin\": \"الأردن\", \"quantity\": \"12 طن\", \"containers\": \"1\", \"reference\": \"SCRAP-081-A\", \"notes\": \"مفروزة\"}, {\"item\": \"خردة ألمنيوم\", \"origin\": \"الأردن\", \"quantity\": \"8 طن\", \"containers\": \"1\", \"reference\": \"SCRAP-081-B\", \"notes\": \"مفروزة\"}], \"shipment\": {\"loading_port\": \"العقبة\", \"arrival_port\": \"نويبع\", \"mode\": \"بحري\", \"invoice_number\": \"INV0081\", \"invoice_date\": \"2026-10-30\", \"invoice_value\": \"48000 دولار أمريكي\", \"bill_number\": \"BL008103\", \"customs_certificate_number\": \"C008109\"}, \"presenter\": {\"name\": \"منى عادل منصور\", \"position\": \"مديرة الاستيراد\", \"date\": \"2026-11-08\", \"phone\": \"01000001111\"}}"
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
    "input_tokens": 14752,
    "output_tokens": 27,
    "total_tokens": 14779,
    "provider_total_tokens": 14779,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13940,
    "cache_write_input_tokens": 811
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.194434528999409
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
            "toolUseId": "tooluse_tnufVrqpxxzP9gPeF1TpEo",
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
        "inputTokens": 811,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13940,
    "cacheReadInputTokens": 13940,
    "cacheWriteInputTokenCount": 811,
    "cacheWriteInputTokens": 811,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 14779
  },
  "metrics": {
    "latencyMs": 846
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
          "toolUseId": "tooluse_tnufVrqpxxzP9gPeF1TpEo",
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
          "toolUseId": "tooluse_tnufVrqpxxzP9gPeF1TpEo",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-SCRAP-INSPECTION-FORM",
                    "title": "طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02",
                    "url": "https://www.goeic.gov.eg/upload/online/2025/06/documents/files/ar/1731.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:09:09.777938+00:00",
                    "sha256": "0b2c8c11c28d06a410b9aaf8a291204ae98127bf7abf566460c356c42a372778",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 2,
                    "page_line_counts": [
                      24,
                      45
                    ]
                  },
                  {
                    "document_id": "EG-INSPECTION-GUIDE",
                    "title": "دليل وحدة فحص المنتجات",
                    "url": "https://www.goeic.gov.eg/upload/online/2024/04/documents/files/ar/1536.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:09:09.778772+00:00",
                    "sha256": "1bba93a347f1b400e8567043adba6595e57e6354dd606c046ad9cdca2dc92cb9",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 18,
                    "page_line_counts": [
                      5,
                      15,
                      14,
                      14,
                      9,
                      15,
                      17,
                      32,
                      36,
                      39,
                      10,
                      10,
                      9,
                      9,
                      9,
                      11,
                      8,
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15217,
    "output_tokens": 89,
    "total_tokens": 15306,
    "provider_total_tokens": 15306,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14751,
    "cache_write_input_tokens": 465
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4741122830000677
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
              "identifier": "EG-SCRAP-INSPECTION-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_qCvhvjVuJxdUJ03xHO9ovq",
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
        "inputTokens": 465,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14751,
    "cacheReadInputTokens": 14751,
    "cacheWriteInputTokenCount": 465,
    "cacheWriteInputTokens": 465,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 15306
  },
  "metrics": {
    "latencyMs": 1096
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
            "location": "source",
            "identifier": "EG-SCRAP-INSPECTION-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_qCvhvjVuJxdUJ03xHO9ovq",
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
          "toolUseId": "tooluse_qCvhvjVuJxdUJ03xHO9ovq",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \"رقم االصـدار \", \"rect\": [501.82000732421875, 46.050357818603516, 566.9028930664062, 61.59263610839844]}, {\"text\": \"تاريخ االصدار \", \"rect\": [497.1400146484375, 62.130374908447266, 566.771728515625, 77.67265319824219]}, {\"text\": \"تاريخ التعديل \", \"rect\": [503.9800109863281, 78.2303466796875, 566.7462158203125, 93.77262878417969]}, {\"text\": \"رقم الصفحة \", \"rect\": [507.82000732421875, 94.43035888671875, 566.8784790039062, 109.97264099121094]}, {\"text\": \":\", \"rect\": [483.3399963378906, 46.050357818603516, 487.24310302734375, 61.59263610839844]}, {\"text\": \":\", \"rect\": [483.3399963378906, 62.130374908447266, 487.24310302734375, 77.67265319824219]}, {\"text\": \":\", \"rect\": [483.3399963378906, 78.2303466796875, 487.24310302734375, 93.77262878417969]}, {\"text\": \":\", \"rect\": [483.3399963378906, 94.43035888671875, 487.24310302734375, 109.97264099121094]}, {\"text\": \" \", \"rect\": [477.1000061035156, 96.94880676269531, 480.16912841796875, 109.2583999633789]}, {\"text\": \"ا\", \"rect\": [468.70001220703125, 46.050357818603516, 471.6062927246094, 61.59263610839844]}, {\"text\": \"لثالث \", \"rect\": [439.7799987792969, 46.050357818603516, 468.7099609375, 61.59263610839844]}, {\"text\": \"26\", \"rect\": [456.82000732421875, 62.130374908447266, 471.64508056640625, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [452.9800109863281, 62.130374908447266, 456.88311767578125, 77.67265319824219]}, {\"text\": \"11\", \"rect\": [438.2200012207031, 62.130374908447266, 453.0450744628906, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [434.260009765625, 62.130374908447266, 438.1631164550781, 77.67265319824219]}, {\"text\": \"2024\", \"rect\": [404.8299865722656, 62.130374908447266, 434.2718811035156, 77.67265319824219]}, {\"text\": \" \", \"rect\": [398.3500061035156, 62.130374908447266, 401.8600158691406, 77.67265319824219]}, {\"text\": \" \", \"rect\": [465.1000061035156, 78.2303466796875, 468.6100158691406, 93.77262878417969]}, {\"text\": \"1/2\", \"rect\": [452.9800109863281, 94.43035888671875, 471.5250549316406, 109.97264099121094]}, {\"text\": \" \", \"rect\": [445.8999938964844, 94.43035888671875, 449.4100036621094, 109.97264099121094]}, {\"text\": \"الهيئة العامة للرقابة على الصادرات والواردات \", \"rect\": [164.66000366210938, 54.090335845947266, 371.8600158691406, 69.63261413574219]}, {\"text\": \"اإل دارة المركزية\", \"rect\": [302.4700012207031, 70.19036865234375, 377.6162414550781, 85.73265075683594]}, {\"text\": \"لشئون مكتب رئيس مجلس اإلدارة \", \"rect\": [155.4199981689453, 70.19036865234375, 381.1000061035156, 85.73265075683594]}, {\"text\": \"وحدة فحص المنتجات \", \"rect\": [219.2899932861328, 86.2703857421875, 317.260009765625, 101.81266784667969]}, {\"text\": \" \", \"rect\": [124.33999633789062, 120.22877502441406, 127.40911865234375, 132.5383758544922]}, {\"text\": \"F 07-01-01/02 طلب شهادة فحص \", \"rect\": [217.61000061035156, 111.09617614746094, 530.9345092773438, 137.56625366210938]}, {\"text\": \" \", \"rect\": [315.42999267578125, 111.09617614746094, 319.86688232421875, 128.89157104492188]}, {\"text\": \" لصنف\", \"rect\": [313.1499938964844, 129.4562225341797, 350.1133728027344, 147.25161743164062]}, {\"text\": \"خردة ومخلفات المنتجات \", \"rect\": [183.0500030517578, 129.4562225341797, 312.9917907714844, 147.25161743164062]}, {\"text\": \" \", \"rect\": [350.1099853515625, 129.4562225341797, 354.546875, 147.25161743164062]}, {\"text\": \"السيد ا\", \"rect\": [532.6599731445312, 148.75961303710938, 566.8143310546875, 166.42733764648438]}, {\"text\": \"لمهندس  /المدير التنفيذي لوحدة فحص المنتجات \", \"rect\": [275.92999267578125, 148.75961303710938, 532.6353759765625, 166.42733764648438]}, {\"text\": \" \", \"rect\": [565.2000122070312, 166.50497436523438, 566.0339965820312, 169.8499755859375]}, {\"text\": \"،،، تحية طيبة وبعد \", \"rect\": [248.69000244140625, 170.59963989257812, 354.9018249511719, 188.26736450195312]}, {\"text\": \" \", \"rect\": [565.2000122070312, 188.34500122070312, 566.0339965820312, 191.69000244140625]}, {\"text\": \" برجاء التكرم بالموافقة على\", \"rect\": [440.8599853515625, 192.2303466796875, 566.7848510742188, 207.7726287841797]}, {\"text\": \"إصدار شهادة فحص ل\", \"rect\": [345.19000244140625, 192.2303466796875, 440.8780822753906, 207.7726287841797]}, {\"text\": \"شحنة \", \"rect\": [316.1499938964844, 192.2303466796875, 345.18280029296875, 207.7726287841797]}, {\"text\": \"،بياناتها كما يلي \", \"rect\": [240.52999877929688, 192.2303466796875, 316.0633544921875, 207.7726287841797]}, {\"text\": \" إ مع\", \"rect\": [221.57000732421875, 192.2303466796875, 240.49136352539062, 207.7726287841797]}, {\"text\": \"ستعدادى التام لسداد أى رسوم:\", \"rect\": [83.06400299072266, 192.03378295898438, 221.50303649902344, 207.7726287841797]}, {\"text\": \" \", \"rect\": [75.14399719238281, 192.03378295898438, 79.047119140625, 207.68838500976562]}, {\"text\": \" \", \"rect\": [562.4400024414062, 207.90379333496094, 564.6751098632812, 216.86839294433594]}, {\"text\": \"المستورد \", \"rect\": [517.2999877929688, 217.35379028320312, 566.876708984375, 233.00839233398438]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 233.94381713867188, 566.9407958984375, 249.59841918945312]}, {\"text\": \" العنوان \", \"rect\": [304.75, 233.94381713867188, 504.6430969238281, 249.59841918945312]}, {\"text\": \" \", \"rect\": [200.69000244140625, 233.94381713867188, 204.59312438964844, 249.59841918945312]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 250.62380981445312, 566.9307250976562, 266.2784118652344]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 250.62380981445312, 504.6430969238281, 266.2784118652344]}, {\"text\": \" \", \"rect\": [200.69000244140625, 250.62380981445312, 204.59312438964844, 266.2784118652344]}, {\"text\": \" \", \"rect\": [562.4400024414062, 266.9737854003906, 564.6751098632812, 275.9383850097656]}, {\"text\": \"المصدر \", \"rect\": [525.0999755859375, 276.4237976074219, 566.8985595703125, 292.0783996582031]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 292.9837951660156, 566.9407958984375, 308.6383972167969]}, {\"text\": \" العنوان \", \"rect\": [304.75, 292.9837951660156, 504.6430969238281, 308.6383972167969]}, {\"text\": \" \", \"rect\": [200.69000244140625, 292.9837951660156, 204.59312438964844, 308.6383972167969]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 309.5437927246094, 566.9307250976562, 325.1983947753906]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 309.5437927246094, 504.6430969238281, 325.1983947753906]}, {\"text\": \" \", \"rect\": [200.69000244140625, 309.5437927246094, 204.59312438964844, 325.1983947753906]}, {\"text\": \" \", \"rect\": [562.4400024414062, 326.0137939453125, 564.6751098632812, 334.9783935546875]}, {\"text\": \"المنتج \", \"rect\": [531.3400268554688, 335.3437805175781, 566.8908081054688, 350.9983825683594]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 352.0238037109375, 566.9407958984375, 367.67840576171875]}, {\"text\": \" العنوان \", \"rect\": [304.75, 352.0238037109375, 504.6430969238281, 367.67840576171875]}, {\"text\": \" \", \"rect\": [200.69000244140625, 352.0238037109375, 204.59312438964844, 367.67840576171875]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 368.58380126953125, 566.9307250976562, 384.2384033203125]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 368.58380126953125, 504.6430969238281, 384.2384033203125]}, {\"text\": \" \", \"rect\": [200.69000244140625, 368.58380126953125, 204.59312438964844, 384.2384033203125]}, {\"text\": \" \", \"rect\": [562.4400024414062, 384.93377685546875, 564.6751098632812, 393.89837646484375]}, {\"text\": \" بيان ووصف\", \"rect\": [506.5, 394.4037780761719, 566.791748046875, 410.0583801269531]}, {\"text\": \"العينات:\", \"rect\": [470.6199951171875, 394.4037780761719, 506.573486328125, 410.0583801269531]}, {\"text\": \" \", \"rect\": [464.6199951171875, 397.1187744140625, 467.6891174316406, 409.4283752441406]}, {\"text\": \"الصنف المنشأ الكمية عدد الحاويات المرجع مالحظات \", \"rect\": [64.10399627685547, 411.1603698730469, 546.989990234375, 426.7026672363281]}, {\"text\": \" \", \"rect\": [527.6199951171875, 433.7637939453125, 531.5231323242188, 449.41839599609375]}, {\"text\": \" \", \"rect\": [438.5799865722656, 433.7637939453125, 442.48309326171875, 449.41839599609375]}, {\"text\": \" \", \"rect\": [349.510009765625, 433.7637939453125, 353.4131164550781, 449.41839599609375]}, {\"text\": \" \", \"rect\": [256.6099853515625, 433.7637939453125, 260.5130920410156, 449.41839599609375]}, {\"text\": \" \", \"rect\": [163.23379516601562, 454.9268798828125, 178.88839721679688, 458.8299865722656]}, {\"text\": \" \", \"rect\": [84.26399993896484, 433.7637939453125, 88.16712188720703, 449.41839599609375]}, {\"text\": \" \", \"rect\": [527.6199951171875, 462.56378173828125, 531.5231323242188, 478.2183837890625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 462.56378173828125, 442.48309326171875, 478.2183837890625]}, {\"text\": \" \", \"rect\": [349.510009765625, 462.56378173828125, 353.4131164550781, 478.2183837890625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 462.56378173828125, 260.5130920410156, 478.2183837890625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 462.56378173828125, 88.16712188720703, 478.2183837890625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 491.4837951660156, 531.5231323242188, 507.1383972167969]}, {\"text\": \" \", \"rect\": [438.5799865722656, 491.4837951660156, 442.48309326171875, 507.1383972167969]}, {\"text\": \" \", \"rect\": [349.510009765625, 491.4837951660156, 353.4131164550781, 507.1383972167969]}, {\"text\": \" \", \"rect\": [256.6099853515625, 491.4837951660156, 260.5130920410156, 507.1383972167969]}, {\"text\": \" \", \"rect\": [84.26399993896484, 491.4837951660156, 88.16712188720703, 507.1383972167969]}, {\"text\": \" \", \"rect\": [527.6199951171875, 520.2838134765625, 531.5231323242188, 535.9384155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 520.2838134765625, 442.48309326171875, 535.9384155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 520.2838134765625, 353.4131164550781, 535.9384155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 520.2838134765625, 260.5130920410156, 535.9384155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 520.2838134765625, 88.16712188720703, 535.9384155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 549.0838012695312, 531.5231323242188, 564.7384033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 549.0838012695312, 442.48309326171875, 564.7384033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 549.0838012695312, 353.4131164550781, 564.7384033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 549.0838012695312, 260.5130920410156, 564.7384033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 549.0838012695312, 88.16712188720703, 564.7384033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 578.0338134765625, 531.5231323242188, 593.6884155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 578.0338134765625, 442.48309326171875, 593.6884155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 578.0338134765625, 353.4131164550781, 593.6884155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 578.0338134765625, 260.5130920410156, 593.6884155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 578.0338134765625, 88.16712188720703, 593.6884155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 606.8338012695312, 531.5231323242188, 622.4884033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 606.8338012695312, 442.48309326171875, 622.4884033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 606.8338012695312, 353.4131164550781, 622.4884033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 606.8338012695312, 260.5130920410156, 622.4884033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 606.8338012695312, 88.16712188720703, 622.4884033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 635.7538452148438, 531.5231323242188, 651.408447265625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 635.7538452148438, 442.48309326171875, 651.408447265625]}, {\"text\": \" \", \"rect\": [349.510009765625, 635.7538452148438, 353.4131164550781, 651.408447265625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 635.7538452148438, 260.5130920410156, 651.408447265625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 635.7538452148438, 88.16712188720703, 651.408447265625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 664.5538330078125, 531.5231323242188, 680.2084350585938]}, {\"text\": \" \", \"rect\": [438.5799865722656, 664.5538330078125, 442.48309326171875, 680.2084350585938]}, {\"text\": \" \", \"rect\": [349.510009765625, 664.5538330078125, 353.4131164550781, 680.2084350585938]}, {\"text\": \" \", \"rect\": [256.6099853515625, 664.5538330078125, 260.5130920410156, 680.2084350585938]}, {\"text\": \" \", \"rect\": [84.26399993896484, 664.5538330078125, 88.16712188720703, 680.2084350585938]}, {\"text\": \" \", \"rect\": [527.6199951171875, 693.349853515625, 531.5231323242188, 709.0044555664062]}, {\"text\": \" \", \"rect\": [438.5799865722656, 693.349853515625, 442.48309326171875, 709.0044555664062]}, {\"text\": \" \", \"rect\": [349.510009765625, 693.349853515625, 353.4131164550781, 709.0044555664062]}, {\"text\": \" \", \"rect\": [256.6099853515625, 693.349853515625, 260.5130920410156, 709.0044555664062]}, {\"text\": \" \", \"rect\": [84.26399993896484, 693.349853515625, 88.16712188720703, 709.0044555664062]}, {\"text\": \" \", \"rect\": [560.8800048828125, 716.1047973632812, 563.9490966796875, 728.4144287109375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 45.36004638671875, 140.3000030517578, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.36004638671875, 140.77999877929688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 45.36004638671875, 392.3500061035156, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.36004638671875, 392.83001708984375, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 45.36004638671875, 476.85400390625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [476.8599853515625, 45.36004638671875, 477.3399658203125, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [477.3399963378906, 45.36004638671875, 492.4599914550781, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.4599914550781, 45.36004638671875, 492.94000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.94000244140625, 45.36004638671875, 571.9240112304688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.83599853515625, 40.20000076293945, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.83599853515625, 140.77999877929688, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.83599853515625, 392.83001708984375, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.83599853515625, 572.4000244140625, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.300048828125, 40.20000076293945, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.300048828125, 140.77999877929688, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 110.300048828125, 392.3500061035156, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.300048828125, 392.83001708984375, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.300048828125, 572.4000244140625, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.77996826171875, 40.20000076293945, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 147.6199951171875, 140.3000030517578, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.77996826171875, 140.77999877929688, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 147.6199951171875, 140.77999877929688, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 147.6199951171875, 392.3500061035156, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.77996826171875, 392.83001708984375, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 147.6199951171875, 392.83001708984375, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 147.6199951171875, 571.9199829101562, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.77996826171875, 572.4000244140625, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [525.0999755859375, 231.5, 566.7639770507812, 232.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 233.17999267578125, 213.64999389648438, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.17999267578125, 214.1300048828125, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 233.17999267578125, 349.75, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.17999267578125, 350.22998046875, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 233.17999267578125, 513.6900024414062, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.17999267578125, 514.1800537109375, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 233.17999267578125, 571.9240112304688, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.666015625, 40.20000076293945, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.666015625, 214.1300048828125, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.666015625, 350.22998046875, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.666015625, 514.1800537109375, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.666015625, 572.4000244140625, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 249.8900146484375, 40.20000076293945, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 249.8900146484375, 213.64999389648438, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 249.8900146484375, 214.1300048828125, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 249.8900146484375, 349.75, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 249.8900146484375, 350.22998046875, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 249.8900146484375, 513.6900024414062, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 249.8900146484375, 514.1800537109375, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 249.8900146484375, 571.9240112304688, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 249.8900146484375, 572.4000244140625, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 250.3699951171875, 40.20000076293945, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 266.45001220703125, 213.64999389648438, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 250.3699951171875, 214.1300048828125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 266.45001220703125, 214.1300048828125, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 266.45001220703125, 349.75, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 250.3699951171875, 350.22998046875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 266.45001220703125, 350.22998046875, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 266.45001220703125, 513.6900024414062, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 250.3699951171875, 514.1800537109375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 266.45001220703125, 514.1800537109375, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 266.45001220703125, 571.9240112304688, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 250.3699951171875, 572.4000244140625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [532.9000244140625, 290.57000732421875, 566.7640380859375, 292.010009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 292.2500305175781, 213.64999389648438, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.2500305175781, 214.1300048828125, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 292.2500305175781, 349.75, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.2500305175781, 350.22998046875, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 292.2500305175781, 513.6900024414062, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.2500305175781, 514.1800537109375, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 292.2500305175781, 571.9240112304688, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.7300109863281, 40.20000076293945, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.7300109863281, 214.1300048828125, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.7300109863281, 350.22998046875, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.7300109863281, 514.1800537109375, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.7300109863281, 572.4000244140625, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 308.8100280761719, 40.20000076293945, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 308.8100280761719, 213.64999389648438, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 308.8100280761719, 214.1300048828125, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 308.8100280761719, 349.75, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 308.8100280761719, 350.22998046875, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 308.8100280761719, 513.6900024414062, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 308.8100280761719, 514.1800537109375, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 308.8100280761719, 571.9240112304688, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 308.8100280761719, 572.4000244140625, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 309.28997802734375, 40.20000076293945, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 325.489990234375, 213.64999389648438, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 309.28997802734375, 214.1300048828125, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 325.489990234375, 214.1300048828125, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 325.489990234375, 349.75, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 309.28997802734375, 350.22998046875, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 325.489990234375, 350.22998046875, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 325.489990234375, 513.6900024414062, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 309.28997802734375, 514.1800537109375, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 325.489990234375, 514.1800537109375, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 325.489990234375, 571.9240112304688, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 309.28997802734375, 572.4000244140625, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [539.1400146484375, 349.489990234375, 566.7640380859375, 350.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 351.28997802734375, 213.64999389648438, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.28997802734375, 214.1300048828125, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 351.28997802734375, 349.75, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.28997802734375, 350.22998046875, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 351.28997802734375, 513.6900024414062, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.28997802734375, 514.1800537109375, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 351.28997802734375, 571.9240112304688, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.77001953125, 40.20000076293945, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.77001953125, 214.1300048828125, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.77001953125, 350.22998046875, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.77001953125, 514.1800537109375, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.77001953125, 572.4000244140625, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 367.8499755859375, 40.20000076293945, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 367.8499755859375, 213.64999389648438, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 367.8499755859375, 214.1300048828125, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 367.8499755859375, 349.75, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 367.8499755859375, 350.22998046875, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 367.8499755859375, 513.6900024414062, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 367.8499755859375, 514.1800537109375, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 367.8499755859375, 571.9240112304688, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 367.8499755859375, 572.4000244140625, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 368.33001708984375, 40.20000076293945, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 384.4100036621094, 213.64999389648438, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 368.33001708984375, 214.1300048828125, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 384.4100036621094, 214.1300048828125, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 384.4100036621094, 349.75, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 368.33001708984375, 350.22998046875, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 384.4100036621094, 350.22998046875, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 384.4100036621094, 513.6900024414062, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 368.33001708984375, 514.1800537109375, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 384.4100036621094, 514.1800537109375, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 384.4100036621094, 571.9240112304688, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 368.33001708984375, 572.4000244140625, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [470.5, 408.54998779296875, 566.7639770507812, 409.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 410.22998046875, 128.4239959716797, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.22998046875, 128.90000915527344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 410.22998046875, 208.00399780273438, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.22998046875, 208.49000549316406, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 410.22998046875, 304.8740234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.22998046875, 305.3499755859375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 410.22998046875, 393.6700134277344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.22998046875, 394.1500244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 410.22998046875, 482.9739990234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.22998046875, 483.4599914550781, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 410.22998046875, 571.9240112304688, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.71002197265625, 40.20000076293945, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.71002197265625, 128.90000915527344, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.71002197265625, 208.49000549316406, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.71002197265625, 305.3499755859375, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.71002197265625, 394.1500244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.71002197265625, 483.4599914550781, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.71002197265625, 572.4000244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 426.78997802734375, 40.20000076293945, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 426.78997802734375, 128.4239959716797, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 426.78997802734375, 128.90000915527344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 426.78997802734375, 208.00399780273438, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 426.78997802734375, 208.49000549316406, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 426.78997802734375, 304.8740234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 426.78997802734375, 305.3499755859375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 426.78997802734375, 393.6700134277344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 426.78997802734375, 394.1500244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 426.78997802734375, 482.9739990234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 426.78997802734375, 483.4599914550781, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 426.78997802734375, 571.9240112304688, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 426.78997802734375, 572.4000244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 427.2699890136719, 40.20000076293945, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 427.2699890136719, 128.90000915527344, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 427.2699890136719, 208.49000549316406, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 427.2699890136719, 305.3499755859375, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 427.2699890136719, 394.1500244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 427.2699890136719, 483.4599914550781, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 427.2699890136719, 572.4000244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 455.7099914550781, 40.20000076293945, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 455.7099914550781, 128.4239959716797, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 455.7099914550781, 128.90000915527344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 455.7099914550781, 208.49000549316406, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 455.7099914550781, 304.8740234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 455.7099914550781, 305.3499755859375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 455.7099914550781, 393.6700134277344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 455.7099914550781, 394.1500244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 455.7099914550781, 482.9739990234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 455.7099914550781, 483.4599914550781, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 455.7099914550781, 571.9240112304688, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 455.7099914550781, 572.4000244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 456.19000244140625, 40.20000076293945, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 456.19000244140625, 128.90000915527344, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 456.19000244140625, 208.49000549316406, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 456.19000244140625, 305.3499755859375, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 456.19000244140625, 394.1500244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 456.19000244140625, 483.4599914550781, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 456.19000244140625, 572.4000244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.5099792480469, 40.20000076293945, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 484.5099792480469, 128.4239959716797, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.5099792480469, 128.90000915527344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.5099792480469, 208.49000549316406, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 484.5099792480469, 304.8740234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.5099792480469, 305.3499755859375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 484.5099792480469, 393.6700134277344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.5099792480469, 394.1500244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 484.5099792480469, 482.9739990234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.5099792480469, 483.4599914550781, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 484.5099792480469, 571.9240112304688, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.5099792480469, 572.4000244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.989990234375, 40.20000076293945, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.989990234375, 128.90000915527344, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.989990234375, 208.49000549316406, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.989990234375, 305.3499755859375, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.989990234375, 394.1500244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.989990234375, 483.4599914550781, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.989990234375, 572.4000244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.4300537109375, 40.20000076293945, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 513.4300537109375, 128.4239959716797, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.4300537109375, 128.90000915527344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.4300537109375, 208.49000549316406, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 513.4300537109375, 304.8740234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.4300537109375, 305.3499755859375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 513.4300537109375, 393.6700134277344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.4300537109375, 394.1500244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 513.4300537109375, 482.9739990234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.4300537109375, 483.4599914550781, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 513.4300537109375, 571.9240112304688, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.4300537109375, 572.4000244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.9100341796875, 40.20000076293945, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.9100341796875, 128.90000915527344, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.9100341796875, 208.49000549316406, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.9100341796875, 305.3499755859375, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.9100341796875, 394.1500244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.9100341796875, 483.4599914550781, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.9100341796875, 572.4000244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.2300415039062, 40.20000076293945, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 542.2300415039062, 128.4239959716797, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.2300415039062, 128.90000915527344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.2300415039062, 208.49000549316406, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 542.2300415039062, 304.8740234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.2300415039062, 305.3499755859375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 542.2300415039062, 393.6700134277344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.2300415039062, 394.1500244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 542.2300415039062, 482.9739990234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.2300415039062, 483.4599914550781, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 542.2300415039062, 571.9240112304688, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.2300415039062, 572.4000244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.7160034179688, 40.20000076293945, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.7160034179688, 128.90000915527344, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.7160034179688, 208.49000549316406, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.7160034179688, 305.3499755859375, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.7160034179688, 394.1500244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.7160034179688, 483.4599914550781, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.7160034179688, 572.4000244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.1800537109375, 40.20000076293945, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 571.1800537109375, 128.4239959716797, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.1800537109375, 128.90000915527344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.1800537109375, 208.49000549316406, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 571.1800537109375, 304.8740234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.1800537109375, 305.3499755859375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 571.1800537109375, 393.6700134277344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.1800537109375, 394.1500244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 571.1800537109375, 482.9739990234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.1800537109375, 483.4599914550781, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 571.1800537109375, 571.9240112304688, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.1800537109375, 572.4000244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.6600341796875, 40.20000076293945, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.6600341796875, 128.90000915527344, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.6600341796875, 208.49000549316406, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.6600341796875, 305.3499755859375, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.6600341796875, 394.1500244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.6600341796875, 483.4599914550781, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.6600341796875, 572.4000244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 599.9800415039062, 40.20000076293945, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 599.9800415039062, 128.4239959716797, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 599.9800415039062, 128.90000915527344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 599.9800415039062, 208.49000549316406, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 599.9800415039062, 304.8740234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 599.9800415039062, 305.3499755859375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 599.9800415039062, 393.6700134277344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 599.9800415039062, 394.1500244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 599.9800415039062, 482.9739990234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 599.9800415039062, 483.4599914550781, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 599.9800415039062, 571.9240112304688, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 599.9800415039062, 572.4000244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 600.4599609375, 40.20000076293945, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 600.4599609375, 128.90000915527344, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 600.4599609375, 208.49000549316406, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 600.4599609375, 305.3499755859375, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 600.4599609375, 394.1500244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 600.4599609375, 483.4599914550781, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 600.4599609375, 572.4000244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 628.780029296875, 40.20000076293945, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 628.780029296875, 128.4239959716797, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 628.780029296875, 128.90000915527344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 628.780029296875, 208.49000549316406, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 628.780029296875, 304.8740234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 628.780029296875, 305.3499755859375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 628.780029296875, 393.6700134277344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 628.780029296875, 394.1500244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 628.780029296875, 482.9739990234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 628.780029296875, 483.4599914550781, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 628.780029296875, 571.9240112304688, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 628.780029296875, 572.4000244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 629.260009765625, 40.20000076293945, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 629.260009765625, 128.90000915527344, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 629.260009765625, 208.49000549316406, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 629.260009765625, 305.3499755859375, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 629.260009765625, 394.1500244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 629.260009765625, 483.4599914550781, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 629.260009765625, 572.4000244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 657.699951171875, 40.20000076293945, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 657.699951171875, 128.4239959716797, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 657.699951171875, 128.90000915527344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 657.699951171875, 208.49000549316406, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 657.699951171875, 304.8740234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 657.699951171875, 305.3499755859375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 657.699951171875, 393.6700134277344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 657.699951171875, 394.1500244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 657.699951171875, 482.9739990234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 657.699951171875, 483.4599914550781, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 657.699951171875, 571.9240112304688, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 657.699951171875, 572.4000244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 658.1799926757812, 40.20000076293945, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 658.1799926757812, 128.90000915527344, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 658.1799926757812, 208.49000549316406, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 658.1799926757812, 305.3499755859375, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 658.1799926757812, 394.1500244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 658.1799926757812, 483.4599914550781, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 658.1799926757812, 572.4000244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.5, 40.20000076293945, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 686.5, 128.4239959716797, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.5, 128.90000915527344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.5, 208.49000549316406, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 686.5, 304.8740234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.5, 305.3499755859375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 686.5, 393.6700134277344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.5, 394.1500244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 686.5, 482.9739990234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.5, 483.4599914550781, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 686.5, 571.9240112304688, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.5, 572.4000244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.9760131835938, 40.20000076293945, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 715.416015625, 128.4239959716797, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.9760131835938, 128.90000915527344, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 715.416015625, 128.90000915527344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 715.416015625, 208.00399780273438, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.9760131835938, 208.49000549316406, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 715.416015625, 208.49000549316406, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 715.416015625, 304.8740234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.9760131835938, 305.3499755859375, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 715.416015625, 305.3499755859375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 715.416015625, 393.6700134277344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.9760131835938, 394.1500244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 715.416015625, 394.1500244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 715.416015625, 482.9739990234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.9760131835938, 483.4599914550781, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 715.416015625, 483.4599914550781, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 715.416015625, 571.9240112304688, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.9760131835938, 572.4000244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 755.1599731445312, 29.520000457763672, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 762.5040283203125, 36.86399841308594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 24.45599937438965, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 756.8400268554688, 31.7760009765625, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 756.8400268554688, 32.35200119018555, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 767.5440063476562, 31.7760009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 24.45599937438965, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 34.608001708984375, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 759.6719970703125, 34.608001708984375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 767.5440063476562, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 23.9959716796875, 36.86399841308594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25604248046875, 36.86399841308594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25201416015625, 29.520000457763672, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 36.86399841308594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 35.15999984741211, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 31.89398193359375, 35.15999984741211, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 24.45599937438965, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 32.35200119018555, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 24.00201416015625, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.15399169921875, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.14801025390625, 24.45599937438965, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 755.1599731445312, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 762.5040283203125, 49.944000244140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 767.5440063476562, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 755.1599731445312, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 762.5040283203125, 63.02400207519531, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 767.5440063476562, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 755.1599731445312, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 762.5040283203125, 76.10400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 767.5440063476562, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 755.1599731445312, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 762.5040283203125, 89.18399810791016, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 767.5440063476562, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 755.1599731445312, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 762.5040283203125, 102.26399993896484, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 767.5440063476562, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 755.1599731445312, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 762.5040283203125, 115.33999633789062, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 767.5440063476562, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 755.1599731445312, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 762.5040283203125, 128.4199981689453, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 767.5440063476562, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 755.1599731445312, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 762.5040283203125, 141.5, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 767.5440063476562, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 755.1599731445312, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 762.5040283203125, 154.60398864746094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 767.5440063476562, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 755.1599731445312, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 762.5040283203125, 167.68399047851562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 767.5440063476562, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 755.1599731445312, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 762.5040283203125, 180.7639923095703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 767.5440063476562, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 755.1599731445312, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 762.5040283203125, 193.85000610351562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 767.5440063476562, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 755.1599731445312, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 762.5040283203125, 206.9300079345703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 767.5440063476562, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 755.1599731445312, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 762.5040283203125, 220.010009765625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 767.5440063476562, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 755.1599731445312, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 762.5040283203125, 233.0900115966797, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 767.5440063476562, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 755.1599731445312, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 762.5040283203125, 246.17001342773438, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 767.5440063476562, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 755.1599731445312, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 762.5040283203125, 259.25, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 767.5440063476562, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 755.1599731445312, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 762.5040283203125, 272.35400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 767.5440063476562, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 755.1599731445312, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 762.5040283203125, 285.43402099609375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 767.5440063476562, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 755.1599731445312, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 762.5040283203125, 298.5140075683594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 767.5440063476562, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 755.1599731445312, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 762.5040283203125, 311.593994140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 767.5440063476562, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 755.1599731445312, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 762.5040283203125, 324.66998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 767.5440063476562, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 755.1599731445312, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 762.5040283203125, 337.75, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 767.5440063476562, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 755.1599731445312, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 762.5040283203125, 350.8299865722656, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 767.5440063476562, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 755.1599731445312, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 762.5040283203125, 363.9100036621094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 767.5440063476562, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 755.1599731445312, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 762.5040283203125, 376.989990234375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 767.5440063476562, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 755.1599731445312, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 762.5040283203125, 390.1899719238281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 767.5440063476562, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 755.1599731445312, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 762.5040283203125, 403.41400146484375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 767.5440063476562, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 755.1599731445312, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 762.5040283203125, 416.614013671875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 767.5440063476562, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 755.1599731445312, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 762.5040283203125, 429.8139953613281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 767.5440063476562, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 755.1599731445312, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 762.5040283203125, 443.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 767.5440063476562, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 755.1599731445312, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 762.5040283203125, 456.2200012207031, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 767.5440063476562, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 755.1599731445312, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 762.5040283203125, 469.41998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 767.5440063476562, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 755.1599731445312, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 762.5040283203125, 482.6199951171875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 767.5440063476562, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 755.1599731445312, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 762.5040283203125, 495.8199768066406, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 767.5440063476562, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 755.1599731445312, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 762.5040283203125, 509.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 767.5440063476562, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 755.1599731445312, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 762.5040283203125, 522.2440185546875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 767.5440063476562, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 755.1599731445312, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 762.5040283203125, 535.4440307617188, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 767.5440063476562, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 755.1599731445312, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 762.5040283203125, 548.6439819335938, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 767.5440063476562, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 755.1599731445312, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 762.5040283203125, 561.8400268554688, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 767.5440063476562, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 755.1599731445312, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 762.5040283203125, 575.0400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 767.5440063476562, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 23.9959716796875, 49.944000244140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 26.25604248046875, 49.944000244140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 24.0040283203125, 49.944000244140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 23.9959716796875, 63.02400207519531, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 26.25604248046875, 63.02400207519531, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 24.0040283203125, 63.02400207519531, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 23.9959716796875, 76.10400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 26.25604248046875, 76.10400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 24.0040283203125, 76.10400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 23.9959716796875, 89.18399810791016, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 26.25604248046875, 89.18399810791016, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 24.0040283203125, 89.18399810791016, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 23.9959716796875, 102.26399993896484, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 26.25604248046875, 102.26399993896484, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 24.0040283203125, 102.26399993896484, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 23.9959716796875, 115.33999633789062, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 26.25604248046875, 115.33999633789062, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 24.0040283203125, 115.33999633789062, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 23.9959716796875, 128.4199981689453, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 26.25604248046875, 128.4199981689453, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 24.0040283203125, 128.4199981689453, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 23.9959716796875, 141.5, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 26.25604248046875, 141.5, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 24.0040283203125, 141.5, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 23.9959716796875, 154.60398864746094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 26.25604248046875, 154.60398864746094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 24.0040283203125, 154.60398864746094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 23.9959716796875, 167.68399047851562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 26.25604248046875, 167.68399047851562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 24.0040283203125, 167.68399047851562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 23.9959716796875, 180.7639923095703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 26.25604248046875, 180.7639923095703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 24.0040283203125, 180.7639923095703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 23.9959716796875, 193.85000610351562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 26.25604248046875, 193.85000610351562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 24.0040283203125, 193.85000610351562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 23.9959716796875, 206.9300079345703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 26.25604248046875, 206.9300079345703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 24.0040283203125, 206.9300079345703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 23.9959716796875, 220.010009765625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 26.25604248046875, 220.010009765625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 24.0040283203125, 220.010009765625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 23.9959716796875, 233.0900115966797, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 26.25604248046875, 233.0900115966797, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 24.0040283203125, 233.0900115966797, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 23.9959716796875, 246.17001342773438, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 26.25604248046875, 246.17001342773438, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 24.0040283203125, 246.17001342773438, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 23.9959716796875, 259.25, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 26.25604248046875, 259.25, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 24.0040283203125, 259.25, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 23.9959716796875, 272.35400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 26.25604248046875, 272.35400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 24.0040283203125, 272.35400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 23.9959716796875, 285.43402099609375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 26.25604248046875, 285.43402099609375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 24.0040283203125, 285.43402099609375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 23.9959716796875, 298.5140075683594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 26.25604248046875, 298.5140075683594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 24.0040283203125, 298.5140075683594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 23.9959716796875, 311.593994140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 26.25604248046875, 311.593994140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 24.0040283203125, 311.593994140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 23.9959716796875, 324.66998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 26.25604248046875, 324.66998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 24.0040283203125, 324.66998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 23.9959716796875, 337.75, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 26.25604248046875, 337.75, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 24.0040283203125, 337.75, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 23.9959716796875, 350.8299865722656, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 26.25604248046875, 350.8299865722656, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 24.0040283203125, 350.8299865722656, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 23.9959716796875, 363.9100036621094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 26.25604248046875, 363.9100036621094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 24.0040283203125, 363.9100036621094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 23.9959716796875, 376.989990234375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 26.25604248046875, 376.989990234375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 24.0040283203125, 376.989990234375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 23.9959716796875, 390.1899719238281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 26.25604248046875, 390.1899719238281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 24.0040283203125, 390.1899719238281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 23.9959716796875, 403.41400146484375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 26.25604248046875, 403.41400146484375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 24.0040283203125, 403.41400146484375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 23.9959716796875, 416.614013671875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 26.25604248046875, 416.614013671875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 24.0040283203125, 416.614013671875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 23.9959716796875, 429.8139953613281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 26.25604248046875, 429.8139953613281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 24.0040283203125, 429.8139953613281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 23.9959716796875, 443.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 26.25604248046875, 443.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 24.0040283203125, 443.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 23.9959716796875, 456.2200012207031, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 26.25604248046875, 456.2200012207031, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 24.0040283203125, 456.2200012207031, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 23.9959716796875, 469.41998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 26.25604248046875, 469.41998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 24.0040283203125, 469.41998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 23.9959716796875, 482.6199951171875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 26.25604248046875, 482.6199951171875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 24.0040283203125, 482.6199951171875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 23.9959716796875, 495.8199768066406, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 26.25604248046875, 495.8199768066406, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 24.0040283203125, 495.8199768066406, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 23.9959716796875, 509.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 26.25604248046875, 509.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 24.0040283203125, 509.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 23.9959716796875, 522.2440185546875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 26.25604248046875, 522.2440185546875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 24.0040283203125, 522.2440185546875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 23.9959716796875, 535.4440307617188, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 26.25604248046875, 535.4440307617188, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 24.0040283203125, 535.4440307617188, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 23.9959716796875, 548.6439819335938, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 26.25604248046875, 548.6439819335938, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 24.0040283203125, 548.6439819335938, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 23.9959716796875, 561.8400268554688, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 26.25604248046875, 561.8400268554688, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 24.0040283203125, 561.8400268554688, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 23.9959716796875, 575.0400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 26.25604248046875, 575.0400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 24.0040283203125, 575.0400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 755.1599731445312, 588.0, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 762.5040283203125, 585.719970703125, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 755.1599731445312, 585.7200927734375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 767.5440063476562, 577.2959594726562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 760.2239990234375, 577.2960205078125, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 759.6719970703125, 588.0, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 760.2239990234375, 587.9959716796875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 767.5440063476562, 587.9979858398438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 580.1019897460938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 587.9979858398438, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 755.1599731445312, 587.9959716796875, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 23.9959716796875, 588.0, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 26.25201416015625, 585.7200927734375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 26.25604248046875, 585.719970703125, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 34.70001220703125, 587.9959716796875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 34.7039794921875, 587.9959716796875, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 24.0, 580.1019897460938, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 24.0040283203125, 587.9959716796875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 23.99798583984375, 587.9959716796875, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 31.89398193359375, 588.0039672851562, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 23.99798583984375, 577.8519897460938, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 24.0040283203125, 577.8479614257812, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 36.95599365234375, 588.0, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 36.95599365234375, 585.7200927734375, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 36.95599365234375, 587.9959716796875, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 50.156005859375, 588.0, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 50.156005859375, 585.7200927734375, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 50.156005859375, 587.9959716796875, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 63.35601806640625, 588.0, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 63.35601806640625, 585.7200927734375, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 63.35601806640625, 587.9959716796875, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 76.55596923828125, 588.0, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 76.55596923828125, 585.7200927734375, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 76.55596923828125, 587.9959716796875, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 89.77996826171875, 588.0, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 89.77996826171875, 585.7200927734375, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 89.77996826171875, 587.9959716796875, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 102.97998046875, 588.0, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 102.97998046875, 585.7200927734375, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 102.97998046875, 587.9959716796875, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 116.17999267578125, 588.0, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 116.17999267578125, 585.7200927734375, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 116.17999267578125, 587.9959716796875, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 129.3800048828125, 588.0, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 129.3800048828125, 585.7200927734375, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 129.3800048828125, 587.9959716796875, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 142.5799560546875, 588.0, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 142.5799560546875, 585.7200927734375, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 142.5799560546875, 587.9959716796875, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 155.77996826171875, 588.0, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 155.77996826171875, 585.7200927734375, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 155.77996826171875, 587.9959716796875, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 168.97998046875, 588.0, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 168.97998046875, 585.7200927734375, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 168.97998046875, 587.9959716796875, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 182.29998779296875, 588.0, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 182.29998779296875, 585.7200927734375, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 182.29998779296875, 587.9959716796875, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 195.6199951171875, 588.0, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 195.6199951171875, 585.7200927734375, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 195.6199951171875, 587.9959716796875, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 208.94598388671875, 588.0, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 208.94598388671875, 585.7200927734375, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 208.94598388671875, 587.9959716796875, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 222.2659912109375, 588.0, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 222.2659912109375, 585.7200927734375, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 222.2659912109375, 587.9959716796875, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 235.58599853515625, 588.0, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 235.58599853515625, 585.7200927734375, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 235.58599853515625, 587.9959716796875, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 248.92999267578125, 588.0, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 248.92999267578125, 585.7200927734375, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 248.92999267578125, 587.9959716796875, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 262.25, 588.0, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 262.25, 585.7200927734375, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 262.25, 587.9959716796875, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 275.57000732421875, 588.0, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 275.57000732421875, 585.7200927734375, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 275.57000732421875, 587.9959716796875, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 288.8899841308594, 588.0, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 288.8899841308594, 585.7200927734375, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 288.8899841308594, 587.9959716796875, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 302.2099914550781, 588.0, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 302.2099914550781, 585.7200927734375, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 302.2099914550781, 587.9959716796875, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 315.5299987792969, 588.0, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 315.5299987792969, 585.7200927734375, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 315.5299987792969, 587.9959716796875, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 328.8499755859375, 588.0, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 328.8499755859375, 585.7200927734375, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 328.8499755859375, 587.9959716796875, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 342.16998291015625, 588.0, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 342.16998291015625, 585.7200927734375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 342.16998291015625, 587.9959716796875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 355.489990234375, 588.0, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 355.489990234375, 585.7200927734375, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 355.489990234375, 587.9959716796875, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 368.8059997558594, 588.0, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 368.8059997558594, 585.7200927734375, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 368.8059997558594, 587.9959716796875, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 382.1260070800781, 588.0, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 382.1260070800781, 585.7200927734375, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 382.1260070800781, 587.9959716796875, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 395.4460144042969, 588.0, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 395.4460144042969, 585.7200927734375, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 395.4460144042969, 587.9959716796875, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 408.78997802734375, 588.0, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 408.78997802734375, 585.7200927734375, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 408.78997802734375, 587.9959716796875, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 422.1099853515625, 588.0, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 422.1099853515625, 585.7200927734375, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 422.1099853515625, 587.9959716796875, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 435.42999267578125, 588.0, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 435.42999267578125, 585.7200927734375, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 435.42999267578125, 587.9959716796875, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 448.75, 588.0, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 448.75, 585.7200927734375, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 448.75, 587.9959716796875, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 462.0699768066406, 588.0, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 462.0699768066406, 585.7200927734375, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 462.0699768066406, 587.9959716796875, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 475.3899841308594, 588.0, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 475.3899841308594, 585.7200927734375, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 475.3899841308594, 587.9959716796875, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 488.7099914550781, 588.0, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 488.7099914550781, 585.7200927734375, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 488.7099914550781, 587.9959716796875, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 502.0299987792969, 588.0, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 502.0299987792969, 585.7200927734375, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 502.0299987792969, 587.9959716796875, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 515.3499755859375, 588.0, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 515.3499755859375, 585.7200927734375, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 515.3499755859375, 587.9959716796875, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 528.676025390625, 588.0, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 528.676025390625, 585.7200927734375, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 528.676025390625, 587.9959716796875, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 541.9959716796875, 588.0, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 541.9959716796875, 585.7200927734375, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 541.9959716796875, 587.9959716796875, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 555.3159790039062, 588.0, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 555.3159790039062, 585.7200927734375, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 555.3159790039062, 587.9959716796875, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 568.6600341796875, 588.0, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 568.6600341796875, 585.7200927734375, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 568.6600341796875, 587.9959716796875, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 581.97998046875, 588.0, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 581.97998046875, 585.7200927734375, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 581.97998046875, 587.9959716796875, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 595.2999877929688, 588.0, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 595.2999877929688, 585.7200927734375, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 595.2999877929688, 587.9959716796875, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 608.6199951171875, 588.0, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 608.6199951171875, 585.7200927734375, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 608.6199951171875, 587.9959716796875, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 621.9400024414062, 588.0, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 621.9400024414062, 585.7200927734375, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 621.9400024414062, 587.9959716796875, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 635.260009765625, 588.0, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 635.260009765625, 585.7200927734375, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 635.260009765625, 587.9959716796875, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 648.5800170898438, 588.0, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 648.5800170898438, 585.7200927734375, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 648.5800170898438, 587.9959716796875, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 661.9000244140625, 588.0, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 661.9000244140625, 585.7200927734375, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 661.9000244140625, 587.9959716796875, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 675.219970703125, 588.0, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 675.219970703125, 585.7200927734375, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 675.219970703125, 587.9959716796875, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 688.5360107421875, 588.0, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 688.5360107421875, 585.7200927734375, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 688.5360107421875, 587.9959716796875, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 701.8560180664062, 588.0, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 701.8560180664062, 585.7200927734375, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 701.8560180664062, 587.9959716796875, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 715.176025390625, 588.0, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 715.176025390625, 585.7200927734375, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 715.176025390625, 587.9959716796875, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 728.4959716796875, 588.0, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 728.4959716796875, 585.7200927734375, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 728.4959716796875, 587.9959716796875, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 741.8400268554688, 588.0, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 741.8400268554688, 585.7200927734375, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 741.8400268554688, 587.9959716796875, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 36.86399841308594, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 36.95599365234375, 29.520000457763672, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 24.45599937438965, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 36.86399841308594, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 50.156005859375, 29.520000457763672, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 24.45599937438965, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 36.86399841308594, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 63.35601806640625, 29.520000457763672, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 24.45599937438965, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 36.86399841308594, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 76.55596923828125, 29.520000457763672, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 24.45599937438965, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 36.86399841308594, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 89.77996826171875, 29.520000457763672, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 24.45599937438965, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 36.86399841308594, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 102.97998046875, 29.520000457763672, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 24.45599937438965, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 36.86399841308594, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 116.17999267578125, 29.520000457763672, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 24.45599937438965, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 36.86399841308594, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 129.3800048828125, 29.520000457763672, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 24.45599937438965, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 36.86399841308594, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 142.5799560546875, 29.520000457763672, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 24.45599937438965, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 36.86399841308594, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 155.77996826171875, 29.520000457763672, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 24.45599937438965, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 36.86399841308594, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 168.97998046875, 29.520000457763672, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 24.45599937438965, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 36.86399841308594, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 182.29998779296875, 29.520000457763672, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 24.45599937438965, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 36.86399841308594, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 195.6199951171875, 29.520000457763672, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 24.45599937438965, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 36.86399841308594, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 208.94598388671875, 29.520000457763672, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 24.45599937438965, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 36.86399841308594, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 222.2659912109375, 29.520000457763672, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 24.45599937438965, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 36.86399841308594, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 235.58599853515625, 29.520000457763672, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 24.45599937438965, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 36.86399841308594, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 248.92999267578125, 29.520000457763672, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 24.45599937438965, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 36.86399841308594, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 262.25, 29.520000457763672, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 24.45599937438965, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 36.86399841308594, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 275.57000732421875, 29.520000457763672, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 24.45599937438965, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 36.86399841308594, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 288.8899841308594, 29.520000457763672, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 24.45599937438965, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 36.86399841308594, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 302.2099914550781, 29.520000457763672, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 24.45599937438965, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 36.86399841308594, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 315.5299987792969, 29.520000457763672, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 24.45599937438965, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 36.86399841308594, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 328.8499755859375, 29.520000457763672, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 24.45599937438965, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 36.86399841308594, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 342.16998291015625, 29.520000457763672, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 24.45599937438965, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 36.86399841308594, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 355.489990234375, 29.520000457763672, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 24.45599937438965, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 36.86399841308594, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 368.8059997558594, 29.520000457763672, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 24.45599937438965, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 36.86399841308594, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 382.1260070800781, 29.520000457763672, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 24.45599937438965, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 36.86399841308594, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 395.4460144042969, 29.520000457763672, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 24.45599937438965, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 36.86399841308594, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 408.78997802734375, 29.520000457763672, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 24.45599937438965, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 36.86399841308594, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 422.1099853515625, 29.520000457763672, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 24.45599937438965, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 36.86399841308594, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 435.42999267578125, 29.520000457763672, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 24.45599937438965, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 36.86399841308594, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 448.75, 29.520000457763672, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 24.45599937438965, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 36.86399841308594, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 462.0699768066406, 29.520000457763672, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 24.45599937438965, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 36.86399841308594, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 475.3899841308594, 29.520000457763672, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 24.45599937438965, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 36.86399841308594, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 488.7099914550781, 29.520000457763672, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 24.45599937438965, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 36.86399841308594, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 502.0299987792969, 29.520000457763672, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 24.45599937438965, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 36.86399841308594, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 515.3499755859375, 29.520000457763672, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 24.45599937438965, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 36.86399841308594, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 528.676025390625, 29.520000457763672, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 24.45599937438965, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 36.86399841308594, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 541.9959716796875, 29.520000457763672, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 24.45599937438965, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 36.86399841308594, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 555.3159790039062, 29.520000457763672, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 24.45599937438965, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 36.86399841308594, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 568.6600341796875, 29.520000457763672, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 24.45599937438965, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 36.86399841308594, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 581.97998046875, 29.520000457763672, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 24.45599937438965, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 36.86399841308594, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 595.2999877929688, 29.520000457763672, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 24.45599937438965, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 36.86399841308594, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 608.6199951171875, 29.520000457763672, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 24.45599937438965, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 36.86399841308594, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 621.9400024414062, 29.520000457763672, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 24.45599937438965, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 36.86399841308594, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 635.260009765625, 29.520000457763672, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 24.45599937438965, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 36.86399841308594, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 648.5800170898438, 29.520000457763672, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 24.45599937438965, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 36.86399841308594, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 661.9000244140625, 29.520000457763672, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 24.45599937438965, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 36.86399841308594, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 675.219970703125, 29.520000457763672, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 24.45599937438965, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 36.86399841308594, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 688.5360107421875, 29.520000457763672, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 24.45599937438965, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 36.86399841308594, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 701.8560180664062, 29.520000457763672, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 24.45599937438965, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 36.86399841308594, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 715.176025390625, 29.520000457763672, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 24.45599937438965, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 36.86399841308594, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 728.4959716796875, 29.520000457763672, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 24.45599937438965, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 36.86399841308594, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 741.8400268554688, 29.520000457763672, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 24.45599937438965, 755.0399780273438]}]}"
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
    "input_tokens": 70096,
    "output_tokens": 107,
    "total_tokens": 70203,
    "provider_total_tokens": 70203,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15216,
    "cache_write_input_tokens": 54879
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4107694120002634
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحة الثانية:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "EG-SCRAP-INSPECTION-FORM",
              "location": "source",
              "page": 2
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_qMMWdIjExFZ4zRPj0CNjtp",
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
        "inputTokens": 54879,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15216,
    "cacheReadInputTokens": 15216,
    "cacheWriteInputTokenCount": 54879,
    "cacheWriteInputTokens": 54879,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 70203
  },
  "metrics": {
    "latencyMs": 1969
  }
}
```

### Model text, verbatim

الآن أفحص الصفحة الثانية:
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
        "text": "الآن أفحص الصفحة الثانية:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "EG-SCRAP-INSPECTION-FORM",
            "location": "source",
            "page": 2
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_qMMWdIjExFZ4zRPj0CNjtp",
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
          "toolUseId": "tooluse_qMMWdIjExFZ4zRPj0CNjtp",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 2,
                "content": "{\"page_count\": 2, \"page\": 2, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \"رقم االصـدار \", \"rect\": [501.82000732421875, 46.050357818603516, 566.9028930664062, 61.59263610839844]}, {\"text\": \"تاريخ االصدار \", \"rect\": [497.1400146484375, 62.130374908447266, 566.771728515625, 77.67265319824219]}, {\"text\": \"تاريخ التعديل \", \"rect\": [503.9800109863281, 78.2303466796875, 566.7462158203125, 93.77262878417969]}, {\"text\": \"رقم الصفحة \", \"rect\": [507.82000732421875, 94.43035888671875, 566.8784790039062, 109.97264099121094]}, {\"text\": \":\", \"rect\": [483.3399963378906, 46.050357818603516, 487.24310302734375, 61.59263610839844]}, {\"text\": \":\", \"rect\": [483.3399963378906, 62.130374908447266, 487.24310302734375, 77.67265319824219]}, {\"text\": \":\", \"rect\": [483.3399963378906, 78.2303466796875, 487.24310302734375, 93.77262878417969]}, {\"text\": \":\", \"rect\": [483.3399963378906, 94.43035888671875, 487.24310302734375, 109.97264099121094]}, {\"text\": \" \", \"rect\": [477.1000061035156, 96.94880676269531, 480.16912841796875, 109.2583999633789]}, {\"text\": \"الثالث \", \"rect\": [439.7799987792969, 46.050357818603516, 471.6162414550781, 61.59263610839844]}, {\"text\": \"26\", \"rect\": [456.82000732421875, 62.130374908447266, 471.64508056640625, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [452.9800109863281, 62.130374908447266, 456.88311767578125, 77.67265319824219]}, {\"text\": \"11\", \"rect\": [438.2200012207031, 62.130374908447266, 453.0450744628906, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [434.260009765625, 62.130374908447266, 438.1631164550781, 77.67265319824219]}, {\"text\": \"2024\", \"rect\": [404.8299865722656, 62.130374908447266, 434.2718811035156, 77.67265319824219]}, {\"text\": \" \", \"rect\": [398.3500061035156, 62.130374908447266, 401.8600158691406, 77.67265319824219]}, {\"text\": \" \", \"rect\": [465.1000061035156, 78.2303466796875, 468.6100158691406, 93.77262878417969]}, {\"text\": \"2/2\", \"rect\": [452.9800109863281, 94.43035888671875, 471.5250549316406, 109.97264099121094]}, {\"text\": \" \", \"rect\": [445.8999938964844, 94.43035888671875, 449.4100036621094, 109.97264099121094]}, {\"text\": \"الهيئة العامة للرقابة على الصادرات والواردات \", \"rect\": [164.66000366210938, 54.090335845947266, 371.8600158691406, 69.63261413574219]}, {\"text\": \"اإل دارة المركزية\", \"rect\": [302.4700012207031, 70.19036865234375, 377.6162414550781, 85.73265075683594]}, {\"text\": \"لشئون مكتب رئيس مجلس اإلدارة \", \"rect\": [155.4199981689453, 70.19036865234375, 381.1000061035156, 85.73265075683594]}, {\"text\": \"وحدة فحص المنتجات \", \"rect\": [219.2899932861328, 86.2703857421875, 317.260009765625, 101.81266784667969]}, {\"text\": \" \", \"rect\": [124.33999633789062, 120.22877502441406, 127.40911865234375, 132.5383758544922]}, {\"text\": \"F 07-01-01/02 طلب شهادة \", \"rect\": [252.41000366210938, 111.09617614746094, 530.9345092773438, 137.56625366210938]}, {\"text\": \" فحص \", \"rect\": [217.61000061035156, 111.09617614746094, 319.86688232421875, 128.89157104492188]}, {\"text\": \"لصنف خردة ومخلفات المنتجات \", \"rect\": [185.2100067138672, 129.4562225341797, 352.2668762207031, 147.25161743164062]}, {\"text\": \" بيان:الشحنة \", \"rect\": [502.05999755859375, 148.35379028320312, 566.791748046875, 164.00839233398438]}, {\"text\": \"ميناء الشحن \", \"rect\": [502.05999755859375, 164.91378784179688, 566.7999267578125, 180.56838989257812]}, {\"text\": \" \", \"rect\": [450.3399963378906, 164.91378784179688, 454.24310302734375, 180.56838989257812]}, {\"text\": \"ميناء الوصول \", \"rect\": [495.70001220703125, 181.47378540039062, 566.7860107421875, 197.12838745117188]}, {\"text\": \" \", \"rect\": [450.3399963378906, 181.47378540039062, 454.24310302734375, 197.12838745117188]}, {\"text\": \"أسلوب الشحن \", \"rect\": [495.1000061035156, 198.15377807617188, 566.9300537109375, 213.80838012695312]}, {\"text\": \" \", \"rect\": [450.3399963378906, 198.15377807617188, 454.24310302734375, 213.80838012695312]}, {\"text\": \"رقم الفاتورة \", \"rect\": [504.5799865722656, 214.71377563476562, 566.7506713867188, 230.36837768554688]}, {\"text\": \" \", \"rect\": [450.3399963378906, 214.71377563476562, 454.24310302734375, 230.36837768554688]}, {\"text\": \"تاريخ الفاتورة \", \"rect\": [495.2200012207031, 231.30380249023438, 566.7974853515625, 246.95840454101562]}, {\"text\": \" \", \"rect\": [450.3399963378906, 231.30380249023438, 454.24310302734375, 246.95840454101562]}, {\"text\": \"قيمة الفاتورة \", \"rect\": [500.260009765625, 247.98379516601562, 566.7550048828125, 263.6383972167969]}, {\"text\": \" \", \"rect\": [450.3399963378906, 247.98379516601562, 454.24310302734375, 263.6383972167969]}, {\"text\": \"رقم بوليصة الشحن \", \"rect\": [472.17999267578125, 264.5437927246094, 566.740966796875, 280.1983947753906]}, {\"text\": \" \", \"rect\": [450.3399963378906, 264.5437927246094, 454.24310302734375, 280.1983947753906]}, {\"text\": \"رقم الشهادة الجمركية \", \"rect\": [450.3399963378906, 281.1037902832031, 566.7390747070312, 296.7583923339844]}, {\"text\": \" \", \"rect\": [564.9600219726562, 298.0400085449219, 565.6380004882812, 301.0400085449219]}, {\"text\": \"المرفقات \", \"rect\": [519.5800170898438, 301.3837890625, 566.8822021484375, 317.03839111328125]}, {\"text\": \"\", \"rect\": [556.2000122070312, 318.614013671875, 566.8920288085938, 331.19000244140625]}, {\"text\": \" الفاتورة \", \"rect\": [515.8599853515625, 317.8700256347656, 556.176025390625, 331.25]}, {\"text\": \"\", \"rect\": [556.2000122070312, 332.41400146484375, 566.8920288085938, 344.989990234375]}, {\"text\": \" البوليصة \", \"rect\": [511.5400085449219, 331.6700134277344, 556.176025390625, 345.04998779296875]}, {\"text\": \"\", \"rect\": [556.2000122070312, 346.2139892578125, 566.8920288085938, 358.78997802734375]}, {\"text\": \" بيان العبوة \", \"rect\": [504.3399963378906, 345.4700012207031, 556.176025390625, 358.8499755859375]}, {\"text\": \"\", \"rect\": [556.0800170898438, 360.0140075683594, 566.7720336914062, 372.5899963378906]}, {\"text\": \" التفويض \", \"rect\": [512.02001953125, 359.27001953125, 556.0559692382812, 372.6499938964844]}, {\"text\": \"\", \"rect\": [556.0800170898438, 373.8139953613281, 566.7720336914062, 386.3899841308594]}, {\"text\": \" شهادات التبخير قبل الشحن وعند الوصول \", \"rect\": [384.54998779296875, 373.07000732421875, 556.0559692382812, 386.4499816894531]}, {\"text\": \"\", \"rect\": [556.2000122070312, 387.614013671875, 566.8920288085938, 400.19000244140625]}, {\"text\": \" \", \"rect\": [552.8400268554688, 386.8700256347656, 556.176025390625, 400.25]}, {\"text\": \" أخرى...................................\", \"rect\": [410.95001220703125, 386.8700256347656, 552.783935546875, 400.25]}, {\"text\": \" \", \"rect\": [404.1099853515625, 386.8700256347656, 407.44598388671875, 400.25]}, {\"text\": \"،،، وتفضلوا سيادتكم بقبول فائق التحية واالحترام \", \"rect\": [180.2899932861328, 401.7696228027344, 435.72998046875, 419.4373474121094]}, {\"text\": \" \", \"rect\": [45.36000061035156, 419.393798828125, 47.59511947631836, 428.3583984375]}, {\"text\": \" \", \"rect\": [557.8800048828125, 429.0262145996094, 562.31689453125, 446.82159423828125]}, {\"text\": \"، مقدمه لسيادتكم \", \"rect\": [174.02000427246094, 429.36962890625, 268.824951171875, 447.037353515625]}, {\"text\": \" \", \"rect\": [557.8800048828125, 447.3861999511719, 562.31689453125, 465.18157958984375]}, {\"text\": \" األسم \", \"rect\": [233.92999267578125, 447.3861999511719, 512.6168823242188, 465.3973693847656]}, {\"text\": \":\", \"rect\": [212.08999633789062, 447.7296447753906, 217.40467834472656, 465.3973693847656]}, {\"text\": \".................\", \"rect\": [134.5399932861328, 448.4037780761719, 200.58407592773438, 464.0583801269531]}, {\"text\": \"..................\", \"rect\": [64.46399688720703, 448.4037780761719, 134.45343017578125, 464.0583801269531]}, {\"text\": \"...\", \"rect\": [52.79999923706055, 448.4037780761719, 64.49532318115234, 464.0583801269531]}, {\"text\": \" \", \"rect\": [44.880001068115234, 448.4037780761719, 48.78312301635742, 464.0583801269531]}, {\"text\": \" \", \"rect\": [557.8800048828125, 465.7462158203125, 562.31689453125, 483.5415954589844]}, {\"text\": \" الوظيفة:\", \"rect\": [212.08999633789062, 465.7462158203125, 512.6168823242188, 483.7573547363281]}, {\"text\": \".................\", \"rect\": [134.5399932861328, 466.8837890625, 200.58407592773438, 482.53839111328125]}, {\"text\": \"..................\", \"rect\": [64.46399688720703, 466.8837890625, 134.45343017578125, 482.53839111328125]}, {\"text\": \"...\", \"rect\": [52.79999923706055, 466.8837890625, 64.49532318115234, 482.53839111328125]}, {\"text\": \" \", \"rect\": [44.880001068115234, 466.8837890625, 48.78312301635742, 482.53839111328125]}, {\"text\": \" \", \"rect\": [557.8800048828125, 484.106201171875, 562.31689453125, 501.9015808105469]}, {\"text\": \" التوقيع \", \"rect\": [225.1699981689453, 484.106201171875, 512.6168823242188, 502.11737060546875]}, {\"text\": \":\", \"rect\": [212.08999633789062, 484.44964599609375, 217.40467834472656, 502.11737060546875]}, {\"text\": \".................\", \"rect\": [134.5399932861328, 485.2438049316406, 200.58407592773438, 500.8984069824219]}, {\"text\": \"..................\", \"rect\": [64.46399688720703, 485.2438049316406, 134.45343017578125, 500.8984069824219]}, {\"text\": \"...\", \"rect\": [52.79999923706055, 485.2438049316406, 64.49532318115234, 500.8984069824219]}, {\"text\": \" \", \"rect\": [48.2400016784668, 490.6737976074219, 50.475120544433594, 499.6383972167969]}, {\"text\": \" \", \"rect\": [557.8800048828125, 502.58624267578125, 562.31689453125, 520.3816528320312]}, {\"text\": \" التاريخ \", \"rect\": [225.1699981689453, 502.58624267578125, 512.6168823242188, 520.597412109375]}, {\"text\": \":\", \"rect\": [212.08999633789062, 502.9296569824219, 217.40467834472656, 520.597412109375]}, {\"text\": \".................\", \"rect\": [134.5399932861328, 503.6037902832031, 200.58407592773438, 519.2584228515625]}, {\"text\": \"..................\", \"rect\": [64.46399688720703, 503.6037902832031, 134.45343017578125, 519.2584228515625]}, {\"text\": \"...\", \"rect\": [52.79999923706055, 503.6037902832031, 64.49532318115234, 519.2584228515625]}, {\"text\": \" \", \"rect\": [48.2400016784668, 509.0337829589844, 50.475120544433594, 517.9984130859375]}, {\"text\": \" \", \"rect\": [557.8800048828125, 520.9462280273438, 562.31689453125, 538.7416381835938]}, {\"text\": \" التليفون:\", \"rect\": [212.08999633789062, 520.9462280273438, 512.6168823242188, 538.9573974609375]}, {\"text\": \".................\", \"rect\": [134.5399932861328, 522.0838623046875, 200.58407592773438, 537.7384643554688]}, {\"text\": \"..................\", \"rect\": [64.46399688720703, 522.0838623046875, 134.45343017578125, 537.7384643554688]}, {\"text\": \"...\", \"rect\": [52.79999923706055, 522.0838623046875, 64.49532318115234, 537.7384643554688]}, {\"text\": \" \", \"rect\": [48.2400016784668, 527.5138549804688, 50.475120544433594, 536.4784545898438]}, {\"text\": \" \", \"rect\": [565.2000122070312, 539.0349731445312, 566.0339965820312, 542.3800048828125]}, {\"text\": \":سياسة السرية \", \"rect\": [504.70001220703125, 542.77001953125, 566.823974609375, 556.2219848632812]}, {\"text\": \" تلتزم وحدة فحص المنتجات بالمحافظة على\", \"rect\": [335.7099914550781, 542.77001953125, 504.5861511230469, 556.1500244140625]}, {\"text\": \"سرية المعلومات التي تم الحصول عليها أو إنشائها أثناء أداء أنشطة \", \"rect\": [71.42400360107422, 542.77001953125, 335.3761291503906, 556.1500244140625]}, {\"text\": \" الفحص بإستثناء\", \"rect\": [500.3800048828125, 556.5700073242188, 566.8001098632812, 569.9500122070312]}, {\"text\": \"المعلومات الموفرة للعامة أو عندما تكون وحدة فحص المنتجات مطلوباً منها بموجب القانون اإلفصاح عن \", \"rect\": [93.6240005493164, 555.8499755859375, 500.3680419921875, 569.9500122070312]}, {\"text\": \" معلومات\", \"rect\": [57.02399826049805, 556.5700073242188, 93.52800750732422, 569.9500122070312]}, {\"text\": \".سرية \", \"rect\": [535.9000244140625, 570.4000244140625, 566.8440551757812, 583.780029296875]}, {\"text\": \"                                 \", \"rect\": [456.70001220703125, 584.2000122070312, 566.6920776367188, 597.5800170898438]}, {\"text\": \"                                              المدير الفني المدير\", \"rect\": [231.2899932861328, 584.2000122070312, 456.398193359375, 597.5800170898438]}, {\"text\": \"التنفيذي \", \"rect\": [196.00999450683594, 584.2000122070312, 231.24200439453125, 597.5800170898438]}, {\"text\": \" \", \"rect\": [565.2000122070312, 597.864990234375, 566.0339965820312, 601.2100219726562]}, {\"text\": \"السيد األستاذ / مدير الخ زينة \", \"rect\": [430.4200134277344, 601.63037109375, 566.91748046875, 617.1726684570312]}, {\"text\": \"،،، تحية طيبة وبعد \", \"rect\": [255.88999938964844, 617.7103271484375, 348.80694580078125, 633.2526245117188]}, {\"text\": \"برجاء تحصيل مبلغ \", \"rect\": [477.3399963378906, 633.7138061523438, 566.7615356445312, 649.45263671875]}, {\"text\": \".........................................\", \"rect\": [317.8299865722656, 633.7138061523438, 477.28179931640625, 649.368408203125]}, {\"text\": \".............\", \"rect\": [267.1700134277344, 633.7138061523438, 317.7279052734375, 649.368408203125]}, {\"text\": \" .\", \"rect\": [259.3699951171875, 633.7138061523438, 267.2331237792969, 649.368408203125]}, {\"text\": \" نظير فحص وإختبار وإصدار شهادة الفحص\", \"rect\": [62.54399871826172, 633.9103393554688, 259.3617248535156, 649.45263671875]}, {\"text\": \"والتحليل للشحنة المذكور بياناتها بعاليه \", \"rect\": [389.3500061035156, 649.9903564453125, 566.8250732421875, 665.5326538085938]}, {\"text\": \" وذلك على الكود الخاص بتحصيل رسوم وحدة فحص المنتجات(\", \"rect\": [107.30000305175781, 649.9903564453125, 389.2561950683594, 665.5326538085938]}, {\"text\": \"1042\", \"rect\": [75.86399841308594, 649.9903564453125, 107.28551483154297, 665.5326538085938]}, {\"text\": \").\", \"rect\": [67.34400177001953, 649.7938232421875, 75.85932159423828, 665.5326538085938]}, {\"text\": \" \", \"rect\": [59.42399978637695, 649.7938232421875, 63.32712173461914, 665.4484252929688]}, {\"text\": \" وتفضلوا بقبول فائق،،، التحية واالحترام \", \"rect\": [207.41000366210938, 666.1903686523438, 397.205810546875, 681.732666015625]}, {\"text\": \"المدير الفن\", \"rect\": [420.4599914550781, 684.1863403320312, 465.486328125, 699.7286376953125]}, {\"text\": \"ى المدير ال\", \"rect\": [169.5800018310547, 684.1863403320312, 420.5281677246094, 699.7286376953125]}, {\"text\": \"تنفيذ\", \"rect\": [148.6999969482422, 684.1863403320312, 169.53536987304688, 699.7286376953125]}, {\"text\": \"ى \", \"rect\": [132.74000549316406, 684.1863403320312, 148.8758087158203, 699.7286376953125]}, {\"text\": \"األسم \", \"rect\": [536.3800048828125, 702.1863403320312, 566.9407958984375, 717.7286376953125]}, {\"text\": \":\", \"rect\": [512.3800048828125, 702.1863403320312, 517.0552978515625, 717.7286376953125]}, {\"text\": \"..............................\", \"rect\": [383.5899963378906, 701.9898071289062, 500.2339782714844, 717.6444091796875]}, {\"text\": \".............\", \"rect\": [333.07000732421875, 701.9898071289062, 383.6278991699219, 717.6444091796875]}, {\"text\": \"....\", \"rect\": [317.4700012207031, 701.9898071289062, 333.1105041503906, 717.6444091796875]}, {\"text\": \" األسم \", \"rect\": [269.92999267578125, 701.9898071289062, 313.4530944824219, 717.7286376953125]}, {\"text\": \":\", \"rect\": [247.85000610351562, 702.1863403320312, 252.52532958984375, 717.7286376953125]}, {\"text\": \"..............................\", \"rect\": [119.05999755859375, 701.9898071289062, 235.70419311523438, 717.6444091796875]}, {\"text\": \".............\", \"rect\": [68.54399871826172, 701.9898071289062, 119.1020736694336, 717.6444091796875]}, {\"text\": \"....\", \"rect\": [52.91999816894531, 701.9898071289062, 68.5605697631836, 717.6444091796875]}, {\"text\": \" \", \"rect\": [45.0, 701.9898071289062, 48.90312194824219, 717.6444091796875]}, {\"text\": \"التوقيع \", \"rect\": [528.7000122070312, 718.266357421875, 566.8787231445312, 733.8086547851562]}, {\"text\": \":\", \"rect\": [512.3800048828125, 718.266357421875, 517.0552978515625, 733.8086547851562]}, {\"text\": \"..............................\", \"rect\": [383.5899963378906, 718.06982421875, 500.2339782714844, 733.7244262695312]}, {\"text\": \".............\", \"rect\": [333.07000732421875, 718.06982421875, 383.6278991699219, 733.7244262695312]}, {\"text\": \"....\", \"rect\": [317.4700012207031, 718.06982421875, 333.1105041503906, 733.7244262695312]}, {\"text\": \" التوقيع \", \"rect\": [262.25, 718.06982421875, 313.4530944824219, 733.8086547851562]}, {\"text\": \":\", \"rect\": [247.85000610351562, 718.266357421875, 252.52532958984375, 733.8086547851562]}, {\"text\": \"..............................\", \"rect\": [119.05999755859375, 718.06982421875, 235.70419311523438, 733.7244262695312]}, {\"text\": \".............\", \"rect\": [68.54399871826172, 718.06982421875, 119.1020736694336, 733.7244262695312]}, {\"text\": \"....\", \"rect\": [52.91999816894531, 718.06982421875, 68.5605697631836, 733.7244262695312]}, {\"text\": \" \", \"rect\": [45.0, 718.06982421875, 48.90312194824219, 733.7244262695312]}, {\"text\": \" \", \"rect\": [565.2000122070312, 733.9649658203125, 566.0339965820312, 737.3099975585938]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 45.36004638671875, 140.3000030517578, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.36004638671875, 140.77999877929688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 45.36004638671875, 392.3500061035156, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.36004638671875, 392.83001708984375, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 45.36004638671875, 476.85400390625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [476.8599853515625, 45.36004638671875, 477.3399658203125, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [477.3399963378906, 45.36004638671875, 492.4599914550781, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.4599914550781, 45.36004638671875, 492.94000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.94000244140625, 45.36004638671875, 571.9240112304688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.83599853515625, 40.20000076293945, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.83599853515625, 140.77999877929688, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.83599853515625, 392.83001708984375, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.83599853515625, 572.4000244140625, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.300048828125, 40.20000076293945, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.300048828125, 140.77999877929688, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 110.300048828125, 392.3500061035156, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.300048828125, 392.83001708984375, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.300048828125, 572.4000244140625, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.77996826171875, 40.20000076293945, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 147.6199951171875, 140.3000030517578, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.77996826171875, 140.77999877929688, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 147.6199951171875, 140.77999877929688, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 147.6199951171875, 392.3500061035156, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.77996826171875, 392.83001708984375, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 147.6199951171875, 392.83001708984375, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 147.6199951171875, 571.9199829101562, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.77996826171875, 572.4000244140625, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [507.94000244140625, 162.5, 566.7639770507812, 163.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 164.17999267578125, 40.20000076293945, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 164.17999267578125, 40.20000076293945, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 164.17999267578125, 463.3000183105469, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 164.17999267578125, 463.7799987792969, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 164.17999267578125, 571.9199829101562, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 164.17999267578125, 572.4000244140625, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 164.17999267578125, 572.4000244140625, 164.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 164.65997314453125, 40.20000076293945, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 164.65997314453125, 463.7799987792969, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 164.65997314453125, 572.4000244140625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 180.739990234375, 40.20000076293945, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 180.739990234375, 463.3000183105469, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 180.739990234375, 463.7799987792969, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 180.739990234375, 571.9199829101562, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 180.739990234375, 572.4000244140625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 181.219970703125, 40.20000076293945, 197.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 181.219970703125, 463.7799987792969, 197.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 181.219970703125, 572.4000244140625, 197.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 197.300048828125, 40.20000076293945, 197.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 197.300048828125, 463.3000183105469, 197.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 197.300048828125, 463.7799987792969, 197.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 197.300048828125, 571.9199829101562, 197.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 197.300048828125, 572.4000244140625, 197.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 197.77996826171875, 40.20000076293945, 213.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 197.77996826171875, 463.7799987792969, 213.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 197.77996826171875, 572.4000244140625, 213.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 213.98004150390625, 40.20000076293945, 214.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 213.98004150390625, 463.3000183105469, 214.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 213.98004150390625, 463.7799987792969, 214.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 213.98004150390625, 571.9199829101562, 214.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 213.98004150390625, 572.4000244140625, 214.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 214.4599609375, 40.20000076293945, 230.53997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 214.4599609375, 463.7799987792969, 230.53997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 214.4599609375, 572.4000244140625, 230.53997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 230.5400390625, 40.20000076293945, 231.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 230.5400390625, 463.3000183105469, 231.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 230.5400390625, 463.7799987792969, 231.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 230.5400390625, 571.9199829101562, 231.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 230.5400390625, 572.4000244140625, 231.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 231.0260009765625, 40.20000076293945, 247.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 231.0260009765625, 463.7799987792969, 247.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 231.0260009765625, 572.4000244140625, 247.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 247.1300048828125, 40.20000076293945, 247.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 247.1300048828125, 463.3000183105469, 247.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 247.1300048828125, 463.7799987792969, 247.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 247.1300048828125, 571.9199829101562, 247.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 247.1300048828125, 572.4000244140625, 247.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 247.6099853515625, 40.20000076293945, 263.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 247.6099853515625, 463.7799987792969, 263.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 247.6099853515625, 572.4000244140625, 263.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 263.80999755859375, 40.20000076293945, 264.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 263.80999755859375, 463.3000183105469, 264.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 263.80999755859375, 463.7799987792969, 264.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 263.80999755859375, 571.9199829101562, 264.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 263.80999755859375, 572.4000244140625, 264.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 264.28997802734375, 40.20000076293945, 280.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 264.28997802734375, 463.7799987792969, 280.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 264.28997802734375, 572.4000244140625, 280.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 280.3700256347656, 40.20000076293945, 280.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 280.3700256347656, 463.3000183105469, 280.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 280.3700256347656, 463.7799987792969, 280.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 280.3700256347656, 571.9199829101562, 280.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 280.3700256347656, 572.4000244140625, 280.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 280.8499755859375, 40.20000076293945, 297.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 297.04998779296875, 40.20000076293945, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 297.04998779296875, 40.20000076293945, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 297.04998779296875, 463.3000183105469, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 280.8499755859375, 463.7799987792969, 297.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.29998779296875, 297.04998779296875, 463.7799987792969, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [463.7799987792969, 297.04998779296875, 571.9199829101562, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 280.8499755859375, 572.4000244140625, 297.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 297.04998779296875, 572.4000244140625, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 297.04998779296875, 572.4000244140625, 297.5299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [527.3800048828125, 315.5299987792969, 566.7639770507812, 316.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 317.21002197265625, 40.20000076293945, 317.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 317.21002197265625, 40.20000076293945, 317.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 317.21002197265625, 571.9199829101562, 317.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 317.21002197265625, 572.4000244140625, 317.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 317.21002197265625, 572.4000244140625, 317.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 317.69000244140625, 40.20000076293945, 400.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 400.6099853515625, 40.20000076293945, 401.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 400.6099853515625, 40.20000076293945, 401.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 400.6099853515625, 571.9199829101562, 401.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 317.69000244140625, 572.4000244140625, 400.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 400.6099853515625, 572.4000244140625, 401.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 400.6099853515625, 572.4000244140625, 401.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [507.94000244140625, 554.9500122070312, 566.7639770507812, 556.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [93.6240005493164, 555.916015625, 96.98400115966797, 570.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [71.06400299072266, 664.0601196289062, 111.86399841308594, 665.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 755.1599731445312, 29.520000457763672, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 762.5040283203125, 36.86399841308594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 24.45599937438965, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 756.8400268554688, 31.7760009765625, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 756.8400268554688, 32.35200119018555, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 767.5440063476562, 31.7760009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 24.45599937438965, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 34.608001708984375, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 759.6719970703125, 34.608001708984375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 767.5440063476562, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 23.9959716796875, 36.86399841308594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25604248046875, 36.86399841308594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25201416015625, 29.520000457763672, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 36.86399841308594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 35.15999984741211, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 31.89398193359375, 35.15999984741211, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 24.45599937438965, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 32.35200119018555, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 24.00201416015625, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.15399169921875, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.14801025390625, 24.45599937438965, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 755.1599731445312, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 762.5040283203125, 49.944000244140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 767.5440063476562, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 755.1599731445312, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 762.5040283203125, 63.02400207519531, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 767.5440063476562, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 755.1599731445312, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 762.5040283203125, 76.10400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 767.5440063476562, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 755.1599731445312, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 762.5040283203125, 89.18399810791016, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 767.5440063476562, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 755.1599731445312, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 762.5040283203125, 102.26399993896484, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 767.5440063476562, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 755.1599731445312, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 762.5040283203125, 115.33999633789062, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 767.5440063476562, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 755.1599731445312, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 762.5040283203125, 128.4199981689453, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 767.5440063476562, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 755.1599731445312, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 762.5040283203125, 141.5, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 767.5440063476562, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 755.1599731445312, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 762.5040283203125, 154.60398864746094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 767.5440063476562, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 755.1599731445312, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 762.5040283203125, 167.68399047851562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 767.5440063476562, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 755.1599731445312, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 762.5040283203125, 180.7639923095703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 767.5440063476562, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 755.1599731445312, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 762.5040283203125, 193.85000610351562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 767.5440063476562, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 755.1599731445312, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 762.5040283203125, 206.9300079345703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 767.5440063476562, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 755.1599731445312, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 762.5040283203125, 220.010009765625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 767.5440063476562, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 755.1599731445312, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 762.5040283203125, 233.0900115966797, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 767.5440063476562, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 755.1599731445312, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 762.5040283203125, 246.17001342773438, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 767.5440063476562, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 755.1599731445312, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 762.5040283203125, 259.25, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 767.5440063476562, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 755.1599731445312, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 762.5040283203125, 272.35400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 767.5440063476562, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 755.1599731445312, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 762.5040283203125, 285.43402099609375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 767.5440063476562, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 755.1599731445312, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 762.5040283203125, 298.5140075683594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 767.5440063476562, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 755.1599731445312, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 762.5040283203125, 311.593994140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 767.5440063476562, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 755.1599731445312, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 762.5040283203125, 324.66998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 767.5440063476562, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 755.1599731445312, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 762.5040283203125, 337.75, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 767.5440063476562, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 755.1599731445312, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 762.5040283203125, 350.8299865722656, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 767.5440063476562, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 755.1599731445312, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 762.5040283203125, 363.9100036621094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 767.5440063476562, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 755.1599731445312, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 762.5040283203125, 376.989990234375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 767.5440063476562, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 755.1599731445312, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 762.5040283203125, 390.1899719238281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 767.5440063476562, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 755.1599731445312, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 762.5040283203125, 403.41400146484375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 767.5440063476562, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 755.1599731445312, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 762.5040283203125, 416.614013671875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 767.5440063476562, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 755.1599731445312, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 762.5040283203125, 429.8139953613281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 767.5440063476562, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 755.1599731445312, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 762.5040283203125, 443.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 767.5440063476562, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 755.1599731445312, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 762.5040283203125, 456.2200012207031, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 767.5440063476562, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 755.1599731445312, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 762.5040283203125, 469.41998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 767.5440063476562, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 755.1599731445312, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 762.5040283203125, 482.6199951171875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 767.5440063476562, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 755.1599731445312, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 762.5040283203125, 495.8199768066406, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 767.5440063476562, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 755.1599731445312, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 762.5040283203125, 509.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 767.5440063476562, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 755.1599731445312, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 762.5040283203125, 522.2440185546875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 767.5440063476562, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 755.1599731445312, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 762.5040283203125, 535.4440307617188, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 767.5440063476562, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 755.1599731445312, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 762.5040283203125, 548.6439819335938, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 767.5440063476562, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 755.1599731445312, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 762.5040283203125, 561.8400268554688, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 767.5440063476562, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 755.1599731445312, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 762.5040283203125, 575.0400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 767.5440063476562, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 23.9959716796875, 49.944000244140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 26.25604248046875, 49.944000244140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 24.0040283203125, 49.944000244140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 23.9959716796875, 63.02400207519531, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 26.25604248046875, 63.02400207519531, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 24.0040283203125, 63.02400207519531, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 23.9959716796875, 76.10400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 26.25604248046875, 76.10400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 24.0040283203125, 76.10400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 23.9959716796875, 89.18399810791016, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 26.25604248046875, 89.18399810791016, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 24.0040283203125, 89.18399810791016, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 23.9959716796875, 102.26399993896484, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 26.25604248046875, 102.26399993896484, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 24.0040283203125, 102.26399993896484, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 23.9959716796875, 115.33999633789062, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 26.25604248046875, 115.33999633789062, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 24.0040283203125, 115.33999633789062, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 23.9959716796875, 128.4199981689453, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 26.25604248046875, 128.4199981689453, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 24.0040283203125, 128.4199981689453, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 23.9959716796875, 141.5, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 26.25604248046875, 141.5, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 24.0040283203125, 141.5, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 23.9959716796875, 154.60398864746094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 26.25604248046875, 154.60398864746094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 24.0040283203125, 154.60398864746094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 23.9959716796875, 167.68399047851562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 26.25604248046875, 167.68399047851562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 24.0040283203125, 167.68399047851562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 23.9959716796875, 180.7639923095703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 26.25604248046875, 180.7639923095703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 24.0040283203125, 180.7639923095703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 23.9959716796875, 193.85000610351562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 26.25604248046875, 193.85000610351562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 24.0040283203125, 193.85000610351562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 23.9959716796875, 206.9300079345703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 26.25604248046875, 206.9300079345703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 24.0040283203125, 206.9300079345703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 23.9959716796875, 220.010009765625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 26.25604248046875, 220.010009765625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 24.0040283203125, 220.010009765625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 23.9959716796875, 233.0900115966797, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 26.25604248046875, 233.0900115966797, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 24.0040283203125, 233.0900115966797, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 23.9959716796875, 246.17001342773438, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 26.25604248046875, 246.17001342773438, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 24.0040283203125, 246.17001342773438, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 23.9959716796875, 259.25, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 26.25604248046875, 259.25, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 24.0040283203125, 259.25, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 23.9959716796875, 272.35400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 26.25604248046875, 272.35400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 24.0040283203125, 272.35400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 23.9959716796875, 285.43402099609375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 26.25604248046875, 285.43402099609375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 24.0040283203125, 285.43402099609375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 23.9959716796875, 298.5140075683594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 26.25604248046875, 298.5140075683594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 24.0040283203125, 298.5140075683594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 23.9959716796875, 311.593994140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 26.25604248046875, 311.593994140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 24.0040283203125, 311.593994140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 23.9959716796875, 324.66998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 26.25604248046875, 324.66998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 24.0040283203125, 324.66998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 23.9959716796875, 337.75, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 26.25604248046875, 337.75, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 24.0040283203125, 337.75, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 23.9959716796875, 350.8299865722656, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 26.25604248046875, 350.8299865722656, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 24.0040283203125, 350.8299865722656, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 23.9959716796875, 363.9100036621094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 26.25604248046875, 363.9100036621094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 24.0040283203125, 363.9100036621094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 23.9959716796875, 376.989990234375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 26.25604248046875, 376.989990234375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 24.0040283203125, 376.989990234375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 23.9959716796875, 390.1899719238281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 26.25604248046875, 390.1899719238281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 24.0040283203125, 390.1899719238281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 23.9959716796875, 403.41400146484375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 26.25604248046875, 403.41400146484375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 24.0040283203125, 403.41400146484375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 23.9959716796875, 416.614013671875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 26.25604248046875, 416.614013671875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 24.0040283203125, 416.614013671875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 23.9959716796875, 429.8139953613281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 26.25604248046875, 429.8139953613281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 24.0040283203125, 429.8139953613281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 23.9959716796875, 443.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 26.25604248046875, 443.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 24.0040283203125, 443.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 23.9959716796875, 456.2200012207031, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 26.25604248046875, 456.2200012207031, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 24.0040283203125, 456.2200012207031, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 23.9959716796875, 469.41998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 26.25604248046875, 469.41998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 24.0040283203125, 469.41998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 23.9959716796875, 482.6199951171875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 26.25604248046875, 482.6199951171875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 24.0040283203125, 482.6199951171875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 23.9959716796875, 495.8199768066406, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 26.25604248046875, 495.8199768066406, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 24.0040283203125, 495.8199768066406, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 23.9959716796875, 509.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 26.25604248046875, 509.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 24.0040283203125, 509.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 23.9959716796875, 522.2440185546875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 26.25604248046875, 522.2440185546875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 24.0040283203125, 522.2440185546875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 23.9959716796875, 535.4440307617188, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 26.25604248046875, 535.4440307617188, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 24.0040283203125, 535.4440307617188, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 23.9959716796875, 548.6439819335938, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 26.25604248046875, 548.6439819335938, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 24.0040283203125, 548.6439819335938, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 23.9959716796875, 561.8400268554688, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 26.25604248046875, 561.8400268554688, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 24.0040283203125, 561.8400268554688, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 23.9959716796875, 575.0400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 26.25604248046875, 575.0400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 24.0040283203125, 575.0400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 755.1599731445312, 588.0, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 762.5040283203125, 585.719970703125, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 755.1599731445312, 585.7200927734375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 767.5440063476562, 577.2959594726562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 760.2239990234375, 577.2960205078125, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 759.6719970703125, 588.0, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 760.2239990234375, 587.9959716796875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 767.5440063476562, 587.9979858398438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 580.1019897460938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 587.9979858398438, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 755.1599731445312, 587.9959716796875, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 23.9959716796875, 588.0, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 26.25201416015625, 585.7200927734375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 26.25604248046875, 585.719970703125, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 34.70001220703125, 587.9959716796875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 34.7039794921875, 587.9959716796875, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 24.0, 580.1019897460938, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 24.0040283203125, 587.9959716796875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 23.99798583984375, 587.9959716796875, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 31.89398193359375, 588.0039672851562, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 23.99798583984375, 577.8519897460938, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 24.0040283203125, 577.8479614257812, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 36.95599365234375, 588.0, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 36.95599365234375, 585.7200927734375, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 36.95599365234375, 587.9959716796875, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 50.156005859375, 588.0, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 50.156005859375, 585.7200927734375, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 50.156005859375, 587.9959716796875, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 63.35601806640625, 588.0, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 63.35601806640625, 585.7200927734375, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 63.35601806640625, 587.9959716796875, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 76.55596923828125, 588.0, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 76.55596923828125, 585.7200927734375, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 76.55596923828125, 587.9959716796875, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 89.77996826171875, 588.0, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 89.77996826171875, 585.7200927734375, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 89.77996826171875, 587.9959716796875, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 102.97998046875, 588.0, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 102.97998046875, 585.7200927734375, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 102.97998046875, 587.9959716796875, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 116.17999267578125, 588.0, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 116.17999267578125, 585.7200927734375, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 116.17999267578125, 587.9959716796875, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 129.3800048828125, 588.0, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 129.3800048828125, 585.7200927734375, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 129.3800048828125, 587.9959716796875, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 142.5799560546875, 588.0, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 142.5799560546875, 585.7200927734375, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 142.5799560546875, 587.9959716796875, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 155.77996826171875, 588.0, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 155.77996826171875, 585.7200927734375, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 155.77996826171875, 587.9959716796875, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 168.97998046875, 588.0, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 168.97998046875, 585.7200927734375, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 168.97998046875, 587.9959716796875, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 182.29998779296875, 588.0, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 182.29998779296875, 585.7200927734375, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 182.29998779296875, 587.9959716796875, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 195.6199951171875, 588.0, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 195.6199951171875, 585.7200927734375, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 195.6199951171875, 587.9959716796875, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 208.94598388671875, 588.0, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 208.94598388671875, 585.7200927734375, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 208.94598388671875, 587.9959716796875, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 222.2659912109375, 588.0, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 222.2659912109375, 585.7200927734375, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 222.2659912109375, 587.9959716796875, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 235.58599853515625, 588.0, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 235.58599853515625, 585.7200927734375, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 235.58599853515625, 587.9959716796875, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 248.92999267578125, 588.0, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 248.92999267578125, 585.7200927734375, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 248.92999267578125, 587.9959716796875, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 262.25, 588.0, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 262.25, 585.7200927734375, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 262.25, 587.9959716796875, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 275.57000732421875, 588.0, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 275.57000732421875, 585.7200927734375, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 275.57000732421875, 587.9959716796875, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 288.8899841308594, 588.0, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 288.8899841308594, 585.7200927734375, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 288.8899841308594, 587.9959716796875, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 302.2099914550781, 588.0, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 302.2099914550781, 585.7200927734375, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 302.2099914550781, 587.9959716796875, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 315.5299987792969, 588.0, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 315.5299987792969, 585.7200927734375, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 315.5299987792969, 587.9959716796875, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 328.8499755859375, 588.0, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 328.8499755859375, 585.7200927734375, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 328.8499755859375, 587.9959716796875, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 342.16998291015625, 588.0, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 342.16998291015625, 585.7200927734375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 342.16998291015625, 587.9959716796875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 355.489990234375, 588.0, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 355.489990234375, 585.7200927734375, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 355.489990234375, 587.9959716796875, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 368.8059997558594, 588.0, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 368.8059997558594, 585.7200927734375, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 368.8059997558594, 587.9959716796875, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 382.1260070800781, 588.0, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 382.1260070800781, 585.7200927734375, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 382.1260070800781, 587.9959716796875, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 395.4460144042969, 588.0, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 395.4460144042969, 585.7200927734375, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 395.4460144042969, 587.9959716796875, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 408.78997802734375, 588.0, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 408.78997802734375, 585.7200927734375, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 408.78997802734375, 587.9959716796875, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 422.1099853515625, 588.0, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 422.1099853515625, 585.7200927734375, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 422.1099853515625, 587.9959716796875, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 435.42999267578125, 588.0, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 435.42999267578125, 585.7200927734375, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 435.42999267578125, 587.9959716796875, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 448.75, 588.0, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 448.75, 585.7200927734375, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 448.75, 587.9959716796875, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 462.0699768066406, 588.0, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 462.0699768066406, 585.7200927734375, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 462.0699768066406, 587.9959716796875, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 475.3899841308594, 588.0, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 475.3899841308594, 585.7200927734375, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 475.3899841308594, 587.9959716796875, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 488.7099914550781, 588.0, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 488.7099914550781, 585.7200927734375, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 488.7099914550781, 587.9959716796875, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 502.0299987792969, 588.0, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 502.0299987792969, 585.7200927734375, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 502.0299987792969, 587.9959716796875, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 515.3499755859375, 588.0, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 515.3499755859375, 585.7200927734375, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 515.3499755859375, 587.9959716796875, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 528.676025390625, 588.0, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 528.676025390625, 585.7200927734375, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 528.676025390625, 587.9959716796875, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 541.9959716796875, 588.0, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 541.9959716796875, 585.7200927734375, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 541.9959716796875, 587.9959716796875, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 555.3159790039062, 588.0, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 555.3159790039062, 585.7200927734375, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 555.3159790039062, 587.9959716796875, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 568.6600341796875, 588.0, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 568.6600341796875, 585.7200927734375, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 568.6600341796875, 587.9959716796875, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 581.97998046875, 588.0, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 581.97998046875, 585.7200927734375, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 581.97998046875, 587.9959716796875, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 595.2999877929688, 588.0, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 595.2999877929688, 585.7200927734375, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 595.2999877929688, 587.9959716796875, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 608.6199951171875, 588.0, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 608.6199951171875, 585.7200927734375, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 608.6199951171875, 587.9959716796875, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 621.9400024414062, 588.0, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 621.9400024414062, 585.7200927734375, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 621.9400024414062, 587.9959716796875, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 635.260009765625, 588.0, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 635.260009765625, 585.7200927734375, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 635.260009765625, 587.9959716796875, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 648.5800170898438, 588.0, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 648.5800170898438, 585.7200927734375, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 648.5800170898438, 587.9959716796875, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 661.9000244140625, 588.0, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 661.9000244140625, 585.7200927734375, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 661.9000244140625, 587.9959716796875, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 675.219970703125, 588.0, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 675.219970703125, 585.7200927734375, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 675.219970703125, 587.9959716796875, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 688.5360107421875, 588.0, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 688.5360107421875, 585.7200927734375, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 688.5360107421875, 587.9959716796875, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 701.8560180664062, 588.0, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 701.8560180664062, 585.7200927734375, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 701.8560180664062, 587.9959716796875, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 715.176025390625, 588.0, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 715.176025390625, 585.7200927734375, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 715.176025390625, 587.9959716796875, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 728.4959716796875, 588.0, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 728.4959716796875, 585.7200927734375, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 728.4959716796875, 587.9959716796875, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 741.8400268554688, 588.0, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 741.8400268554688, 585.7200927734375, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 741.8400268554688, 587.9959716796875, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 36.86399841308594, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 36.95599365234375, 29.520000457763672, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 24.45599937438965, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 36.86399841308594, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 50.156005859375, 29.520000457763672, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 24.45599937438965, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 36.86399841308594, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 63.35601806640625, 29.520000457763672, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 24.45599937438965, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 36.86399841308594, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 76.55596923828125, 29.520000457763672, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 24.45599937438965, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 36.86399841308594, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 89.77996826171875, 29.520000457763672, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 24.45599937438965, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 36.86399841308594, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 102.97998046875, 29.520000457763672, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 24.45599937438965, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 36.86399841308594, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 116.17999267578125, 29.520000457763672, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 24.45599937438965, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 36.86399841308594, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 129.3800048828125, 29.520000457763672, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 24.45599937438965, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 36.86399841308594, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 142.5799560546875, 29.520000457763672, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 24.45599937438965, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 36.86399841308594, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 155.77996826171875, 29.520000457763672, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 24.45599937438965, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 36.86399841308594, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 168.97998046875, 29.520000457763672, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 24.45599937438965, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 36.86399841308594, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 182.29998779296875, 29.520000457763672, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 24.45599937438965, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 36.86399841308594, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 195.6199951171875, 29.520000457763672, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 24.45599937438965, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 36.86399841308594, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 208.94598388671875, 29.520000457763672, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 24.45599937438965, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 36.86399841308594, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 222.2659912109375, 29.520000457763672, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 24.45599937438965, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 36.86399841308594, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 235.58599853515625, 29.520000457763672, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 24.45599937438965, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 36.86399841308594, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 248.92999267578125, 29.520000457763672, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 24.45599937438965, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 36.86399841308594, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 262.25, 29.520000457763672, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 24.45599937438965, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 36.86399841308594, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 275.57000732421875, 29.520000457763672, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 24.45599937438965, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 36.86399841308594, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 288.8899841308594, 29.520000457763672, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 24.45599937438965, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 36.86399841308594, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 302.2099914550781, 29.520000457763672, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 24.45599937438965, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 36.86399841308594, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 315.5299987792969, 29.520000457763672, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 24.45599937438965, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 36.86399841308594, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 328.8499755859375, 29.520000457763672, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 24.45599937438965, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 36.86399841308594, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 342.16998291015625, 29.520000457763672, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 24.45599937438965, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 36.86399841308594, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 355.489990234375, 29.520000457763672, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 24.45599937438965, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 36.86399841308594, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 368.8059997558594, 29.520000457763672, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 24.45599937438965, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 36.86399841308594, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 382.1260070800781, 29.520000457763672, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 24.45599937438965, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 36.86399841308594, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 395.4460144042969, 29.520000457763672, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 24.45599937438965, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 36.86399841308594, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 408.78997802734375, 29.520000457763672, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 24.45599937438965, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 36.86399841308594, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 422.1099853515625, 29.520000457763672, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 24.45599937438965, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 36.86399841308594, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 435.42999267578125, 29.520000457763672, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 24.45599937438965, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 36.86399841308594, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 448.75, 29.520000457763672, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 24.45599937438965, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 36.86399841308594, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 462.0699768066406, 29.520000457763672, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 24.45599937438965, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 36.86399841308594, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 475.3899841308594, 29.520000457763672, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 24.45599937438965, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 36.86399841308594, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 488.7099914550781, 29.520000457763672, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 24.45599937438965, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 36.86399841308594, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 502.0299987792969, 29.520000457763672, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 24.45599937438965, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 36.86399841308594, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 515.3499755859375, 29.520000457763672, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 24.45599937438965, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 36.86399841308594, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 528.676025390625, 29.520000457763672, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 24.45599937438965, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 36.86399841308594, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 541.9959716796875, 29.520000457763672, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 24.45599937438965, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 36.86399841308594, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 555.3159790039062, 29.520000457763672, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 24.45599937438965, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 36.86399841308594, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 568.6600341796875, 29.520000457763672, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 24.45599937438965, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 36.86399841308594, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 581.97998046875, 29.520000457763672, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 24.45599937438965, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 36.86399841308594, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 595.2999877929688, 29.520000457763672, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 24.45599937438965, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 36.86399841308594, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 608.6199951171875, 29.520000457763672, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 24.45599937438965, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 36.86399841308594, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 621.9400024414062, 29.520000457763672, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 24.45599937438965, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 36.86399841308594, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 635.260009765625, 29.520000457763672, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 24.45599937438965, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 36.86399841308594, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 648.5800170898438, 29.520000457763672, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 24.45599937438965, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 36.86399841308594, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 661.9000244140625, 29.520000457763672, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 24.45599937438965, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 36.86399841308594, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 675.219970703125, 29.520000457763672, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 24.45599937438965, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 36.86399841308594, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 688.5360107421875, 29.520000457763672, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 24.45599937438965, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 36.86399841308594, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 701.8560180664062, 29.520000457763672, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 24.45599937438965, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 36.86399841308594, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 715.176025390625, 29.520000457763672, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 24.45599937438965, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 36.86399841308594, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 728.4959716796875, 29.520000457763672, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 24.45599937438965, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 36.86399841308594, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 741.8400268554688, 29.520000457763672, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 24.45599937438965, 755.0399780273438]}]}"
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
    "input_tokens": 113626,
    "output_tokens": 317,
    "total_tokens": 113943,
    "provider_total_tokens": 113943,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70095,
    "cache_write_input_tokens": 43530
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.30532508000033
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات اللازمة. سأنشئ الحزمة الكاملة. الصفحة الأولى تحتوي: الأطراف (مستورد/مصدر/منتج) وبيانات العينات. الصفحة الثانية تحتوي: بيانات الشحنة والمرفقات وقسم مقدم الطلب والجزء الخاص بالموظفين.\n\n**تحليل التخطيط:**\n- الصفحة 1: الأعمدة الأربعة للعينات تبدأ x من ~40 ويسار صفحة، وترتيب الجدول من يمين إلى يسار: الصنف (128→208), المنشأ (208→305), الكمية (305→394), عدد الحاويات (394→483), المرجع (483→572)\n- نحتاج overlay للبيانات إذ لا توجد حقول widgets"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_iChMmsKdrXxdHqXnWAPEys",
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
        "inputTokens": 43530,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70095,
    "cacheReadInputTokens": 70095,
    "cacheWriteInputTokenCount": 43530,
    "cacheWriteInputTokens": 43530,
    "inputTokens": 1,
    "outputTokens": 317,
    "serverToolUsage": {},
    "totalTokens": 113943
  },
  "metrics": {
    "latencyMs": 4962
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات اللازمة. سأنشئ الحزمة الكاملة. الصفحة الأولى تحتوي: الأطراف (مستورد/مصدر/منتج) وبيانات العينات. الصفحة الثانية تحتوي: بيانات الشحنة والمرفقات وقسم مقدم الطلب والجزء الخاص بالموظفين.

**تحليل التخطيط:**
- الصفحة 1: الأعمدة الأربعة للعينات تبدأ x من ~40 ويسار صفحة، وترتيب الجدول من يمين إلى يسار: الصنف (128→208), المنشأ (208→305), الكمية (305→394), عدد الحاويات (394→483), المرجع (483→572)
- نحتاج overlay للبيانات إذ لا توجد حقول widgets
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
        "text": "الآن لديّ كل المعلومات اللازمة. سأنشئ الحزمة الكاملة. الصفحة الأولى تحتوي: الأطراف (مستورد/مصدر/منتج) وبيانات العينات. الصفحة الثانية تحتوي: بيانات الشحنة والمرفقات وقسم مقدم الطلب والجزء الخاص بالموظفين.\n\n**تحليل التخطيط:**\n- الصفحة 1: الأعمدة الأربعة للعينات تبدأ x من ~40 ويسار صفحة، وترتيب الجدول من يمين إلى يسار: الصنف (128→208), المنشأ (208→305), الكمية (305→394), عدد الحاويات (394→483), المرجع (483→572)\n- نحتاج overlay للبيانات إذ لا توجد حقول widgets"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_iChMmsKdrXxdHqXnWAPEys",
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
          "toolUseId": "tooluse_iChMmsKdrXxdHqXnWAPEys",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 113980,
    "output_tokens": 5528,
    "total_tokens": 119508,
    "provider_total_tokens": 119508,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113625,
    "cache_write_input_tokens": 354
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.15443927999968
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
              "request_id": "training-inspection-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب الفحص — F07-01-01/02\\n## (مسودة تدريبية — البيانات خيالية بالكامل)\\n\\n---\\n\\n## 1. مصدر البيانات والنموذج\\n\\n| العنصر | المصدر |\\n|--------|--------|\\n| النموذج الرسمي | `EG-SCRAP-INSPECTION-FORM` — طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 [EG-SCRAP-INSPECTION-FORM#p1:L1-L4] |\\n| الإصدار المثبت | الثالث، 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16] |\\n| بيانات الحالة | حالة تدريبية خيالية أنشأها Sarj، ليست سجلاً فعلياً |\\n\\n---\\n\\n## 2. اكتمال البيانات المنقولة\\n\\n### أ. الأطراف (الصفحة 1)\\n\\n| الحقل | القيمة المنقولة | ملاحظة |\\n|-------|----------------|--------|\\n| المستورد — الاسم | شركة الأفق لإعادة التدوير | مصدر: case.parties.importer.name |\\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية | مصدر: case.parties.importer.address |\\n| المستورد — التليفون | 01000001111 | مصدر: case.parties.importer.phone |\\n| المستورد — البريد الإلكتروني | import@ofok.example | مصدر: case.parties.importer.email |\\n| المصدر — الاسم | شركة الساحل للمعادن | مصدر: case.parties.exporter.name |\\n| المصدر — العنوان | عمّان - شارع الصناعة | مصدر: case.parties.exporter.address |\\n| المصدر — التليفون | 00962790001111 | مصدر: case.parties.exporter.phone |\\n| المصدر — البريد الإلكتروني | export@sahel.example | مصدر: case.parties.exporter.email |\\n| المنتج — الاسم | مصنع الساحل | مصدر: case.parties.producer.name |\\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية | مصدر: case.parties.producer.address |\\n| المنتج — التليفون | 00962790002222 | مصدر: case.parties.producer.phone |\\n| المنتج — البريد الإلكتروني | factory@sahel.example | مصدر: case.parties.producer.email |\\n\\n### ب. بيانات العينات — جدول الصنف (الصفحة 1)\\nالنموذج يحتوي أعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\\n\\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\\n|---|-------|--------|--------|----------|--------|----------|\\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\\n\\nالصفوف 3–9 في الجدول: تُركت فارغة لأنه لا توجد بيانات إضافية في الحالة.\\n\\n### ج. بيانات الشحنة (الصفحة 2)\\n\\n| الحقل | القيمة | ملاحظة |\\n|-------|--------|--------|\\n| ميناء الشحن | العقبة | case.shipment.loading_port |\\n| ميناء الوصول | نويبع | case.shipment.arrival_port |\\n| أسلوب الشحن | بحري | case.shipment.mode |\\n| رقم الفاتورة | INV0081 | case.shipment.invoice_number |\\n| تاريخ الفاتورة | 30/10/2026 | case.shipment.invoice_date |\\n| قيمة الفاتورة | 48000 دولار أمريكي | case.shipment.invoice_value |\\n| رقم بوليصة الشحن | BL008103 | case.shipment.bill_number |\\n| رقم الشهادة الجمركية | C008109 | case.shipment.customs_certificate_number |\\n\\n### د. مقدم الطلب (الصفحة 2)\\n\\n| الحقل | القيمة | ملاحظة |\\n|-------|--------|--------|\\n| الاسم | منى عادل منصور | case.presenter.name |\\n| الوظيفة | مديرة الاستيراد | case.presenter.position |\\n| التاريخ | 08/11/2026 | case.presenter.date |\\n| التليفون | 01000001111 | case.presenter.phone |\\n| التوقيع | (متروك — مسودة غير موقعة) | — |\\n\\n---\\n\\n## 3. المرفقات\\n\\nالنموذج يذكر في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\\n\\n**الموقف في هذه المسودة:**\\n- لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية صريحة: «لا توجد مستندات إثبات مرفقة» (case.attachments).\\n- لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع بموجب القيد المنصوص في بيانات الحالة.\\n\\n---\\n\\n## 4. الأجزاء المتروكة\\n\\n| الجزء | سبب الترك |\\n|-------|-----------|\\n| توقيع مقدم الطلب | مسودة غير موقعة، لا توقيع فعلي في الحالة |\\n| خانات الموظفين (المدير التنفيذي — المدير الفني — أسماء وتواقيع) [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بالموظفين الداخليين، ليست في بيانات الحالة |\\n| قسم تحصيل الرسوم (خطاب مدير الخزينة) [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء داخلي يتجاوز نطاق المسودة |\\n| خانات الأسماء والتواقيع (المدير الفني / التنفيذي) [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\\n\\n---\\n\\n## 5. حدود الأدلة\\n\\n- **جميع البيانات خيالية** ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\\n- رقم صفحة النموذج المصدر: 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19]، إصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p2:L10-L16].\\n- البيانات الجمركية (رقم الشهادة، البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\\n- لا يوجد رقم طلب رسمي (رقم الطلب الصادر عن الهيئة) لأنه لم يُقدَّم الطلب فعلياً.\\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي ولم تُعدَّل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\\n\\n---\\n\\n## 6. تنبيه\\n\\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "inspection_request.pdf",
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        213,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        234,
                        349,
                        249
                      ],
                      "text": "العاشر من رمضان - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        213,
                        266
                      ],
                      "text": "import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        251,
                        513,
                        266
                      ],
                      "text": "البريد: import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        213,
                        308
                      ],
                      "text": "شركة الساحل للمعادن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        292,
                        349,
                        308
                      ],
                      "text": "عمّان - شارع الصناعة",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        213,
                        325
                      ],
                      "text": "export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        310,
                        513,
                        325
                      ],
                      "text": "البريد: export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        213,
                        367
                      ],
                      "text": "مصنع الساحل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        352,
                        349,
                        367
                      ],
                      "text": "الزرقاء - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        213,
                        384
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        369,
                        513,
                        384
                      ],
                      "text": "البريد: factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        716,
                        571,
                        730
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "48000 دولار أمريكي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        735,
                        571,
                        750
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_31AsbOdTM8Z0837xMC3XLN",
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
        "inputTokens": 354,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113625,
    "cacheReadInputTokens": 113625,
    "cacheWriteInputTokenCount": 354,
    "cacheWriteInputTokens": 354,
    "inputTokens": 1,
    "outputTokens": 5528,
    "serverToolUsage": {},
    "totalTokens": 119508
  },
  "metrics": {
    "latencyMs": 37709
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
            "request_id": "training-inspection-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب الفحص — F07-01-01/02\\n## (مسودة تدريبية — البيانات خيالية بالكامل)\\n\\n---\\n\\n## 1. مصدر البيانات والنموذج\\n\\n| العنصر | المصدر |\\n|--------|--------|\\n| النموذج الرسمي | `EG-SCRAP-INSPECTION-FORM` — طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 [EG-SCRAP-INSPECTION-FORM#p1:L1-L4] |\\n| الإصدار المثبت | الثالث، 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16] |\\n| بيانات الحالة | حالة تدريبية خيالية أنشأها Sarj، ليست سجلاً فعلياً |\\n\\n---\\n\\n## 2. اكتمال البيانات المنقولة\\n\\n### أ. الأطراف (الصفحة 1)\\n\\n| الحقل | القيمة المنقولة | ملاحظة |\\n|-------|----------------|--------|\\n| المستورد — الاسم | شركة الأفق لإعادة التدوير | مصدر: case.parties.importer.name |\\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية | مصدر: case.parties.importer.address |\\n| المستورد — التليفون | 01000001111 | مصدر: case.parties.importer.phone |\\n| المستورد — البريد الإلكتروني | import@ofok.example | مصدر: case.parties.importer.email |\\n| المصدر — الاسم | شركة الساحل للمعادن | مصدر: case.parties.exporter.name |\\n| المصدر — العنوان | عمّان - شارع الصناعة | مصدر: case.parties.exporter.address |\\n| المصدر — التليفون | 00962790001111 | مصدر: case.parties.exporter.phone |\\n| المصدر — البريد الإلكتروني | export@sahel.example | مصدر: case.parties.exporter.email |\\n| المنتج — الاسم | مصنع الساحل | مصدر: case.parties.producer.name |\\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية | مصدر: case.parties.producer.address |\\n| المنتج — التليفون | 00962790002222 | مصدر: case.parties.producer.phone |\\n| المنتج — البريد الإلكتروني | factory@sahel.example | مصدر: case.parties.producer.email |\\n\\n### ب. بيانات العينات — جدول الصنف (الصفحة 1)\\nالنموذج يحتوي أعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\\n\\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\\n|---|-------|--------|--------|----------|--------|----------|\\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\\n\\nالصفوف 3–9 في الجدول: تُركت فارغة لأنه لا توجد بيانات إضافية في الحالة.\\n\\n### ج. بيانات الشحنة (الصفحة 2)\\n\\n| الحقل | القيمة | ملاحظة |\\n|-------|--------|--------|\\n| ميناء الشحن | العقبة | case.shipment.loading_port |\\n| ميناء الوصول | نويبع | case.shipment.arrival_port |\\n| أسلوب الشحن | بحري | case.shipment.mode |\\n| رقم الفاتورة | INV0081 | case.shipment.invoice_number |\\n| تاريخ الفاتورة | 30/10/2026 | case.shipment.invoice_date |\\n| قيمة الفاتورة | 48000 دولار أمريكي | case.shipment.invoice_value |\\n| رقم بوليصة الشحن | BL008103 | case.shipment.bill_number |\\n| رقم الشهادة الجمركية | C008109 | case.shipment.customs_certificate_number |\\n\\n### د. مقدم الطلب (الصفحة 2)\\n\\n| الحقل | القيمة | ملاحظة |\\n|-------|--------|--------|\\n| الاسم | منى عادل منصور | case.presenter.name |\\n| الوظيفة | مديرة الاستيراد | case.presenter.position |\\n| التاريخ | 08/11/2026 | case.presenter.date |\\n| التليفون | 01000001111 | case.presenter.phone |\\n| التوقيع | (متروك — مسودة غير موقعة) | — |\\n\\n---\\n\\n## 3. المرفقات\\n\\nالنموذج يذكر في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\\n\\n**الموقف في هذه المسودة:**\\n- لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية صريحة: «لا توجد مستندات إثبات مرفقة» (case.attachments).\\n- لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع بموجب القيد المنصوص في بيانات الحالة.\\n\\n---\\n\\n## 4. الأجزاء المتروكة\\n\\n| الجزء | سبب الترك |\\n|-------|-----------|\\n| توقيع مقدم الطلب | مسودة غير موقعة، لا توقيع فعلي في الحالة |\\n| خانات الموظفين (المدير التنفيذي — المدير الفني — أسماء وتواقيع) [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بالموظفين الداخليين، ليست في بيانات الحالة |\\n| قسم تحصيل الرسوم (خطاب مدير الخزينة) [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء داخلي يتجاوز نطاق المسودة |\\n| خانات الأسماء والتواقيع (المدير الفني / التنفيذي) [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\\n\\n---\\n\\n## 5. حدود الأدلة\\n\\n- **جميع البيانات خيالية** ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\\n- رقم صفحة النموذج المصدر: 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19]، إصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p2:L10-L16].\\n- البيانات الجمركية (رقم الشهادة، البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\\n- لا يوجد رقم طلب رسمي (رقم الطلب الصادر عن الهيئة) لأنه لم يُقدَّم الطلب فعلياً.\\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي ولم تُعدَّل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\\n\\n---\\n\\n## 6. تنبيه\\n\\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "inspection_request.pdf",
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      213,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      234,
                      349,
                      249
                    ],
                    "text": "العاشر من رمضان - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      213,
                      266
                    ],
                    "text": "import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      251,
                      513,
                      266
                    ],
                    "text": "البريد: import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      213,
                      308
                    ],
                    "text": "شركة الساحل للمعادن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      292,
                      349,
                      308
                    ],
                    "text": "عمّان - شارع الصناعة",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      213,
                      325
                    ],
                    "text": "export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      310,
                      513,
                      325
                    ],
                    "text": "البريد: export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      213,
                      367
                    ],
                    "text": "مصنع الساحل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      352,
                      349,
                      367
                    ],
                    "text": "الزرقاء - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      213,
                      384
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      369,
                      513,
                      384
                    ],
                    "text": "البريد: factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      716,
                      571,
                      730
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "48000 دولار أمريكي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      735,
                      571,
                      750
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_31AsbOdTM8Z0837xMC3XLN",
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
          "toolUseId": "tooluse_31AsbOdTM8Z0837xMC3XLN",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 120014,
    "output_tokens": 4593,
    "total_tokens": 124607,
    "provider_total_tokens": 124607,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113979,
    "cache_write_input_tokens": 6034
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 25.281890545999886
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
              "request_id": "training-inspection-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## (مسودة تدريبية — البيانات خيالية بالكامل)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\n| العنصر | المصدر |\n|--------|--------|\n| النموذج الرسمي | EG-SCRAP-INSPECTION-FORM — طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 |\n| الإصدار المثبت | الثالث، 26/11/2024 |\n| بيانات الحالة | حالة تدريبية خيالية، ليست سجلاً فعلياً |\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف (الصفحة 1)\n\n| الحقل | القيمة المنقولة | ملاحظة |\n|-------|----------------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير | case.parties.importer.name |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية | case.parties.importer.address |\n| المستورد — التليفون | 01000001111 | case.parties.importer.phone |\n| المستورد — البريد | import@ofok.example | case.parties.importer.email |\n| المصدر — الاسم | شركة الساحل للمعادن | case.parties.exporter.name |\n| المصدر — العنوان | عمان - شارع الصناعة | case.parties.exporter.address |\n| المصدر — التليفون | 00962790001111 | case.parties.exporter.phone |\n| المصدر — البريد | export@sahel.example | case.parties.exporter.email |\n| المنتج — الاسم | مصنع الساحل | case.parties.producer.name |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية | case.parties.producer.address |\n| المنتج — التليفون | 00962790002222 | case.parties.producer.phone |\n| المنتج — البريد | factory@sahel.example | case.parties.producer.email |\n\n### ب. بيانات العينات — جدول الصنف (الصفحة 1)\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|----------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3-9 في الجدول: تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة (الصفحة 2)\n\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | ملاحظة |\n|-------|--------|--------|\n| ميناء الشحن | العقبة | case.shipment.loading_port |\n| ميناء الوصول | نويبع | case.shipment.arrival_port |\n| أسلوب الشحن | بحري | case.shipment.mode |\n| رقم الفاتورة | INV0081 | case.shipment.invoice_number |\n| تاريخ الفاتورة | 30/10/2026 | case.shipment.invoice_date |\n| قيمة الفاتورة | 48000 دولار أمريكي | case.shipment.invoice_value |\n| رقم بوليصة الشحن | BL008103 | case.shipment.bill_number |\n| رقم الشهادة الجمركية | C008109 | case.shipment.customs_certificate_number |\n\n### د. مقدم الطلب (الصفحة 2)\n\n| الحقل | القيمة | ملاحظة |\n|-------|--------|--------|\n| الاسم | منى عادل منصور | case.presenter.name |\n| الوظيفة | مديرة الاستيراد | case.presenter.position |\n| التاريخ | 08/11/2026 | case.presenter.date |\n| التليفون | 01000001111 | case.presenter.phone |\n| التوقيع | (متروك — مسودة غير موقعة) | — |\n\n---\n\n## 3. المرفقات\n\nالنموذج يذكر في الصفحة الثانية قائمة مرفقات: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40]\n\n**الموقف في هذه المسودة:**\n- لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: لا توجد مستندات إثبات مرفقة.\n- لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة، لا توقيع فعلي في الحالة |\n| خانات الموظفين — المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بالموظفين الداخليين للهيئة، ليست في بيانات الحالة |\n| قسم تحصيل الرسوم — خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي يتجاوز نطاق مقدم الطلب |\n| أسماء وتواقيع المدير الفني والتنفيذي [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية للهيئة |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\n- رقم صفحة النموذج: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17]، الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16].\n- البيانات الجمركية (رقم الشهادة، رقم البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأنه لم يُقدَّم الطلب فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        213,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        234,
                        349,
                        249
                      ],
                      "text": "العاشر من رمضان - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        350,
                        266
                      ],
                      "text": "import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        213,
                        308
                      ],
                      "text": "شركة الساحل للمعادن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        292,
                        349,
                        308
                      ],
                      "text": "عمان - شارع الصناعة",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        350,
                        325
                      ],
                      "text": "export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        213,
                        367
                      ],
                      "text": "مصنع الساحل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        215,
                        352,
                        349,
                        367
                      ],
                      "text": "الزرقاء - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        350,
                        384
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        716,
                        571,
                        730
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "48000 دولار أمريكي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        735,
                        571,
                        750
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2L8egWEF8Kk9u3i3PpvOqY",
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
        "inputTokens": 6034,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113979,
    "cacheReadInputTokens": 113979,
    "cacheWriteInputTokenCount": 6034,
    "cacheWriteInputTokens": 6034,
    "inputTokens": 1,
    "outputTokens": 4593,
    "serverToolUsage": {},
    "totalTokens": 124607
  },
  "metrics": {
    "latencyMs": 24635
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
            "request_id": "training-inspection-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## (مسودة تدريبية — البيانات خيالية بالكامل)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\n| العنصر | المصدر |\n|--------|--------|\n| النموذج الرسمي | EG-SCRAP-INSPECTION-FORM — طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 |\n| الإصدار المثبت | الثالث، 26/11/2024 |\n| بيانات الحالة | حالة تدريبية خيالية، ليست سجلاً فعلياً |\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف (الصفحة 1)\n\n| الحقل | القيمة المنقولة | ملاحظة |\n|-------|----------------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير | case.parties.importer.name |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية | case.parties.importer.address |\n| المستورد — التليفون | 01000001111 | case.parties.importer.phone |\n| المستورد — البريد | import@ofok.example | case.parties.importer.email |\n| المصدر — الاسم | شركة الساحل للمعادن | case.parties.exporter.name |\n| المصدر — العنوان | عمان - شارع الصناعة | case.parties.exporter.address |\n| المصدر — التليفون | 00962790001111 | case.parties.exporter.phone |\n| المصدر — البريد | export@sahel.example | case.parties.exporter.email |\n| المنتج — الاسم | مصنع الساحل | case.parties.producer.name |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية | case.parties.producer.address |\n| المنتج — التليفون | 00962790002222 | case.parties.producer.phone |\n| المنتج — البريد | factory@sahel.example | case.parties.producer.email |\n\n### ب. بيانات العينات — جدول الصنف (الصفحة 1)\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|----------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3-9 في الجدول: تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة (الصفحة 2)\n\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | ملاحظة |\n|-------|--------|--------|\n| ميناء الشحن | العقبة | case.shipment.loading_port |\n| ميناء الوصول | نويبع | case.shipment.arrival_port |\n| أسلوب الشحن | بحري | case.shipment.mode |\n| رقم الفاتورة | INV0081 | case.shipment.invoice_number |\n| تاريخ الفاتورة | 30/10/2026 | case.shipment.invoice_date |\n| قيمة الفاتورة | 48000 دولار أمريكي | case.shipment.invoice_value |\n| رقم بوليصة الشحن | BL008103 | case.shipment.bill_number |\n| رقم الشهادة الجمركية | C008109 | case.shipment.customs_certificate_number |\n\n### د. مقدم الطلب (الصفحة 2)\n\n| الحقل | القيمة | ملاحظة |\n|-------|--------|--------|\n| الاسم | منى عادل منصور | case.presenter.name |\n| الوظيفة | مديرة الاستيراد | case.presenter.position |\n| التاريخ | 08/11/2026 | case.presenter.date |\n| التليفون | 01000001111 | case.presenter.phone |\n| التوقيع | (متروك — مسودة غير موقعة) | — |\n\n---\n\n## 3. المرفقات\n\nالنموذج يذكر في الصفحة الثانية قائمة مرفقات: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40]\n\n**الموقف في هذه المسودة:**\n- لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: لا توجد مستندات إثبات مرفقة.\n- لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة، لا توقيع فعلي في الحالة |\n| خانات الموظفين — المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بالموظفين الداخليين للهيئة، ليست في بيانات الحالة |\n| قسم تحصيل الرسوم — خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي يتجاوز نطاق مقدم الطلب |\n| أسماء وتواقيع المدير الفني والتنفيذي [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية للهيئة |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\n- رقم صفحة النموذج: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17]، الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16].\n- البيانات الجمركية (رقم الشهادة، رقم البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأنه لم يُقدَّم الطلب فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      213,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      234,
                      349,
                      249
                    ],
                    "text": "العاشر من رمضان - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      350,
                      266
                    ],
                    "text": "import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      213,
                      308
                    ],
                    "text": "شركة الساحل للمعادن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      292,
                      349,
                      308
                    ],
                    "text": "عمان - شارع الصناعة",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      350,
                      325
                    ],
                    "text": "export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      213,
                      367
                    ],
                    "text": "مصنع الساحل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      215,
                      352,
                      349,
                      367
                    ],
                    "text": "الزرقاء - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      350,
                      384
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      716,
                      571,
                      730
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "48000 دولار أمريكي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      735,
                      571,
                      750
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2L8egWEF8Kk9u3i3PpvOqY",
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
          "toolUseId": "tooluse_2L8egWEF8Kk9u3i3PpvOqY",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 132280,
    "output_tokens": 5243,
    "total_tokens": 137523,
    "provider_total_tokens": 137523,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 120013,
    "cache_write_input_tokens": 12266
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.06406304200027
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك حداً في الـ overlays أو طولها. سأحاول تقليل عدد الـ overlays:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        716,
                        571,
                        730
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "48000 دولار أمريكي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        735,
                        571,
                        750
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-bundle-v1",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب الفحص F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case).\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\nيحتوي النموذج على أقسام: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الحقل | القيمة |\n|-------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية |\n| المستورد — التليفون | 01000001111 |\n| المستورد — البريد | import@ofok.example |\n| المصدر — الاسم | شركة الساحل للمعادن |\n| المصدر — العنوان | عمان - شارع الصناعة |\n| المصدر — التليفون | 00962790001111 |\n| المصدر — البريد | export@sahel.example |\n| المنتج — الاسم | مصنع الساحل |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية |\n| المنتج — التليفون | 00962790002222 |\n| المنتج — البريد | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3-9 تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 30/10/2026 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج قائمة مرفقات في الصفحة الثانية تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16].\n- ترقيم الصفحتين: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و 2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستندات فعلية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XBW9ZWLp6cVbZ7tvcPdiVx",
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
        "inputTokens": 12266,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 120013,
    "cacheReadInputTokens": 120013,
    "cacheWriteInputTokenCount": 12266,
    "cacheWriteInputTokens": 12266,
    "inputTokens": 1,
    "outputTokens": 5243,
    "serverToolUsage": {},
    "totalTokens": 137523
  },
  "metrics": {
    "latencyMs": 39631
  }
}
```

### Model text, verbatim

يبدو أن هناك حداً في الـ overlays أو طولها. سأحاول تقليل عدد الـ overlays:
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
        "text": "يبدو أن هناك حداً في الـ overlays أو طولها. سأحاول تقليل عدد الـ overlays:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      716,
                      571,
                      730
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "48000 دولار أمريكي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      735,
                      571,
                      750
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-bundle-v1",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب الفحص F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case).\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\nيحتوي النموذج على أقسام: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الحقل | القيمة |\n|-------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية |\n| المستورد — التليفون | 01000001111 |\n| المستورد — البريد | import@ofok.example |\n| المصدر — الاسم | شركة الساحل للمعادن |\n| المصدر — العنوان | عمان - شارع الصناعة |\n| المصدر — التليفون | 00962790001111 |\n| المصدر — البريد | export@sahel.example |\n| المنتج — الاسم | مصنع الساحل |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية |\n| المنتج — التليفون | 00962790002222 |\n| المنتج — البريد | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3-9 تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 30/10/2026 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج قائمة مرفقات في الصفحة الثانية تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16].\n- ترقيم الصفحتين: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و 2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستندات فعلية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XBW9ZWLp6cVbZ7tvcPdiVx",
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
          "toolUseId": "tooluse_XBW9ZWLp6cVbZ7tvcPdiVx",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 144240,
    "output_tokens": 4457,
    "total_tokens": 148697,
    "provider_total_tokens": 148697,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 132279,
    "cache_write_input_tokens": 11960
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.700104337000084
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن الإشكال في الـ rect حيث الإحداثيات y الكبيرة (716، 730 و735، 750) قد تتجاوز ارتفاع الصفحة (792). دعني أفحص الإشكال — قد تكون المشكلة في إحداثيات y=730 أو y=750 التي قد تتجاوز منطقة الصفحة أو مشكلة في طول النص. سأجرب بدون التنبيهات أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        700,
                        571,
                        715
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "48000 دولار أمريكي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        720,
                        571,
                        735
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-bundle-v1",
              "texts": [
                {
                  "content": "# مراجعة مسودة طلب الفحص F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case).\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\n\nيحتوي النموذج على أقسام: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الحقل | القيمة |\n|-------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية |\n| المستورد — التليفون | 01000001111 |\n| المستورد — البريد | import@ofok.example |\n| المصدر — الاسم | شركة الساحل للمعادن |\n| المصدر — العنوان | عمان - شارع الصناعة |\n| المصدر — التليفون | 00962790001111 |\n| المصدر — البريد | export@sahel.example |\n| المنتج — الاسم | مصنع الساحل |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية |\n| المنتج — التليفون | 00962790002222 |\n| المنتج — البريد | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\n\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 30/10/2026 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات الموظفين — المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، ترقيم الصفحتين: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستندات فعلية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kaR1Pd2vjgyMsct1qdhmDh",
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
        "inputTokens": 11960,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132279,
    "cacheReadInputTokens": 132279,
    "cacheWriteInputTokenCount": 11960,
    "cacheWriteInputTokens": 11960,
    "inputTokens": 1,
    "outputTokens": 4457,
    "serverToolUsage": {},
    "totalTokens": 148697
  },
  "metrics": {
    "latencyMs": 35242
  }
}
```

### Model text, verbatim

يبدو أن الإشكال في الـ rect حيث الإحداثيات y الكبيرة (716، 730 و735، 750) قد تتجاوز ارتفاع الصفحة (792). دعني أفحص الإشكال — قد تكون المشكلة في إحداثيات y=730 أو y=750 التي قد تتجاوز منطقة الصفحة أو مشكلة في طول النص. سأجرب بدون التنبيهات أولاً:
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
        "text": "يبدو أن الإشكال في الـ rect حيث الإحداثيات y الكبيرة (716، 730 و735، 750) قد تتجاوز ارتفاع الصفحة (792). دعني أفحص الإشكال — قد تكون المشكلة في إحداثيات y=730 أو y=750 التي قد تتجاوز منطقة الصفحة أو مشكلة في طول النص. سأجرب بدون التنبيهات أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      700,
                      571,
                      715
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "48000 دولار أمريكي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      720,
                      571,
                      735
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-bundle-v1",
            "texts": [
              {
                "content": "# مراجعة مسودة طلب الفحص F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02 [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case).\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\n\nيحتوي النموذج على أقسام: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الحقل | القيمة |\n|-------|--------|\n| المستورد — الاسم | شركة الأفق لإعادة التدوير |\n| المستورد — العنوان | العاشر من رمضان - المنطقة الصناعية |\n| المستورد — التليفون | 01000001111 |\n| المستورد — البريد | import@ofok.example |\n| المصدر — الاسم | شركة الساحل للمعادن |\n| المصدر — العنوان | عمان - شارع الصناعة |\n| المصدر — التليفون | 00962790001111 |\n| المصدر — البريد | export@sahel.example |\n| المنتج — الاسم | مصنع الساحل |\n| المنتج — العنوان | الزرقاء - المنطقة الصناعية |\n| المنتج — التليفون | 00962790002222 |\n| المنتج — البريد | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 تُركت فارغة — لا بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\n\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 30/10/2026 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات الموظفين — المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، ترقيم الصفحتين: 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستندات فعلية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kaR1Pd2vjgyMsct1qdhmDh",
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
          "toolUseId": "tooluse_kaR1Pd2vjgyMsct1qdhmDh",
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
    "input_tokens": 156449,
    "output_tokens": 287,
    "total_tokens": 156736,
    "provider_total_tokens": 156736,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 144239,
    "cache_write_input_tokens": 12209
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.032805124999868
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قد تكون المشكلة في أن الصفحة بارتفاع 792 نقطة، وإحداثيات y في النموذج تقاس من الأعلى (top-left)، لذا y=720 في الصفحة 2 قد يكون خارج النطاق المسموح. دعني أجرب أولاً بملف نصي فقط لأتأكد من صحة الأداة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [],
              "request_id": "test-text-only-v1",
              "texts": [
                {
                  "content": "test",
                  "name": "test.txt"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_KPqL8BQUMs61hlZNPuBiHk",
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
        "inputTokens": 12209,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 144239,
    "cacheReadInputTokens": 144239,
    "cacheWriteInputTokenCount": 12209,
    "cacheWriteInputTokens": 12209,
    "inputTokens": 1,
    "outputTokens": 287,
    "serverToolUsage": {},
    "totalTokens": 156736
  },
  "metrics": {
    "latencyMs": 3637
  }
}
```

### Model text, verbatim

قد تكون المشكلة في أن الصفحة بارتفاع 792 نقطة، وإحداثيات y في النموذج تقاس من الأعلى (top-left)، لذا y=720 في الصفحة 2 قد يكون خارج النطاق المسموح. دعني أجرب أولاً بملف نصي فقط لأتأكد من صحة الأداة:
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
        "text": "قد تكون المشكلة في أن الصفحة بارتفاع 792 نقطة، وإحداثيات y في النموذج تقاس من الأعلى (top-left)، لذا y=720 في الصفحة 2 قد يكون خارج النطاق المسموح. دعني أجرب أولاً بملف نصي فقط لأتأكد من صحة الأداة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [],
            "request_id": "test-text-only-v1",
            "texts": [
              {
                "content": "test",
                "name": "test.txt"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_KPqL8BQUMs61hlZNPuBiHk",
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
          "toolUseId": "tooluse_KPqL8BQUMs61hlZNPuBiHk",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/test.txt",
                    "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                    "bytes": 4
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح للحالة التدريبية: كمية خردة الألمنيوم 9 طن بدلاً من 8 طن، وقيمة الفاتورة 51000 دولار أمريكي بدلاً من 48000. كل الأرقام والتواريخ والموانئ وعدد الحاويات الأخرى ثابتة. حدّث المسودة والمراجعة دون الادعاء بتوفر فاتورة أو شهادة فعلية."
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
    "input_tokens": 157006,
    "output_tokens": 28,
    "total_tokens": 157034,
    "provider_total_tokens": 157034,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 156448,
    "cache_write_input_tokens": 555
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6646293020003213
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
            "toolUseId": "tooluse_GmpnlQO9aMO9E9BcFonLk8",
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
        "inputTokens": 555,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 156448,
    "cacheReadInputTokens": 156448,
    "cacheWriteInputTokenCount": 555,
    "cacheWriteInputTokens": 555,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 157034
  },
  "metrics": {
    "latencyMs": 1072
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_GmpnlQO9aMO9E9BcFonLk8",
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
          "toolUseId": "tooluse_GmpnlQO9aMO9E9BcFonLk8",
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
                        "path": "bundle/revision-1/test.txt",
                        "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                        "bytes": 4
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 157154,
    "output_tokens": 4290,
    "total_tokens": 161444,
    "provider_total_tokens": 161444,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 157003,
    "cache_write_input_tokens": 150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 36.571660587000224
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1. سأبني الحزمة الكاملة الآن مع التصحيح: خردة الألمنيوم 9 طن وقيمة الفاتورة 51000 دولار."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "training-inspection-bundle-v2-corrected",
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        700,
                        571,
                        714
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار أمريكي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        718,
                        571,
                        732
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل (المراجعة 2 — بعد التصحيح)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case)، مع تصحيح صادر من المستخدم:\n- كمية خردة الألمنيوم: **9 طن** (مُصحَّح من 8 طن)\n- قيمة الفاتورة: **51000 دولار أمريكي** (مُصحَّح من 48000)\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\nأقسام النموذج: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الطرف | الاسم | العنوان | التليفون | البريد |\n|-------|-------|---------|----------|--------|\n| المستورد | شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية | 01000001111 | import@ofok.example |\n| المصدر | شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example |\n| المنتج | مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | **9 طن** ✓ | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 تُركت فارغة — لا توجد بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | حالة التصحيح |\n|-------|--------|---------------|\n| ميناء الشحن | العقبة | ثابت |\n| ميناء الوصول | نويبع | ثابت |\n| أسلوب الشحن | بحري | ثابت |\n| رقم الفاتورة | INV0081 | ثابت |\n| تاريخ الفاتورة | 30/10/2026 | ثابت |\n| قيمة الفاتورة | **51000 دولار أمريكي** ✓ | مُصحَّح |\n| رقم بوليصة الشحن | BL008103 | ثابت |\n| رقم الشهادة الجمركية | C008109 | ثابت |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف في هذه المسودة:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا توقيع فعلي في الحالة |\n| خانات الموظفين الداخليين (المدير التنفيذي والمدير الفني) [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي يتجاوز نطاق مقدم الطلب |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية للهيئة |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]؛ ترقيم الصفحتين 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية (رقم الشهادة، رقم البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n- التصحيحان المُدخَلان (كمية الألمنيوم وقيمة الفاتورة) صادران من المستخدم ولم يُؤكَّدا بمستند مصدري مستقل.\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_RP7Kjee1vslfaJAX5wpnJD",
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
    "cacheReadInputTokenCount": 157003,
    "cacheReadInputTokens": 157003,
    "cacheWriteInputTokenCount": 150,
    "cacheWriteInputTokens": 150,
    "inputTokens": 1,
    "outputTokens": 4290,
    "serverToolUsage": {},
    "totalTokens": 161444
  },
  "metrics": {
    "latencyMs": 35759
  }
}
```

### Model text, verbatim

المراجعة الحالية 1. سأبني الحزمة الكاملة الآن مع التصحيح: خردة الألمنيوم 9 طن وقيمة الفاتورة 51000 دولار.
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
        "text": "المراجعة الحالية 1. سأبني الحزمة الكاملة الآن مع التصحيح: خردة الألمنيوم 9 طن وقيمة الفاتورة 51000 دولار."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "training-inspection-bundle-v2-corrected",
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      700,
                      571,
                      714
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار أمريكي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      718,
                      571,
                      732
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## مسودة تدريبية — البيانات خيالية بالكامل (المراجعة 2 — بعد التصحيح)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي المستخدم: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث بتاريخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات — وحدة فحص المنتجات.\n\nجميع البيانات مصدرها الحالة التدريبية الخيالية (fictional case)، مع تصحيح صادر من المستخدم:\n- كمية خردة الألمنيوم: **9 طن** (مُصحَّح من 8 طن)\n- قيمة الفاتورة: **51000 دولار أمريكي** (مُصحَّح من 48000)\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\nأقسام النموذج: المستورد / المصدر / المنتج، كل قسم يشمل: الاسم، العنوان، التليفون، البريد الإلكتروني/الفاكس [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الطرف | الاسم | العنوان | التليفون | البريد |\n|-------|-------|---------|----------|--------|\n| المستورد | شركة الأفق لإعادة التدوير | العاشر من رمضان - المنطقة الصناعية | 01000001111 | import@ofok.example |\n| المصدر | شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example |\n| المنتج | مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | الحاويات | المرجع | ملاحظات |\n|---|-------|--------|--------|----------|--------|---------|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | **9 طن** ✓ | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 تُركت فارغة — لا توجد بيانات إضافية في الحالة.\n\n### ج. بيانات الشحنة — الصفحة 2\nحقول النموذج [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | حالة التصحيح |\n|-------|--------|---------------|\n| ميناء الشحن | العقبة | ثابت |\n| ميناء الوصول | نويبع | ثابت |\n| أسلوب الشحن | بحري | ثابت |\n| رقم الفاتورة | INV0081 | ثابت |\n| تاريخ الفاتورة | 30/10/2026 | ثابت |\n| قيمة الفاتورة | **51000 دولار أمريكي** ✓ | مُصحَّح |\n| رقم بوليصة الشحن | BL008103 | ثابت |\n| رقم الشهادة الجمركية | C008109 | ثابت |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج في الصفحة الثانية قائمة مرفقات تشمل: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير قبل الشحن وعند الوصول، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف في هذه المسودة:** لم تُعلَّم أي مربعات مرفقات لأن الحالة التدريبية تنص صراحةً: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة أو توقيع.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|-------|-----------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا توقيع فعلي في الحالة |\n| خانات الموظفين الداخليين (المدير التنفيذي والمدير الفني) [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم / خطاب مدير الخزينة [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي يتجاوز نطاق مقدم الطلب |\n| أسماء وتواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية للهيئة |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية ولا تمثل شركات أو أفراداً أو سجلات حقيقية.\n- الإصدار الثالث للنموذج مؤرخ 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]؛ ترقيم الصفحتين 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية (رقم الشهادة، رقم البوليصة) غير مدعومة بمستندات فعلية؛ مأخوذة حصراً من الحالة التدريبية.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة لأن الطلب لم يُقدَّم فعلياً.\n- سياسة السرية المطبوعة في الصفحة الثانية منقولة من النموذج الأصلي دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n- التصحيحان المُدخَلان (كمية الألمنيوم وقيمة الفاتورة) صادران من المستخدم ولم يُؤكَّدا بمستند مصدري مستقل.\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_RP7Kjee1vslfaJAX5wpnJD",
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
          "toolUseId": "tooluse_RP7Kjee1vslfaJAX5wpnJD",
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 170115,
    "output_tokens": 598,
    "total_tokens": 170713,
    "provider_total_tokens": 170713,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 157153,
    "cache_write_input_tokens": 12961
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.140642266000214
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة مستمرة مع الـ PDF. دعني أختبر الـ PDF وحده أولاً بعدد أقل من الـ overlays لتحديد الإشكال:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        471
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        471
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار أمريكي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-small-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_VkQU7I47IlErec651x7D6y",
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
        "inputTokens": 12961,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 157153,
    "cacheReadInputTokens": 157153,
    "cacheWriteInputTokenCount": 12961,
    "cacheWriteInputTokens": 12961,
    "inputTokens": 1,
    "outputTokens": 598,
    "serverToolUsage": {},
    "totalTokens": 170713
  },
  "metrics": {
    "latencyMs": 5489
  }
}
```

### Model text, verbatim

المشكلة مستمرة مع الـ PDF. دعني أختبر الـ PDF وحده أولاً بعدد أقل من الـ overlays لتحديد الإشكال:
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
        "text": "المشكلة مستمرة مع الـ PDF. دعني أختبر الـ PDF وحده أولاً بعدد أقل من الـ overlays لتحديد الإشكال:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      471
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      471
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار أمريكي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-small-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_VkQU7I47IlErec651x7D6y",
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
          "toolUseId": "tooluse_VkQU7I47IlErec651x7D6y",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/inspection_request.pdf",
                    "sha256": "6298f47fd6097002784e58d5d1f0288d0b0041f6cc1226a6977a38c17ae86dc4",
                    "bytes": 1048387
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 170820,
    "output_tokens": 2950,
    "total_tokens": 173770,
    "provider_total_tokens": 173770,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 170114,
    "cache_write_input_tokens": 705
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 17.714863107999918
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "نجح الحفظ مع overlays بسيطة. المشكلة كانت في حجم القيود الإجمالي (عدد الـ overlays × طول النص). سأبني الحزمة الكاملة بشكل تدريجي — أولاً PDF كامل ثم review.md:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار أمريكي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-corrected-pdf-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HcugAKxFJ21nXzQ762EQRb",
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
        "inputTokens": 705,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 170114,
    "cacheReadInputTokens": 170114,
    "cacheWriteInputTokenCount": 705,
    "cacheWriteInputTokens": 705,
    "inputTokens": 1,
    "outputTokens": 2950,
    "serverToolUsage": {},
    "totalTokens": 173770
  },
  "metrics": {
    "latencyMs": 17065
  }
}
```

### Model text, verbatim

نجح الحفظ مع overlays بسيطة. المشكلة كانت في حجم القيود الإجمالي (عدد الـ overlays × طول النص). سأبني الحزمة الكاملة بشكل تدريجي — أولاً PDF كامل ثم review.md:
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
        "text": "نجح الحفظ مع overlays بسيطة. المشكلة كانت في حجم القيود الإجمالي (عدد الـ overlays × طول النص). سأبني الحزمة الكاملة بشكل تدريجي — أولاً PDF كامل ثم review.md:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار أمريكي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ بيانات تدريبية خيالية - لا تُستخدم في أي إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-corrected-pdf-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HcugAKxFJ21nXzQ762EQRb",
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
          "toolUseId": "tooluse_HcugAKxFJ21nXzQ762EQRb",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 173867,
    "output_tokens": 2680,
    "total_tokens": 176547,
    "provider_total_tokens": 176547,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 170819,
    "cache_write_input_tokens": 3047
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 14.412405779999972
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأضيف الـ overlays تدريجياً لأحدد الحد المسموح:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي - لا إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار أمريكي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي - لا إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-corrected-pdf-v2",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_DBBhgtszGoLyPiDbpRoPG3",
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
        "inputTokens": 3047,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 170819,
    "cacheReadInputTokens": 170819,
    "cacheWriteInputTokenCount": 3047,
    "cacheWriteInputTokens": 3047,
    "inputTokens": 1,
    "outputTokens": 2680,
    "serverToolUsage": {},
    "totalTokens": 176547
  },
  "metrics": {
    "latencyMs": 13685
  }
}
```

### Model text, verbatim

سأضيف الـ overlays تدريجياً لأحدد الحد المسموح:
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
        "text": "سأضيف الـ overlays تدريجياً لأحدد الحد المسموح:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي - لا إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار أمريكي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي - لا إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-corrected-pdf-v2",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_DBBhgtszGoLyPiDbpRoPG3",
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
          "toolUseId": "tooluse_DBBhgtszGoLyPiDbpRoPG3",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 176644,
    "output_tokens": 2489,
    "total_tokens": 179133,
    "provider_total_tokens": 179133,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 173866,
    "cache_write_input_tokens": 2777
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 12.298406462999992
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة تستمر حتى مع 36 overlay. دعني أختبر عند 30:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي - لا إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار أمريكي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي - لا إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-corrected-pdf-v3",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AOT6WJGN4MP0nR92VaWuaf",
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
        "inputTokens": 2777,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 173866,
    "cacheReadInputTokens": 173866,
    "cacheWriteInputTokenCount": 2777,
    "cacheWriteInputTokens": 2777,
    "inputTokens": 1,
    "outputTokens": 2489,
    "serverToolUsage": {},
    "totalTokens": 179133
  },
  "metrics": {
    "latencyMs": 11881
  }
}
```

### Model text, verbatim

المشكلة تستمر حتى مع 36 overlay. دعني أختبر عند 30:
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
        "text": "المشكلة تستمر حتى مع 36 overlay. دعني أختبر عند 30:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي - لا إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار أمريكي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي - لا إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-corrected-pdf-v3",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AOT6WJGN4MP0nR92VaWuaf",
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
          "toolUseId": "tooluse_AOT6WJGN4MP0nR92VaWuaf",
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 179230,
    "output_tokens": 2384,
    "total_tokens": 181614,
    "provider_total_tokens": 181614,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 176643,
    "cache_write_input_tokens": 2586
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.695516972000405
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة تظهر عند 35 overlay حتى بنصوص قصيرة. دعني أعرف الحد الفعلي:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-inspection-corrected-pdf-v4",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6ylrczLX25C9YCSNO4bkkg",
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
        "inputTokens": 2586,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 176643,
    "cacheReadInputTokens": 176643,
    "cacheWriteInputTokenCount": 2586,
    "cacheWriteInputTokens": 2586,
    "inputTokens": 1,
    "outputTokens": 2384,
    "serverToolUsage": {},
    "totalTokens": 181614
  },
  "metrics": {
    "latencyMs": 11318
  }
}
```

### Model text, verbatim

المشكلة تظهر عند 35 overlay حتى بنصوص قصيرة. دعني أعرف الحد الفعلي:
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
        "text": "المشكلة تظهر عند 35 overlay حتى بنصوص قصيرة. دعني أعرف الحد الفعلي:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-inspection-corrected-pdf-v4",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6ylrczLX25C9YCSNO4bkkg",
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
          "toolUseId": "tooluse_6ylrczLX25C9YCSNO4bkkg",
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 181711,
    "output_tokens": 1136,
    "total_tokens": 182847,
    "provider_total_tokens": 182847,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 179229,
    "cache_write_input_tokens": 2481
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.666902308999852
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحد هو 100 overlay حسب المخطط، لكن هناك قيد آخر. المشكلة في الصفحة 2: إحداثيات y=718 و y=732 — الصفحة ارتفاعها 792 نقطة من الأعلى، هذا يعني y=718 يقع ضمن الصفحة. لكن لاحظت أن الـ PDF أصلي لا يحتوي على widgets وهذا قد لا يكون المشكلة. دعني أجرب بالصفحة 2 فقط بإحداثيات مختلفة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-page2-only",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tQ0x82zotyjqu8LlGn0xtw",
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
        "inputTokens": 2481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 179229,
    "cacheReadInputTokens": 179229,
    "cacheWriteInputTokenCount": 2481,
    "cacheWriteInputTokens": 2481,
    "inputTokens": 1,
    "outputTokens": 1136,
    "serverToolUsage": {},
    "totalTokens": 182847
  },
  "metrics": {
    "latencyMs": 6856
  }
}
```

### Model text, verbatim

الحد هو 100 overlay حسب المخطط، لكن هناك قيد آخر. المشكلة في الصفحة 2: إحداثيات y=718 و y=732 — الصفحة ارتفاعها 792 نقطة من الأعلى، هذا يعني y=718 يقع ضمن الصفحة. لكن لاحظت أن الـ PDF أصلي لا يحتوي على widgets وهذا قد لا يكون المشكلة. دعني أجرب بالصفحة 2 فقط بإحداثيات مختلفة:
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
        "text": "الحد هو 100 overlay حسب المخطط، لكن هناك قيد آخر. المشكلة في الصفحة 2: إحداثيات y=718 و y=732 — الصفحة ارتفاعها 792 نقطة من الأعلى، هذا يعني y=718 يقع ضمن الصفحة. لكن لاحظت أن الـ PDF أصلي لا يحتوي على widgets وهذا قد لا يكون المشكلة. دعني أجرب بالصفحة 2 فقط بإحداثيات مختلفة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-page2-only",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tQ0x82zotyjqu8LlGn0xtw",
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
          "toolUseId": "tooluse_tQ0x82zotyjqu8LlGn0xtw",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/inspection_request.pdf",
                    "sha256": "619b42ad6df477959ac6b7e4b4bf41075f8c820aad942c1a8c0acded7f89a40e",
                    "bytes": 1814213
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 182955,
    "output_tokens": 2440,
    "total_tokens": 185395,
    "provider_total_tokens": 185395,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 181710,
    "cache_write_input_tokens": 1244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 13.791890131999935
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "نجح مع 13 overlay على الصفحة 2. الحد إذاً في جمع الصفحتين. سأبني الحزمة النهائية: PDF كامل + review.md في استدعاء واحد بتقليل نصوص الـ overlays وتقسيمها بشكل يبقى ضمن الحد:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        427,
                        482,
                        455
                      ],
                      "text": "SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        395,
                        456,
                        482,
                        484
                      ],
                      "text": "SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "INV0081"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "51000 دولار"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "BL008103"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-final-pdf-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_mRtEoFJJUwbrGDQKT0xwMo",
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
        "inputTokens": 1244,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 181710,
    "cacheReadInputTokens": 181710,
    "cacheWriteInputTokenCount": 1244,
    "cacheWriteInputTokens": 1244,
    "inputTokens": 1,
    "outputTokens": 2440,
    "serverToolUsage": {},
    "totalTokens": 185395
  },
  "metrics": {
    "latencyMs": 13299
  }
}
```

### Model text, verbatim

نجح مع 13 overlay على الصفحة 2. الحد إذاً في جمع الصفحتين. سأبني الحزمة النهائية: PDF كامل + review.md في استدعاء واحد بتقليل نصوص الـ overlays وتقسيمها بشكل يبقى ضمن الحد:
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
        "text": "نجح مع 13 overlay على الصفحة 2. الحد إذاً في جمع الصفحتين. سأبني الحزمة النهائية: PDF كامل + review.md في استدعاء واحد بتقليل نصوص الـ overlays وتقسيمها بشكل يبقى ضمن الحد:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      427,
                      482,
                      455
                    ],
                    "text": "SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      395,
                      456,
                      482,
                      484
                    ],
                    "text": "SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "INV0081"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "51000 دولار"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "BL008103"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-final-pdf-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_mRtEoFJJUwbrGDQKT0xwMo",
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
          "toolUseId": "tooluse_mRtEoFJJUwbrGDQKT0xwMo",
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 185492,
    "output_tokens": 1968,
    "total_tokens": 187460,
    "provider_total_tokens": 187460,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 182954,
    "cache_write_input_tokens": 2537
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.875484592999783
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لا يزال يفشل عند 35 overlay. دعني أتحقق من حد الـ overlays عند 25:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        393,
                        455
                      ],
                      "text": "1 | SCRAP-081-A"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        427,
                        571,
                        455
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        393,
                        484
                      ],
                      "text": "1 | SCRAP-081-B"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        484,
                        456,
                        571,
                        484
                      ],
                      "text": "مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        296
                      ],
                      "text": "العقبة | نويبع | بحري | INV0081 | 30/10/2026 | 51000د | BL008103 | C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "منى عادل منصور"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        519
                      ],
                      "text": "مديرة الاستيراد | 08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-final-pdf-v2",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Hl72mR1Nkm6Qn8FZWMeIe1",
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
        "inputTokens": 2537,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 182954,
    "cacheReadInputTokens": 182954,
    "cacheWriteInputTokenCount": 2537,
    "cacheWriteInputTokens": 2537,
    "inputTokens": 1,
    "outputTokens": 1968,
    "serverToolUsage": {},
    "totalTokens": 187460
  },
  "metrics": {
    "latencyMs": 10423
  }
}
```

### Model text, verbatim

لا يزال يفشل عند 35 overlay. دعني أتحقق من حد الـ overlays عند 25:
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
        "text": "لا يزال يفشل عند 35 overlay. دعني أتحقق من حد الـ overlays عند 25:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      393,
                      455
                    ],
                    "text": "1 | SCRAP-081-A"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      427,
                      571,
                      455
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      393,
                      484
                    ],
                    "text": "1 | SCRAP-081-B"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      484,
                      456,
                      571,
                      484
                    ],
                    "text": "مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      296
                    ],
                    "text": "العقبة | نويبع | بحري | INV0081 | 30/10/2026 | 51000د | BL008103 | C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "منى عادل منصور"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      519
                    ],
                    "text": "مديرة الاستيراد | 08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-final-pdf-v2",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Hl72mR1Nkm6Qn8FZWMeIe1",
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
          "toolUseId": "tooluse_Hl72mR1Nkm6Qn8FZWMeIe1",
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
  "number": 21,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 187557,
    "output_tokens": 1805,
    "total_tokens": 189362,
    "provider_total_tokens": 189362,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 185491,
    "cache_write_input_tokens": 2065
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.039264115999686
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحد أقل من 25. عند 13 نجح. دعني أجرب 22:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        304,
                        455
                      ],
                      "text": "الأردن | 12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        571,
                        455
                      ],
                      "text": "1 | SCRAP-081-A | مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        304,
                        484
                      ],
                      "text": "الأردن | 9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        571,
                        484
                      ],
                      "text": "1 | SCRAP-081-B | مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        246
                      ],
                      "text": "نويبع | بحري | INV0081 | 30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        296
                      ],
                      "text": "51000 دولار | BL008103 | C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        519
                      ],
                      "text": "منى عادل | مديرة | 08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-final-pdf-v3",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ns1EGje0qygG4bm7Yv8GUW",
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
        "inputTokens": 2065,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 185491,
    "cacheReadInputTokens": 185491,
    "cacheWriteInputTokenCount": 2065,
    "cacheWriteInputTokens": 2065,
    "inputTokens": 1,
    "outputTokens": 1805,
    "serverToolUsage": {},
    "totalTokens": 189362
  },
  "metrics": {
    "latencyMs": 9507
  }
}
```

### Model text, verbatim

الحد أقل من 25. عند 13 نجح. دعني أجرب 22:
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
        "text": "الحد أقل من 25. عند 13 نجح. دعني أجرب 22:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      304,
                      455
                    ],
                    "text": "الأردن | 12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      571,
                      455
                    ],
                    "text": "1 | SCRAP-081-A | مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      304,
                      484
                    ],
                    "text": "الأردن | 9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      571,
                      484
                    ],
                    "text": "1 | SCRAP-081-B | مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      246
                    ],
                    "text": "نويبع | بحري | INV0081 | 30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      296
                    ],
                    "text": "51000 دولار | BL008103 | C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      519
                    ],
                    "text": "منى عادل | مديرة | 08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-final-pdf-v3",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ns1EGje0qygG4bm7Yv8GUW",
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
          "toolUseId": "tooluse_ns1EGje0qygG4bm7Yv8GUW",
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 189459,
    "output_tokens": 1681,
    "total_tokens": 191140,
    "provider_total_tokens": 191140,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 187556,
    "cache_write_input_tokens": 1902
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.987868511999295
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
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "شركة الأفق | العاشر من رمضان"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        515,
                        234,
                        571,
                        249
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        251,
                        400,
                        266
                      ],
                      "text": "import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "شركة الساحل | عمان"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        292,
                        571,
                        308
                      ],
                      "text": "00962790001111"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        310,
                        400,
                        325
                      ],
                      "text": "export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "مصنع الساحل | الزرقاء"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        515,
                        352,
                        571,
                        367
                      ],
                      "text": "00962790002222"
                    },
                    {
                      "align": "right",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        369,
                        400,
                        384
                      ],
                      "text": "factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        304,
                        455
                      ],
                      "text": "الأردن | 12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        306,
                        427,
                        571,
                        455
                      ],
                      "text": "1 | SCRAP-081-A | مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        304,
                        484
                      ],
                      "text": "الأردن | 9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        306,
                        456,
                        571,
                        484
                      ],
                      "text": "1 | SCRAP-081-B | مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ خيالي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        296
                      ],
                      "text": "العقبة | نويبع | بحري | INV0081 | 30/10/2026 | 51000د | BL008103 | C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        519
                      ],
                      "text": "منى عادل | مديرة | 08/11/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ خيالي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-final-pdf-v4",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LtPRfaL5K77X3QtBu5StKz",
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
        "inputTokens": 1902,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 187556,
    "cacheReadInputTokens": 187556,
    "cacheWriteInputTokenCount": 1902,
    "cacheWriteInputTokens": 1902,
    "inputTokens": 1,
    "outputTokens": 1681,
    "serverToolUsage": {},
    "totalTokens": 191140
  },
  "metrics": {
    "latencyMs": 7136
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
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "شركة الأفق | العاشر من رمضان"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      515,
                      234,
                      571,
                      249
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      251,
                      400,
                      266
                    ],
                    "text": "import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "شركة الساحل | عمان"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      292,
                      571,
                      308
                    ],
                    "text": "00962790001111"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      310,
                      400,
                      325
                    ],
                    "text": "export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "مصنع الساحل | الزرقاء"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      515,
                      352,
                      571,
                      367
                    ],
                    "text": "00962790002222"
                  },
                  {
                    "align": "right",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      369,
                      400,
                      384
                    ],
                    "text": "factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      304,
                      455
                    ],
                    "text": "الأردن | 12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      306,
                      427,
                      571,
                      455
                    ],
                    "text": "1 | SCRAP-081-A | مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      304,
                      484
                    ],
                    "text": "الأردن | 9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      306,
                      456,
                      571,
                      484
                    ],
                    "text": "1 | SCRAP-081-B | مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ خيالي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      296
                    ],
                    "text": "العقبة | نويبع | بحري | INV0081 | 30/10/2026 | 51000د | BL008103 | C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      519
                    ],
                    "text": "منى عادل | مديرة | 08/11/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ خيالي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-final-pdf-v4",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LtPRfaL5K77X3QtBu5StKz",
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
          "toolUseId": "tooluse_LtPRfaL5K77X3QtBu5StKz",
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
  "number": 23,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 191237,
    "output_tokens": 1217,
    "total_tokens": 192454,
    "provider_total_tokens": 192454,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 189458,
    "cache_write_input_tokens": 1778
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.5570104060007
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة إذاً ليست في عدد الـ overlays بل في شيء آخر. عند التجربة الناجحة كان الـ PDF يحتوي على الصفحة 2 فقط. دعني أجرب بالصفحتين معاً بـ 20 overlay بسيط:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        350,
                        249
                      ],
                      "text": "p1-test-1"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        350,
                        308
                      ],
                      "text": "p1-test-2"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        350,
                        367
                      ],
                      "text": "p1-test-3"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "p1-test-4"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        304,
                        455
                      ],
                      "text": "p1-test-5"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "p1-test-6"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        304,
                        484
                      ],
                      "text": "p1-test-7"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "p1-test-8"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "p2-test-1"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "p2-test-2"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        213
                      ],
                      "text": "p2-test-3"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        214,
                        463,
                        230
                      ],
                      "text": "p2-test-4"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        246
                      ],
                      "text": "p2-test-5"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        263
                      ],
                      "text": "p2-test-6"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        280
                      ],
                      "text": "p2-test-7"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        296
                      ],
                      "text": "p2-test-8"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        465
                      ],
                      "text": "p2-test-9"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        212,
                        483
                      ],
                      "text": "p2-test-10"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        519
                      ],
                      "text": "p2-test-11"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        212,
                        538
                      ],
                      "text": "p2-test-12"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-both-pages-20",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_gjNpeJDzPMWzyQgvlcCTrd",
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
        "inputTokens": 1778,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 189458,
    "cacheReadInputTokens": 189458,
    "cacheWriteInputTokenCount": 1778,
    "cacheWriteInputTokens": 1778,
    "inputTokens": 1,
    "outputTokens": 1217,
    "serverToolUsage": {},
    "totalTokens": 192454
  },
  "metrics": {
    "latencyMs": 6707
  }
}
```

### Model text, verbatim

المشكلة إذاً ليست في عدد الـ overlays بل في شيء آخر. عند التجربة الناجحة كان الـ PDF يحتوي على الصفحة 2 فقط. دعني أجرب بالصفحتين معاً بـ 20 overlay بسيط:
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
        "text": "المشكلة إذاً ليست في عدد الـ overlays بل في شيء آخر. عند التجربة الناجحة كان الـ PDF يحتوي على الصفحة 2 فقط. دعني أجرب بالصفحتين معاً بـ 20 overlay بسيط:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      350,
                      249
                    ],
                    "text": "p1-test-1"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      350,
                      308
                    ],
                    "text": "p1-test-2"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      350,
                      367
                    ],
                    "text": "p1-test-3"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "p1-test-4"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      304,
                      455
                    ],
                    "text": "p1-test-5"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "p1-test-6"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      304,
                      484
                    ],
                    "text": "p1-test-7"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "p1-test-8"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "p2-test-1"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "p2-test-2"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      213
                    ],
                    "text": "p2-test-3"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      214,
                      463,
                      230
                    ],
                    "text": "p2-test-4"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      246
                    ],
                    "text": "p2-test-5"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      263
                    ],
                    "text": "p2-test-6"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      280
                    ],
                    "text": "p2-test-7"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      296
                    ],
                    "text": "p2-test-8"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      465
                    ],
                    "text": "p2-test-9"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      212,
                      483
                    ],
                    "text": "p2-test-10"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      519
                    ],
                    "text": "p2-test-11"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      212,
                      538
                    ],
                    "text": "p2-test-12"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-both-pages-20",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_gjNpeJDzPMWzyQgvlcCTrd",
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
          "toolUseId": "tooluse_gjNpeJDzPMWzyQgvlcCTrd",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/inspection_request.pdf",
                    "sha256": "02e056edd0e84130a855a339820b277215f2cb3084fa6d1dfd7da3991e7dc745",
                    "bytes": 2421732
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
  "number": 24,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 192558,
    "output_tokens": 10830,
    "total_tokens": 203388,
    "provider_total_tokens": 203388,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 191236,
    "cache_write_input_tokens": 1321
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 80.1628817740002
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "20 overlay على الصفحتين معاً ينجح. الحد إذاً يتعلق بحجم الـ PDF الناتج — الـ PDF الأصلي كبير (حوالي 1MB) وإضافة كثير من الـ overlays تتجاوز حد الـ 20MB. سأبني الحزمة الكاملة الآن بـ 20 overlay مدمجة بذكاء مع review.md:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "EG-SCRAP-INSPECTION-FORM",
                  "name": "inspection_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        234,
                        515,
                        249
                      ],
                      "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان — المنطقة الصناعية | 01000001111 | import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        515,
                        325
                      ],
                      "text": "شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        352,
                        515,
                        384
                      ],
                      "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        128,
                        455
                      ],
                      "text": "خردة نحاس"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        427,
                        208,
                        455
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        305,
                        427,
                        571,
                        455
                      ],
                      "text": "1 | SCRAP-081-A | مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        128,
                        484
                      ],
                      "text": "خردة ألمنيوم"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        130,
                        456,
                        208,
                        484
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        210,
                        456,
                        304,
                        484
                      ],
                      "text": "9 طن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        305,
                        456,
                        571,
                        484
                      ],
                      "text": "1 | SCRAP-081-B | مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        44,
                        700,
                        570,
                        714
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        180
                      ],
                      "text": "العقبة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        197
                      ],
                      "text": "نويبع"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        246
                      ],
                      "text": "بحري | INV0081 | 30/10/2026"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        296
                      ],
                      "text": "51000 دولار أمريكي | BL008103 | C008109"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        212,
                        483
                      ],
                      "text": "منى عادل منصور | مديرة الاستيراد"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        212,
                        538
                      ],
                      "text": "08/11/2026 | 01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        718,
                        570,
                        732
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "training-corrected-full-v1",
              "texts": [
                {
                  "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## مسودة تدريبية | بيانات خيالية — مراجعة 2 (بعد تصحيح الكمية وقيمة الفاتورة)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات.\n\n**تصحيحات صادرة من المستخدم:**\n- كمية خردة الألمنيوم: **9 طن** (كانت 8 طن)\n- قيمة الفاتورة: **51000 دولار أمريكي** (كانت 48000)\n- جميع البيانات الأخرى ثابتة بلا تعديل.\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\n\nالنموذج يتضمن ثلاثة أطراف ([المستورد | المصدر | المنتج]) ولكل منها: اسم، عنوان، تليفون، بريد [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الطرف | الاسم | العنوان | تليفون | بريد |\n|---|---|---|---|---|\n| المستورد | شركة الأفق لإعادة التدوير | العاشر من رمضان | 01000001111 | import@ofok.example |\n| المصدر | شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example |\n| المنتج | مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | حاويات | المرجع | ملاحظات |\n|---|---|---|---|---|---|---|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | **9 طن** ✓ | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 فارغة — لا بيانات إضافية.\n\n### ج. بيانات الشحنة — الصفحة 2 [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | حالة التصحيح |\n|---|---|---|\n| ميناء الشحن | العقبة | ثابت |\n| ميناء الوصول | نويبع | ثابت |\n| أسلوب الشحن | بحري | ثابت |\n| رقم الفاتورة | INV0081 | ثابت |\n| تاريخ الفاتورة | 30/10/2026 | ثابت |\n| قيمة الفاتورة | **51000 دولار أمريكي** ✓ | مُصحَّح |\n| رقم بوليصة الشحن | BL008103 | ثابت |\n| رقم الشهادة الجمركية | C008109 | ثابت |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|---|---|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج قائمة مرفقات: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مرفقات. الحالة تنص: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|---|---|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| تواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]؛ صفحتا النموذج 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستند فعلي — لم تُنشأ فاتورة أو شهادة.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة.\n- سياسة السرية منقولة من النموذج دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n- التصحيحان (كمية الألمنيوم وقيمة الفاتورة) صادران من المستخدم ولم يُؤكَّدا بمستند مصدري مستقل.\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_7JFEbMrm8HnWnD8TLEu5LH",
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
        "inputTokens": 1321,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 191236,
    "cacheReadInputTokens": 191236,
    "cacheWriteInputTokenCount": 1321,
    "cacheWriteInputTokens": 1321,
    "inputTokens": 1,
    "outputTokens": 10830,
    "serverToolUsage": {},
    "totalTokens": 203388
  },
  "metrics": {
    "latencyMs": 79223
  }
}
```

### Model text, verbatim

20 overlay على الصفحتين معاً ينجح. الحد إذاً يتعلق بحجم الـ PDF الناتج — الـ PDF الأصلي كبير (حوالي 1MB) وإضافة كثير من الـ overlays تتجاوز حد الـ 20MB. سأبني الحزمة الكاملة الآن بـ 20 overlay مدمجة بذكاء مع review.md:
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
        "text": "20 overlay على الصفحتين معاً ينجح. الحد إذاً يتعلق بحجم الـ PDF الناتج — الـ PDF الأصلي كبير (حوالي 1MB) وإضافة كثير من الـ overlays تتجاوز حد الـ 20MB. سأبني الحزمة الكاملة الآن بـ 20 overlay مدمجة بذكاء مع review.md:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "EG-SCRAP-INSPECTION-FORM",
                "name": "inspection_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      234,
                      515,
                      249
                    ],
                    "text": "شركة الأفق لإعادة التدوير | العاشر من رمضان — المنطقة الصناعية | 01000001111 | import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      515,
                      325
                    ],
                    "text": "شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      352,
                      515,
                      384
                    ],
                    "text": "مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      128,
                      455
                    ],
                    "text": "خردة نحاس"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      427,
                      208,
                      455
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      305,
                      427,
                      571,
                      455
                    ],
                    "text": "1 | SCRAP-081-A | مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      128,
                      484
                    ],
                    "text": "خردة ألمنيوم"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      130,
                      456,
                      208,
                      484
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      210,
                      456,
                      304,
                      484
                    ],
                    "text": "9 طن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      305,
                      456,
                      571,
                      484
                    ],
                    "text": "1 | SCRAP-081-B | مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      44,
                      700,
                      570,
                      714
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      180
                    ],
                    "text": "العقبة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      197
                    ],
                    "text": "نويبع"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      246
                    ],
                    "text": "بحري | INV0081 | 30/10/2026"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      296
                    ],
                    "text": "51000 دولار أمريكي | BL008103 | C008109"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      212,
                      483
                    ],
                    "text": "منى عادل منصور | مديرة الاستيراد"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      212,
                      538
                    ],
                    "text": "08/11/2026 | 01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      718,
                      570,
                      732
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تُستخدم في أي إجراء رسمي"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "training-corrected-full-v1",
            "texts": [
              {
                "content": "# مراجعة مسودة طلب الفحص — F07-01-01/02\n## مسودة تدريبية | بيانات خيالية — مراجعة 2 (بعد تصحيح الكمية وقيمة الفاتورة)\n\n---\n\n## 1. مصدر البيانات والنموذج\n\nالنموذج الرسمي: «طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02» [EG-SCRAP-INSPECTION-FORM#p1:L1-L4]، الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]، صادر عن الهيئة العامة للرقابة على الصادرات والواردات.\n\n**تصحيحات صادرة من المستخدم:**\n- كمية خردة الألمنيوم: **9 طن** (كانت 8 طن)\n- قيمة الفاتورة: **51000 دولار أمريكي** (كانت 48000)\n- جميع البيانات الأخرى ثابتة بلا تعديل.\n\n---\n\n## 2. اكتمال البيانات المنقولة\n\n### أ. الأطراف — الصفحة 1\n\nالنموذج يتضمن ثلاثة أطراف ([المستورد | المصدر | المنتج]) ولكل منها: اسم، عنوان، تليفون، بريد [EG-SCRAP-INSPECTION-FORM#p1:L5-L24]\n\n| الطرف | الاسم | العنوان | تليفون | بريد |\n|---|---|---|---|---|\n| المستورد | شركة الأفق لإعادة التدوير | العاشر من رمضان | 01000001111 | import@ofok.example |\n| المصدر | شركة الساحل للمعادن | عمان - شارع الصناعة | 00962790001111 | export@sahel.example |\n| المنتج | مصنع الساحل | الزرقاء - المنطقة الصناعية | 00962790002222 | factory@sahel.example |\n\n### ب. جدول العينات — الصفحة 1\n\nأعمدة النموذج: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات [EG-SCRAP-INSPECTION-FORM#p1:L25-L26]\n\n| # | الصنف | المنشأ | الكمية | حاويات | المرجع | ملاحظات |\n|---|---|---|---|---|---|---|\n| 1 | خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| 2 | خردة ألمنيوم | الأردن | **9 طن** ✓ | 1 | SCRAP-081-B | مفروزة |\n\nالصفوف 3–9 فارغة — لا بيانات إضافية.\n\n### ج. بيانات الشحنة — الصفحة 2 [EG-SCRAP-INSPECTION-FORM#p2:L29-L42]\n\n| الحقل | القيمة | حالة التصحيح |\n|---|---|---|\n| ميناء الشحن | العقبة | ثابت |\n| ميناء الوصول | نويبع | ثابت |\n| أسلوب الشحن | بحري | ثابت |\n| رقم الفاتورة | INV0081 | ثابت |\n| تاريخ الفاتورة | 30/10/2026 | ثابت |\n| قيمة الفاتورة | **51000 دولار أمريكي** ✓ | مُصحَّح |\n| رقم بوليصة الشحن | BL008103 | ثابت |\n| رقم الشهادة الجمركية | C008109 | ثابت |\n\n### د. مقدم الطلب — الصفحة 2\n\n| الحقل | القيمة |\n|---|---|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التاريخ | 08/11/2026 |\n| التليفون | 01000001111 |\n| التوقيع | متروك — مسودة غير موقعة |\n\n---\n\n## 3. المرفقات\n\nيذكر النموذج قائمة مرفقات: الفاتورة، البوليصة، بيان العبوة، التفويض، شهادات التبخير، أخرى [EG-SCRAP-INSPECTION-FORM#p2:L29-L40].\n\n**الموقف:** لم تُعلَّم أي مرفقات. الحالة تنص: «لا توجد مستندات إثبات مرفقة». لم تُنشأ أي فاتورة أو بوليصة أو شهادة.\n\n---\n\n## 4. الأجزاء المتروكة\n\n| الجزء | سبب الترك |\n|---|---|\n| توقيع مقدم الطلب | مسودة غير موقعة |\n| خانات المدير التنفيذي والمدير الفني [EG-SCRAP-INSPECTION-FORM#p2:L43-L58] | تختص بموظفي الهيئة الداخليين |\n| قسم تحصيل الرسوم [EG-SCRAP-INSPECTION-FORM#p2:L44-L55] | إجراء مالي داخلي |\n| تواقيع المديرين الختامية [EG-SCRAP-INSPECTION-FORM#p2:L56-L65] | تختص بالجهة الداخلية |\n\n---\n\n## 5. حدود الأدلة\n\n- جميع البيانات خيالية لا تمثل شركات أو أفراداً حقيقيين.\n- الإصدار الثالث 26/11/2024 [EG-SCRAP-INSPECTION-FORM#p1:L10-L16]؛ صفحتا النموذج 1/2 [EG-SCRAP-INSPECTION-FORM#p1:L19-L19] و2/2 [EG-SCRAP-INSPECTION-FORM#p2:L17-L17].\n- البيانات الجمركية مأخوذة حصراً من الحالة التدريبية وغير مدعومة بمستند فعلي — لم تُنشأ فاتورة أو شهادة.\n- لا يوجد رقم طلب رسمي صادر عن الهيئة.\n- سياسة السرية منقولة من النموذج دون تعديل [EG-SCRAP-INSPECTION-FORM#p2:L30-L35].\n- التصحيحان (كمية الألمنيوم وقيمة الفاتورة) صادران من المستخدم ولم يُؤكَّدا بمستند مصدري مستقل.\n\n---\n\n## 6. تنبيه\n\n> **هذه المسودة تدريبية بالكامل. البيانات خيالية ولا تمثل جهات أو معاملات حقيقية. لا يجوز استخدامها في أي إجراء رسمي.**\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_7JFEbMrm8HnWnD8TLEu5LH",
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
          "toolUseId": "tooluse_7JFEbMrm8HnWnD8TLEu5LH",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 5,
                "directory": "bundle/revision-5",
                "files": [
                  {
                    "path": "bundle/revision-5/inspection_request.pdf",
                    "sha256": "e71d6e1e424b368586b478747aac46225de656d50a2788cd8e6ba749d991f940",
                    "bytes": 2357611
                  },
                  {
                    "path": "bundle/revision-5/review.md",
                    "sha256": "1291ad9c7bad7cb0268a445a86cafff44327b729e0c089370c8fe3fdfa141fcc",
                    "bytes": 5315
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
  "number": 25,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 203548,
    "output_tokens": 131,
    "total_tokens": 203679,
    "provider_total_tokens": 203679,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 192557,
    "cache_write_input_tokens": 10990
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0027036829997087
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح في المراجعة 5. الآن أفحص الصفحتين المحفوظتين:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-5/inspection_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_vUxhTXfrXrDT78OluxcYkY",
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
        "inputTokens": 10990,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 192557,
    "cacheReadInputTokens": 192557,
    "cacheWriteInputTokenCount": 10990,
    "cacheWriteInputTokens": 10990,
    "inputTokens": 1,
    "outputTokens": 131,
    "serverToolUsage": {},
    "totalTokens": 203679
  },
  "metrics": {
    "latencyMs": 2222
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح في المراجعة 5. الآن أفحص الصفحتين المحفوظتين:
## API call 26

[Full submitted request](api_calls/026.request.json) · No provider response retained.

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
        "text": "تم الحفظ بنجاح في المراجعة 5. الآن أفحص الصفحتين المحفوظتين:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-5/inspection_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_vUxhTXfrXrDT78OluxcYkY",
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
          "toolUseId": "tooluse_vUxhTXfrXrDT78OluxcYkY",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \"رقم االصـدار \", \"rect\": [501.82000732421875, 46.050357818603516, 566.9028930664062, 61.59263610839844]}, {\"text\": \"تاريخ االصدار \", \"rect\": [497.1400146484375, 62.130374908447266, 566.771728515625, 77.67265319824219]}, {\"text\": \"تاريخ التعديل \", \"rect\": [503.9800109863281, 78.2303466796875, 566.7462158203125, 93.77262878417969]}, {\"text\": \"رقم الصفحة \", \"rect\": [507.82000732421875, 94.43035888671875, 566.8784790039062, 109.97264099121094]}, {\"text\": \":\", \"rect\": [483.3399963378906, 46.050357818603516, 487.24310302734375, 61.59263610839844]}, {\"text\": \":\", \"rect\": [483.3399963378906, 62.130374908447266, 487.24310302734375, 77.67265319824219]}, {\"text\": \":\", \"rect\": [483.3399963378906, 78.2303466796875, 487.24310302734375, 93.77262878417969]}, {\"text\": \":\", \"rect\": [483.3399963378906, 94.43035888671875, 487.24310302734375, 109.97264099121094]}, {\"text\": \" \", \"rect\": [477.1000061035156, 96.94880676269531, 480.16912841796875, 109.2583999633789]}, {\"text\": \"ا\", \"rect\": [468.70001220703125, 46.050357818603516, 471.6062927246094, 61.59263610839844]}, {\"text\": \"لثالث \", \"rect\": [439.7799987792969, 46.050357818603516, 468.7099609375, 61.59263610839844]}, {\"text\": \"26\", \"rect\": [456.82000732421875, 62.130374908447266, 471.64508056640625, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [452.9800109863281, 62.130374908447266, 456.88311767578125, 77.67265319824219]}, {\"text\": \"11\", \"rect\": [438.2200012207031, 62.130374908447266, 453.0450744628906, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [434.260009765625, 62.130374908447266, 438.1631164550781, 77.67265319824219]}, {\"text\": \"2024\", \"rect\": [404.8299865722656, 62.130374908447266, 434.2718811035156, 77.67265319824219]}, {\"text\": \" \", \"rect\": [398.3500061035156, 62.130374908447266, 401.8600158691406, 77.67265319824219]}, {\"text\": \" \", \"rect\": [465.1000061035156, 78.2303466796875, 468.6100158691406, 93.77262878417969]}, {\"text\": \"1/2\", \"rect\": [452.9800109863281, 94.43035888671875, 471.5250549316406, 109.97264099121094]}, {\"text\": \" \", \"rect\": [445.8999938964844, 94.43035888671875, 449.4100036621094, 109.97264099121094]}, {\"text\": \"الهيئة العامة للرقابة على الصادرات والواردات \", \"rect\": [164.66000366210938, 54.090335845947266, 371.8600158691406, 69.63261413574219]}, {\"text\": \"اإل دارة المركزية\", \"rect\": [302.4700012207031, 70.19036865234375, 377.6162414550781, 85.73265075683594]}, {\"text\": \"لشئون مكتب رئيس مجلس اإلدارة \", \"rect\": [155.4199981689453, 70.19036865234375, 381.1000061035156, 85.73265075683594]}, {\"text\": \"وحدة فحص المنتجات \", \"rect\": [219.2899932861328, 86.2703857421875, 317.260009765625, 101.81266784667969]}, {\"text\": \" \", \"rect\": [124.33999633789062, 120.22877502441406, 127.40911865234375, 132.5383758544922]}, {\"text\": \"F 07-01-01/02 طلب شهادة فحص \", \"rect\": [217.61000061035156, 111.09617614746094, 530.9345092773438, 137.56625366210938]}, {\"text\": \" \", \"rect\": [315.42999267578125, 111.09617614746094, 319.86688232421875, 128.89157104492188]}, {\"text\": \" لصنف\", \"rect\": [313.1499938964844, 129.4562225341797, 350.1133728027344, 147.25161743164062]}, {\"text\": \"خردة ومخلفات المنتجات \", \"rect\": [183.0500030517578, 129.4562225341797, 312.9917907714844, 147.25161743164062]}, {\"text\": \" \", \"rect\": [350.1099853515625, 129.4562225341797, 354.546875, 147.25161743164062]}, {\"text\": \"السيد ا\", \"rect\": [532.6599731445312, 148.75961303710938, 566.8143310546875, 166.42733764648438]}, {\"text\": \"لمهندس  /المدير التنفيذي لوحدة فحص المنتجات \", \"rect\": [275.92999267578125, 148.75961303710938, 532.6353759765625, 166.42733764648438]}, {\"text\": \" \", \"rect\": [565.2000122070312, 166.50497436523438, 566.0339965820312, 169.8499755859375]}, {\"text\": \"،،، تحية طيبة وبعد \", \"rect\": [248.69000244140625, 170.59963989257812, 354.9018249511719, 188.26736450195312]}, {\"text\": \" \", \"rect\": [565.2000122070312, 188.34500122070312, 566.0339965820312, 191.69000244140625]}, {\"text\": \" برجاء التكرم بالموافقة على\", \"rect\": [440.8599853515625, 192.2303466796875, 566.7848510742188, 207.7726287841797]}, {\"text\": \"إصدار شهادة فحص ل\", \"rect\": [345.19000244140625, 192.2303466796875, 440.8780822753906, 207.7726287841797]}, {\"text\": \"شحنة \", \"rect\": [316.1499938964844, 192.2303466796875, 345.18280029296875, 207.7726287841797]}, {\"text\": \"،بياناتها كما يلي \", \"rect\": [240.52999877929688, 192.2303466796875, 316.0633544921875, 207.7726287841797]}, {\"text\": \" إ مع\", \"rect\": [221.57000732421875, 192.2303466796875, 240.49136352539062, 207.7726287841797]}, {\"text\": \"ستعدادى التام لسداد أى رسوم:\", \"rect\": [83.06400299072266, 192.03378295898438, 221.50303649902344, 207.7726287841797]}, {\"text\": \" \", \"rect\": [75.14399719238281, 192.03378295898438, 79.047119140625, 207.68838500976562]}, {\"text\": \" \", \"rect\": [562.4400024414062, 207.90379333496094, 564.6751098632812, 216.86839294433594]}, {\"text\": \"المستورد \", \"rect\": [517.2999877929688, 217.35379028320312, 566.876708984375, 233.00839233398438]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 233.94381713867188, 566.9407958984375, 249.59841918945312]}, {\"text\": \" العنوان \", \"rect\": [304.75, 233.94381713867188, 504.6430969238281, 249.59841918945312]}, {\"text\": \" \", \"rect\": [200.69000244140625, 233.94381713867188, 204.59312438964844, 249.59841918945312]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 250.62380981445312, 566.9307250976562, 266.2784118652344]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 250.62380981445312, 504.6430969238281, 266.2784118652344]}, {\"text\": \" \", \"rect\": [200.69000244140625, 250.62380981445312, 204.59312438964844, 266.2784118652344]}, {\"text\": \" \", \"rect\": [562.4400024414062, 266.9737854003906, 564.6751098632812, 275.9383850097656]}, {\"text\": \"المصدر \", \"rect\": [525.0999755859375, 276.4237976074219, 566.8985595703125, 292.0783996582031]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 292.9837951660156, 566.9407958984375, 308.6383972167969]}, {\"text\": \" العنوان \", \"rect\": [304.75, 292.9837951660156, 504.6430969238281, 308.6383972167969]}, {\"text\": \" \", \"rect\": [200.69000244140625, 292.9837951660156, 204.59312438964844, 308.6383972167969]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 309.5437927246094, 566.9307250976562, 325.1983947753906]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 309.5437927246094, 504.6430969238281, 325.1983947753906]}, {\"text\": \" \", \"rect\": [200.69000244140625, 309.5437927246094, 204.59312438964844, 325.1983947753906]}, {\"text\": \" \", \"rect\": [562.4400024414062, 326.0137939453125, 564.6751098632812, 334.9783935546875]}, {\"text\": \"المنتج \", \"rect\": [531.3400268554688, 335.3437805175781, 566.8908081054688, 350.9983825683594]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 352.0238037109375, 566.9407958984375, 367.67840576171875]}, {\"text\": \" العنوان \", \"rect\": [304.75, 352.0238037109375, 504.6430969238281, 367.67840576171875]}, {\"text\": \" \", \"rect\": [200.69000244140625, 352.0238037109375, 204.59312438964844, 367.67840576171875]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 368.58380126953125, 566.9307250976562, 384.2384033203125]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 368.58380126953125, 504.6430969238281, 384.2384033203125]}, {\"text\": \" \", \"rect\": [200.69000244140625, 368.58380126953125, 204.59312438964844, 384.2384033203125]}, {\"text\": \" \", \"rect\": [562.4400024414062, 384.93377685546875, 564.6751098632812, 393.89837646484375]}, {\"text\": \" بيان ووصف\", \"rect\": [506.5, 394.4037780761719, 566.791748046875, 410.0583801269531]}, {\"text\": \"العينات:\", \"rect\": [470.6199951171875, 394.4037780761719, 506.573486328125, 410.0583801269531]}, {\"text\": \" \", \"rect\": [464.6199951171875, 397.1187744140625, 467.6891174316406, 409.4283752441406]}, {\"text\": \"الصنف المنشأ الكمية عدد الحاويات المرجع مالحظات \", \"rect\": [64.10399627685547, 411.1603698730469, 546.989990234375, 426.7026672363281]}, {\"text\": \" \", \"rect\": [527.6199951171875, 433.7637939453125, 531.5231323242188, 449.41839599609375]}, {\"text\": \" \", \"rect\": [438.5799865722656, 433.7637939453125, 442.48309326171875, 449.41839599609375]}, {\"text\": \" \", \"rect\": [349.510009765625, 433.7637939453125, 353.4131164550781, 449.41839599609375]}, {\"text\": \" \", \"rect\": [256.6099853515625, 433.7637939453125, 260.5130920410156, 449.41839599609375]}, {\"text\": \" \", \"rect\": [163.23379516601562, 454.9268798828125, 178.88839721679688, 458.8299865722656]}, {\"text\": \" \", \"rect\": [84.26399993896484, 433.7637939453125, 88.16712188720703, 449.41839599609375]}, {\"text\": \" \", \"rect\": [527.6199951171875, 462.56378173828125, 531.5231323242188, 478.2183837890625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 462.56378173828125, 442.48309326171875, 478.2183837890625]}, {\"text\": \" \", \"rect\": [349.510009765625, 462.56378173828125, 353.4131164550781, 478.2183837890625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 462.56378173828125, 260.5130920410156, 478.2183837890625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 462.56378173828125, 88.16712188720703, 478.2183837890625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 491.4837951660156, 531.5231323242188, 507.1383972167969]}, {\"text\": \" \", \"rect\": [438.5799865722656, 491.4837951660156, 442.48309326171875, 507.1383972167969]}, {\"text\": \" \", \"rect\": [349.510009765625, 491.4837951660156, 353.4131164550781, 507.1383972167969]}, {\"text\": \" \", \"rect\": [256.6099853515625, 491.4837951660156, 260.5130920410156, 507.1383972167969]}, {\"text\": \" \", \"rect\": [84.26399993896484, 491.4837951660156, 88.16712188720703, 507.1383972167969]}, {\"text\": \" \", \"rect\": [527.6199951171875, 520.2838134765625, 531.5231323242188, 535.9384155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 520.2838134765625, 442.48309326171875, 535.9384155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 520.2838134765625, 353.4131164550781, 535.9384155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 520.2838134765625, 260.5130920410156, 535.9384155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 520.2838134765625, 88.16712188720703, 535.9384155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 549.0838012695312, 531.5231323242188, 564.7384033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 549.0838012695312, 442.48309326171875, 564.7384033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 549.0838012695312, 353.4131164550781, 564.7384033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 549.0838012695312, 260.5130920410156, 564.7384033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 549.0838012695312, 88.16712188720703, 564.7384033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 578.0338134765625, 531.5231323242188, 593.6884155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 578.0338134765625, 442.48309326171875, 593.6884155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 578.0338134765625, 353.4131164550781, 593.6884155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 578.0338134765625, 260.5130920410156, 593.6884155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 578.0338134765625, 88.16712188720703, 593.6884155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 606.8338012695312, 531.5231323242188, 622.4884033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 606.8338012695312, 442.48309326171875, 622.4884033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 606.8338012695312, 353.4131164550781, 622.4884033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 606.8338012695312, 260.5130920410156, 622.4884033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 606.8338012695312, 88.16712188720703, 622.4884033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 635.7538452148438, 531.5231323242188, 651.408447265625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 635.7538452148438, 442.48309326171875, 651.408447265625]}, {\"text\": \" \", \"rect\": [349.510009765625, 635.7538452148438, 353.4131164550781, 651.408447265625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 635.7538452148438, 260.5130920410156, 651.408447265625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 635.7538452148438, 88.16712188720703, 651.408447265625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 664.5538330078125, 531.5231323242188, 680.2084350585938]}, {\"text\": \" \", \"rect\": [438.5799865722656, 664.5538330078125, 442.48309326171875, 680.2084350585938]}, {\"text\": \" \", \"rect\": [349.510009765625, 664.5538330078125, 353.4131164550781, 680.2084350585938]}, {\"text\": \" \", \"rect\": [256.6099853515625, 664.5538330078125, 260.5130920410156, 680.2084350585938]}, {\"text\": \" \", \"rect\": [84.26399993896484, 664.5538330078125, 88.16712188720703, 680.2084350585938]}, {\"text\": \" \", \"rect\": [527.6199951171875, 693.349853515625, 531.5231323242188, 709.0044555664062]}, {\"text\": \" \", \"rect\": [438.5799865722656, 693.349853515625, 442.48309326171875, 709.0044555664062]}, {\"text\": \" \", \"rect\": [349.510009765625, 693.349853515625, 353.4131164550781, 709.0044555664062]}, {\"text\": \" \", \"rect\": [256.6099853515625, 693.349853515625, 260.5130920410156, 709.0044555664062]}, {\"text\": \" \", \"rect\": [84.26399993896484, 693.349853515625, 88.16712188720703, 709.0044555664062]}, {\"text\": \" \", \"rect\": [560.8800048828125, 716.1047973632812, 563.9490966796875, 728.4144287109375]}, {\"text\": \"ﺷﺮﻛﺔ اﻷﻓﻖ ﻹﻋﺎدة اﻟﺘﺪوﻳﺮ | اﻟﻌﺎﺷﺮ ﻣﻦ رﻣﻀﺎن — اﻟﻤﻨﻄﻘﺔ اﻟﺼﻨﺎﻋﻴﺔ | 01000001111\", \"rect\": [151.46142578125, 234.7480010986328, 475.5281066894531, 245.2150115966797]}, {\"text\": \" | \", \"rect\": [142.6875762939453, 234.7480010986328, 151.45358276367188, 245.2150115966797]}, {\"text\": \"import@ofok.example\", \"rect\": [43.0, 234.7480010986328, 142.62100219726562, 245.2150115966797]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﺴﺎﺣﻞ ﻟﻠﻤﻌﺎدن | ﻋﻤﺎن - ﺷﺎرع اﻟﺼﻨﺎﻋﺔ | 00962790001111\", \"rect\": [155.45166015625, 292.7480163574219, 417.9289855957031, 303.2149963378906]}, {\"text\": \" | \", \"rect\": [146.6778106689453, 292.7480163574219, 155.44381713867188, 303.2149963378906]}, {\"text\": \"export@sahel.example\", \"rect\": [43.0, 292.7480163574219, 146.5900115966797, 303.2149963378906]}, {\"text\": \"ﻣﺼﻨﻊ اﻟﺴﺎﺣﻞ | اﻟﺰرﻗﺎء - اﻟﻤﻨﻄﻘﺔ اﻟﺼﻨﺎﻋﻴﺔ | 00962790002222\", \"rect\": [157.99169921875, 352.7480163574219, 406.04400634765625, 363.2149963378906]}, {\"text\": \" | \", \"rect\": [149.2178497314453, 352.7480163574219, 157.98385620117188, 363.2149963378906]}, {\"text\": \"factory@sahel.example\", \"rect\": [43.0, 352.7480163574219, 149.1280059814453, 363.2149963378906]}, {\"text\": \"ﺧﺮدة ﻧﺤﺎس\", \"rect\": [42.96477127075195, 427.7480163574219, 87.15476989746094, 438.2149963378906]}, {\"text\": \"اﻷردن12\", \"rect\": [157.68284606933594, 427.7480163574219, 271.159423828125, 438.2149963378906]}, {\"text\": \" ﻃﻦ1\", \"rect\": [242.819580078125, 427.7480163574219, 486.9239501953125, 438.2149963378906]}, {\"text\": \" | \", \"rect\": [474.0369567871094, 427.7760009765625, 481.8289794921875, 437.08001708984375]}, {\"text\": \"SCRAP-081-A\", \"rect\": [421.51953125, 427.7760009765625, 474.0155029296875, 437.08001708984375]}, {\"text\": \" | ﻣﻔﺮوزة\", \"rect\": [389.0005798339844, 427.7760009765625, 421.5125732421875, 437.08001708984375]}, {\"text\": \"ﺧﺮدة أﻟﻤﻨﻴﻮم\", \"rect\": [42.92592239379883, 456.7480163574219, 91.21092224121094, 467.2149963378906]}, {\"text\": \"اﻷردن9\", \"rect\": [157.68284606933594, 456.7480163574219, 268.2984619140625, 467.2149963378906]}, {\"text\": \" ﻃﻦ1\", \"rect\": [245.6826171875, 456.7480163574219, 486.9317626953125, 467.2149963378906]}, {\"text\": \" | \", \"rect\": [474.0447692871094, 456.7760009765625, 481.8367919921875, 466.08001708984375]}, {\"text\": \"SCRAP-081-B\", \"rect\": [421.51171875, 456.7760009765625, 474.0237121582031, 466.08001708984375]}, {\"text\": \" | ﻣﻔﺮوزة\", \"rect\": [388.9927673339844, 456.7760009765625, 421.5047607421875, 466.08001708984375]}, {\"text\": \"⚠\", \"rect\": [405.527587890625, 700.7479858398438, 413.5915832519531, 711.2149658203125]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺗﺪرﻳﺒﻴﺔ ﺧﻴﺎﻟﻴﺔ — ﻻ ﺗُﺴﺘﺨﺪم ﻓﻲ أي إﺟﺮاء رﺳﻤﻲ\", \"rect\": [200.26980590820312, 700.7479858398438, 405.5185852050781, 711.8741455078125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 45.36004638671875, 140.3000030517578, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.36004638671875, 140.77999877929688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 45.36004638671875, 392.3500061035156, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.36004638671875, 392.83001708984375, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 45.36004638671875, 476.85400390625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [476.8599853515625, 45.36004638671875, 477.3399658203125, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [477.3399963378906, 45.36004638671875, 492.4599914550781, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.4599914550781, 45.36004638671875, 492.94000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.94000244140625, 45.36004638671875, 571.9240112304688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.83599853515625, 40.20000076293945, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.83599853515625, 140.77999877929688, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.83599853515625, 392.83001708984375, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.83599853515625, 572.4000244140625, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.300048828125, 40.20000076293945, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.300048828125, 140.77999877929688, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 110.300048828125, 392.3500061035156, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.300048828125, 392.83001708984375, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.300048828125, 572.4000244140625, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.77996826171875, 40.20000076293945, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 147.6199951171875, 140.3000030517578, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.77996826171875, 140.77999877929688, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 147.6199951171875, 140.77999877929688, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 147.6199951171875, 392.3500061035156, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.77996826171875, 392.83001708984375, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 147.6199951171875, 392.83001708984375, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 147.6199951171875, 571.9199829101562, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.77996826171875, 572.4000244140625, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [525.0999755859375, 231.5, 566.7639770507812, 232.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 233.17999267578125, 213.64999389648438, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.17999267578125, 214.1300048828125, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 233.17999267578125, 349.75, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.17999267578125, 350.22998046875, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 233.17999267578125, 513.6900024414062, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.17999267578125, 514.1800537109375, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 233.17999267578125, 571.9240112304688, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.666015625, 40.20000076293945, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.666015625, 214.1300048828125, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.666015625, 350.22998046875, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.666015625, 514.1800537109375, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.666015625, 572.4000244140625, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 249.8900146484375, 40.20000076293945, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 249.8900146484375, 213.64999389648438, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 249.8900146484375, 214.1300048828125, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 249.8900146484375, 349.75, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 249.8900146484375, 350.22998046875, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 249.8900146484375, 513.6900024414062, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 249.8900146484375, 514.1800537109375, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 249.8900146484375, 571.9240112304688, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 249.8900146484375, 572.4000244140625, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 250.3699951171875, 40.20000076293945, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 266.45001220703125, 213.64999389648438, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 250.3699951171875, 214.1300048828125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 266.45001220703125, 214.1300048828125, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 266.45001220703125, 349.75, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 250.3699951171875, 350.22998046875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 266.45001220703125, 350.22998046875, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 266.45001220703125, 513.6900024414062, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 250.3699951171875, 514.1800537109375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 266.45001220703125, 514.1800537109375, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 266.45001220703125, 571.9240112304688, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 250.3699951171875, 572.4000244140625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [532.9000244140625, 290.57000732421875, 566.7640380859375, 292.010009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 292.2500305175781, 213.64999389648438, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.2500305175781, 214.1300048828125, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 292.2500305175781, 349.75, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.2500305175781, 350.22998046875, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 292.2500305175781, 513.6900024414062, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.2500305175781, 514.1800537109375, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 292.2500305175781, 571.9240112304688, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.7300109863281, 40.20000076293945, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.7300109863281, 214.1300048828125, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.7300109863281, 350.22998046875, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.7300109863281, 514.1800537109375, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.7300109863281, 572.4000244140625, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 308.8100280761719, 40.20000076293945, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 308.8100280761719, 213.64999389648438, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 308.8100280761719, 214.1300048828125, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 308.8100280761719, 349.75, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 308.8100280761719, 350.22998046875, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 308.8100280761719, 513.6900024414062, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 308.8100280761719, 514.1800537109375, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 308.8100280761719, 571.9240112304688, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 308.8100280761719, 572.4000244140625, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 309.28997802734375, 40.20000076293945, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 325.489990234375, 213.64999389648438, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 309.28997802734375, 214.1300048828125, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 325.489990234375, 214.1300048828125, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 325.489990234375, 349.75, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 309.28997802734375, 350.22998046875, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 325.489990234375, 350.22998046875, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 325.489990234375, 513.6900024414062, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 309.28997802734375, 514.1800537109375, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 325.489990234375, 514.1800537109375, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 325.489990234375, 571.9240112304688, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 309.28997802734375, 572.4000244140625, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [539.1400146484375, 349.489990234375, 566.7640380859375, 350.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 351.28997802734375, 213.64999389648438, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.28997802734375, 214.1300048828125, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 351.28997802734375, 349.75, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.28997802734375, 350.22998046875, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 351.28997802734375, 513.6900024414062, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.28997802734375, 514.1800537109375, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 351.28997802734375, 571.9240112304688, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.77001953125, 40.20000076293945, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.77001953125, 214.1300048828125, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.77001953125, 350.22998046875, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.77001953125, 514.1800537109375, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.77001953125, 572.4000244140625, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 367.8499755859375, 40.20000076293945, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 367.8499755859375, 213.64999389648438, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 367.8499755859375, 214.1300048828125, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 367.8499755859375, 349.75, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 367.8499755859375, 350.22998046875, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 367.8499755859375, 513.6900024414062, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 367.8499755859375, 514.1800537109375, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 367.8499755859375, 571.9240112304688, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 367.8499755859375, 572.4000244140625, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 368.33001708984375, 40.20000076293945, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 384.4100036621094, 213.64999389648438, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 368.33001708984375, 214.1300048828125, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 384.4100036621094, 214.1300048828125, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 384.4100036621094, 349.75, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 368.33001708984375, 350.22998046875, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 384.4100036621094, 350.22998046875, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 384.4100036621094, 513.6900024414062, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 368.33001708984375, 514.1800537109375, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 384.4100036621094, 514.1800537109375, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 384.4100036621094, 571.9240112304688, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 368.33001708984375, 572.4000244140625, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [470.5, 408.54998779296875, 566.7639770507812, 409.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 410.22998046875, 128.4239959716797, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.22998046875, 128.90000915527344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 410.22998046875, 208.00399780273438, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.22998046875, 208.49000549316406, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 410.22998046875, 304.8740234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.22998046875, 305.3499755859375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 410.22998046875, 393.6700134277344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.22998046875, 394.1500244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 410.22998046875, 482.9739990234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.22998046875, 483.4599914550781, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 410.22998046875, 571.9240112304688, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.71002197265625, 40.20000076293945, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.71002197265625, 128.90000915527344, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.71002197265625, 208.49000549316406, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.71002197265625, 305.3499755859375, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.71002197265625, 394.1500244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.71002197265625, 483.4599914550781, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.71002197265625, 572.4000244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 426.78997802734375, 40.20000076293945, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 426.78997802734375, 128.4239959716797, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 426.78997802734375, 128.90000915527344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 426.78997802734375, 208.00399780273438, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 426.78997802734375, 208.49000549316406, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 426.78997802734375, 304.8740234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 426.78997802734375, 305.3499755859375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 426.78997802734375, 393.6700134277344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 426.78997802734375, 394.1500244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 426.78997802734375, 482.9739990234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 426.78997802734375, 483.4599914550781, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 426.78997802734375, 571.9240112304688, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 426.78997802734375, 572.4000244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 427.2699890136719, 40.20000076293945, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 427.2699890136719, 128.90000915527344, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 427.2699890136719, 208.49000549316406, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 427.2699890136719, 305.3499755859375, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 427.2699890136719, 394.1500244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 427.2699890136719, 483.4599914550781, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 427.2699890136719, 572.4000244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 455.7099914550781, 40.20000076293945, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 455.7099914550781, 128.4239959716797, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 455.7099914550781, 128.90000915527344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 455.7099914550781, 208.49000549316406, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 455.7099914550781, 304.8740234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 455.7099914550781, 305.3499755859375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 455.7099914550781, 393.6700134277344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 455.7099914550781, 394.1500244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 455.7099914550781, 482.9739990234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 455.7099914550781, 483.4599914550781, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 455.7099914550781, 571.9240112304688, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 455.7099914550781, 572.4000244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 456.19000244140625, 40.20000076293945, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 456.19000244140625, 128.90000915527344, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 456.19000244140625, 208.49000549316406, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 456.19000244140625, 305.3499755859375, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 456.19000244140625, 394.1500244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 456.19000244140625, 483.4599914550781, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 456.19000244140625, 572.4000244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.5099792480469, 40.20000076293945, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 484.5099792480469, 128.4239959716797, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.5099792480469, 128.90000915527344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.5099792480469, 208.49000549316406, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 484.5099792480469, 304.8740234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.5099792480469, 305.3499755859375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 484.5099792480469, 393.6700134277344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.5099792480469, 394.1500244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 484.5099792480469, 482.9739990234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.5099792480469, 483.4599914550781, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 484.5099792480469, 571.9240112304688, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.5099792480469, 572.4000244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.989990234375, 40.20000076293945, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.989990234375, 128.90000915527344, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.989990234375, 208.49000549316406, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.989990234375, 305.3499755859375, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.989990234375, 394.1500244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.989990234375, 483.4599914550781, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.989990234375, 572.4000244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.4300537109375, 40.20000076293945, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 513.4300537109375, 128.4239959716797, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.4300537109375, 128.90000915527344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.4300537109375, 208.49000549316406, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 513.4300537109375, 304.8740234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.4300537109375, 305.3499755859375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 513.4300537109375, 393.6700134277344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.4300537109375, 394.1500244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 513.4300537109375, 482.9739990234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.4300537109375, 483.4599914550781, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 513.4300537109375, 571.9240112304688, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.4300537109375, 572.4000244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.9100341796875, 40.20000076293945, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.9100341796875, 128.90000915527344, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.9100341796875, 208.49000549316406, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.9100341796875, 305.3499755859375, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.9100341796875, 394.1500244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.9100341796875, 483.4599914550781, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.9100341796875, 572.4000244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.2300415039062, 40.20000076293945, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 542.2300415039062, 128.4239959716797, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.2300415039062, 128.90000915527344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.2300415039062, 208.49000549316406, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 542.2300415039062, 304.8740234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.2300415039062, 305.3499755859375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 542.2300415039062, 393.6700134277344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.2300415039062, 394.1500244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 542.2300415039062, 482.9739990234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.2300415039062, 483.4599914550781, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 542.2300415039062, 571.9240112304688, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.2300415039062, 572.4000244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.7160034179688, 40.20000076293945, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.7160034179688, 128.90000915527344, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.7160034179688, 208.49000549316406, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.7160034179688, 305.3499755859375, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.7160034179688, 394.1500244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.7160034179688, 483.4599914550781, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.7160034179688, 572.4000244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.1800537109375, 40.20000076293945, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 571.1800537109375, 128.4239959716797, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.1800537109375, 128.90000915527344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.1800537109375, 208.49000549316406, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 571.1800537109375, 304.8740234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.1800537109375, 305.3499755859375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 571.1800537109375, 393.6700134277344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.1800537109375, 394.1500244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 571.1800537109375, 482.9739990234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.1800537109375, 483.4599914550781, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 571.1800537109375, 571.9240112304688, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.1800537109375, 572.4000244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.6600341796875, 40.20000076293945, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.6600341796875, 128.90000915527344, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.6600341796875, 208.49000549316406, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.6600341796875, 305.3499755859375, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.6600341796875, 394.1500244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.6600341796875, 483.4599914550781, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.6600341796875, 572.4000244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 599.9800415039062, 40.20000076293945, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 599.9800415039062, 128.4239959716797, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 599.9800415039062, 128.90000915527344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 599.9800415039062, 208.49000549316406, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 599.9800415039062, 304.8740234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 599.9800415039062, 305.3499755859375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 599.9800415039062, 393.6700134277344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 599.9800415039062, 394.1500244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 599.9800415039062, 482.9739990234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 599.9800415039062, 483.4599914550781, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 599.9800415039062, 571.9240112304688, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 599.9800415039062, 572.4000244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 600.4599609375, 40.20000076293945, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 600.4599609375, 128.90000915527344, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 600.4599609375, 208.49000549316406, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 600.4599609375, 305.3499755859375, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 600.4599609375, 394.1500244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 600.4599609375, 483.4599914550781, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 600.4599609375, 572.4000244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 628.780029296875, 40.20000076293945, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 628.780029296875, 128.4239959716797, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 628.780029296875, 128.90000915527344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 628.780029296875, 208.49000549316406, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 628.780029296875, 304.8740234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 628.780029296875, 305.3499755859375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 628.780029296875, 393.6700134277344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 628.780029296875, 394.1500244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 628.780029296875, 482.9739990234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 628.780029296875, 483.4599914550781, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 628.780029296875, 571.9240112304688, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 628.780029296875, 572.4000244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 629.260009765625, 40.20000076293945, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 629.260009765625, 128.90000915527344, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 629.260009765625, 208.49000549316406, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 629.260009765625, 305.3499755859375, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 629.260009765625, 394.1500244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 629.260009765625, 483.4599914550781, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 629.260009765625, 572.4000244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 657.699951171875, 40.20000076293945, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 657.699951171875, 128.4239959716797, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 657.699951171875, 128.90000915527344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 657.699951171875, 208.49000549316406, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 657.699951171875, 304.8740234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 657.699951171875, 305.3499755859375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 657.699951171875, 393.6700134277344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 657.699951171875, 394.1500244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 657.699951171875, 482.9739990234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 657.699951171875, 483.4599914550781, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 657.699951171875, 571.9240112304688, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 657.699951171875, 572.4000244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 658.1799926757812, 40.20000076293945, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 658.1799926757812, 128.90000915527344, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 658.1799926757812, 208.49000549316406, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 658.1799926757812, 305.3499755859375, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 658.1799926757812, 394.1500244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 658.1799926757812, 483.4599914550781, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 658.1799926757812, 572.4000244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.5, 40.20000076293945, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 686.5, 128.4239959716797, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.5, 128.90000915527344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.5, 208.49000549316406, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 686.5, 304.8740234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.5, 305.3499755859375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 686.5, 393.6700134277344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.5, 394.1500244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 686.5, 482.9739990234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.5, 483.4599914550781, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 686.5, 571.9240112304688, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.5, 572.4000244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.9760131835938, 40.20000076293945, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 715.416015625, 128.4239959716797, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.9760131835938, 128.90000915527344, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 715.416015625, 128.90000915527344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 715.416015625, 208.00399780273438, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.9760131835938, 208.49000549316406, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 715.416015625, 208.49000549316406, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 715.416015625, 304.8740234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.9760131835938, 305.3499755859375, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 715.416015625, 305.3499755859375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 715.416015625, 393.6700134277344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.9760131835938, 394.1500244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 715.416015625, 394.1500244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 715.416015625, 482.9739990234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.9760131835938, 483.4599914550781, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 715.416015625, 483.4599914550781, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 715.416015625, 571.9240112304688, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.9760131835938, 572.4000244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 755.1599731445312, 29.520000457763672, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 762.5040283203125, 36.86399841308594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 24.45599937438965, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 756.8400268554688, 31.7760009765625, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 756.8400268554688, 32.35200119018555, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 767.5440063476562, 31.7760009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 24.45599937438965, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 34.608001708984375, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 759.6719970703125, 34.608001708984375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 767.5440063476562, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 23.9959716796875, 36.86399841308594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25604248046875, 36.86399841308594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25201416015625, 29.520000457763672, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 36.86399841308594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 35.15999984741211, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 31.89398193359375, 35.15999984741211, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 24.45599937438965, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 32.35200119018555, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 24.00201416015625, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.15399169921875, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.14801025390625, 24.45599937438965, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 755.1599731445312, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 762.5040283203125, 49.944000244140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 767.5440063476562, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 755.1599731445312, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 762.5040283203125, 63.02400207519531, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 767.5440063476562, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 755.1599731445312, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 762.5040283203125, 76.10400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 767.5440063476562, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 755.1599731445312, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 762.5040283203125, 89.18399810791016, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 767.5440063476562, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 755.1599731445312, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 762.5040283203125, 102.26399993896484, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 767.5440063476562, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 755.1599731445312, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 762.5040283203125, 115.33999633789062, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 767.5440063476562, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 755.1599731445312, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 762.5040283203125, 128.4199981689453, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 767.5440063476562, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 755.1599731445312, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 762.5040283203125, 141.5, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 767.5440063476562, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 755.1599731445312, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 762.5040283203125, 154.60398864746094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 767.5440063476562, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 755.1599731445312, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 762.5040283203125, 167.68399047851562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 767.5440063476562, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 755.1599731445312, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 762.5040283203125, 180.7639923095703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 767.5440063476562, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 755.1599731445312, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 762.5040283203125, 193.85000610351562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 767.5440063476562, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 755.1599731445312, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 762.5040283203125, 206.9300079345703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 767.5440063476562, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 755.1599731445312, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 762.5040283203125, 220.010009765625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 767.5440063476562, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 755.1599731445312, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 762.5040283203125, 233.0900115966797, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 767.5440063476562, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 755.1599731445312, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 762.5040283203125, 246.17001342773438, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 767.5440063476562, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 755.1599731445312, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 762.5040283203125, 259.25, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 767.5440063476562, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 755.1599731445312, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 762.5040283203125, 272.35400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 767.5440063476562, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 755.1599731445312, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 762.5040283203125, 285.43402099609375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 767.5440063476562, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 755.1599731445312, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 762.5040283203125, 298.5140075683594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 767.5440063476562, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 755.1599731445312, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 762.5040283203125, 311.593994140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 767.5440063476562, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 755.1599731445312, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 762.5040283203125, 324.66998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 767.5440063476562, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 755.1599731445312, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 762.5040283203125, 337.75, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 767.5440063476562, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 755.1599731445312, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 762.5040283203125, 350.8299865722656, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 767.5440063476562, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 755.1599731445312, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 762.5040283203125, 363.9100036621094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 767.5440063476562, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 755.1599731445312, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 762.5040283203125, 376.989990234375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 767.5440063476562, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 755.1599731445312, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 762.5040283203125, 390.1899719238281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 767.5440063476562, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 755.1599731445312, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 762.5040283203125, 403.41400146484375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 767.5440063476562, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 755.1599731445312, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 762.5040283203125, 416.614013671875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 767.5440063476562, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 755.1599731445312, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 762.5040283203125, 429.8139953613281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 767.5440063476562, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 755.1599731445312, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 762.5040283203125, 443.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 767.5440063476562, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 755.1599731445312, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 762.5040283203125, 456.2200012207031, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 767.5440063476562, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 755.1599731445312, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 762.5040283203125, 469.41998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 767.5440063476562, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 755.1599731445312, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 762.5040283203125, 482.6199951171875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 767.5440063476562, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 755.1599731445312, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 762.5040283203125, 495.8199768066406, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 767.5440063476562, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 755.1599731445312, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 762.5040283203125, 509.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 767.5440063476562, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 755.1599731445312, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 762.5040283203125, 522.2440185546875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 767.5440063476562, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 755.1599731445312, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 762.5040283203125, 535.4440307617188, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 767.5440063476562, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 755.1599731445312, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 762.5040283203125, 548.6439819335938, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 767.5440063476562, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 755.1599731445312, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 762.5040283203125, 561.8400268554688, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 767.5440063476562, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 755.1599731445312, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 762.5040283203125, 575.0400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 767.5440063476562, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 23.9959716796875, 49.944000244140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 26.25604248046875, 49.944000244140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 24.0040283203125, 49.944000244140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 23.9959716796875, 63.02400207519531, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 26.25604248046875, 63.02400207519531, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 24.0040283203125, 63.02400207519531, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 23.9959716796875, 76.10400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 26.25604248046875, 76.10400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 24.0040283203125, 76.10400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 23.9959716796875, 89.18399810791016, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 26.25604248046875, 89.18399810791016, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 24.0040283203125, 89.18399810791016, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 23.9959716796875, 102.26399993896484, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 26.25604248046875, 102.26399993896484, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 24.0040283203125, 102.26399993896484, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 23.9959716796875, 115.33999633789062, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 26.25604248046875, 115.33999633789062, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 24.0040283203125, 115.33999633789062, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 23.9959716796875, 128.4199981689453, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 26.25604248046875, 128.4199981689453, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 24.0040283203125, 128.4199981689453, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 23.9959716796875, 141.5, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 26.25604248046875, 141.5, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 24.0040283203125, 141.5, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 23.9959716796875, 154.60398864746094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 26.25604248046875, 154.60398864746094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 24.0040283203125, 154.60398864746094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 23.9959716796875, 167.68399047851562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 26.25604248046875, 167.68399047851562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 24.0040283203125, 167.68399047851562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 23.9959716796875, 180.7639923095703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 26.25604248046875, 180.7639923095703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 24.0040283203125, 180.7639923095703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 23.9959716796875, 193.85000610351562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 26.25604248046875, 193.85000610351562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 24.0040283203125, 193.85000610351562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 23.9959716796875, 206.9300079345703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 26.25604248046875, 206.9300079345703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 24.0040283203125, 206.9300079345703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 23.9959716796875, 220.010009765625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 26.25604248046875, 220.010009765625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 24.0040283203125, 220.010009765625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 23.9959716796875, 233.0900115966797, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 26.25604248046875, 233.0900115966797, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 24.0040283203125, 233.0900115966797, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 23.9959716796875, 246.17001342773438, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 26.25604248046875, 246.17001342773438, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 24.0040283203125, 246.17001342773438, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 23.9959716796875, 259.25, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 26.25604248046875, 259.25, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 24.0040283203125, 259.25, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 23.9959716796875, 272.35400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 26.25604248046875, 272.35400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 24.0040283203125, 272.35400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 23.9959716796875, 285.43402099609375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 26.25604248046875, 285.43402099609375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 24.0040283203125, 285.43402099609375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 23.9959716796875, 298.5140075683594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 26.25604248046875, 298.5140075683594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 24.0040283203125, 298.5140075683594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 23.9959716796875, 311.593994140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 26.25604248046875, 311.593994140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 24.0040283203125, 311.593994140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 23.9959716796875, 324.66998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 26.25604248046875, 324.66998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 24.0040283203125, 324.66998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 23.9959716796875, 337.75, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 26.25604248046875, 337.75, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 24.0040283203125, 337.75, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 23.9959716796875, 350.8299865722656, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 26.25604248046875, 350.8299865722656, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 24.0040283203125, 350.8299865722656, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 23.9959716796875, 363.9100036621094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 26.25604248046875, 363.9100036621094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 24.0040283203125, 363.9100036621094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 23.9959716796875, 376.989990234375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 26.25604248046875, 376.989990234375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 24.0040283203125, 376.989990234375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 23.9959716796875, 390.1899719238281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 26.25604248046875, 390.1899719238281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 24.0040283203125, 390.1899719238281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 23.9959716796875, 403.41400146484375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 26.25604248046875, 403.41400146484375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 24.0040283203125, 403.41400146484375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 23.9959716796875, 416.614013671875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 26.25604248046875, 416.614013671875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 24.0040283203125, 416.614013671875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 23.9959716796875, 429.8139953613281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 26.25604248046875, 429.8139953613281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 24.0040283203125, 429.8139953613281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 23.9959716796875, 443.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 26.25604248046875, 443.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 24.0040283203125, 443.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 23.9959716796875, 456.2200012207031, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 26.25604248046875, 456.2200012207031, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 24.0040283203125, 456.2200012207031, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 23.9959716796875, 469.41998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 26.25604248046875, 469.41998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 24.0040283203125, 469.41998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 23.9959716796875, 482.6199951171875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 26.25604248046875, 482.6199951171875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 24.0040283203125, 482.6199951171875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 23.9959716796875, 495.8199768066406, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 26.25604248046875, 495.8199768066406, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 24.0040283203125, 495.8199768066406, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 23.9959716796875, 509.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 26.25604248046875, 509.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 24.0040283203125, 509.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 23.9959716796875, 522.2440185546875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 26.25604248046875, 522.2440185546875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 24.0040283203125, 522.2440185546875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 23.9959716796875, 535.4440307617188, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 26.25604248046875, 535.4440307617188, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 24.0040283203125, 535.4440307617188, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 23.9959716796875, 548.6439819335938, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 26.25604248046875, 548.6439819335938, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 24.0040283203125, 548.6439819335938, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 23.9959716796875, 561.8400268554688, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 26.25604248046875, 561.8400268554688, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 24.0040283203125, 561.8400268554688, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 23.9959716796875, 575.0400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 26.25604248046875, 575.0400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 24.0040283203125, 575.0400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 755.1599731445312, 588.0, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 762.5040283203125, 585.719970703125, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 755.1599731445312, 585.7200927734375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 767.5440063476562, 577.2959594726562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 760.2239990234375, 577.2960205078125, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 759.6719970703125, 588.0, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 760.2239990234375, 587.9959716796875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 767.5440063476562, 587.9979858398438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 580.1019897460938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 587.9979858398438, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 755.1599731445312, 587.9959716796875, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 23.9959716796875, 588.0, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 26.25201416015625, 585.7200927734375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 26.25604248046875, 585.719970703125, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 34.70001220703125, 587.9959716796875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 34.7039794921875, 587.9959716796875, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 24.0, 580.1019897460938, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 24.0040283203125, 587.9959716796875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 23.99798583984375, 587.9959716796875, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 31.89398193359375, 588.0039672851562, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 23.99798583984375, 577.8519897460938, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 24.0040283203125, 577.8479614257812, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 36.95599365234375, 588.0, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 36.95599365234375, 585.7200927734375, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 36.95599365234375, 587.9959716796875, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 50.156005859375, 588.0, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 50.156005859375, 585.7200927734375, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 50.156005859375, 587.9959716796875, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 63.35601806640625, 588.0, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 63.35601806640625, 585.7200927734375, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 63.35601806640625, 587.9959716796875, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 76.55596923828125, 588.0, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 76.55596923828125, 585.7200927734375, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 76.55596923828125, 587.9959716796875, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 89.77996826171875, 588.0, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 89.77996826171875, 585.7200927734375, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 89.77996826171875, 587.9959716796875, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 102.97998046875, 588.0, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 102.97998046875, 585.7200927734375, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 102.97998046875, 587.9959716796875, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 116.17999267578125, 588.0, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 116.17999267578125, 585.7200927734375, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 116.17999267578125, 587.9959716796875, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 129.3800048828125, 588.0, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 129.3800048828125, 585.7200927734375, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 129.3800048828125, 587.9959716796875, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 142.5799560546875, 588.0, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 142.5799560546875, 585.7200927734375, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 142.5799560546875, 587.9959716796875, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 155.77996826171875, 588.0, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 155.77996826171875, 585.7200927734375, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 155.77996826171875, 587.9959716796875, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 168.97998046875, 588.0, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 168.97998046875, 585.7200927734375, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 168.97998046875, 587.9959716796875, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 182.29998779296875, 588.0, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 182.29998779296875, 585.7200927734375, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 182.29998779296875, 587.9959716796875, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 195.6199951171875, 588.0, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 195.6199951171875, 585.7200927734375, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 195.6199951171875, 587.9959716796875, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 208.94598388671875, 588.0, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 208.94598388671875, 585.7200927734375, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 208.94598388671875, 587.9959716796875, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 222.2659912109375, 588.0, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 222.2659912109375, 585.7200927734375, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 222.2659912109375, 587.9959716796875, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 235.58599853515625, 588.0, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 235.58599853515625, 585.7200927734375, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 235.58599853515625, 587.9959716796875, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 248.92999267578125, 588.0, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 248.92999267578125, 585.7200927734375, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 248.92999267578125, 587.9959716796875, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 262.25, 588.0, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 262.25, 585.7200927734375, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 262.25, 587.9959716796875, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 275.57000732421875, 588.0, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 275.57000732421875, 585.7200927734375, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 275.57000732421875, 587.9959716796875, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 288.8899841308594, 588.0, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 288.8899841308594, 585.7200927734375, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 288.8899841308594, 587.9959716796875, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 302.2099914550781, 588.0, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 302.2099914550781, 585.7200927734375, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 302.2099914550781, 587.9959716796875, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 315.5299987792969, 588.0, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 315.5299987792969, 585.7200927734375, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 315.5299987792969, 587.9959716796875, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 328.8499755859375, 588.0, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 328.8499755859375, 585.7200927734375, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 328.8499755859375, 587.9959716796875, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 342.16998291015625, 588.0, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 342.16998291015625, 585.7200927734375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 342.16998291015625, 587.9959716796875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 355.489990234375, 588.0, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 355.489990234375, 585.7200927734375, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 355.489990234375, 587.9959716796875, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 368.8059997558594, 588.0, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 368.8059997558594, 585.7200927734375, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 368.8059997558594, 587.9959716796875, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 382.1260070800781, 588.0, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 382.1260070800781, 585.7200927734375, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 382.1260070800781, 587.9959716796875, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 395.4460144042969, 588.0, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 395.4460144042969, 585.7200927734375, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 395.4460144042969, 587.9959716796875, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 408.78997802734375, 588.0, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 408.78997802734375, 585.7200927734375, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 408.78997802734375, 587.9959716796875, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 422.1099853515625, 588.0, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 422.1099853515625, 585.7200927734375, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 422.1099853515625, 587.9959716796875, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 435.42999267578125, 588.0, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 435.42999267578125, 585.7200927734375, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 435.42999267578125, 587.9959716796875, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 448.75, 588.0, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 448.75, 585.7200927734375, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 448.75, 587.9959716796875, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 462.0699768066406, 588.0, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 462.0699768066406, 585.7200927734375, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 462.0699768066406, 587.9959716796875, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 475.3899841308594, 588.0, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 475.3899841308594, 585.7200927734375, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 475.3899841308594, 587.9959716796875, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 488.7099914550781, 588.0, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 488.7099914550781, 585.7200927734375, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 488.7099914550781, 587.9959716796875, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 502.0299987792969, 588.0, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 502.0299987792969, 585.7200927734375, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 502.0299987792969, 587.9959716796875, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 515.3499755859375, 588.0, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 515.3499755859375, 585.7200927734375, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 515.3499755859375, 587.9959716796875, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 528.676025390625, 588.0, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 528.676025390625, 585.7200927734375, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 528.676025390625, 587.9959716796875, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 541.9959716796875, 588.0, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 541.9959716796875, 585.7200927734375, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 541.9959716796875, 587.9959716796875, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 555.3159790039062, 588.0, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 555.3159790039062, 585.7200927734375, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 555.3159790039062, 587.9959716796875, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 568.6600341796875, 588.0, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 568.6600341796875, 585.7200927734375, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 568.6600341796875, 587.9959716796875, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 581.97998046875, 588.0, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 581.97998046875, 585.7200927734375, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 581.97998046875, 587.9959716796875, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 595.2999877929688, 588.0, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 595.2999877929688, 585.7200927734375, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 595.2999877929688, 587.9959716796875, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 608.6199951171875, 588.0, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 608.6199951171875, 585.7200927734375, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 608.6199951171875, 587.9959716796875, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 621.9400024414062, 588.0, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 621.9400024414062, 585.7200927734375, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 621.9400024414062, 587.9959716796875, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 635.260009765625, 588.0, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 635.260009765625, 585.7200927734375, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 635.260009765625, 587.9959716796875, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 648.5800170898438, 588.0, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 648.5800170898438, 585.7200927734375, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 648.5800170898438, 587.9959716796875, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 661.9000244140625, 588.0, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 661.9000244140625, 585.7200927734375, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 661.9000244140625, 587.9959716796875, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 675.219970703125, 588.0, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 675.219970703125, 585.7200927734375, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 675.219970703125, 587.9959716796875, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 688.5360107421875, 588.0, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 688.5360107421875, 585.7200927734375, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 688.5360107421875, 587.9959716796875, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 701.8560180664062, 588.0, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 701.8560180664062, 585.7200927734375, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 701.8560180664062, 587.9959716796875, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 715.176025390625, 588.0, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 715.176025390625, 585.7200927734375, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 715.176025390625, 587.9959716796875, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 728.4959716796875, 588.0, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 728.4959716796875, 585.7200927734375, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 728.4959716796875, 587.9959716796875, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 741.8400268554688, 588.0, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 741.8400268554688, 585.7200927734375, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 741.8400268554688, 587.9959716796875, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 36.86399841308594, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 36.95599365234375, 29.520000457763672, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 24.45599937438965, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 36.86399841308594, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 50.156005859375, 29.520000457763672, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 24.45599937438965, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 36.86399841308594, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 63.35601806640625, 29.520000457763672, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 24.45599937438965, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 36.86399841308594, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 76.55596923828125, 29.520000457763672, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 24.45599937438965, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 36.86399841308594, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 89.77996826171875, 29.520000457763672, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 24.45599937438965, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 36.86399841308594, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 102.97998046875, 29.520000457763672, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 24.45599937438965, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 36.86399841308594, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 116.17999267578125, 29.520000457763672, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 24.45599937438965, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 36.86399841308594, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 129.3800048828125, 29.520000457763672, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 24.45599937438965, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 36.86399841308594, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 142.5799560546875, 29.520000457763672, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 24.45599937438965, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 36.86399841308594, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 155.77996826171875, 29.520000457763672, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 24.45599937438965, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 36.86399841308594, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 168.97998046875, 29.520000457763672, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 24.45599937438965, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 36.86399841308594, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 182.29998779296875, 29.520000457763672, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 24.45599937438965, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 36.86399841308594, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 195.6199951171875, 29.520000457763672, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 24.45599937438965, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 36.86399841308594, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 208.94598388671875, 29.520000457763672, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 24.45599937438965, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 36.86399841308594, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 222.2659912109375, 29.520000457763672, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 24.45599937438965, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 36.86399841308594, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 235.58599853515625, 29.520000457763672, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 24.45599937438965, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 36.86399841308594, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 248.92999267578125, 29.520000457763672, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 24.45599937438965, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 36.86399841308594, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 262.25, 29.520000457763672, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 24.45599937438965, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 36.86399841308594, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 275.57000732421875, 29.520000457763672, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 24.45599937438965, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 36.86399841308594, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 288.8899841308594, 29.520000457763672, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 24.45599937438965, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 36.86399841308594, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 302.2099914550781, 29.520000457763672, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 24.45599937438965, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 36.86399841308594, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 315.5299987792969, 29.520000457763672, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 24.45599937438965, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 36.86399841308594, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 328.8499755859375, 29.520000457763672, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 24.45599937438965, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 36.86399841308594, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 342.16998291015625, 29.520000457763672, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 24.45599937438965, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 36.86399841308594, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 355.489990234375, 29.520000457763672, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 24.45599937438965, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 36.86399841308594, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 368.8059997558594, 29.520000457763672, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 24.45599937438965, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 36.86399841308594, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 382.1260070800781, 29.520000457763672, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 24.45599937438965, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 36.86399841308594, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 395.4460144042969, 29.520000457763672, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 24.45599937438965, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 36.86399841308594, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 408.78997802734375, 29.520000457763672, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 24.45599937438965, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 36.86399841308594, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 422.1099853515625, 29.520000457763672, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 24.45599937438965, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 36.86399841308594, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 435.42999267578125, 29.520000457763672, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 24.45599937438965, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 36.86399841308594, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 448.75, 29.520000457763672, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 24.45599937438965, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 36.86399841308594, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 462.0699768066406, 29.520000457763672, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 24.45599937438965, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 36.86399841308594, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 475.3899841308594, 29.520000457763672, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 24.45599937438965, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 36.86399841308594, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 488.7099914550781, 29.520000457763672, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 24.45599937438965, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 36.86399841308594, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 502.0299987792969, 29.520000457763672, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 24.45599937438965, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 36.86399841308594, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 515.3499755859375, 29.520000457763672, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 24.45599937438965, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 36.86399841308594, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 528.676025390625, 29.520000457763672, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 24.45599937438965, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 36.86399841308594, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 541.9959716796875, 29.520000457763672, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 24.45599937438965, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 36.86399841308594, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 555.3159790039062, 29.520000457763672, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 24.45599937438965, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 36.86399841308594, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 568.6600341796875, 29.520000457763672, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 24.45599937438965, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 36.86399841308594, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 581.97998046875, 29.520000457763672, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 24.45599937438965, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 36.86399841308594, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 595.2999877929688, 29.520000457763672, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 24.45599937438965, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 36.86399841308594, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 608.6199951171875, 29.520000457763672, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 24.45599937438965, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 36.86399841308594, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 621.9400024414062, 29.520000457763672, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 24.45599937438965, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 36.86399841308594, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 635.260009765625, 29.520000457763672, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 24.45599937438965, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 36.86399841308594, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 648.5800170898438, 29.520000457763672, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 24.45599937438965, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 36.86399841308594, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 661.9000244140625, 29.520000457763672, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 24.45599937438965, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 36.86399841308594, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 675.219970703125, 29.520000457763672, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 24.45599937438965, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 36.86399841308594, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 688.5360107421875, 29.520000457763672, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 24.45599937438965, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 36.86399841308594, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 701.8560180664062, 29.520000457763672, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 24.45599937438965, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 36.86399841308594, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 715.176025390625, 29.520000457763672, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 24.45599937438965, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 36.86399841308594, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 728.4959716796875, 29.520000457763672, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 24.45599937438965, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 36.86399841308594, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 741.8400268554688, 29.520000457763672, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 24.45599937438965, 755.0399780273438]}]}"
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
  "status": "infrastructure_error",
  "session_number": 1,
  "error": {
    "category": "request_size_limit",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 0.005223886999374372
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 25,
    "agent_steps": 43,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 26,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 3593950,
      "output_tokens": 57303,
      "total_tokens": 3651253
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 29,
      "cache_read_input_tokens": 3403817,
      "cache_write_input_tokens": 190104,
      "output_tokens": 57303
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt) — 4 bytes; SHA-256 `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`.

- [bundle/revision-2/inspection_request.pdf](artifacts/bundle/revision-2/inspection_request.pdf) — 1048387 bytes; SHA-256 `6298f47fd6097002784e58d5d1f0288d0b0041f6cc1226a6977a38c17ae86dc4`.

- [bundle/revision-3/inspection_request.pdf](artifacts/bundle/revision-3/inspection_request.pdf) — 1814213 bytes; SHA-256 `619b42ad6df477959ac6b7e4b4bf41075f8c820aad942c1a8c0acded7f89a40e`.

- [bundle/revision-4/inspection_request.pdf](artifacts/bundle/revision-4/inspection_request.pdf) — 2421732 bytes; SHA-256 `02e056edd0e84130a855a339820b277215f2cb3084fa6d1dfd7da3991e7dc745`.

- [bundle/revision-5/inspection_request.pdf](artifacts/bundle/revision-5/inspection_request.pdf) — 2357611 bytes; SHA-256 `e71d6e1e424b368586b478747aac46225de656d50a2788cd8e6ba749d991f940`.

- [bundle/revision-5/review.md](artifacts/bundle/revision-5/review.md) — 5315 bytes; SHA-256 `1291ad9c7bad7cb0268a445a86cafff44327b729e0c089370c8fe3fdfa141fcc`.
