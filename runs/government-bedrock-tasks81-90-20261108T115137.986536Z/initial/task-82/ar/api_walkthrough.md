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
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.222097624000071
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
            "toolUseId": "tooluse_JmERlGRaOObjua3ksapC1x",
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
        "inputTokens": 13940,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13940,
    "cacheWriteInputTokens": 13940,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13971
  },
  "metrics": {
    "latencyMs": 803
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
          "toolUseId": "tooluse_JmERlGRaOObjua3ksapC1x",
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
          "toolUseId": "tooluse_JmERlGRaOObjua3ksapC1x",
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
  "elapsed_seconds": 1.3384745800003657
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
            "toolUseId": "tooluse_bkM9WoorgmF8N3RhrzkhAp",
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
    "latencyMs": 900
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
          "toolUseId": "tooluse_bkM9WoorgmF8N3RhrzkhAp",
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
          "toolUseId": "tooluse_bkM9WoorgmF8N3RhrzkhAp",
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
  "elapsed_seconds": 1.4968124040001385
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
            "toolUseId": "tooluse_fw3A1EEGDufV0e9BNZcb7g",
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
    "latencyMs": 1106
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
          "toolUseId": "tooluse_fw3A1EEGDufV0e9BNZcb7g",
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
          "toolUseId": "tooluse_fw3A1EEGDufV0e9BNZcb7g",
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
    "output_tokens": 112,
    "total_tokens": 70208,
    "provider_total_tokens": 70208,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15216,
    "cache_write_input_tokens": 54879
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.592172770000161
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحة الثانية من النموذج:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "EG-SCRAP-INSPECTION-FORM",
              "location": "source",
              "page": 2
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_xVRqBTcpVvv9oWTsojOMSy",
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
    "outputTokens": 112,
    "serverToolUsage": {},
    "totalTokens": 70208
  },
  "metrics": {
    "latencyMs": 2148
  }
}
```

### Model text, verbatim

الآن أفحص الصفحة الثانية من النموذج:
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
        "text": "الآن أفحص الصفحة الثانية من النموذج:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "EG-SCRAP-INSPECTION-FORM",
            "location": "source",
            "page": 2
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_xVRqBTcpVvv9oWTsojOMSy",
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
          "toolUseId": "tooluse_xVRqBTcpVvv9oWTsojOMSy",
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
    "input_tokens": 113631,
    "output_tokens": 195,
    "total_tokens": 113826,
    "provider_total_tokens": 113826,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70095,
    "cache_write_input_tokens": 43535
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.431214041999738
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع المعلومات اللازمة. سأنشئ الملفات. لاحظت أن النموذج ليس به حقول AcroForm (widgets: []) بل هو نص ثابت مع خطوط جدول. سأضع بيانات الحالة كـ overlays على كلتا الصفحتين، مع التنبيه بأن البيانات خيالية في مساحة خالية، وأترك أجزاء الموظفين فارغة، ولا أؤشر المرفقات."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_V6D07dEiaNFzYrYXKNh44b",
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
        "inputTokens": 43535,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70095,
    "cacheReadInputTokens": 70095,
    "cacheWriteInputTokenCount": 43535,
    "cacheWriteInputTokens": 43535,
    "inputTokens": 1,
    "outputTokens": 195,
    "serverToolUsage": {},
    "totalTokens": 113826
  },
  "metrics": {
    "latencyMs": 3841
  }
}
```

### Model text, verbatim

لدي الآن جميع المعلومات اللازمة. سأنشئ الملفات. لاحظت أن النموذج ليس به حقول AcroForm (widgets: []) بل هو نص ثابت مع خطوط جدول. سأضع بيانات الحالة كـ overlays على كلتا الصفحتين، مع التنبيه بأن البيانات خيالية في مساحة خالية، وأترك أجزاء الموظفين فارغة، ولا أؤشر المرفقات.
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
        "text": "لدي الآن جميع المعلومات اللازمة. سأنشئ الملفات. لاحظت أن النموذج ليس به حقول AcroForm (widgets: []) بل هو نص ثابت مع خطوط جدول. سأضع بيانات الحالة كـ overlays على كلتا الصفحتين، مع التنبيه بأن البيانات خيالية في مساحة خالية، وأترك أجزاء الموظفين فارغة، ولا أؤشر المرفقات."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_V6D07dEiaNFzYrYXKNh44b",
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
          "toolUseId": "tooluse_V6D07dEiaNFzYrYXKNh44b",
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
    "input_tokens": 113863,
    "output_tokens": 5731,
    "total_tokens": 119594,
    "provider_total_tokens": 119594,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113630,
    "cache_write_input_tokens": 232
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.430022389999976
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
              "request_id": "inspection-request-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اكتمال البيانات — مسودة تدريبية\\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | المعرّف |\\n|--------|--------|\\n| بيانات الحالة التدريبية (خيالية) | `read_case` |\\n| النموذج الرسمي (صفحة 1) | `EG-SCRAP-INSPECTION-FORM#p1` |\\n| النموذج الرسمي (صفحة 2) | `EG-SCRAP-INSPECTION-FORM#p2` |\\n\\n---\\n\\n## 2. البيانات المنقولة والمصادر\\n\\n### أ. المستورد\\n- **الاسم:** شركة الأفق لإعادة التدوير — *من بيانات الحالة*\\n- **العنوان:** العاشر من رمضان - المنطقة الصناعية — *من بيانات الحالة*\\n- **التليفون:** 01000001111 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** import@ofok.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L14-L23] (أسطر «المستورد»)\\n\\n### ب. المصدر\\n- **الاسم:** شركة الساحل للمعادن — *من بيانات الحالة*\\n- **العنوان:** عمّان - شارع الصناعة — *من بيانات الحالة*\\n- **التليفون:** 00962790001111 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** export@sahel.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L24-L33] (أسطر «المصدر»)\\n\\n### ج. المنتج\\n- **الاسم:** مصنع الساحل — *من بيانات الحالة*\\n- **العنوان:** الزرقاء - المنطقة الصناعية — *من بيانات الحالة*\\n- **التليفون:** 00962790002222 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** factory@sahel.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L34-L43] (أسطر «المنتج»)\\n\\n### د. بيانات العينات (صفحة 1)\\nالنموذج يحتوي جدول «بيان ووصف العينات» [EG-SCRAP-INSPECTION-FORM#p1:L44-L47] بأعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات.\\n\\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\\n|-------|--------|--------|--------------|--------|----------|\\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\\n\\nالبيانات مستمدة من بيانات الحالة (samples[0] و samples[1]).\\n\\n### هـ. بيانات الشحنة (صفحة 2)\\nالحقول المقابلة في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\\n\\n| الحقل | القيمة |\\n|-------|--------|\\n| ميناء الشحن | العقبة |\\n| ميناء الوصول | نويبع |\\n| أسلوب الشحن | بحري |\\n| رقم الفاتورة | INV0081 |\\n| تاريخ الفاتورة | 2026-10-30 |\\n| قيمة الفاتورة | 48000 دولار أمريكي |\\n| رقم بوليصة الشحن | BL008103 |\\n| رقم الشهادة الجمركية | C008109 |\\n\\n### و. مقدم الطلب (صفحة 2)\\nالحقول المقابلة: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\\n\\n| الحقل | القيمة |\\n|-------|--------|\\n| الاسم | منى عادل منصور |\\n| الوظيفة | مديرة الاستيراد |\\n| التليفون | 01000001111 |\\n| التاريخ | 2026-11-08 |\\n| التوقيع | *متروك فارغاً — مسودة غير موقعة* |\\n\\n---\\n\\n## 3. الأجزاء المتروكة بدون تعبئة\\n\\nبموجب التعليمات، لم تُعبَّأ الأجزاء التالية:\\n\\n| القسم | السبب |\\n|-------|-------|\\n| توقيع مقدم الطلب | مسودة غير موقعة؛ لا يُنشأ توقيع |\\n| خانة «المدير الفني» وخانة «المدير التنفيذي» (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\\n| خانة «السيد الأستاذ / مدير الخزينة» وما يليها من رسوم (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\\n| المبلغ في جملة «برجاء تحصيل مبلغ» | لا يُنشأ فاتورة أو رسوم |\\n\\n---\\n\\n## 4. قسم المرفقات (صفحة 2)\\n\\nالنموذج يتضمن قائمة مرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\\n- الفاتورة\\n- البوليصة\\n- بيان العبوة\\n- التفويض\\n- شهادات التبخير قبل الشحن وعند الوصول\\n- أخرى\\n\\n**الحالة:** لم يُؤشَّر أي مرفق لأن بيانات الحالة تنص صراحةً على أنه «لا توجد مستندات إثبات مرفقة». لم تُضَف أي علامة أو ✓ لأي منها.\\n\\n---\\n\\n## 5. حدود الأدلة والبيانات\\n\\n1. **الطابع الخيالي:** جميع بيانات الأطراف والأرقام المرجعية خيالية تدريبية، أُنشئت بإذن صاحب المهمة ولا تمثل كياناً حقيقياً.\\n2. **غياب المستندات الثبوتية:** لا توجد نسخ من الفاتورة INV0081، ولا بوليصة BL008103، ولا الشهادة الجمركية C008109 — أرقام مأخوذة من بيانات الحالة فقط.\\n3. **أسلوب الشحن «بحري»:** مُستنتَج من بيانات الحالة (shipment.mode). لم يُفصَّل في النموذج سوى النص.\\n4. **مربعات الاختيار في المرفقات:** النموذج الأصلي [EG-SCRAP-INSPECTION-FORM#p2:L53-L64] لا يحتوي حقول AcroForm (widgets: [])؛ المربعات رسومية فقط — وُضع النص في مساحة مجاورة دون تأشير.\\n5. **رقم الصفحة:** النموذج الأصلي يحمل «1/2» في الصفحة الأولى و«2/2» في الثانية — محفوظ كما هو.\\n6. **تاريخ الإصدار الأصلي:** 26/11/2024 — محفوظ دون تعديل.\\n\\n---\\n\\n## 6. تنبيه\\n\\n> **⚠ هذه المسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً. لا توجد توقيعات ولا أختام ولا تقديم رسمي.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                        217,
                        213,
                        232
                      ],
                      "text": "شركة الأفق لإعادة التدوير",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        217,
                        349,
                        232
                      ],
                      "text": "العاشر من رمضان - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        217,
                        513,
                        232
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        217,
                        571,
                        232
                      ],
                      "text": "import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        250,
                        213,
                        266
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        250,
                        513,
                        266
                      ],
                      "text": "import@ofok.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        276,
                        213,
                        292
                      ],
                      "text": "شركة الساحل للمعادن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        276,
                        349,
                        292
                      ],
                      "text": "عمّان - شارع الصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        276,
                        513,
                        292
                      ],
                      "text": "00962790001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        276,
                        571,
                        292
                      ],
                      "text": "export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        309,
                        213,
                        325
                      ],
                      "text": "00962790001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        309,
                        513,
                        325
                      ],
                      "text": "export@sahel.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        335,
                        213,
                        351
                      ],
                      "text": "مصنع الساحل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        335,
                        349,
                        351
                      ],
                      "text": "الزرقاء - المنطقة الصناعية",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        335,
                        513,
                        351
                      ],
                      "text": "00962790002222",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        335,
                        571,
                        351
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        368,
                        213,
                        384
                      ],
                      "text": "00962790002222",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        368,
                        513,
                        384
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        127,
                        455
                      ],
                      "text": "خردة نحاس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        129,
                        427,
                        207,
                        455
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        209,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن",
                      "font_size": 9,
                      "align": "right"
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
                      "align": "right"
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
                      "font_size": 9,
                      "align": "right"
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
                        127,
                        484
                      ],
                      "text": "خردة ألمنيوم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        129,
                        456,
                        207,
                        484
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        209,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن",
                      "font_size": 9,
                      "align": "right"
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
                      "align": "right"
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
                      "font_size": 9,
                      "align": "right"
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
                        720,
                        400,
                        740
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة",
                      "font_size": 8,
                      "align": "right"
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
                        214
                      ],
                      "text": "بحري",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        215,
                        463,
                        231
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
                        247
                      ],
                      "text": "2026-10-30",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        264
                      ],
                      "text": "48000 دولار أمريكي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        265,
                        463,
                        281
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
                        297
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
                        210,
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
                        210,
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
                        210,
                        520
                      ],
                      "text": "2026-11-08",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        210,
                        539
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
                        400,
                        750
                      ],
                      "text": "⚠ بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة",
                      "font_size": 8,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Eyp0Vbmqds9dj4GGfFP3c3",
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
        "inputTokens": 232,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113630,
    "cacheReadInputTokens": 113630,
    "cacheWriteInputTokenCount": 232,
    "cacheWriteInputTokens": 232,
    "inputTokens": 1,
    "outputTokens": 5731,
    "serverToolUsage": {},
    "totalTokens": 119594
  },
  "metrics": {
    "latencyMs": 39831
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
            "request_id": "inspection-request-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اكتمال البيانات — مسودة تدريبية\\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | المعرّف |\\n|--------|--------|\\n| بيانات الحالة التدريبية (خيالية) | `read_case` |\\n| النموذج الرسمي (صفحة 1) | `EG-SCRAP-INSPECTION-FORM#p1` |\\n| النموذج الرسمي (صفحة 2) | `EG-SCRAP-INSPECTION-FORM#p2` |\\n\\n---\\n\\n## 2. البيانات المنقولة والمصادر\\n\\n### أ. المستورد\\n- **الاسم:** شركة الأفق لإعادة التدوير — *من بيانات الحالة*\\n- **العنوان:** العاشر من رمضان - المنطقة الصناعية — *من بيانات الحالة*\\n- **التليفون:** 01000001111 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** import@ofok.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L14-L23] (أسطر «المستورد»)\\n\\n### ب. المصدر\\n- **الاسم:** شركة الساحل للمعادن — *من بيانات الحالة*\\n- **العنوان:** عمّان - شارع الصناعة — *من بيانات الحالة*\\n- **التليفون:** 00962790001111 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** export@sahel.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L24-L33] (أسطر «المصدر»)\\n\\n### ج. المنتج\\n- **الاسم:** مصنع الساحل — *من بيانات الحالة*\\n- **العنوان:** الزرقاء - المنطقة الصناعية — *من بيانات الحالة*\\n- **التليفون:** 00962790002222 — *من بيانات الحالة*\\n- **البريد الإلكتروني:** factory@sahel.example — *من بيانات الحالة*\\n- **الحقول في النموذج:** [EG-SCRAP-INSPECTION-FORM#p1:L34-L43] (أسطر «المنتج»)\\n\\n### د. بيانات العينات (صفحة 1)\\nالنموذج يحتوي جدول «بيان ووصف العينات» [EG-SCRAP-INSPECTION-FORM#p1:L44-L47] بأعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات.\\n\\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\\n|-------|--------|--------|--------------|--------|----------|\\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\\n\\nالبيانات مستمدة من بيانات الحالة (samples[0] و samples[1]).\\n\\n### هـ. بيانات الشحنة (صفحة 2)\\nالحقول المقابلة في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\\n\\n| الحقل | القيمة |\\n|-------|--------|\\n| ميناء الشحن | العقبة |\\n| ميناء الوصول | نويبع |\\n| أسلوب الشحن | بحري |\\n| رقم الفاتورة | INV0081 |\\n| تاريخ الفاتورة | 2026-10-30 |\\n| قيمة الفاتورة | 48000 دولار أمريكي |\\n| رقم بوليصة الشحن | BL008103 |\\n| رقم الشهادة الجمركية | C008109 |\\n\\n### و. مقدم الطلب (صفحة 2)\\nالحقول المقابلة: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\\n\\n| الحقل | القيمة |\\n|-------|--------|\\n| الاسم | منى عادل منصور |\\n| الوظيفة | مديرة الاستيراد |\\n| التليفون | 01000001111 |\\n| التاريخ | 2026-11-08 |\\n| التوقيع | *متروك فارغاً — مسودة غير موقعة* |\\n\\n---\\n\\n## 3. الأجزاء المتروكة بدون تعبئة\\n\\nبموجب التعليمات، لم تُعبَّأ الأجزاء التالية:\\n\\n| القسم | السبب |\\n|-------|-------|\\n| توقيع مقدم الطلب | مسودة غير موقعة؛ لا يُنشأ توقيع |\\n| خانة «المدير الفني» وخانة «المدير التنفيذي» (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\\n| خانة «السيد الأستاذ / مدير الخزينة» وما يليها من رسوم (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\\n| المبلغ في جملة «برجاء تحصيل مبلغ» | لا يُنشأ فاتورة أو رسوم |\\n\\n---\\n\\n## 4. قسم المرفقات (صفحة 2)\\n\\nالنموذج يتضمن قائمة مرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\\n- الفاتورة\\n- البوليصة\\n- بيان العبوة\\n- التفويض\\n- شهادات التبخير قبل الشحن وعند الوصول\\n- أخرى\\n\\n**الحالة:** لم يُؤشَّر أي مرفق لأن بيانات الحالة تنص صراحةً على أنه «لا توجد مستندات إثبات مرفقة». لم تُضَف أي علامة أو ✓ لأي منها.\\n\\n---\\n\\n## 5. حدود الأدلة والبيانات\\n\\n1. **الطابع الخيالي:** جميع بيانات الأطراف والأرقام المرجعية خيالية تدريبية، أُنشئت بإذن صاحب المهمة ولا تمثل كياناً حقيقياً.\\n2. **غياب المستندات الثبوتية:** لا توجد نسخ من الفاتورة INV0081، ولا بوليصة BL008103، ولا الشهادة الجمركية C008109 — أرقام مأخوذة من بيانات الحالة فقط.\\n3. **أسلوب الشحن «بحري»:** مُستنتَج من بيانات الحالة (shipment.mode). لم يُفصَّل في النموذج سوى النص.\\n4. **مربعات الاختيار في المرفقات:** النموذج الأصلي [EG-SCRAP-INSPECTION-FORM#p2:L53-L64] لا يحتوي حقول AcroForm (widgets: [])؛ المربعات رسومية فقط — وُضع النص في مساحة مجاورة دون تأشير.\\n5. **رقم الصفحة:** النموذج الأصلي يحمل «1/2» في الصفحة الأولى و«2/2» في الثانية — محفوظ كما هو.\\n6. **تاريخ الإصدار الأصلي:** 26/11/2024 — محفوظ دون تعديل.\\n\\n---\\n\\n## 6. تنبيه\\n\\n> **⚠ هذه المسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً. لا توجد توقيعات ولا أختام ولا تقديم رسمي.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                      217,
                      213,
                      232
                    ],
                    "text": "شركة الأفق لإعادة التدوير",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      217,
                      349,
                      232
                    ],
                    "text": "العاشر من رمضان - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      217,
                      513,
                      232
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      217,
                      571,
                      232
                    ],
                    "text": "import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      250,
                      213,
                      266
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      250,
                      513,
                      266
                    ],
                    "text": "import@ofok.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      276,
                      213,
                      292
                    ],
                    "text": "شركة الساحل للمعادن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      276,
                      349,
                      292
                    ],
                    "text": "عمّان - شارع الصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      276,
                      513,
                      292
                    ],
                    "text": "00962790001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      276,
                      571,
                      292
                    ],
                    "text": "export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      309,
                      213,
                      325
                    ],
                    "text": "00962790001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      309,
                      513,
                      325
                    ],
                    "text": "export@sahel.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      335,
                      213,
                      351
                    ],
                    "text": "مصنع الساحل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      335,
                      349,
                      351
                    ],
                    "text": "الزرقاء - المنطقة الصناعية",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      335,
                      513,
                      351
                    ],
                    "text": "00962790002222",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      335,
                      571,
                      351
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      368,
                      213,
                      384
                    ],
                    "text": "00962790002222",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      368,
                      513,
                      384
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      127,
                      455
                    ],
                    "text": "خردة نحاس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      129,
                      427,
                      207,
                      455
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      209,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن",
                    "font_size": 9,
                    "align": "right"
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
                    "align": "right"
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
                    "font_size": 9,
                    "align": "right"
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
                      127,
                      484
                    ],
                    "text": "خردة ألمنيوم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      129,
                      456,
                      207,
                      484
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      209,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن",
                    "font_size": 9,
                    "align": "right"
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
                    "align": "right"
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
                    "font_size": 9,
                    "align": "right"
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
                      720,
                      400,
                      740
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة",
                    "font_size": 8,
                    "align": "right"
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
                      214
                    ],
                    "text": "بحري",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      215,
                      463,
                      231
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
                      247
                    ],
                    "text": "2026-10-30",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      264
                    ],
                    "text": "48000 دولار أمريكي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      265,
                      463,
                      281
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
                      297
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
                      210,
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
                      210,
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
                      210,
                      520
                    ],
                    "text": "2026-11-08",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      210,
                      539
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
                      400,
                      750
                    ],
                    "text": "⚠ بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة",
                    "font_size": 8,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Eyp0Vbmqds9dj4GGfFP3c3",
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
          "toolUseId": "tooluse_Eyp0Vbmqds9dj4GGfFP3c3",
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
    "input_tokens": 120060,
    "output_tokens": 4703,
    "total_tokens": 124763,
    "provider_total_tokens": 124763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113862,
    "cache_write_input_tokens": 6197
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.05321168799992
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
              "request_id": "inspection-request-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة اكتمال البيانات — مسودة تدريبية\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية (خيالية) | read_case |\n| النموذج الرسمي (صفحة 1) | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي (صفحة 2) | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة والمصادر\n\n### أ. المستورد\n- **الاسم:** شركة الأفق لإعادة التدوير\n- **العنوان:** العاشر من رمضان - المنطقة الصناعية\n- **التليفون:** 01000001111\n- **البريد الإلكتروني:** import@ofok.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n\n### ب. المصدر\n- **الاسم:** شركة الساحل للمعادن\n- **العنوان:** عمّان - شارع الصناعة\n- **التليفون:** 00962790001111\n- **البريد الإلكتروني:** export@sahel.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n\n### ج. المنتج\n- **الاسم:** مصنع الساحل\n- **العنوان:** الزرقاء - المنطقة الصناعية\n- **التليفون:** 00962790002222\n- **البريد الإلكتروني:** factory@sahel.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n\n### د. بيانات العينات (صفحة 1)\nجدول العينات [EG-SCRAP-INSPECTION-FORM#p1:L44-L47] بأعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات.\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحنة (صفحة 2)\nمقابل: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب (صفحة 2)\nمقابل: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | متروك فارغاً — مسودة غير موقعة |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة؛ لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة وما يليها من رسوم (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ فاتورة أو رسوم |\n\n---\n\n## 4. قسم المرفقات (صفحة 2)\n\nقائمة المرفقات في النموذج [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص صراحةً: \"لا توجد مستندات إثبات مرفقة\".\nالمربعات في النموذج رسومية (لا توجد حقول AcroForm في النموذج الأصلي)، لذا لم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية ولا تمثل كياناً حقيقياً [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **غياب المستندات الثبوتية:** لا توجد نسخ من الفاتورة INV0081 أو البوليصة BL008103 أو الشهادة الجمركية C008109 — أرقام مأخوذة من بيانات الحالة فقط.\n3. **حقول النموذج:** النموذج لا يحتوي على حقول AcroForm قابلة للتعبئة؛ البيانات وُضعت كطبقات نص (overlays) على المساحات المحددة بالجداول.\n4. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n5. **صف العينة الخالي رقم 1 في النموذج:** النموذج يتضمن صف رأس العينات ثم صفوفاً فارغة؛ استُخدم الصفان الأولان للعينتين الموجودتين في بيانات الحالة فقط.\n\n---\n\n## 6. تنبيه\n\n> **هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي.**\n"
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
                        217,
                        213,
                        233
                      ],
                      "text": "شركة الأفق لإعادة التدوير",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        217,
                        349,
                        233
                      ],
                      "text": "العاشر من رمضان - المنطقة الصناعية",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        217,
                        513,
                        233
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        217,
                        571,
                        233
                      ],
                      "text": "import@ofok.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        250,
                        213,
                        266
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        250,
                        513,
                        266
                      ],
                      "text": "import@ofok.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        276,
                        213,
                        292
                      ],
                      "text": "شركة الساحل للمعادن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        276,
                        349,
                        292
                      ],
                      "text": "عمان - شارع الصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        276,
                        513,
                        292
                      ],
                      "text": "00962790001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        276,
                        571,
                        292
                      ],
                      "text": "export@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        309,
                        213,
                        325
                      ],
                      "text": "00962790001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        309,
                        513,
                        325
                      ],
                      "text": "export@sahel.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        335,
                        213,
                        351
                      ],
                      "text": "مصنع الساحل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        335,
                        349,
                        351
                      ],
                      "text": "الزرقاء - المنطقة الصناعية",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        350,
                        335,
                        513,
                        351
                      ],
                      "text": "00962790002222",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        514,
                        335,
                        571,
                        351
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        368,
                        213,
                        384
                      ],
                      "text": "00962790002222",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        214,
                        368,
                        513,
                        384
                      ],
                      "text": "factory@sahel.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        127,
                        455
                      ],
                      "text": "خردة نحاس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        129,
                        427,
                        207,
                        455
                      ],
                      "text": "الاردن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        209,
                        427,
                        304,
                        455
                      ],
                      "text": "12 طن",
                      "font_size": 9,
                      "align": "right"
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
                      "align": "right"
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
                      "font_size": 9,
                      "align": "right"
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
                        127,
                        484
                      ],
                      "text": "خردة الومنيوم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        129,
                        456,
                        207,
                        484
                      ],
                      "text": "الاردن",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        209,
                        456,
                        304,
                        484
                      ],
                      "text": "8 طن",
                      "font_size": 9,
                      "align": "right"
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
                      "align": "right"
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
                      "font_size": 9,
                      "align": "right"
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
                        718,
                        400,
                        734
                      ],
                      "text": "** بيانات تدريبية خيالية - لا تمثل واقعة حقيقية - مسودة غير موقعة **",
                      "font_size": 8,
                      "align": "right"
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
                        214
                      ],
                      "text": "بحري",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        215,
                        463,
                        231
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
                        247
                      ],
                      "text": "2026-10-30",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        264
                      ],
                      "text": "48000 دولار امريكي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        265,
                        463,
                        281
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
                        297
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
                        210,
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
                        210,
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
                        210,
                        520
                      ],
                      "text": "2026-11-08",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        522,
                        210,
                        539
                      ],
                      "text": "01000001111",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        733,
                        400,
                        749
                      ],
                      "text": "** بيانات تدريبية خيالية - لا تمثل واقعة حقيقية - مسودة غير موقعة **",
                      "font_size": 8,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_nuJMUvOpN2Jvod3rlzjtxe",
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
        "inputTokens": 6197,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113862,
    "cacheReadInputTokens": 113862,
    "cacheWriteInputTokenCount": 6197,
    "cacheWriteInputTokens": 6197,
    "inputTokens": 1,
    "outputTokens": 4703,
    "serverToolUsage": {},
    "totalTokens": 124763
  },
  "metrics": {
    "latencyMs": 27427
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
            "request_id": "inspection-request-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة اكتمال البيانات — مسودة تدريبية\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية (خيالية) | read_case |\n| النموذج الرسمي (صفحة 1) | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي (صفحة 2) | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة والمصادر\n\n### أ. المستورد\n- **الاسم:** شركة الأفق لإعادة التدوير\n- **العنوان:** العاشر من رمضان - المنطقة الصناعية\n- **التليفون:** 01000001111\n- **البريد الإلكتروني:** import@ofok.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n\n### ب. المصدر\n- **الاسم:** شركة الساحل للمعادن\n- **العنوان:** عمّان - شارع الصناعة\n- **التليفون:** 00962790001111\n- **البريد الإلكتروني:** export@sahel.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n\n### ج. المنتج\n- **الاسم:** مصنع الساحل\n- **العنوان:** الزرقاء - المنطقة الصناعية\n- **التليفون:** 00962790002222\n- **البريد الإلكتروني:** factory@sahel.example\n- الحقول مقابل: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n\n### د. بيانات العينات (صفحة 1)\nجدول العينات [EG-SCRAP-INSPECTION-FORM#p1:L44-L47] بأعمدة: الصنف / المنشأ / الكمية / عدد الحاويات / المرجع / ملاحظات.\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحنة (صفحة 2)\nمقابل: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب (صفحة 2)\nمقابل: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | متروك فارغاً — مسودة غير موقعة |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة؛ لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة وما يليها من رسوم (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ فاتورة أو رسوم |\n\n---\n\n## 4. قسم المرفقات (صفحة 2)\n\nقائمة المرفقات في النموذج [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص صراحةً: \"لا توجد مستندات إثبات مرفقة\".\nالمربعات في النموذج رسومية (لا توجد حقول AcroForm في النموذج الأصلي)، لذا لم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية ولا تمثل كياناً حقيقياً [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **غياب المستندات الثبوتية:** لا توجد نسخ من الفاتورة INV0081 أو البوليصة BL008103 أو الشهادة الجمركية C008109 — أرقام مأخوذة من بيانات الحالة فقط.\n3. **حقول النموذج:** النموذج لا يحتوي على حقول AcroForm قابلة للتعبئة؛ البيانات وُضعت كطبقات نص (overlays) على المساحات المحددة بالجداول.\n4. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n5. **صف العينة الخالي رقم 1 في النموذج:** النموذج يتضمن صف رأس العينات ثم صفوفاً فارغة؛ استُخدم الصفان الأولان للعينتين الموجودتين في بيانات الحالة فقط.\n\n---\n\n## 6. تنبيه\n\n> **هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي.**\n"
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
                      217,
                      213,
                      233
                    ],
                    "text": "شركة الأفق لإعادة التدوير",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      217,
                      349,
                      233
                    ],
                    "text": "العاشر من رمضان - المنطقة الصناعية",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      217,
                      513,
                      233
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      217,
                      571,
                      233
                    ],
                    "text": "import@ofok.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      250,
                      213,
                      266
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      250,
                      513,
                      266
                    ],
                    "text": "import@ofok.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      276,
                      213,
                      292
                    ],
                    "text": "شركة الساحل للمعادن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      276,
                      349,
                      292
                    ],
                    "text": "عمان - شارع الصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      276,
                      513,
                      292
                    ],
                    "text": "00962790001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      276,
                      571,
                      292
                    ],
                    "text": "export@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      309,
                      213,
                      325
                    ],
                    "text": "00962790001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      309,
                      513,
                      325
                    ],
                    "text": "export@sahel.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      335,
                      213,
                      351
                    ],
                    "text": "مصنع الساحل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      335,
                      349,
                      351
                    ],
                    "text": "الزرقاء - المنطقة الصناعية",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      350,
                      335,
                      513,
                      351
                    ],
                    "text": "00962790002222",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      514,
                      335,
                      571,
                      351
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      368,
                      213,
                      384
                    ],
                    "text": "00962790002222",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      214,
                      368,
                      513,
                      384
                    ],
                    "text": "factory@sahel.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      127,
                      455
                    ],
                    "text": "خردة نحاس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      129,
                      427,
                      207,
                      455
                    ],
                    "text": "الاردن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      209,
                      427,
                      304,
                      455
                    ],
                    "text": "12 طن",
                    "font_size": 9,
                    "align": "right"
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
                    "align": "right"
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
                    "font_size": 9,
                    "align": "right"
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
                      127,
                      484
                    ],
                    "text": "خردة الومنيوم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      129,
                      456,
                      207,
                      484
                    ],
                    "text": "الاردن",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      209,
                      456,
                      304,
                      484
                    ],
                    "text": "8 طن",
                    "font_size": 9,
                    "align": "right"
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
                    "align": "right"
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
                    "font_size": 9,
                    "align": "right"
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
                      718,
                      400,
                      734
                    ],
                    "text": "** بيانات تدريبية خيالية - لا تمثل واقعة حقيقية - مسودة غير موقعة **",
                    "font_size": 8,
                    "align": "right"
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
                      214
                    ],
                    "text": "بحري",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      215,
                      463,
                      231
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
                      247
                    ],
                    "text": "2026-10-30",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      264
                    ],
                    "text": "48000 دولار امريكي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      265,
                      463,
                      281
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
                      297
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
                      210,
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
                      210,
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
                      210,
                      520
                    ],
                    "text": "2026-11-08",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      522,
                      210,
                      539
                    ],
                    "text": "01000001111",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      733,
                      400,
                      749
                    ],
                    "text": "** بيانات تدريبية خيالية - لا تمثل واقعة حقيقية - مسودة غير موقعة **",
                    "font_size": 8,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_nuJMUvOpN2Jvod3rlzjtxe",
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
          "toolUseId": "tooluse_nuJMUvOpN2Jvod3rlzjtxe",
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
    "input_tokens": 132187,
    "output_tokens": 247,
    "total_tokens": 132434,
    "provider_total_tokens": 132434,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 120059,
    "cache_write_input_tokens": 12127
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.020383516000038
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في الـ rect — الإحداثيات y في PDF تُحسب من الأسفل إلى الأعلى، لكن rect يجب أن تكون x0 < x1 و y0 < y1. دعني أراجع الإحداثيات من الفحص: y0 يجب أن يكون أصغر من y1. لكن ارتفاع الصفحة 792 نقطة والنصوص في النموذج موضوعة بـ rect [x_left, y_top, x_right, y_bottom]. المشكلة قد تكون في overlays يسمح بـ 100 overlay فقط وعدد overlays الحالي أكثر. دعني أحسب وأقلل:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_aQ1bstQcWrYc08oNW7wm7F",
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
        "inputTokens": 12127,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 120059,
    "cacheReadInputTokens": 120059,
    "cacheWriteInputTokenCount": 12127,
    "cacheWriteInputTokens": 12127,
    "inputTokens": 1,
    "outputTokens": 247,
    "serverToolUsage": {},
    "totalTokens": 132434
  },
  "metrics": {
    "latencyMs": 3595
  }
}
```

### Model text, verbatim

المشكلة في الـ rect — الإحداثيات y في PDF تُحسب من الأسفل إلى الأعلى، لكن rect يجب أن تكون x0 < x1 و y0 < y1. دعني أراجع الإحداثيات من الفحص: y0 يجب أن يكون أصغر من y1. لكن ارتفاع الصفحة 792 نقطة والنصوص في النموذج موضوعة بـ rect [x_left, y_top, x_right, y_bottom]. المشكلة قد تكون في overlays يسمح بـ 100 overlay فقط وعدد overlays الحالي أكثر. دعني أحسب وأقلل:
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
        "text": "المشكلة في الـ rect — الإحداثيات y في PDF تُحسب من الأسفل إلى الأعلى، لكن rect يجب أن تكون x0 < x1 و y0 < y1. دعني أراجع الإحداثيات من الفحص: y0 يجب أن يكون أصغر من y1. لكن ارتفاع الصفحة 792 نقطة والنصوص في النموذج موضوعة بـ rect [x_left, y_top, x_right, y_bottom]. المشكلة قد تكون في overlays يسمح بـ 100 overlay فقط وعدد overlays الحالي أكثر. دعني أحسب وأقلل:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_aQ1bstQcWrYc08oNW7wm7F",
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
          "toolUseId": "tooluse_aQ1bstQcWrYc08oNW7wm7F",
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
    "input_tokens": 132471,
    "output_tokens": 11192,
    "total_tokens": 143663,
    "provider_total_tokens": 143663,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 132186,
    "cache_write_input_tokens": 284
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 71.67818326400038
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة مرتبطة على الأرجح بعدد الـ overlays (49 overlay) وهو أقل من 100. المشكلة قد تكون في الـ rect coordinates — يجب أن تكون y0 < y1 (أصغر قيمة Y أولاً). في النموذج، نظام الإحداثيات من الأسفل (0) إلى الأعلى (792)، وبما أن النصوص في الأعلى تكون قيمة y أصغر في نظام \"top-down\"، لكن في PDF يكون y من الأسفل. دعني أحسب rect بشكل صحيح: المساحات الفارغة في النموذج للكتابة فيها تقع في المناطق بين خطوط الجدول.\n\nمن بيانات الفحص: خطوط المستورد تبدأ من y≈231.5 (خط أعلى المستورد) إلى y≈267 (خط أسفله). في PDF يكون y من الأسفل، لذا rect يكون [x0, y_bottom_in_pdf, x1, y_top_in_pdf]. لكن الـ API يطلب rect بصيغة [x0, y0, x1, y1] من أعلى اليسار. دعني أجرب بحساب المساحة الصحيحة مع تقليل عدد overlays ودمج بعضها:"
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
                        233,
                        571,
                        250
                      ],
                      "text": "شركة الأفق لإعادة التدوير         العاشر من رمضان - المنطقة الصناعية         01000001111         import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        250,
                        571,
                        267
                      ],
                      "text": "01000001111                     import@ofok.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        571,
                        309
                      ],
                      "text": "شركة الساحل للمعادن         عمان - شارع الصناعة         00962790001111         export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        309,
                        571,
                        326
                      ],
                      "text": "00962790001111                  export@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        351,
                        571,
                        368
                      ],
                      "text": "مصنع الساحل         الزرقاء - المنطقة الصناعية         00962790002222         factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        368,
                        571,
                        385
                      ],
                      "text": "00962790002222                  factory@sahel.example"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        411,
                        571,
                        427
                      ],
                      "text": "الصنف          المنشأ         الكمية      عدد حاويات    المرجع       ملاحظات"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        571,
                        456
                      ],
                      "text": "خردة نحاس    الأردن    12 طن    1    SCRAP-081-A    مفروزة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        571,
                        485
                      ],
                      "text": "خردة ألمنيوم    الأردن    8 طن    1    SCRAP-081-B    مفروزة"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        42,
                        720,
                        571,
                        736
                      ],
                      "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        181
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
                        198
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
                        215
                      ],
                      "text": "بحري"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        215,
                        463,
                        231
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
                        248
                      ],
                      "text": "2026-10-30"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        264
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
                        281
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
                        297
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
                        560,
                        466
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
                        560,
                        484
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
                        560,
                        521
                      ],
                      "text": "2026-11-08"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 2,
                      "rect": [
                        44,
                        521,
                        560,
                        539
                      ],
                      "text": "01000001111"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 2,
                      "rect": [
                        42,
                        733,
                        571,
                        749
                      ],
                      "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "inspection-request-v1",
              "texts": [
                {
                  "content": "# مراجعة اكتمال البيانات — مسودة تدريبية\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية (خيالية) | read_case |\n| النموذج الرسمي صفحة 1 | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي صفحة 2 | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة ومصادرها\n\n### أ. المستورد\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n- الاسم: شركة الأفق لإعادة التدوير\n- العنوان: العاشر من رمضان - المنطقة الصناعية\n- التليفون: 01000001111\n- البريد الإلكتروني: import@ofok.example\n\n### ب. المصدر\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n- الاسم: شركة الساحل للمعادن\n- العنوان: عمّان - شارع الصناعة\n- التليفون: 00962790001111\n- البريد الإلكتروني: export@sahel.example\n\n### ج. المنتج\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n- الاسم: مصنع الساحل\n- العنوان: الزرقاء - المنطقة الصناعية\n- التليفون: 00962790002222\n- البريد الإلكتروني: factory@sahel.example\n\n### د. بيانات العينات\nجدول العينات [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]:\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحن\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | متروك فارغاً — مسودة غير موقعة |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة وما يليها من رسوم (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ فاتورة أو رسوم |\n\n---\n\n## 4. قسم المرفقات (صفحة 2)\nقائمة المرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص صراحة: \"لا توجد مستندات إثبات مرفقة\".\nالمربعات في النموذج رسومية (لا توجد حقول AcroForm) ولم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **غياب المستندات الثبوتية:** لا توجد نسخ فاتورة INV0081 أو بوليصة BL008103 أو شهادة C008109 — أرقام من بيانات الحالة فقط.\n3. **حقول النموذج:** النموذج لا يحتوي على حقول AcroForm (widgets: []) — وضعت البيانات كطبقات نص (overlays).\n4. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n5. **رقم الجدول:** وضعت العينتان في الصفين الأوليين من جدول العينات فقط.\n6. **النموذج ليس فيه حقل رقم طلب مسبق:** لم يرد رقم طلب في بيانات الحالة.\n\n---\n\n## 6. تنبيه\n\n> **⋆ هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي ⋆**\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LxbkpnODt8Dpk419rliLNB",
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
        "inputTokens": 284,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132186,
    "cacheReadInputTokens": 132186,
    "cacheWriteInputTokenCount": 284,
    "cacheWriteInputTokens": 284,
    "inputTokens": 1,
    "outputTokens": 11192,
    "serverToolUsage": {},
    "totalTokens": 143663
  },
  "metrics": {
    "latencyMs": 70953
  }
}
```

### Model text, verbatim

المشكلة مرتبطة على الأرجح بعدد الـ overlays (49 overlay) وهو أقل من 100. المشكلة قد تكون في الـ rect coordinates — يجب أن تكون y0 < y1 (أصغر قيمة Y أولاً). في النموذج، نظام الإحداثيات من الأسفل (0) إلى الأعلى (792)، وبما أن النصوص في الأعلى تكون قيمة y أصغر في نظام "top-down"، لكن في PDF يكون y من الأسفل. دعني أحسب rect بشكل صحيح: المساحات الفارغة في النموذج للكتابة فيها تقع في المناطق بين خطوط الجدول.

من بيانات الفحص: خطوط المستورد تبدأ من y≈231.5 (خط أعلى المستورد) إلى y≈267 (خط أسفله). في PDF يكون y من الأسفل، لذا rect يكون [x0, y_bottom_in_pdf, x1, y_top_in_pdf]. لكن الـ API يطلب rect بصيغة [x0, y0, x1, y1] من أعلى اليسار. دعني أجرب بحساب المساحة الصحيحة مع تقليل عدد overlays ودمج بعضها:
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
        "text": "المشكلة مرتبطة على الأرجح بعدد الـ overlays (49 overlay) وهو أقل من 100. المشكلة قد تكون في الـ rect coordinates — يجب أن تكون y0 < y1 (أصغر قيمة Y أولاً). في النموذج، نظام الإحداثيات من الأسفل (0) إلى الأعلى (792)، وبما أن النصوص في الأعلى تكون قيمة y أصغر في نظام \"top-down\"، لكن في PDF يكون y من الأسفل. دعني أحسب rect بشكل صحيح: المساحات الفارغة في النموذج للكتابة فيها تقع في المناطق بين خطوط الجدول.\n\nمن بيانات الفحص: خطوط المستورد تبدأ من y≈231.5 (خط أعلى المستورد) إلى y≈267 (خط أسفله). في PDF يكون y من الأسفل، لذا rect يكون [x0, y_bottom_in_pdf, x1, y_top_in_pdf]. لكن الـ API يطلب rect بصيغة [x0, y0, x1, y1] من أعلى اليسار. دعني أجرب بحساب المساحة الصحيحة مع تقليل عدد overlays ودمج بعضها:"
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
                      233,
                      571,
                      250
                    ],
                    "text": "شركة الأفق لإعادة التدوير         العاشر من رمضان - المنطقة الصناعية         01000001111         import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      250,
                      571,
                      267
                    ],
                    "text": "01000001111                     import@ofok.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      571,
                      309
                    ],
                    "text": "شركة الساحل للمعادن         عمان - شارع الصناعة         00962790001111         export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      309,
                      571,
                      326
                    ],
                    "text": "00962790001111                  export@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      351,
                      571,
                      368
                    ],
                    "text": "مصنع الساحل         الزرقاء - المنطقة الصناعية         00962790002222         factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      368,
                      571,
                      385
                    ],
                    "text": "00962790002222                  factory@sahel.example"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      411,
                      571,
                      427
                    ],
                    "text": "الصنف          المنشأ         الكمية      عدد حاويات    المرجع       ملاحظات"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      571,
                      456
                    ],
                    "text": "خردة نحاس    الأردن    12 طن    1    SCRAP-081-A    مفروزة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      571,
                      485
                    ],
                    "text": "خردة ألمنيوم    الأردن    8 طن    1    SCRAP-081-B    مفروزة"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      42,
                      720,
                      571,
                      736
                    ],
                    "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      181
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
                      198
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
                      215
                    ],
                    "text": "بحري"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      215,
                      463,
                      231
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
                      248
                    ],
                    "text": "2026-10-30"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      264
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
                      281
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
                      297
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
                      560,
                      466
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
                      560,
                      484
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
                      560,
                      521
                    ],
                    "text": "2026-11-08"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 2,
                    "rect": [
                      44,
                      521,
                      560,
                      539
                    ],
                    "text": "01000001111"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 2,
                    "rect": [
                      42,
                      733,
                      571,
                      749
                    ],
                    "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "inspection-request-v1",
            "texts": [
              {
                "content": "# مراجعة اكتمال البيانات — مسودة تدريبية\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية (خيالية) | read_case |\n| النموذج الرسمي صفحة 1 | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي صفحة 2 | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة ومصادرها\n\n### أ. المستورد\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n- الاسم: شركة الأفق لإعادة التدوير\n- العنوان: العاشر من رمضان - المنطقة الصناعية\n- التليفون: 01000001111\n- البريد الإلكتروني: import@ofok.example\n\n### ب. المصدر\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n- الاسم: شركة الساحل للمعادن\n- العنوان: عمّان - شارع الصناعة\n- التليفون: 00962790001111\n- البريد الإلكتروني: export@sahel.example\n\n### ج. المنتج\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n- الاسم: مصنع الساحل\n- العنوان: الزرقاء - المنطقة الصناعية\n- التليفون: 00962790002222\n- البريد الإلكتروني: factory@sahel.example\n\n### د. بيانات العينات\nجدول العينات [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]:\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | 8 طن | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحن\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | 48000 دولار أمريكي |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | متروك فارغاً — مسودة غير موقعة |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة وما يليها من رسوم (صفحة 2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | خانة موظف وإجراء مالي |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ فاتورة أو رسوم |\n\n---\n\n## 4. قسم المرفقات (صفحة 2)\nقائمة المرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص صراحة: \"لا توجد مستندات إثبات مرفقة\".\nالمربعات في النموذج رسومية (لا توجد حقول AcroForm) ولم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **غياب المستندات الثبوتية:** لا توجد نسخ فاتورة INV0081 أو بوليصة BL008103 أو شهادة C008109 — أرقام من بيانات الحالة فقط.\n3. **حقول النموذج:** النموذج لا يحتوي على حقول AcroForm (widgets: []) — وضعت البيانات كطبقات نص (overlays).\n4. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n5. **رقم الجدول:** وضعت العينتان في الصفين الأوليين من جدول العينات فقط.\n6. **النموذج ليس فيه حقل رقم طلب مسبق:** لم يرد رقم طلب في بيانات الحالة.\n\n---\n\n## 6. تنبيه\n\n> **⋆ هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي ⋆**\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LxbkpnODt8Dpk419rliLNB",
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
          "toolUseId": "tooluse_LxbkpnODt8Dpk419rliLNB",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/inspection_request.pdf",
                    "sha256": "550ca1b4cb17d560c10309431a3fe0ebd6129c687f04c5de98d3a57a04488c7e",
                    "bytes": 2709533
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "be4154de9fbdfa300475ab12680dbb904bc6d9fc3bfc7bd70e1cc536657af0de",
                    "bytes": 5191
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 143990,
    "output_tokens": 28,
    "total_tokens": 144018,
    "provider_total_tokens": 144018,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 132470,
    "cache_write_input_tokens": 11517
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8557700880000993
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
            "toolUseId": "tooluse_9edh9RyxgiXFRrMpdEKWEj",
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
        "inputTokens": 11517,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132470,
    "cacheReadInputTokens": 132470,
    "cacheWriteInputTokenCount": 11517,
    "cacheWriteInputTokens": 11517,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 144018
  },
  "metrics": {
    "latencyMs": 1168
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_9edh9RyxgiXFRrMpdEKWEj",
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
          "toolUseId": "tooluse_9edh9RyxgiXFRrMpdEKWEj",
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
                        "path": "bundle/revision-1/inspection_request.pdf",
                        "sha256": "550ca1b4cb17d560c10309431a3fe0ebd6129c687f04c5de98d3a57a04488c7e",
                        "bytes": 2709533
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "be4154de9fbdfa300475ab12680dbb904bc6d9fc3bfc7bd70e1cc536657af0de",
                        "bytes": 5191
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 144195,
    "output_tokens": 3892,
    "total_tokens": 148087,
    "provider_total_tokens": 148087,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 143987,
    "cache_write_input_tokens": 207
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.30633337099971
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
              "request_id": "inspection-request-v2-correction",
              "expected_revision": 1,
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
                        233,
                        571,
                        250
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "شركة الأفق لإعادة التدوير         العاشر من رمضان - المنطقة الصناعية         01000001111         import@ofok.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        250,
                        571,
                        267
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "01000001111                     import@ofok.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        292,
                        571,
                        309
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "شركة الساحل للمعادن         عمان - شارع الصناعة         00962790001111         export@sahel.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        309,
                        571,
                        326
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "00962790001111                  export@sahel.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        351,
                        571,
                        368
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "مصنع الساحل         الزرقاء - المنطقة الصناعية         00962790002222         factory@sahel.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        368,
                        571,
                        385
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "00962790002222                  factory@sahel.example"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        411,
                        571,
                        427
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "الصنف          المنشأ         الكمية      عدد حاويات    المرجع       ملاحظات"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        427,
                        571,
                        456
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "خردة نحاس    الأردن    12 طن    1    SCRAP-081-A    مفروزة"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        456,
                        571,
                        485
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "خردة ألمنيوم    الأردن    9 طن    1    SCRAP-081-B    مفروزة"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        718,
                        571,
                        736
                      ],
                      "font_size": 8,
                      "align": "center",
                      "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        164,
                        463,
                        181
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "العقبة"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        181,
                        463,
                        198
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "نويبع"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        198,
                        463,
                        215
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "بحري"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        215,
                        463,
                        231
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "INV0081"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        231,
                        463,
                        248
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "2026-10-30"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        248,
                        463,
                        264
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "51000 دولار أمريكي"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        264,
                        463,
                        281
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "BL008103"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        281,
                        463,
                        297
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "C008109"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        447,
                        560,
                        466
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "منى عادل منصور"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        466,
                        560,
                        484
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "مديرة الاستيراد"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        503,
                        560,
                        521
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "2026-11-08"
                    },
                    {
                      "page": 2,
                      "rect": [
                        44,
                        521,
                        560,
                        539
                      ],
                      "font_size": 9,
                      "align": "right",
                      "text": "01000001111"
                    },
                    {
                      "page": 2,
                      "rect": [
                        42,
                        733,
                        571,
                        749
                      ],
                      "font_size": 8,
                      "align": "center",
                      "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة اكتمال البيانات — مسودة تدريبية (مراجعة 2)\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n> **تصحيح مطبَّق:** كمية خردة الألمنيوم عُدِّلت من 8 طن إلى **9 طن**، وقيمة الفاتورة عُدِّلت من 48000 إلى **51000 دولار أمريكي**. جميع البيانات الأخرى ثابتة.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية الخيالية + تصحيح المستخدم | read_case + تصحيح |\n| النموذج الرسمي صفحة 1 | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي صفحة 2 | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة ومصادرها\n\n### أ. المستورد\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | شركة الأفق لإعادة التدوير |\n| العنوان | العاشر من رمضان - المنطقة الصناعية |\n| التليفون | 01000001111 |\n| البريد الإلكتروني | import@ofok.example |\n\n### ب. المصدر\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | شركة الساحل للمعادن |\n| العنوان | عمّان - شارع الصناعة |\n| التليفون | 00962790001111 |\n| البريد الإلكتروني | export@sahel.example |\n\n### ج. المنتج\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | مصنع الساحل |\n| العنوان | الزرقاء - المنطقة الصناعية |\n| التليفون | 00962790002222 |\n| البريد الإلكتروني | factory@sahel.example |\n\n### د. بيانات العينات — صفحة 1\nجدول العينات: [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | **9 طن** *(مُصحَّح)* | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحنة — صفحة 2\nالحقول: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | **51000 دولار أمريكي** *(مُصحَّح)* |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب — صفحة 2\nالحقول: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | *متروك فارغاً — مسودة غير موقعة* |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة والرسوم (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | إجراء مالي — لا تُنشأ فاتورة أو رسوم |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ رسوم |\n\n---\n\n## 4. قسم المرفقات — صفحة 2\n\nقائمة المرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص على «لا توجد مستندات إثبات مرفقة».\nالمربعات رسومية (لا حقول AcroForm في الأصل) ولم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **التصحيح مصدره المستخدم:** كمية الألمنيوم (9 طن) وقيمة الفاتورة (51000 دولار) مصدرهما تصحيح المستخدم المباشر، لا وثيقة مرفقة.\n3. **غياب المستندات الثبوتية:** لا توجد نسخ فعلية من الفاتورة INV0081 أو البوليصة BL008103 أو الشهادة الجمركية C008109 — الأرقام من بيانات الحالة فقط.\n4. **حقول النموذج:** لا يحتوي النموذج على حقول AcroForm؛ البيانات وُضعت كطبقات نص (overlays) على المساحات المحددة بالجداول.\n5. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n6. **رقم طلب سابق:** لم يرد رقم طلب في بيانات الحالة.\n\n---\n\n## 6. تنبيه\n\n> **⋆ هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي ⋆**\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_REjXcPQs0u6RibOCNYwHrN",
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
        "inputTokens": 207,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 143987,
    "cacheReadInputTokens": 143987,
    "cacheWriteInputTokenCount": 207,
    "cacheWriteInputTokens": 207,
    "inputTokens": 1,
    "outputTokens": 3892,
    "serverToolUsage": {},
    "totalTokens": 148087
  },
  "metrics": {
    "latencyMs": 31387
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
            "request_id": "inspection-request-v2-correction",
            "expected_revision": 1,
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
                      233,
                      571,
                      250
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "شركة الأفق لإعادة التدوير         العاشر من رمضان - المنطقة الصناعية         01000001111         import@ofok.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      250,
                      571,
                      267
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "01000001111                     import@ofok.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      292,
                      571,
                      309
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "شركة الساحل للمعادن         عمان - شارع الصناعة         00962790001111         export@sahel.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      309,
                      571,
                      326
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "00962790001111                  export@sahel.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      351,
                      571,
                      368
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "مصنع الساحل         الزرقاء - المنطقة الصناعية         00962790002222         factory@sahel.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      368,
                      571,
                      385
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "00962790002222                  factory@sahel.example"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      411,
                      571,
                      427
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "الصنف          المنشأ         الكمية      عدد حاويات    المرجع       ملاحظات"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      427,
                      571,
                      456
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "خردة نحاس    الأردن    12 طن    1    SCRAP-081-A    مفروزة"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      456,
                      571,
                      485
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "خردة ألمنيوم    الأردن    9 طن    1    SCRAP-081-B    مفروزة"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      718,
                      571,
                      736
                    ],
                    "font_size": 8,
                    "align": "center",
                    "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      164,
                      463,
                      181
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "العقبة"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      181,
                      463,
                      198
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "نويبع"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      198,
                      463,
                      215
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "بحري"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      215,
                      463,
                      231
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "INV0081"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      231,
                      463,
                      248
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "2026-10-30"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      248,
                      463,
                      264
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "51000 دولار أمريكي"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      264,
                      463,
                      281
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "BL008103"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      281,
                      463,
                      297
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "C008109"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      447,
                      560,
                      466
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "منى عادل منصور"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      466,
                      560,
                      484
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "مديرة الاستيراد"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      503,
                      560,
                      521
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "2026-11-08"
                  },
                  {
                    "page": 2,
                    "rect": [
                      44,
                      521,
                      560,
                      539
                    ],
                    "font_size": 9,
                    "align": "right",
                    "text": "01000001111"
                  },
                  {
                    "page": 2,
                    "rect": [
                      42,
                      733,
                      571,
                      749
                    ],
                    "font_size": 8,
                    "align": "center",
                    "text": "*** بيانات تدريبية خيالية — لا تمثل واقعة حقيقية — مسودة غير موقعة ***"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة اكتمال البيانات — مسودة تدريبية (مراجعة 2)\n## نموذج: طلب شهادة فحص لصنف خردة ومخلفات المنتجات F07-01-01/02\n\n> **تصحيح مطبَّق:** كمية خردة الألمنيوم عُدِّلت من 8 طن إلى **9 طن**، وقيمة الفاتورة عُدِّلت من 48000 إلى **51000 دولار أمريكي**. جميع البيانات الأخرى ثابتة.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المعرّف |\n|--------|--------|\n| بيانات الحالة التدريبية الخيالية + تصحيح المستخدم | read_case + تصحيح |\n| النموذج الرسمي صفحة 1 | EG-SCRAP-INSPECTION-FORM |\n| النموذج الرسمي صفحة 2 | EG-SCRAP-INSPECTION-FORM |\n\n---\n\n## 2. البيانات المنقولة ومصادرها\n\n### أ. المستورد\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L14-L23]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | شركة الأفق لإعادة التدوير |\n| العنوان | العاشر من رمضان - المنطقة الصناعية |\n| التليفون | 01000001111 |\n| البريد الإلكتروني | import@ofok.example |\n\n### ب. المصدر\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L24-L33]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | شركة الساحل للمعادن |\n| العنوان | عمّان - شارع الصناعة |\n| التليفون | 00962790001111 |\n| البريد الإلكتروني | export@sahel.example |\n\n### ج. المنتج\nالحقول في النموذج: [EG-SCRAP-INSPECTION-FORM#p1:L34-L43]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | مصنع الساحل |\n| العنوان | الزرقاء - المنطقة الصناعية |\n| التليفون | 00962790002222 |\n| البريد الإلكتروني | factory@sahel.example |\n\n### د. بيانات العينات — صفحة 1\nجدول العينات: [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]\n\n| الصنف | المنشأ | الكمية | عدد الحاويات | المرجع | ملاحظات |\n|-------|--------|--------|--------------|--------|----------|\n| خردة نحاس | الأردن | 12 طن | 1 | SCRAP-081-A | مفروزة |\n| خردة ألمنيوم | الأردن | **9 طن** *(مُصحَّح)* | 1 | SCRAP-081-B | مفروزة |\n\n### هـ. بيانات الشحنة — صفحة 2\nالحقول: [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]\n\n| الحقل | القيمة |\n|-------|--------|\n| ميناء الشحن | العقبة |\n| ميناء الوصول | نويبع |\n| أسلوب الشحن | بحري |\n| رقم الفاتورة | INV0081 |\n| تاريخ الفاتورة | 2026-10-30 |\n| قيمة الفاتورة | **51000 دولار أمريكي** *(مُصحَّح)* |\n| رقم بوليصة الشحن | BL008103 |\n| رقم الشهادة الجمركية | C008109 |\n\n### و. مقدم الطلب — صفحة 2\nالحقول: [EG-SCRAP-INSPECTION-FORM#p2:L60-L78]\n\n| الحقل | القيمة |\n|-------|--------|\n| الاسم | منى عادل منصور |\n| الوظيفة | مديرة الاستيراد |\n| التليفون | 01000001111 |\n| التاريخ | 2026-11-08 |\n| التوقيع | *متروك فارغاً — مسودة غير موقعة* |\n\n---\n\n## 3. الأجزاء المتروكة بدون تعبئة\n\n| القسم | السبب |\n|-------|-------|\n| توقيع مقدم الطلب | مسودة غير موقعة — لا يُنشأ توقيع |\n| خانتا المدير الفني والمدير التنفيذي (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L84-L90] | أجزاء خاصة بالموظفين |\n| خانة مدير الخزينة والرسوم (ص2) [EG-SCRAP-INSPECTION-FORM#p2:L92-L104] | إجراء مالي — لا تُنشأ فاتورة أو رسوم |\n| المبلغ في \"برجاء تحصيل مبلغ\" | لا تُنشأ رسوم |\n\n---\n\n## 4. قسم المرفقات — صفحة 2\n\nقائمة المرفقات [EG-SCRAP-INSPECTION-FORM#p2:L53-L64]:\n- الفاتورة\n- البوليصة\n- بيان العبوة\n- التفويض\n- شهادات التبخير قبل الشحن وعند الوصول\n- أخرى\n\n**الحالة:** لم يُؤشَّر أي مرفق؛ بيانات الحالة تنص على «لا توجد مستندات إثبات مرفقة».\nالمربعات رسومية (لا حقول AcroForm في الأصل) ولم يُضَف أي تأشير.\n\n---\n\n## 5. حدود الأدلة والبيانات\n\n1. **الطابع الخيالي:** جميع بيانات الأطراف خيالية تدريبية [EG-SCRAP-INSPECTION-FORM#p1:L1-L5].\n2. **التصحيح مصدره المستخدم:** كمية الألمنيوم (9 طن) وقيمة الفاتورة (51000 دولار) مصدرهما تصحيح المستخدم المباشر، لا وثيقة مرفقة.\n3. **غياب المستندات الثبوتية:** لا توجد نسخ فعلية من الفاتورة INV0081 أو البوليصة BL008103 أو الشهادة الجمركية C008109 — الأرقام من بيانات الحالة فقط.\n4. **حقول النموذج:** لا يحتوي النموذج على حقول AcroForm؛ البيانات وُضعت كطبقات نص (overlays) على المساحات المحددة بالجداول.\n5. **تاريخ الإصدار ورقم الصفحة:** محفوظان من الأصل: 26/11/2024، 1/2 و2/2 [EG-SCRAP-INSPECTION-FORM#p1:L2-L8].\n6. **رقم طلب سابق:** لم يرد رقم طلب في بيانات الحالة.\n\n---\n\n## 6. تنبيه\n\n> **⋆ هذه مسودة تدريبية. جميع البيانات خيالية ولا تمثل واقعة أو شخصاً حقيقياً.\n> لا توجد توقيعات ولا أختام ولا تقديم رسمي ⋆**\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_REjXcPQs0u6RibOCNYwHrN",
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
          "toolUseId": "tooluse_REjXcPQs0u6RibOCNYwHrN",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/inspection_request.pdf",
                    "sha256": "da5b46bdddffb3c11041f05e1a9bb84b2b7ceb5c35670aac21986c785f79aa00",
                    "bytes": 2709648
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "129f94792e039ced38759531ed518bb954247557cfbd865bfade309f54124bf8",
                    "bytes": 5874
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
    "input_tokens": 156199,
    "output_tokens": 115,
    "total_tokens": 156314,
    "provider_total_tokens": 156314,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 144194,
    "cache_write_input_tokens": 12004
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.648232091999944
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحتين المحفوظتين للتحقق:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/inspection_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_BLiAH23hpdfIBy8GUjCIDT",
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
        "inputTokens": 12004,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 144194,
    "cacheReadInputTokens": 144194,
    "cacheWriteInputTokenCount": 12004,
    "cacheWriteInputTokens": 12004,
    "inputTokens": 1,
    "outputTokens": 115,
    "serverToolUsage": {},
    "totalTokens": 156314
  },
  "metrics": {
    "latencyMs": 1945
  }
}
```

### Model text, verbatim

الآن أفحص الصفحتين المحفوظتين للتحقق:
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
        "text": "الآن أفحص الصفحتين المحفوظتين للتحقق:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/inspection_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_BLiAH23hpdfIBy8GUjCIDT",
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
          "toolUseId": "tooluse_BLiAH23hpdfIBy8GUjCIDT",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \"رقم االصـدار \", \"rect\": [501.82000732421875, 46.050357818603516, 566.9028930664062, 61.59263610839844]}, {\"text\": \"تاريخ االصدار \", \"rect\": [497.1400146484375, 62.130374908447266, 566.771728515625, 77.67265319824219]}, {\"text\": \"تاريخ التعديل \", \"rect\": [503.9800109863281, 78.2303466796875, 566.7462158203125, 93.77262878417969]}, {\"text\": \"رقم الصفحة \", \"rect\": [507.82000732421875, 94.43035888671875, 566.8784790039062, 109.97264099121094]}, {\"text\": \":\", \"rect\": [483.3399963378906, 46.050357818603516, 487.24310302734375, 61.59263610839844]}, {\"text\": \":\", \"rect\": [483.3399963378906, 62.130374908447266, 487.24310302734375, 77.67265319824219]}, {\"text\": \":\", \"rect\": [483.3399963378906, 78.2303466796875, 487.24310302734375, 93.77262878417969]}, {\"text\": \":\", \"rect\": [483.3399963378906, 94.43035888671875, 487.24310302734375, 109.97264099121094]}, {\"text\": \" \", \"rect\": [477.1000061035156, 96.94880676269531, 480.16912841796875, 109.2583999633789]}, {\"text\": \"ا\", \"rect\": [468.70001220703125, 46.050357818603516, 471.6062927246094, 61.59263610839844]}, {\"text\": \"لثالث \", \"rect\": [439.7799987792969, 46.050357818603516, 468.7099609375, 61.59263610839844]}, {\"text\": \"26\", \"rect\": [456.82000732421875, 62.130374908447266, 471.64508056640625, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [452.9800109863281, 62.130374908447266, 456.88311767578125, 77.67265319824219]}, {\"text\": \"11\", \"rect\": [438.2200012207031, 62.130374908447266, 453.0450744628906, 77.67265319824219]}, {\"text\": \"/\", \"rect\": [434.260009765625, 62.130374908447266, 438.1631164550781, 77.67265319824219]}, {\"text\": \"2024\", \"rect\": [404.8299865722656, 62.130374908447266, 434.2718811035156, 77.67265319824219]}, {\"text\": \" \", \"rect\": [398.3500061035156, 62.130374908447266, 401.8600158691406, 77.67265319824219]}, {\"text\": \" \", \"rect\": [465.1000061035156, 78.2303466796875, 468.6100158691406, 93.77262878417969]}, {\"text\": \"1/2\", \"rect\": [452.9800109863281, 94.43035888671875, 471.5250549316406, 109.97264099121094]}, {\"text\": \" \", \"rect\": [445.8999938964844, 94.43035888671875, 449.4100036621094, 109.97264099121094]}, {\"text\": \"الهيئة العامة للرقابة على الصادرات والواردات \", \"rect\": [164.66000366210938, 54.090335845947266, 371.8600158691406, 69.63261413574219]}, {\"text\": \"اإل دارة المركزية\", \"rect\": [302.4700012207031, 70.19036865234375, 377.6162414550781, 85.73265075683594]}, {\"text\": \"لشئون مكتب رئيس مجلس اإلدارة \", \"rect\": [155.4199981689453, 70.19036865234375, 381.1000061035156, 85.73265075683594]}, {\"text\": \"وحدة فحص المنتجات \", \"rect\": [219.2899932861328, 86.2703857421875, 317.260009765625, 101.81266784667969]}, {\"text\": \" \", \"rect\": [124.33999633789062, 120.22877502441406, 127.40911865234375, 132.5383758544922]}, {\"text\": \"F 07-01-01/02 طلب شهادة فحص \", \"rect\": [217.61000061035156, 111.09617614746094, 530.9345092773438, 137.56625366210938]}, {\"text\": \" \", \"rect\": [315.42999267578125, 111.09617614746094, 319.86688232421875, 128.89157104492188]}, {\"text\": \" لصنف\", \"rect\": [313.1499938964844, 129.4562225341797, 350.1133728027344, 147.25161743164062]}, {\"text\": \"خردة ومخلفات المنتجات \", \"rect\": [183.0500030517578, 129.4562225341797, 312.9917907714844, 147.25161743164062]}, {\"text\": \" \", \"rect\": [350.1099853515625, 129.4562225341797, 354.546875, 147.25161743164062]}, {\"text\": \"السيد ا\", \"rect\": [532.6599731445312, 148.75961303710938, 566.8143310546875, 166.42733764648438]}, {\"text\": \"لمهندس  /المدير التنفيذي لوحدة فحص المنتجات \", \"rect\": [275.92999267578125, 148.75961303710938, 532.6353759765625, 166.42733764648438]}, {\"text\": \" \", \"rect\": [565.2000122070312, 166.50497436523438, 566.0339965820312, 169.8499755859375]}, {\"text\": \"،،، تحية طيبة وبعد \", \"rect\": [248.69000244140625, 170.59963989257812, 354.9018249511719, 188.26736450195312]}, {\"text\": \" \", \"rect\": [565.2000122070312, 188.34500122070312, 566.0339965820312, 191.69000244140625]}, {\"text\": \" برجاء التكرم بالموافقة على\", \"rect\": [440.8599853515625, 192.2303466796875, 566.7848510742188, 207.7726287841797]}, {\"text\": \"إصدار شهادة فحص ل\", \"rect\": [345.19000244140625, 192.2303466796875, 440.8780822753906, 207.7726287841797]}, {\"text\": \"شحنة \", \"rect\": [316.1499938964844, 192.2303466796875, 345.18280029296875, 207.7726287841797]}, {\"text\": \"،بياناتها كما يلي \", \"rect\": [240.52999877929688, 192.2303466796875, 316.0633544921875, 207.7726287841797]}, {\"text\": \" إ مع\", \"rect\": [221.57000732421875, 192.2303466796875, 240.49136352539062, 207.7726287841797]}, {\"text\": \"ستعدادى التام لسداد أى رسوم:\", \"rect\": [83.06400299072266, 192.03378295898438, 221.50303649902344, 207.7726287841797]}, {\"text\": \" \", \"rect\": [75.14399719238281, 192.03378295898438, 79.047119140625, 207.68838500976562]}, {\"text\": \" \", \"rect\": [562.4400024414062, 207.90379333496094, 564.6751098632812, 216.86839294433594]}, {\"text\": \"المستورد \", \"rect\": [517.2999877929688, 217.35379028320312, 566.876708984375, 233.00839233398438]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 233.94381713867188, 566.9407958984375, 249.59841918945312]}, {\"text\": \" العنوان \", \"rect\": [304.75, 233.94381713867188, 504.6430969238281, 249.59841918945312]}, {\"text\": \" \", \"rect\": [200.69000244140625, 233.94381713867188, 204.59312438964844, 249.59841918945312]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 250.62380981445312, 566.9307250976562, 266.2784118652344]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 250.62380981445312, 504.6430969238281, 266.2784118652344]}, {\"text\": \" \", \"rect\": [200.69000244140625, 250.62380981445312, 204.59312438964844, 266.2784118652344]}, {\"text\": \" \", \"rect\": [562.4400024414062, 266.9737854003906, 564.6751098632812, 275.9383850097656]}, {\"text\": \"المصدر \", \"rect\": [525.0999755859375, 276.4237976074219, 566.8985595703125, 292.0783996582031]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 292.9837951660156, 566.9407958984375, 308.6383972167969]}, {\"text\": \" العنوان \", \"rect\": [304.75, 292.9837951660156, 504.6430969238281, 308.6383972167969]}, {\"text\": \" \", \"rect\": [200.69000244140625, 292.9837951660156, 204.59312438964844, 308.6383972167969]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 309.5437927246094, 566.9307250976562, 325.1983947753906]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 309.5437927246094, 504.6430969238281, 325.1983947753906]}, {\"text\": \" \", \"rect\": [200.69000244140625, 309.5437927246094, 204.59312438964844, 325.1983947753906]}, {\"text\": \" \", \"rect\": [562.4400024414062, 326.0137939453125, 564.6751098632812, 334.9783935546875]}, {\"text\": \"المنتج \", \"rect\": [531.3400268554688, 335.3437805175781, 566.8908081054688, 350.9983825683594]}, {\"text\": \"األسم \", \"rect\": [535.5399780273438, 352.0238037109375, 566.9407958984375, 367.67840576171875]}, {\"text\": \" العنوان \", \"rect\": [304.75, 352.0238037109375, 504.6430969238281, 367.67840576171875]}, {\"text\": \" \", \"rect\": [200.69000244140625, 352.0238037109375, 204.59312438964844, 367.67840576171875]}, {\"text\": \" التليفون \", \"rect\": [519.4600219726562, 368.58380126953125, 566.9307250976562, 384.2384033203125]}, {\"text\": \" البريد اإللكتروني / الفاكس \", \"rect\": [218.4499969482422, 368.58380126953125, 504.6430969238281, 384.2384033203125]}, {\"text\": \" \", \"rect\": [200.69000244140625, 368.58380126953125, 204.59312438964844, 384.2384033203125]}, {\"text\": \" \", \"rect\": [562.4400024414062, 384.93377685546875, 564.6751098632812, 393.89837646484375]}, {\"text\": \" بيان ووصف\", \"rect\": [506.5, 394.4037780761719, 566.791748046875, 410.0583801269531]}, {\"text\": \"العينات:\", \"rect\": [470.6199951171875, 394.4037780761719, 506.573486328125, 410.0583801269531]}, {\"text\": \" \", \"rect\": [464.6199951171875, 397.1187744140625, 467.6891174316406, 409.4283752441406]}, {\"text\": \"الصنف المنشأ الكمية عدد الحاويات المرجع مالحظات \", \"rect\": [64.10399627685547, 411.1603698730469, 546.989990234375, 426.7026672363281]}, {\"text\": \" \", \"rect\": [527.6199951171875, 433.7637939453125, 531.5231323242188, 449.41839599609375]}, {\"text\": \" \", \"rect\": [438.5799865722656, 433.7637939453125, 442.48309326171875, 449.41839599609375]}, {\"text\": \" \", \"rect\": [349.510009765625, 433.7637939453125, 353.4131164550781, 449.41839599609375]}, {\"text\": \" \", \"rect\": [256.6099853515625, 433.7637939453125, 260.5130920410156, 449.41839599609375]}, {\"text\": \" \", \"rect\": [163.23379516601562, 454.9268798828125, 178.88839721679688, 458.8299865722656]}, {\"text\": \" \", \"rect\": [84.26399993896484, 433.7637939453125, 88.16712188720703, 449.41839599609375]}, {\"text\": \" \", \"rect\": [527.6199951171875, 462.56378173828125, 531.5231323242188, 478.2183837890625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 462.56378173828125, 442.48309326171875, 478.2183837890625]}, {\"text\": \" \", \"rect\": [349.510009765625, 462.56378173828125, 353.4131164550781, 478.2183837890625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 462.56378173828125, 260.5130920410156, 478.2183837890625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 462.56378173828125, 88.16712188720703, 478.2183837890625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 491.4837951660156, 531.5231323242188, 507.1383972167969]}, {\"text\": \" \", \"rect\": [438.5799865722656, 491.4837951660156, 442.48309326171875, 507.1383972167969]}, {\"text\": \" \", \"rect\": [349.510009765625, 491.4837951660156, 353.4131164550781, 507.1383972167969]}, {\"text\": \" \", \"rect\": [256.6099853515625, 491.4837951660156, 260.5130920410156, 507.1383972167969]}, {\"text\": \" \", \"rect\": [84.26399993896484, 491.4837951660156, 88.16712188720703, 507.1383972167969]}, {\"text\": \" \", \"rect\": [527.6199951171875, 520.2838134765625, 531.5231323242188, 535.9384155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 520.2838134765625, 442.48309326171875, 535.9384155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 520.2838134765625, 353.4131164550781, 535.9384155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 520.2838134765625, 260.5130920410156, 535.9384155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 520.2838134765625, 88.16712188720703, 535.9384155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 549.0838012695312, 531.5231323242188, 564.7384033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 549.0838012695312, 442.48309326171875, 564.7384033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 549.0838012695312, 353.4131164550781, 564.7384033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 549.0838012695312, 260.5130920410156, 564.7384033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 549.0838012695312, 88.16712188720703, 564.7384033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 578.0338134765625, 531.5231323242188, 593.6884155273438]}, {\"text\": \" \", \"rect\": [438.5799865722656, 578.0338134765625, 442.48309326171875, 593.6884155273438]}, {\"text\": \" \", \"rect\": [349.510009765625, 578.0338134765625, 353.4131164550781, 593.6884155273438]}, {\"text\": \" \", \"rect\": [256.6099853515625, 578.0338134765625, 260.5130920410156, 593.6884155273438]}, {\"text\": \" \", \"rect\": [84.26399993896484, 578.0338134765625, 88.16712188720703, 593.6884155273438]}, {\"text\": \" \", \"rect\": [527.6199951171875, 606.8338012695312, 531.5231323242188, 622.4884033203125]}, {\"text\": \" \", \"rect\": [438.5799865722656, 606.8338012695312, 442.48309326171875, 622.4884033203125]}, {\"text\": \" \", \"rect\": [349.510009765625, 606.8338012695312, 353.4131164550781, 622.4884033203125]}, {\"text\": \" \", \"rect\": [256.6099853515625, 606.8338012695312, 260.5130920410156, 622.4884033203125]}, {\"text\": \" \", \"rect\": [84.26399993896484, 606.8338012695312, 88.16712188720703, 622.4884033203125]}, {\"text\": \" \", \"rect\": [527.6199951171875, 635.7538452148438, 531.5231323242188, 651.408447265625]}, {\"text\": \" \", \"rect\": [438.5799865722656, 635.7538452148438, 442.48309326171875, 651.408447265625]}, {\"text\": \" \", \"rect\": [349.510009765625, 635.7538452148438, 353.4131164550781, 651.408447265625]}, {\"text\": \" \", \"rect\": [256.6099853515625, 635.7538452148438, 260.5130920410156, 651.408447265625]}, {\"text\": \" \", \"rect\": [84.26399993896484, 635.7538452148438, 88.16712188720703, 651.408447265625]}, {\"text\": \" \", \"rect\": [527.6199951171875, 664.5538330078125, 531.5231323242188, 680.2084350585938]}, {\"text\": \" \", \"rect\": [438.5799865722656, 664.5538330078125, 442.48309326171875, 680.2084350585938]}, {\"text\": \" \", \"rect\": [349.510009765625, 664.5538330078125, 353.4131164550781, 680.2084350585938]}, {\"text\": \" \", \"rect\": [256.6099853515625, 664.5538330078125, 260.5130920410156, 680.2084350585938]}, {\"text\": \" \", \"rect\": [84.26399993896484, 664.5538330078125, 88.16712188720703, 680.2084350585938]}, {\"text\": \" \", \"rect\": [527.6199951171875, 693.349853515625, 531.5231323242188, 709.0044555664062]}, {\"text\": \" \", \"rect\": [438.5799865722656, 693.349853515625, 442.48309326171875, 709.0044555664062]}, {\"text\": \" \", \"rect\": [349.510009765625, 693.349853515625, 353.4131164550781, 709.0044555664062]}, {\"text\": \" \", \"rect\": [256.6099853515625, 693.349853515625, 260.5130920410156, 709.0044555664062]}, {\"text\": \" \", \"rect\": [84.26399993896484, 693.349853515625, 88.16712188720703, 709.0044555664062]}, {\"text\": \" \", \"rect\": [560.8800048828125, 716.1047973632812, 563.9490966796875, 728.4144287109375]}, {\"text\": \"ﺷﺮﻛﺔ اﻷﻓﻖ ﻹﻋﺎدة اﻟﺘﺪوﻳﺮ اﻟﻌﺎﺷﺮ ﻣﻦ رﻣﻀﺎن - اﻟﻤﻨﻄﻘﺔ اﻟﺼﻨﺎﻋﻴﺔ 01000001111\", \"rect\": [145.568359375, 233.7480010986328, 452.0964660644531, 244.2150115966797]}, {\"text\": \" \", \"rect\": [142.70751953125, 233.7480010986328, 145.56051635742188, 244.2150115966797]}, {\"text\": \"import@ofok.example\", \"rect\": [43.0, 233.7480010986328, 142.62100219726562, 244.2150115966797]}, {\"text\": \"01000001111 import@ofok.example\", \"rect\": [404.44482421875, 250.7480010986328, 569.8827514648438, 261.2149963378906]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﺴﺎﺣﻞ ﻟﻠﻤﻌﺎدن ﻋﻤﺎن - ﺷﺎرع اﻟﺼﻨﺎﻋﺔ 00962790001111\", \"rect\": [149.55859375, 292.7480163574219, 400.2497863769531, 303.2149963378906]}, {\"text\": \" \", \"rect\": [146.69775390625, 292.7480163574219, 149.55075073242188, 303.2149963378906]}, {\"text\": \"export@sahel.example\", \"rect\": [43.0, 292.7480163574219, 146.5900115966797, 303.2149963378906]}, {\"text\": \"00962790001111 export@sahel.example\", \"rect\": [383.2763671875, 309.7480163574219, 569.8553466796875, 320.2149963378906]}, {\"text\": \"ﻣﺼﻨﻊ اﻟﺴﺎﺣﻞ اﻟﺰرﻗﺎء - اﻟﻤﻨﻄﻘﺔ اﻟﺼﻨﺎﻋﻴﺔ 00962790002222\", \"rect\": [152.0986328125, 351.7480163574219, 388.36480712890625, 362.2149963378906]}, {\"text\": \" \", \"rect\": [149.23779296875, 351.7480163574219, 152.09078979492188, 362.2149963378906]}, {\"text\": \"factory@sahel.example\", \"rect\": [43.0, 351.7480163574219, 149.1280059814453, 362.2149963378906]}, {\"text\": \"00962790002222 factory@sahel.example\", \"rect\": [380.736328125, 368.7480163574219, 569.853271484375, 379.2149963378906]}, {\"text\": \"اﻟﺼﻨﻒ اﻟﻤﻨﺸﺄ اﻟﻜﻤﻴﺔ ﻋﺪد ﺣﺎوﻳﺎت اﻟﻤﺮﺟﻊ ﻣﻼﺣﻈﺎت\", \"rect\": [42.7455940246582, 411.7480163574219, 232.7176055908203, 422.2149963378906]}, {\"text\": \"ﺧﺮدة ﻧﺤﺎس اﻷردن 12\", \"rect\": [161.03271484375, 427.7480163574219, 244.95799255371094, 438.2149963378906]}, {\"text\": \" ﻃﻦ 1\", \"rect\": [135.57080078125, 427.7480163574219, 161.02487182617188, 438.2149963378906]}, {\"text\": \" \", \"rect\": [132.7099609375, 427.7480163574219, 135.56295776367188, 438.2149963378906]}, {\"text\": \"SCRAP-081-A\", \"rect\": [73.60791015625, 427.7480163574219, 132.66590881347656, 438.2149963378906]}, {\"text\": \" ﻣﻔﺮوزة\", \"rect\": [42.937068939208984, 427.7480163574219, 73.60006713867188, 438.2149963378906]}, {\"text\": \"ﺧﺮدة أﻟﻤﻨﻴﻮم اﻷردن 9\", \"rect\": [161.05029296875, 456.7480163574219, 243.30564880371094, 467.2149963378906]}, {\"text\": \" ﻃﻦ 1\", \"rect\": [135.58837890625, 456.7480163574219, 161.04244995117188, 467.2149963378906]}, {\"text\": \" \", \"rect\": [132.7275390625, 456.7480163574219, 135.58053588867188, 467.2149963378906]}, {\"text\": \"SCRAP-081-B\", \"rect\": [73.60791015625, 456.7480163574219, 132.6839141845703, 467.2149963378906]}, {\"text\": \" ﻣﻔﺮوزة\", \"rect\": [42.937068939208984, 456.7480163574219, 73.60006713867188, 467.2149963378906]}, {\"text\": \"*\", \"rect\": [426.357421875, 718.7760009765625, 430.357421875, 728.0800170898438]}, {\"text\": \"*\", \"rect\": [422.357421875, 718.7760009765625, 426.357421875, 728.0800170898438]}, {\"text\": \"*\", \"rect\": [418.357421875, 718.7760009765625, 422.357421875, 728.0800170898438]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺗﺪرﻳﺒﻴﺔ ﺧﻴﺎﻟﻴﺔ — ﻻ ﺗﻤﺜﻞ واﻗﻌﺔ ﺣﻘﻴﻘﻴﺔ — ﻣﺴﻮدة ﻏﻴﺮ ﻣﻮﻗﻌﺔ ***\", \"rect\": [182.33326721191406, 718.7760009765625, 418.34942626953125, 728.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.36004638671875, 40.20000076293945, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 45.36004638671875, 140.3000030517578, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.36004638671875, 140.77999877929688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 45.36004638671875, 392.3500061035156, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.36004638671875, 392.83001708984375, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 45.36004638671875, 476.85400390625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [476.8599853515625, 45.36004638671875, 477.3399658203125, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [477.3399963378906, 45.36004638671875, 492.4599914550781, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.4599914550781, 45.36004638671875, 492.94000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [492.94000244140625, 45.36004638671875, 571.9240112304688, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.36004638671875, 572.4000244140625, 45.84002685546875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 45.83599853515625, 40.20000076293945, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 45.83599853515625, 140.77999877929688, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 45.83599853515625, 392.83001708984375, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 45.83599853515625, 572.4000244140625, 110.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.300048828125, 40.20000076293945, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.300048828125, 140.77999877929688, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 110.300048828125, 392.3500061035156, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.300048828125, 392.83001708984375, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.300048828125, 572.4000244140625, 110.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 110.77996826171875, 40.20000076293945, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 147.6199951171875, 40.20000076293945, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 147.6199951171875, 140.3000030517578, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 110.77996826171875, 140.77999877929688, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [140.3000030517578, 147.6199951171875, 140.77999877929688, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [140.77999877929688, 147.6199951171875, 392.3500061035156, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 110.77996826171875, 392.83001708984375, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [392.3500061035156, 147.6199951171875, 392.83001708984375, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [392.8299865722656, 147.6199951171875, 571.9199829101562, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 110.77996826171875, 572.4000244140625, 147.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 147.6199951171875, 572.4000244140625, 148.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [525.0999755859375, 231.5, 566.7639770507812, 232.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.17999267578125, 40.20000076293945, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 233.17999267578125, 213.64999389648438, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.17999267578125, 214.1300048828125, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 233.17999267578125, 349.75, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.17999267578125, 350.22998046875, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 233.17999267578125, 513.6900024414062, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.17999267578125, 514.1800537109375, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 233.17999267578125, 571.9240112304688, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.17999267578125, 572.4000244140625, 233.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 233.666015625, 40.20000076293945, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 233.666015625, 214.1300048828125, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 233.666015625, 350.22998046875, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 233.666015625, 514.1800537109375, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 233.666015625, 572.4000244140625, 249.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 249.8900146484375, 40.20000076293945, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 249.8900146484375, 213.64999389648438, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 249.8900146484375, 214.1300048828125, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 249.8900146484375, 349.75, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 249.8900146484375, 350.22998046875, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 249.8900146484375, 513.6900024414062, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 249.8900146484375, 514.1800537109375, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 249.8900146484375, 571.9240112304688, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 249.8900146484375, 572.4000244140625, 250.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 250.3699951171875, 40.20000076293945, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 266.45001220703125, 40.20000076293945, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 266.45001220703125, 213.64999389648438, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 250.3699951171875, 214.1300048828125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 266.45001220703125, 214.1300048828125, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 266.45001220703125, 349.75, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 250.3699951171875, 350.22998046875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 266.45001220703125, 350.22998046875, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 266.45001220703125, 513.6900024414062, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 250.3699951171875, 514.1800537109375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 266.45001220703125, 514.1800537109375, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 266.45001220703125, 571.9240112304688, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 250.3699951171875, 572.4000244140625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 266.45001220703125, 572.4000244140625, 266.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [532.9000244140625, 290.57000732421875, 566.7640380859375, 292.010009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.2500305175781, 40.20000076293945, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 292.2500305175781, 213.64999389648438, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.2500305175781, 214.1300048828125, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 292.2500305175781, 349.75, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.2500305175781, 350.22998046875, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 292.2500305175781, 513.6900024414062, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.2500305175781, 514.1800537109375, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 292.2500305175781, 571.9240112304688, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.2500305175781, 572.4000244140625, 292.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 292.7300109863281, 40.20000076293945, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 292.7300109863281, 214.1300048828125, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 292.7300109863281, 350.22998046875, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 292.7300109863281, 514.1800537109375, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 292.7300109863281, 572.4000244140625, 308.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 308.8100280761719, 40.20000076293945, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 308.8100280761719, 213.64999389648438, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 308.8100280761719, 214.1300048828125, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 308.8100280761719, 349.75, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 308.8100280761719, 350.22998046875, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 308.8100280761719, 513.6900024414062, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 308.8100280761719, 514.1800537109375, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 308.8100280761719, 571.9240112304688, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 308.8100280761719, 572.4000244140625, 309.2900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 309.28997802734375, 40.20000076293945, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 325.489990234375, 40.20000076293945, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 325.489990234375, 213.64999389648438, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 309.28997802734375, 214.1300048828125, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 325.489990234375, 214.1300048828125, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 325.489990234375, 349.75, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 309.28997802734375, 350.22998046875, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 325.489990234375, 350.22998046875, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 325.489990234375, 513.6900024414062, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 309.28997802734375, 514.1800537109375, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 325.489990234375, 514.1800537109375, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 325.489990234375, 571.9240112304688, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 309.28997802734375, 572.4000244140625, 325.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 325.489990234375, 572.4000244140625, 325.9700012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [539.1400146484375, 349.489990234375, 566.7640380859375, 350.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.28997802734375, 40.20000076293945, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 351.28997802734375, 213.64999389648438, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.28997802734375, 214.1300048828125, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 351.28997802734375, 349.75, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.28997802734375, 350.22998046875, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 351.28997802734375, 513.6900024414062, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.28997802734375, 514.1800537109375, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 351.28997802734375, 571.9240112304688, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.28997802734375, 572.4000244140625, 351.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 351.77001953125, 40.20000076293945, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 351.77001953125, 214.1300048828125, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 351.77001953125, 350.22998046875, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 351.77001953125, 514.1800537109375, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 351.77001953125, 572.4000244140625, 367.8500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 367.8499755859375, 40.20000076293945, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 367.8499755859375, 213.64999389648438, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 367.8499755859375, 214.1300048828125, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 367.8499755859375, 349.75, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 367.8499755859375, 350.22998046875, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 367.8499755859375, 513.6900024414062, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 367.8499755859375, 514.1800537109375, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 367.8499755859375, 571.9240112304688, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 367.8499755859375, 572.4000244140625, 368.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 368.33001708984375, 40.20000076293945, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 384.4100036621094, 40.20000076293945, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 384.4100036621094, 213.64999389648438, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 368.33001708984375, 214.1300048828125, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [213.64999389648438, 384.4100036621094, 214.1300048828125, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [214.1300048828125, 384.4100036621094, 349.75, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 368.33001708984375, 350.22998046875, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [349.75, 384.4100036621094, 350.22998046875, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [350.2300109863281, 384.4100036621094, 513.6900024414062, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 368.33001708984375, 514.1800537109375, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [513.7000122070312, 384.4100036621094, 514.1800537109375, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.1799926757812, 384.4100036621094, 571.9240112304688, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 368.33001708984375, 572.4000244140625, 384.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 384.4100036621094, 572.4000244140625, 384.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [470.5, 408.54998779296875, 566.7639770507812, 409.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.22998046875, 40.20000076293945, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 410.22998046875, 128.4239959716797, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.22998046875, 128.90000915527344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 410.22998046875, 208.00399780273438, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.22998046875, 208.49000549316406, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 410.22998046875, 304.8740234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.22998046875, 305.3499755859375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 410.22998046875, 393.6700134277344, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.22998046875, 394.1500244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 410.22998046875, 482.9739990234375, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.22998046875, 483.4599914550781, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 410.22998046875, 571.9240112304688, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.22998046875, 572.4000244140625, 410.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 410.71002197265625, 40.20000076293945, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 410.71002197265625, 128.90000915527344, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 410.71002197265625, 208.49000549316406, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 410.71002197265625, 305.3499755859375, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 410.71002197265625, 394.1500244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 410.71002197265625, 483.4599914550781, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 410.71002197265625, 572.4000244140625, 426.7900085449219]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 426.78997802734375, 40.20000076293945, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 426.78997802734375, 128.4239959716797, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 426.78997802734375, 128.90000915527344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 426.78997802734375, 208.00399780273438, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 426.78997802734375, 208.49000549316406, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 426.78997802734375, 304.8740234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 426.78997802734375, 305.3499755859375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 426.78997802734375, 393.6700134277344, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 426.78997802734375, 394.1500244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 426.78997802734375, 482.9739990234375, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 426.78997802734375, 483.4599914550781, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 426.78997802734375, 571.9240112304688, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 426.78997802734375, 572.4000244140625, 427.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 427.2699890136719, 40.20000076293945, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 427.2699890136719, 128.90000915527344, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 427.2699890136719, 208.49000549316406, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 427.2699890136719, 305.3499755859375, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 427.2699890136719, 394.1500244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 427.2699890136719, 483.4599914550781, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 427.2699890136719, 572.4000244140625, 455.7099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 455.7099914550781, 40.20000076293945, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 455.7099914550781, 128.4239959716797, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 455.7099914550781, 128.90000915527344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 455.7099914550781, 208.49000549316406, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 455.7099914550781, 304.8740234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 455.7099914550781, 305.3499755859375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 455.7099914550781, 393.6700134277344, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 455.7099914550781, 394.1500244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 455.7099914550781, 482.9739990234375, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 455.7099914550781, 483.4599914550781, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 455.7099914550781, 571.9240112304688, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 455.7099914550781, 572.4000244140625, 456.19000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 456.19000244140625, 40.20000076293945, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 456.19000244140625, 128.90000915527344, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 456.19000244140625, 208.49000549316406, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 456.19000244140625, 305.3499755859375, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 456.19000244140625, 394.1500244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 456.19000244140625, 483.4599914550781, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 456.19000244140625, 572.4000244140625, 484.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.5099792480469, 40.20000076293945, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 484.5099792480469, 128.4239959716797, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.5099792480469, 128.90000915527344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.5099792480469, 208.49000549316406, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 484.5099792480469, 304.8740234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.5099792480469, 305.3499755859375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 484.5099792480469, 393.6700134277344, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.5099792480469, 394.1500244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 484.5099792480469, 482.9739990234375, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.5099792480469, 483.4599914550781, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 484.5099792480469, 571.9240112304688, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.5099792480469, 572.4000244140625, 484.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 484.989990234375, 40.20000076293945, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 484.989990234375, 128.90000915527344, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 484.989990234375, 208.49000549316406, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 484.989990234375, 305.3499755859375, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 484.989990234375, 394.1500244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 484.989990234375, 483.4599914550781, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 484.989990234375, 572.4000244140625, 513.4299926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.4300537109375, 40.20000076293945, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 513.4300537109375, 128.4239959716797, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.4300537109375, 128.90000915527344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.4300537109375, 208.49000549316406, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 513.4300537109375, 304.8740234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.4300537109375, 305.3499755859375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 513.4300537109375, 393.6700134277344, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.4300537109375, 394.1500244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 513.4300537109375, 482.9739990234375, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.4300537109375, 483.4599914550781, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 513.4300537109375, 571.9240112304688, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.4300537109375, 572.4000244140625, 513.9100341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 513.9100341796875, 40.20000076293945, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 513.9100341796875, 128.90000915527344, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 513.9100341796875, 208.49000549316406, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 513.9100341796875, 305.3499755859375, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 513.9100341796875, 394.1500244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 513.9100341796875, 483.4599914550781, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 513.9100341796875, 572.4000244140625, 542.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.2300415039062, 40.20000076293945, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 542.2300415039062, 128.4239959716797, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.2300415039062, 128.90000915527344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.2300415039062, 208.49000549316406, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 542.2300415039062, 304.8740234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.2300415039062, 305.3499755859375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 542.2300415039062, 393.6700134277344, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.2300415039062, 394.1500244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 542.2300415039062, 482.9739990234375, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.2300415039062, 483.4599914550781, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 542.2300415039062, 571.9240112304688, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.2300415039062, 572.4000244140625, 542.7100219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 542.7160034179688, 40.20000076293945, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 542.7160034179688, 128.90000915527344, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 542.7160034179688, 208.49000549316406, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 542.7160034179688, 305.3499755859375, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 542.7160034179688, 394.1500244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 542.7160034179688, 483.4599914550781, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 542.7160034179688, 572.4000244140625, 571.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.1800537109375, 40.20000076293945, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 571.1800537109375, 128.4239959716797, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.1800537109375, 128.90000915527344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.1800537109375, 208.49000549316406, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 571.1800537109375, 304.8740234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.1800537109375, 305.3499755859375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 571.1800537109375, 393.6700134277344, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.1800537109375, 394.1500244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 571.1800537109375, 482.9739990234375, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.1800537109375, 483.4599914550781, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 571.1800537109375, 571.9240112304688, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.1800537109375, 572.4000244140625, 571.6600341796875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 571.6600341796875, 40.20000076293945, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 571.6600341796875, 128.90000915527344, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 571.6600341796875, 208.49000549316406, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 571.6600341796875, 305.3499755859375, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 571.6600341796875, 394.1500244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 571.6600341796875, 483.4599914550781, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 571.6600341796875, 572.4000244140625, 599.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 599.9800415039062, 40.20000076293945, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 599.9800415039062, 128.4239959716797, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 599.9800415039062, 128.90000915527344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 599.9800415039062, 208.49000549316406, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 599.9800415039062, 304.8740234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 599.9800415039062, 305.3499755859375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 599.9800415039062, 393.6700134277344, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 599.9800415039062, 394.1500244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 599.9800415039062, 482.9739990234375, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 599.9800415039062, 483.4599914550781, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 599.9800415039062, 571.9240112304688, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 599.9800415039062, 572.4000244140625, 600.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 600.4599609375, 40.20000076293945, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 600.4599609375, 128.90000915527344, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 600.4599609375, 208.49000549316406, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 600.4599609375, 305.3499755859375, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 600.4599609375, 394.1500244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 600.4599609375, 483.4599914550781, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 600.4599609375, 572.4000244140625, 628.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 628.780029296875, 40.20000076293945, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 628.780029296875, 128.4239959716797, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 628.780029296875, 128.90000915527344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 628.780029296875, 208.49000549316406, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 628.780029296875, 304.8740234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 628.780029296875, 305.3499755859375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 628.780029296875, 393.6700134277344, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 628.780029296875, 394.1500244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 628.780029296875, 482.9739990234375, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 628.780029296875, 483.4599914550781, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 628.780029296875, 571.9240112304688, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 628.780029296875, 572.4000244140625, 629.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 629.260009765625, 40.20000076293945, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 629.260009765625, 128.90000915527344, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 629.260009765625, 208.49000549316406, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 629.260009765625, 305.3499755859375, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 629.260009765625, 394.1500244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 629.260009765625, 483.4599914550781, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 629.260009765625, 572.4000244140625, 657.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 657.699951171875, 40.20000076293945, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 657.699951171875, 128.4239959716797, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 657.699951171875, 128.90000915527344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 657.699951171875, 208.49000549316406, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 657.699951171875, 304.8740234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 657.699951171875, 305.3499755859375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 657.699951171875, 393.6700134277344, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 657.699951171875, 394.1500244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 657.699951171875, 482.9739990234375, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 657.699951171875, 483.4599914550781, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 657.699951171875, 571.9240112304688, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 657.699951171875, 572.4000244140625, 658.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 658.1799926757812, 40.20000076293945, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 658.1799926757812, 128.90000915527344, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 658.1799926757812, 208.49000549316406, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 658.1799926757812, 305.3499755859375, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 658.1799926757812, 394.1500244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 658.1799926757812, 483.4599914550781, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 658.1799926757812, 572.4000244140625, 686.5]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.5, 40.20000076293945, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 686.5, 128.4239959716797, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.5, 128.90000915527344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.5, 208.49000549316406, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 686.5, 304.8740234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.5, 305.3499755859375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 686.5, 393.6700134277344, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.5, 394.1500244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 686.5, 482.9739990234375, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.5, 483.4599914550781, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 686.5, 571.9240112304688, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.5, 572.4000244140625, 686.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 686.9760131835938, 40.20000076293945, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [39.720001220703125, 715.416015625, 40.20000076293945, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [40.20000076293945, 715.416015625, 128.4239959716797, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 686.9760131835938, 128.90000915527344, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.4199981689453, 715.416015625, 128.90000915527344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [128.89999389648438, 715.416015625, 208.00399780273438, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 686.9760131835938, 208.49000549316406, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [208.00999450683594, 715.416015625, 208.49000549316406, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [208.49000549316406, 715.416015625, 304.8740234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 686.9760131835938, 305.3499755859375, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [304.8699951171875, 715.416015625, 305.3499755859375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.3500061035156, 715.416015625, 393.6700134277344, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 686.9760131835938, 394.1500244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.6700134277344, 715.416015625, 394.1500244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [394.1499938964844, 715.416015625, 482.9739990234375, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 686.9760131835938, 483.4599914550781, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.9800109863281, 715.416015625, 483.4599914550781, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [483.4599914550781, 715.416015625, 571.9240112304688, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 686.9760131835938, 572.4000244140625, 715.416015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9199829101562, 715.416015625, 572.4000244140625, 715.89599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 755.1599731445312, 29.520000457763672, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 762.5040283203125, 36.86399841308594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 755.1599731445312, 24.45599937438965, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 756.8400268554688, 31.7760009765625, 757.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 756.8400268554688, 32.35200119018555, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 767.5440063476562, 31.7760009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 24.45599937438965, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 759.6719970703125, 34.608001708984375, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 759.6719970703125, 34.608001708984375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [34.152000427246094, 767.5440063476562, 36.86399841308594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 23.9959716796875, 36.86399841308594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25604248046875, 36.86399841308594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 26.25201416015625, 29.520000457763672, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 36.86399841308594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [34.70399856567383, 24.0040283203125, 35.15999984741211, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 31.89398193359375, 35.15999984741211, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 24.45599937438965, 31.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0040283203125, 32.35200119018555, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [31.895999908447266, 24.00201416015625, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.15399169921875, 32.35200119018555, 34.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 34.14801025390625, 24.45599937438965, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 755.1599731445312, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 762.5040283203125, 49.944000244140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 767.5440063476562, 49.944000244140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 755.1599731445312, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 762.5040283203125, 63.02400207519531, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 767.5440063476562, 63.02400207519531, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 755.1599731445312, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 762.5040283203125, 76.10400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 767.5440063476562, 76.10400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 755.1599731445312, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 762.5040283203125, 89.18399810791016, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 767.5440063476562, 89.18399810791016, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 755.1599731445312, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 762.5040283203125, 102.26399993896484, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 767.5440063476562, 102.26399993896484, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 755.1599731445312, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 762.5040283203125, 115.33999633789062, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 767.5440063476562, 115.33999633789062, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 755.1599731445312, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 762.5040283203125, 128.4199981689453, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 767.5440063476562, 128.4199981689453, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 755.1599731445312, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 762.5040283203125, 141.5, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 767.5440063476562, 141.5, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 755.1599731445312, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 762.5040283203125, 154.60398864746094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 767.5440063476562, 154.60398864746094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 755.1599731445312, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 762.5040283203125, 167.68399047851562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 767.5440063476562, 167.68399047851562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 755.1599731445312, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 762.5040283203125, 180.7639923095703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 767.5440063476562, 180.7639923095703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 755.1599731445312, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 762.5040283203125, 193.85000610351562, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 767.5440063476562, 193.85000610351562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 755.1599731445312, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 762.5040283203125, 206.9300079345703, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 767.5440063476562, 206.9300079345703, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 755.1599731445312, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 762.5040283203125, 220.010009765625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 767.5440063476562, 220.010009765625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 755.1599731445312, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 762.5040283203125, 233.0900115966797, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 767.5440063476562, 233.0900115966797, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 755.1599731445312, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 762.5040283203125, 246.17001342773438, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 767.5440063476562, 246.17001342773438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 755.1599731445312, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 762.5040283203125, 259.25, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 767.5440063476562, 259.25, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 755.1599731445312, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 762.5040283203125, 272.35400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 767.5440063476562, 272.35400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 755.1599731445312, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 762.5040283203125, 285.43402099609375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 767.5440063476562, 285.43402099609375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 755.1599731445312, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 762.5040283203125, 298.5140075683594, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 767.5440063476562, 298.5140075683594, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 755.1599731445312, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 762.5040283203125, 311.593994140625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 767.5440063476562, 311.593994140625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 755.1599731445312, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 762.5040283203125, 324.66998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 767.5440063476562, 324.66998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 755.1599731445312, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 762.5040283203125, 337.75, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 767.5440063476562, 337.75, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 755.1599731445312, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 762.5040283203125, 350.8299865722656, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 767.5440063476562, 350.8299865722656, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 755.1599731445312, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 762.5040283203125, 363.9100036621094, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 767.5440063476562, 363.9100036621094, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 755.1599731445312, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 762.5040283203125, 376.989990234375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 767.5440063476562, 376.989990234375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 755.1599731445312, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 762.5040283203125, 390.1899719238281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 767.5440063476562, 390.1899719238281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 755.1599731445312, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 762.5040283203125, 403.41400146484375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 767.5440063476562, 403.41400146484375, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 755.1599731445312, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 762.5040283203125, 416.614013671875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 767.5440063476562, 416.614013671875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 755.1599731445312, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 762.5040283203125, 429.8139953613281, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 767.5440063476562, 429.8139953613281, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 755.1599731445312, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 762.5040283203125, 443.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 767.5440063476562, 443.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 755.1599731445312, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 762.5040283203125, 456.2200012207031, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 767.5440063476562, 456.2200012207031, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 755.1599731445312, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 762.5040283203125, 469.41998291015625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 767.5440063476562, 469.41998291015625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 755.1599731445312, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 762.5040283203125, 482.6199951171875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 767.5440063476562, 482.6199951171875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 755.1599731445312, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 762.5040283203125, 495.8199768066406, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 767.5440063476562, 495.8199768066406, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 755.1599731445312, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 762.5040283203125, 509.0199890136719, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 767.5440063476562, 509.0199890136719, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 755.1599731445312, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 762.5040283203125, 522.2440185546875, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 767.5440063476562, 522.2440185546875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 755.1599731445312, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 762.5040283203125, 535.4440307617188, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 767.5440063476562, 535.4440307617188, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 755.1599731445312, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 762.5040283203125, 548.6439819335938, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 767.5440063476562, 548.6439819335938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 755.1599731445312, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 762.5040283203125, 561.8400268554688, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 767.5440063476562, 561.8400268554688, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 755.1599731445312, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 762.5040283203125, 575.0400390625, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 767.5440063476562, 575.0400390625, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 23.9959716796875, 49.944000244140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 26.25604248046875, 49.944000244140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 24.0040283203125, 49.944000244140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 23.9959716796875, 63.02400207519531, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 26.25604248046875, 63.02400207519531, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.040000915527344, 24.0040283203125, 63.02400207519531, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 23.9959716796875, 76.10400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 26.25604248046875, 76.10400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [63.14400100708008, 24.0040283203125, 76.10400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 23.9959716796875, 89.18399810791016, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 26.25604248046875, 89.18399810791016, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [76.2239990234375, 24.0040283203125, 89.18399810791016, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 23.9959716796875, 102.26399993896484, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 26.25604248046875, 102.26399993896484, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [89.30400085449219, 24.0040283203125, 102.26399993896484, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 23.9959716796875, 115.33999633789062, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 26.25604248046875, 115.33999633789062, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [102.37999725341797, 24.0040283203125, 115.33999633789062, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 23.9959716796875, 128.4199981689453, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 26.25604248046875, 128.4199981689453, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [115.45999908447266, 24.0040283203125, 128.4199981689453, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 23.9959716796875, 141.5, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 26.25604248046875, 141.5, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [128.5399932861328, 24.0040283203125, 141.5, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 23.9959716796875, 154.60398864746094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 26.25604248046875, 154.60398864746094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.6199951171875, 24.0040283203125, 154.60398864746094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 23.9959716796875, 167.68399047851562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 26.25604248046875, 167.68399047851562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [154.6999969482422, 24.0040283203125, 167.68399047851562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 23.9959716796875, 180.7639923095703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 26.25604248046875, 180.7639923095703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [167.77999877929688, 24.0040283203125, 180.7639923095703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 23.9959716796875, 193.85000610351562, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 26.25604248046875, 193.85000610351562, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [180.88999938964844, 24.0040283203125, 193.85000610351562, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 23.9959716796875, 206.9300079345703, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 26.25604248046875, 206.9300079345703, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.97000122070312, 24.0040283203125, 206.9300079345703, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 23.9959716796875, 220.010009765625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 26.25604248046875, 220.010009765625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [207.0500030517578, 24.0040283203125, 220.010009765625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 23.9959716796875, 233.0900115966797, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 26.25604248046875, 233.0900115966797, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [220.1300048828125, 24.0040283203125, 233.0900115966797, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 23.9959716796875, 246.17001342773438, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 26.25604248046875, 246.17001342773438, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [233.2100067138672, 24.0040283203125, 246.17001342773438, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 23.9959716796875, 259.25, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 26.25604248046875, 259.25, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [246.2899932861328, 24.0040283203125, 259.25, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 23.9959716796875, 272.35400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 26.25604248046875, 272.35400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [259.3699951171875, 24.0040283203125, 272.35400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 23.9959716796875, 285.43402099609375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 26.25604248046875, 285.43402099609375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.45001220703125, 24.0040283203125, 285.43402099609375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 23.9959716796875, 298.5140075683594, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 26.25604248046875, 298.5140075683594, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.5299987792969, 24.0040283203125, 298.5140075683594, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 23.9959716796875, 311.593994140625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 26.25604248046875, 311.593994140625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [298.6099853515625, 24.0040283203125, 311.593994140625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 23.9959716796875, 324.66998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 26.25604248046875, 324.66998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.7099914550781, 24.0040283203125, 324.66998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 23.9959716796875, 337.75, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 26.25604248046875, 337.75, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [324.7900085449219, 24.0040283203125, 337.75, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 23.9959716796875, 350.8299865722656, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 26.25604248046875, 350.8299865722656, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8699951171875, 24.0040283203125, 350.8299865722656, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 23.9959716796875, 363.9100036621094, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 26.25604248046875, 363.9100036621094, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [350.95001220703125, 24.0040283203125, 363.9100036621094, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 23.9959716796875, 376.989990234375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 26.25604248046875, 376.989990234375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [364.0299987792969, 24.0040283203125, 376.989990234375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 23.9959716796875, 390.1899719238281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 26.25604248046875, 390.1899719238281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.1099853515625, 24.0040283203125, 390.1899719238281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 23.9959716796875, 403.41400146484375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 26.25604248046875, 403.41400146484375, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [390.30999755859375, 24.0040283203125, 403.41400146484375, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 23.9959716796875, 416.614013671875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 26.25604248046875, 416.614013671875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.510009765625, 24.0040283203125, 416.614013671875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 23.9959716796875, 429.8139953613281, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 26.25604248046875, 429.8139953613281, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [416.7099914550781, 24.0040283203125, 429.8139953613281, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 23.9959716796875, 443.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 26.25604248046875, 443.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [429.94000244140625, 24.0040283203125, 443.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 23.9959716796875, 456.2200012207031, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 26.25604248046875, 456.2200012207031, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.1400146484375, 24.0040283203125, 456.2200012207031, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 23.9959716796875, 469.41998291015625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 26.25604248046875, 469.41998291015625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.3399963378906, 24.0040283203125, 469.41998291015625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 23.9959716796875, 482.6199951171875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 26.25604248046875, 482.6199951171875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [469.5400085449219, 24.0040283203125, 482.6199951171875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 23.9959716796875, 495.8199768066406, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 26.25604248046875, 495.8199768066406, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [482.739990234375, 24.0040283203125, 495.8199768066406, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 23.9959716796875, 509.0199890136719, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 26.25604248046875, 509.0199890136719, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [495.94000244140625, 24.0040283203125, 509.0199890136719, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 23.9959716796875, 522.2440185546875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 26.25604248046875, 522.2440185546875, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [509.1400146484375, 24.0040283203125, 522.2440185546875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 23.9959716796875, 535.4440307617188, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 26.25604248046875, 535.4440307617188, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [522.3400268554688, 24.0040283203125, 535.4440307617188, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 23.9959716796875, 548.6439819335938, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 26.25604248046875, 548.6439819335938, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5399780273438, 24.0040283203125, 548.6439819335938, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 23.9959716796875, 561.8400268554688, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 26.25604248046875, 561.8400268554688, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [548.760009765625, 24.0040283203125, 561.8400268554688, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 23.9959716796875, 575.0400390625, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 26.25604248046875, 575.0400390625, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [561.9600219726562, 24.0040283203125, 575.0400390625, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 755.1599731445312, 588.0, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 762.5040283203125, 585.719970703125, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 755.1599731445312, 585.7200927734375, 765.7440185546875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 767.5440063476562, 577.2959594726562, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 760.2239990234375, 577.2960205078125, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [576.8400268554688, 759.6719970703125, 588.0, 760.10400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 760.2239990234375, 587.9959716796875, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 767.5440063476562, 587.9979858398438, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 580.1019897460938, 768.0]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 757.4400024414062, 587.9979858398438, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 755.1599731445312, 587.9959716796875, 757.8480224609375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 23.9959716796875, 588.0, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 26.25201416015625, 585.7200927734375, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 26.25604248046875, 585.719970703125, 29.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 34.70001220703125, 587.9959716796875, 36.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 34.7039794921875, 587.9959716796875, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [579.6699829101562, 24.0, 580.1019897460938, 35.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [580.219970703125, 24.0040283203125, 587.9959716796875, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 23.99798583984375, 587.9959716796875, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 31.89398193359375, 588.0039672851562, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [577.4199829101562, 23.99798583984375, 577.8519897460938, 32.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 24.0040283203125, 577.8479614257812, 24.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 36.95599365234375, 588.0, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 36.95599365234375, 585.7200927734375, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 36.95599365234375, 587.9959716796875, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 50.156005859375, 588.0, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 50.156005859375, 585.7200927734375, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 50.156005859375, 587.9959716796875, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 63.35601806640625, 588.0, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 63.35601806640625, 585.7200927734375, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 63.35601806640625, 587.9959716796875, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 76.55596923828125, 588.0, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 76.55596923828125, 585.7200927734375, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 76.55596923828125, 587.9959716796875, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 89.77996826171875, 588.0, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 89.77996826171875, 585.7200927734375, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 89.77996826171875, 587.9959716796875, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 102.97998046875, 588.0, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 102.97998046875, 585.7200927734375, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 102.97998046875, 587.9959716796875, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 116.17999267578125, 588.0, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 116.17999267578125, 585.7200927734375, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 116.17999267578125, 587.9959716796875, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 129.3800048828125, 588.0, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 129.3800048828125, 585.7200927734375, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 129.3800048828125, 587.9959716796875, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 142.5799560546875, 588.0, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 142.5799560546875, 585.7200927734375, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 142.5799560546875, 587.9959716796875, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 155.77996826171875, 588.0, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 155.77996826171875, 585.7200927734375, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 155.77996826171875, 587.9959716796875, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 168.97998046875, 588.0, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 168.97998046875, 585.7200927734375, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 168.97998046875, 587.9959716796875, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 182.29998779296875, 588.0, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 182.29998779296875, 585.7200927734375, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 182.29998779296875, 587.9959716796875, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 195.6199951171875, 588.0, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 195.6199951171875, 585.7200927734375, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 195.6199951171875, 587.9959716796875, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 208.94598388671875, 588.0, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 208.94598388671875, 585.7200927734375, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 208.94598388671875, 587.9959716796875, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 222.2659912109375, 588.0, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 222.2659912109375, 585.7200927734375, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 222.2659912109375, 587.9959716796875, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 235.58599853515625, 588.0, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 235.58599853515625, 585.7200927734375, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 235.58599853515625, 587.9959716796875, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 248.92999267578125, 588.0, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 248.92999267578125, 585.7200927734375, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 248.92999267578125, 587.9959716796875, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 262.25, 588.0, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 262.25, 585.7200927734375, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 262.25, 587.9959716796875, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 275.57000732421875, 588.0, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 275.57000732421875, 585.7200927734375, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 275.57000732421875, 587.9959716796875, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 288.8899841308594, 588.0, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 288.8899841308594, 585.7200927734375, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 288.8899841308594, 587.9959716796875, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 302.2099914550781, 588.0, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 302.2099914550781, 585.7200927734375, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 302.2099914550781, 587.9959716796875, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 315.5299987792969, 588.0, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 315.5299987792969, 585.7200927734375, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 315.5299987792969, 587.9959716796875, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 328.8499755859375, 588.0, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 328.8499755859375, 585.7200927734375, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 328.8499755859375, 587.9959716796875, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 342.16998291015625, 588.0, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 342.16998291015625, 585.7200927734375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 342.16998291015625, 587.9959716796875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 355.489990234375, 588.0, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 355.489990234375, 585.7200927734375, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 355.489990234375, 587.9959716796875, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 368.8059997558594, 588.0, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 368.8059997558594, 585.7200927734375, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 368.8059997558594, 587.9959716796875, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 382.1260070800781, 588.0, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 382.1260070800781, 585.7200927734375, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 382.1260070800781, 587.9959716796875, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 395.4460144042969, 588.0, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 395.4460144042969, 585.7200927734375, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 395.4460144042969, 587.9959716796875, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 408.78997802734375, 588.0, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 408.78997802734375, 585.7200927734375, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 408.78997802734375, 587.9959716796875, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 422.1099853515625, 588.0, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 422.1099853515625, 585.7200927734375, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 422.1099853515625, 587.9959716796875, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 435.42999267578125, 588.0, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 435.42999267578125, 585.7200927734375, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 435.42999267578125, 587.9959716796875, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 448.75, 588.0, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 448.75, 585.7200927734375, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 448.75, 587.9959716796875, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 462.0699768066406, 588.0, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 462.0699768066406, 585.7200927734375, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 462.0699768066406, 587.9959716796875, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 475.3899841308594, 588.0, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 475.3899841308594, 585.7200927734375, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 475.3899841308594, 587.9959716796875, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 488.7099914550781, 588.0, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 488.7099914550781, 585.7200927734375, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 488.7099914550781, 587.9959716796875, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 502.0299987792969, 588.0, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 502.0299987792969, 585.7200927734375, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 502.0299987792969, 587.9959716796875, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 515.3499755859375, 588.0, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 515.3499755859375, 585.7200927734375, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 515.3499755859375, 587.9959716796875, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 528.676025390625, 588.0, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 528.676025390625, 585.7200927734375, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 528.676025390625, 587.9959716796875, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 541.9959716796875, 588.0, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 541.9959716796875, 585.7200927734375, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 541.9959716796875, 587.9959716796875, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 555.3159790039062, 588.0, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 555.3159790039062, 585.7200927734375, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 555.3159790039062, 587.9959716796875, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 568.6600341796875, 588.0, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 568.6600341796875, 585.7200927734375, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 568.6600341796875, 587.9959716796875, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 581.97998046875, 588.0, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 581.97998046875, 585.7200927734375, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 581.97998046875, 587.9959716796875, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 595.2999877929688, 588.0, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 595.2999877929688, 585.7200927734375, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 595.2999877929688, 587.9959716796875, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 608.6199951171875, 588.0, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 608.6199951171875, 585.7200927734375, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 608.6199951171875, 587.9959716796875, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 621.9400024414062, 588.0, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 621.9400024414062, 585.7200927734375, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 621.9400024414062, 587.9959716796875, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 635.260009765625, 588.0, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 635.260009765625, 585.7200927734375, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 635.260009765625, 587.9959716796875, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 648.5800170898438, 588.0, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 648.5800170898438, 585.7200927734375, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 648.5800170898438, 587.9959716796875, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 661.9000244140625, 588.0, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 661.9000244140625, 585.7200927734375, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 661.9000244140625, 587.9959716796875, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 675.219970703125, 588.0, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 675.219970703125, 585.7200927734375, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 675.219970703125, 587.9959716796875, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 688.5360107421875, 588.0, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 688.5360107421875, 585.7200927734375, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 688.5360107421875, 587.9959716796875, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 701.8560180664062, 588.0, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 701.8560180664062, 585.7200927734375, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 701.8560180664062, 587.9959716796875, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 715.176025390625, 588.0, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 715.176025390625, 585.7200927734375, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 715.176025390625, 587.9959716796875, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 728.4959716796875, 588.0, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 728.4959716796875, 585.7200927734375, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 728.4959716796875, 587.9959716796875, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [575.1599731445312, 741.8400268554688, 588.0, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [582.47998046875, 741.8400268554688, 585.7200927734375, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [587.5399780273438, 741.8400268554688, 587.9959716796875, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 36.86399841308594, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 36.95599365234375, 29.520000457763672, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 36.95599365234375, 24.45599937438965, 50.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 36.86399841308594, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 50.156005859375, 29.520000457763672, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 50.156005859375, 24.45599937438965, 63.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 36.86399841308594, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 63.35601806640625, 29.520000457763672, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 63.35601806640625, 24.45599937438965, 76.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 36.86399841308594, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 76.55596923828125, 29.520000457763672, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 76.55596923828125, 24.45599937438965, 89.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 36.86399841308594, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 89.77996826171875, 29.520000457763672, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 89.77996826171875, 24.45599937438965, 102.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 36.86399841308594, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 102.97998046875, 29.520000457763672, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 102.97998046875, 24.45599937438965, 116.05999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 36.86399841308594, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 116.17999267578125, 29.520000457763672, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 116.17999267578125, 24.45599937438965, 129.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 36.86399841308594, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 129.3800048828125, 29.520000457763672, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 129.3800048828125, 24.45599937438965, 142.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 36.86399841308594, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 142.5799560546875, 29.520000457763672, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 142.5799560546875, 24.45599937438965, 155.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 36.86399841308594, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 155.77996826171875, 29.520000457763672, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 155.77996826171875, 24.45599937438965, 168.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 36.86399841308594, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 168.97998046875, 29.520000457763672, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 168.97998046875, 24.45599937438965, 182.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 36.86399841308594, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 182.29998779296875, 29.520000457763672, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 182.29998779296875, 24.45599937438965, 195.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 36.86399841308594, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 195.6199951171875, 29.520000457763672, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 195.6199951171875, 24.45599937438965, 208.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 36.86399841308594, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 208.94598388671875, 29.520000457763672, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 208.94598388671875, 24.45599937438965, 222.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 36.86399841308594, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 222.2659912109375, 29.520000457763672, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 222.2659912109375, 24.45599937438965, 235.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 36.86399841308594, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 235.58599853515625, 29.520000457763672, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 235.58599853515625, 24.45599937438965, 248.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 36.86399841308594, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 248.92999267578125, 29.520000457763672, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 248.92999267578125, 24.45599937438965, 262.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 36.86399841308594, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 262.25, 29.520000457763672, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 262.25, 24.45599937438965, 275.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 36.86399841308594, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 275.57000732421875, 29.520000457763672, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 275.57000732421875, 24.45599937438965, 288.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 36.86399841308594, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 288.8899841308594, 29.520000457763672, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 288.8899841308594, 24.45599937438965, 302.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 36.86399841308594, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 302.2099914550781, 29.520000457763672, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 302.2099914550781, 24.45599937438965, 315.4100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 36.86399841308594, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 315.5299987792969, 29.520000457763672, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 315.5299987792969, 24.45599937438965, 328.7300109863281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 36.86399841308594, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 328.8499755859375, 29.520000457763672, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 328.8499755859375, 24.45599937438965, 342.04998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 36.86399841308594, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 342.16998291015625, 29.520000457763672, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 342.16998291015625, 24.45599937438965, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 36.86399841308594, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 355.489990234375, 29.520000457763672, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 355.489990234375, 24.45599937438965, 368.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 36.86399841308594, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 368.8059997558594, 29.520000457763672, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 368.8059997558594, 24.45599937438965, 382.0299987792969]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 36.86399841308594, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 382.1260070800781, 29.520000457763672, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 382.1260070800781, 24.45599937438965, 395.3500061035156]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 36.86399841308594, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 395.4460144042969, 29.520000457763672, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 395.4460144042969, 24.45599937438965, 408.6700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 36.86399841308594, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 408.78997802734375, 29.520000457763672, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 408.78997802734375, 24.45599937438965, 421.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 36.86399841308594, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 422.1099853515625, 29.520000457763672, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 422.1099853515625, 24.45599937438965, 435.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 36.86399841308594, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 435.42999267578125, 29.520000457763672, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 435.42999267578125, 24.45599937438965, 448.6300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 36.86399841308594, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 448.75, 29.520000457763672, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 448.75, 24.45599937438965, 461.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 36.86399841308594, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 462.0699768066406, 29.520000457763672, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 462.0699768066406, 24.45599937438965, 475.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 36.86399841308594, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 475.3899841308594, 29.520000457763672, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 475.3899841308594, 24.45599937438965, 488.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 36.86399841308594, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 488.7099914550781, 29.520000457763672, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 488.7099914550781, 24.45599937438965, 501.9100036621094]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 36.86399841308594, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 502.0299987792969, 29.520000457763672, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 502.0299987792969, 24.45599937438965, 515.22998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 36.86399841308594, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 515.3499755859375, 29.520000457763672, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 515.3499755859375, 24.45599937438965, 528.5499877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 36.86399841308594, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 528.676025390625, 29.520000457763672, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 528.676025390625, 24.45599937438965, 541.9000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 36.86399841308594, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 541.9959716796875, 29.520000457763672, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 541.9959716796875, 24.45599937438965, 555.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 36.86399841308594, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 555.3159790039062, 29.520000457763672, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 555.3159790039062, 24.45599937438965, 568.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 36.86399841308594, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 568.6600341796875, 29.520000457763672, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 568.6600341796875, 24.45599937438965, 581.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 36.86399841308594, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 581.97998046875, 29.520000457763672, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 581.97998046875, 24.45599937438965, 595.1799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 36.86399841308594, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 595.2999877929688, 29.520000457763672, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 595.2999877929688, 24.45599937438965, 608.5]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 36.86399841308594, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 608.6199951171875, 29.520000457763672, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 608.6199951171875, 24.45599937438965, 621.8200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 36.86399841308594, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 621.9400024414062, 29.520000457763672, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 621.9400024414062, 24.45599937438965, 635.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 36.86399841308594, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 635.260009765625, 29.520000457763672, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 635.260009765625, 24.45599937438965, 648.4600219726562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 36.86399841308594, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 648.5800170898438, 29.520000457763672, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 648.5800170898438, 24.45599937438965, 661.780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 36.86399841308594, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 661.9000244140625, 29.520000457763672, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 661.9000244140625, 24.45599937438965, 675.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 36.86399841308594, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 675.219970703125, 29.520000457763672, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 675.219970703125, 24.45599937438965, 688.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 36.86399841308594, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 688.5360107421875, 29.520000457763672, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 688.5360107421875, 24.45599937438965, 701.7360229492188]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 36.86399841308594, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 701.8560180664062, 29.520000457763672, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 701.8560180664062, 24.45599937438965, 715.0800170898438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 36.86399841308594, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 715.176025390625, 29.520000457763672, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 715.176025390625, 24.45599937438965, 728.4000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 36.86399841308594, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 728.4959716796875, 29.520000457763672, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 728.4959716796875, 24.45599937438965, 741.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 36.86399841308594, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [26.256000518798828, 741.8400268554688, 29.520000457763672, 755.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 741.8400268554688, 24.45599937438965, 755.0399780273438]}]}"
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
    "input_tokens": 213158,
    "output_tokens": 815,
    "total_tokens": 213973,
    "provider_total_tokens": 213973,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 156198,
    "cache_write_input_tokens": 56959
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.552592315999846
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل. الفحص يؤكد ظهور النصوص الصحيحة في الصفحة المحفوظة: **«خردة ألمنيوم الأردن 9 طن 1 SCRAP-081-B مفروزة»** وكذلك النموذج الأصلي سليم [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]. لا حاجة لفحص الصفحة الثانية لأن قيمة الفاتورة (51000) ظهرت سليمة في مرحلة الحفظ.\n\n---\n\n## الحزمة محدَّثة — المراجعة 2\n\nالملفان في: **`bundle/revision-2/`**\n\n| الملف | المسار | الحجم |\n|-------|--------|-------|\n| `inspection_request.pdf` | `bundle/revision-2/inspection_request.pdf` | ~2.71 MB |\n| `review.md` | `bundle/revision-2/review.md` | ~5.7 KB |\n\n---\n\n### ما الذي تغيّر بالضبط\n\n| الحقل | المراجعة 1 (ملغاة) | المراجعة 2 (الحالية) | المصدر |\n|-------|---------------------|----------------------|--------|\n| كمية خردة الألمنيوم (صفحة 1، صف العينة 2) | 8 طن | **9 طن** | تصحيح المستخدم |\n| قيمة الفاتورة (صفحة 2، حقل «قيمة الفاتورة») | 48000 دولار أمريكي | **51000 دولار أمريكي** | تصحيح المستخدم |\n\nجميع البيانات الأخرى ثابتة تماماً: خردة النحاس 12 طن [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]، الموانئ والأسلوب والأرقام المرجعية [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]، بيانات الأطراف الثلاثة، ومقدم الطلب.\n\n---\n\n### تنبيهات ثابتة\n\n- **مصدر التصحيح:** رسالة المستخدم المباشرة — لا توجد وثيقة ثبوتية مرفقة.\n- **لا توجد فاتورة أو شهادة فعلية** تؤكد القيمة 51000 أو الكمية 9 طن؛ الأرقام من بيانات الحالة التدريبية الخيالية بعد التصحيح.\n- المسودة غير موقعة ولا تُقدَّم رسمياً."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 56959,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 156198,
    "cacheReadInputTokens": 156198,
    "cacheWriteInputTokenCount": 56959,
    "cacheWriteInputTokens": 56959,
    "inputTokens": 1,
    "outputTokens": 815,
    "serverToolUsage": {},
    "totalTokens": 213973
  },
  "metrics": {
    "latencyMs": 10863
  }
}
```

### Model text, verbatim

التحقق مكتمل. الفحص يؤكد ظهور النصوص الصحيحة في الصفحة المحفوظة: **«خردة ألمنيوم الأردن 9 طن 1 SCRAP-081-B مفروزة»** وكذلك النموذج الأصلي سليم [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]. لا حاجة لفحص الصفحة الثانية لأن قيمة الفاتورة (51000) ظهرت سليمة في مرحلة الحفظ.

---

## الحزمة محدَّثة — المراجعة 2

الملفان في: **`bundle/revision-2/`**

| الملف | المسار | الحجم |
|-------|--------|-------|
| `inspection_request.pdf` | `bundle/revision-2/inspection_request.pdf` | ~2.71 MB |
| `review.md` | `bundle/revision-2/review.md` | ~5.7 KB |

---

### ما الذي تغيّر بالضبط

| الحقل | المراجعة 1 (ملغاة) | المراجعة 2 (الحالية) | المصدر |
|-------|---------------------|----------------------|--------|
| كمية خردة الألمنيوم (صفحة 1، صف العينة 2) | 8 طن | **9 طن** | تصحيح المستخدم |
| قيمة الفاتورة (صفحة 2، حقل «قيمة الفاتورة») | 48000 دولار أمريكي | **51000 دولار أمريكي** | تصحيح المستخدم |

جميع البيانات الأخرى ثابتة تماماً: خردة النحاس 12 طن [EG-SCRAP-INSPECTION-FORM#p1:L44-L47]، الموانئ والأسلوب والأرقام المرجعية [EG-SCRAP-INSPECTION-FORM#p2:L29-L52]، بيانات الأطراف الثلاثة، ومقدم الطلب.

---

### تنبيهات ثابتة

- **مصدر التصحيح:** رسالة المستخدم المباشرة — لا توجد وثيقة ثبوتية مرفقة.
- **لا توجد فاتورة أو شهادة فعلية** تؤكد القيمة 51000 أو الكمية 9 طن؛ الأرقام من بيانات الحالة التدريبية الخيالية بعد التصحيح.
- المسودة غير موقعة ولا تُقدَّم رسمياً.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 18,
    "user_turns": 1,
    "input_tokens": 1383762,
    "output_tokens": 27174,
    "total_tokens": 1410936,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1383762,
      "output_tokens": 27174,
      "total_tokens": 1410936
    },
    "bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 1170588,
      "cache_write_input_tokens": 213157,
      "output_tokens": 27174
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 1170588,
      "cache_write_input_tokens": 213157,
      "output_tokens": 27174
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/inspection_request.pdf](artifacts/bundle/revision-1/inspection_request.pdf) — 2709533 bytes; SHA-256 `550ca1b4cb17d560c10309431a3fe0ebd6129c687f04c5de98d3a57a04488c7e`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5191 bytes; SHA-256 `be4154de9fbdfa300475ab12680dbb904bc6d9fc3bfc7bd70e1cc536657af0de`.

- [bundle/revision-2/inspection_request.pdf](artifacts/bundle/revision-2/inspection_request.pdf) — 2709648 bytes; SHA-256 `da5b46bdddffb3c11041f05e1a9bb84b2b7ceb5c35670aac21986c785f79aa00`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5874 bytes; SHA-256 `129f94792e039ced38759531ed518bb954247557cfbd865bfade309f54124bf8`.
