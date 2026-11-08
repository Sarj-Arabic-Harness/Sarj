# Exact Bedrock Converse walkthrough — GOV-TA-QA-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-013-ar",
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
    "interface_id": "government-case-files",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "ab697ac0a8851d93141ef4f5e39666943750caa1187ff2f7961a21375f4b7df4",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "f3eef7c85d1e741c6ccaaff389d09c10c0a0b7de589ffad3a145c3bdeca402b8",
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
        "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية. تدعم حقول PDF النصوص والاختيارات وحالات CheckBox الأصلية التي تعرضها inspect_pdf؛ لا تُعدل حقول RadioButton.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "name": "list_case_files",
        "description": "اعرض سجل ملفات المدخلات الخيالية كاملاً. هذه بيانات الحالة وليست أدلة رسمية.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case_file",
        "description": "اقرأ نافذة أسطر من ملف حالة خيالية مسجل (CSV أو JSON أو نص أو نص PDF الأصلي)؛ الصفحة الافتراضية 1. لا تستخرج هذه الأداة نص الصور في PDF.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "file_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              },
              "start_line": {
                "type": "integer",
                "minimum": 1
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "file_id"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "calculate",
        "description": "احسب تعبيراً عشرياً محدوداً بالأرقام و+ و- و* و/ والأقواس. التقريب الاختياري round_places من 0 إلى 6 بطريقة النصف لأعلى. لا متغيرات أو شيفرة أو شبكة أو تفسير مالي. الناتج نص عشري.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "expression": {
                "type": "string"
              },
              "round_places": {
                "type": "integer",
                "minimum": 0,
                "maximum": 6
              }
            },
            "required": [
              "expression"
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
        "text": "اقرأ facts.json كاملاً ثم جهّز application.pdf من أصل طلب تغيير رأس المال لجميع حقول مقدم الطلب المنطبقة، مع تنبيه خيالي وترك التوقيع فارغاً. أرفق مسودة خطاب المدير letter.md، وجدول partners.csv بأعمدة partner,current_shares,proposed_shares,proposed_capital_qar,percent (المعرفان noura وahmad، أرقام عشرية)، وcapital.json بمفاتيح direction نص increase أو decrease، current_capital_qar وproposed_capital_qar وdifference_qar وnominal_share_value_qar وtotal_shares أرقام؛ partners كائن بمفتاحي noura وahmad، ولكل منهما shares وcapital_qar وpercent أرقام. احسب الفارق المقترح ناقص الحالي، وحافظ على نسب الملكية وقيمة الحصة. اشرح في review.md اتساق الملفات ومتطلبات الإثبات مع استشهادات، وضمّن استشهاداً في خطاب المدير أيضاً. لا تكتب الأرقام في أماكن غير مخصصة في النموذج ولا تنشئ وثيقة شريك أو تقرير مدقق. بعد أي تغيير في الطلب حدّث الحزمة كاملة، افحص PDF واقرأ الحسابات المحفوظة وأعطني المسارات؛ لا توقيع أو تقديم."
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
    "input_tokens": 15831,
    "output_tokens": 28,
    "total_tokens": 15859,
    "provider_total_tokens": 15859,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15828
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2187381670009927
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
            "toolUseId": "tooluse_XJfempR0eKPCR92pR42Tv3",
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
        "inputTokens": 15828,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 15828,
    "cacheWriteInputTokens": 15828,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 15859
  },
  "metrics": {
    "latencyMs": 932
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
          "toolUseId": "tooluse_XJfempR0eKPCR92pR42Tv3",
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
          "toolUseId": "tooluse_XJfempR0eKPCR92pR42Tv3",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json للسجل ورأس المال والشركاء، جميعها خيالية.\"}"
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
    "input_tokens": 16121,
    "output_tokens": 29,
    "total_tokens": 16150,
    "provider_total_tokens": 16150,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15828,
    "cache_write_input_tokens": 292
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2395454659999814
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
            "name": "list_case_files",
            "toolUseId": "tooluse_WXZBGNXTwJ5Xh6st5VOTNm",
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
        "inputTokens": 292,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15828,
    "cacheReadInputTokens": 15828,
    "cacheWriteInputTokenCount": 292,
    "cacheWriteInputTokens": 292,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16150
  },
  "metrics": {
    "latencyMs": 795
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
          "name": "list_case_files",
          "toolUseId": "tooluse_WXZBGNXTwJ5Xh6st5VOTNm",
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
          "toolUseId": "tooluse_WXZBGNXTwJ5Xh6st5VOTNm",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 745, \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 16380,
    "output_tokens": 48,
    "total_tokens": 16428,
    "provider_total_tokens": 16428,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16120,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3963296110014198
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
              "file_id": "facts"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_Citmb4FNfSWJmFMXJqgiAq",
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
        "inputTokens": 259,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16120,
    "cacheReadInputTokens": 16120,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16428
  },
  "metrics": {
    "latencyMs": 866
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_Citmb4FNfSWJmFMXJqgiAq",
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
          "toolUseId": "tooluse_Citmb4FNfSWJmFMXJqgiAq",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"page\": 1, \"page_count\": 1, \"line_count\": 25, \"start_line\": 1, \"end_line\": 25, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": {\"}, {\"line\": 4, \"text\": \"    \\\"name\\\": \\\"شركة السهل للتجارة\\\",\"}, {\"line\": 5, \"text\": \"    \\\"commercial_registration\\\": \\\"0097102\\\",\"}, {\"line\": 6, \"text\": \"    \\\"type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"manager\\\": \\\"نورة علي\\\",\"}, {\"line\": 8, \"text\": \"    \\\"manager_qid\\\": \\\"29000110011\\\"\"}, {\"line\": 9, \"text\": \"  },\"}, {\"line\": 10, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 11, \"text\": \"  \\\"current_capital_qar\\\": 200000,\"}, {\"line\": 12, \"text\": \"  \\\"requested_capital_qar\\\": 300000,\"}, {\"line\": 13, \"text\": \"  \\\"partners\\\": [\"}, {\"line\": 14, \"text\": \"    {\"}, {\"line\": 15, \"text\": \"      \\\"name\\\": \\\"نورة علي\\\",\"}, {\"line\": 16, \"text\": \"      \\\"shares\\\": 1200\"}, {\"line\": 17, \"text\": \"    },\"}, {\"line\": 18, \"text\": \"    {\"}, {\"line\": 19, \"text\": \"      \\\"name\\\": \\\"أحمد سالم\\\",\"}, {\"line\": 20, \"text\": \"      \\\"shares\\\": 800\"}, {\"line\": 21, \"text\": \"    }\"}, {\"line\": 22, \"text\": \"  ],\"}, {\"line\": 23, \"text\": \"  \\\"nominal_share_value_qar\\\": 100,\"}, {\"line\": 24, \"text\": \"  \\\"instruction\\\": \\\"زيادة متناسبة تحفظ نسب الشريكين؛ لا مرفقات أصلية ولا توقيع مدير أو شركاء. الشركة ليست ذات مالك واحد.\\\"\"}, {\"line\": 25, \"text\": \"}\"}]}"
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
    "input_tokens": 17320,
    "output_tokens": 27,
    "total_tokens": 17347,
    "provider_total_tokens": 17347,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16379,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.104970663000131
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
            "toolUseId": "tooluse_00aSg8qcDIqQVDjlBrjhMs",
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
    "cacheReadInputTokenCount": 16379,
    "cacheReadInputTokens": 16379,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 17347
  },
  "metrics": {
    "latencyMs": 750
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_00aSg8qcDIqQVDjlBrjhMs",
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
          "toolUseId": "tooluse_00aSg8qcDIqQVDjlBrjhMs",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-CAPITAL-CHANGE-FORM",
                    "title": "طلب الموافقة على رفع أو تخفيض رأس مال الشركات",
                    "url": "https://www.moci.gov.qa/sites/default/files/2026-05/%D8%B7%D9%84%D8%A8-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D9%81%D9%82%D8%A9-%D8%B9%D9%84%D9%89-%D8%B1%D9%81%D8%B9-%D8%AA%D8%AE%D9%81%D9%8A%D8%B6-%D8%B1%D8%A7%D9%94%D8%B3-%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:06:25.792132+00:00",
                    "sha256": "1b2620a04808dd59c7519f0b09eca82b970639ca2f85969cb489078d81927407",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      38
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17753,
    "output_tokens": 88,
    "total_tokens": 17841,
    "provider_total_tokens": 17841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17319,
    "cache_write_input_tokens": 433
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1922689359998913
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
              "identifier": "QA-CAPITAL-CHANGE-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_FwVpw0c7mfibPRJ6Ie3yf9",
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
        "inputTokens": 433,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17319,
    "cacheReadInputTokens": 17319,
    "cacheWriteInputTokenCount": 433,
    "cacheWriteInputTokens": 433,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 17841
  },
  "metrics": {
    "latencyMs": 1513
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
            "identifier": "QA-CAPITAL-CHANGE-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_FwVpw0c7mfibPRJ6Ie3yf9",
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
          "toolUseId": "tooluse_FwVpw0c7mfibPRJ6Ie3yf9",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.280029296875, \"height\": 841.8900146484375, \"widgets\": [{\"key\": \"1:1\", \"name\": \"3\", \"type\": \"Text\", \"value\": \"\", \"rect\": [54.98210144042969, 274.218994140625, 489.3760070800781, 293.20098876953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [55.63650131225586, 295.81903076171875, 471.04998779296875, 314.801025390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"4\", \"type\": \"Text\", \"value\": \"\", \"rect\": [281.3559875488281, 682.552978515625, 468.1709899902344, 701.5339965820312], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"5\", \"type\": \"Text\", \"value\": \"\", \"rect\": [50.652000427246094, 683.02099609375, 218.3070068359375, 702.0020141601562], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Date2_af_date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [56.87409973144531, 713.0250244140625, 237.11599731445312, 735.9130249023438], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Check Box1\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 353.8230285644531, 547.2020263671875, 366.47900390625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Check Box2\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 372.76702880859375, 547.2020263671875, 385.4230041503906], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Check Box3\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 410.89801025390625, 547.4450073242188, 423.55401611328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Check Box4\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 391.9540100097656, 547.4450073242188, 404.6100158691406], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}], \"text_lines\": [{\"text\": \"(طلب الموافقة على رفع / تخفيض رأس مال الشركات )تضامن – توصية بسيطة – ذات مسؤولية محدودة\", \"rect\": [54.749000549316406, 120.12032318115234, 542.4181518554688, 137.85232543945312]}, {\"text\": \"2015 ( لسنة11) نرجـــو من سيادتكـــم الموافقة على الطلب المذكـور أع\\u0002ه وفقاً \\bحكــام قانون الشــركات التجاريـة رقم\", \"rect\": [49.57619857788086, 204.20245361328125, 548.4404296875, 228.50242614746094]}, {\"text\": \".2005 ( لسنــــة25) ، وقانـــــون السجـــــل التجــــــاري رقـــــم2021 ( لسنــــة8) والمعـــــــدل بالقانــــــــون رقـــــــم\", \"rect\": [49.780181884765625, 233.5184326171875, 548.4404296875, 249.50242614746094]}, {\"text\": \"اسم الشركة : ........................................................................................................................................................................................................................................\", \"rect\": [51.67618179321289, 280.29443359375, 548.4420166015625, 296.2784423828125]}, {\"text\": \"سجل تجاري رقم: ..............................................................................................................................................................................................................................\", \"rect\": [53.09218215942383, 301.87042236328125, 548.4408569335938, 317.85443115234375]}, {\"text\": \"نوع الشركة المطلوب تعديلها:\", \"rect\": [414.5802001953125, 328.9784240722656, 548.440185546875, 346.2464294433594]}, {\"text\": \"السيد / مدير إدارة شؤون الشركات          المحترم\", \"rect\": [331.22821044921875, 167.00244140625, 548.0682373046875, 184.27044677734375]}, {\"text\": \"تحية طيبة وبعد،\", \"rect\": [476.272216796875, 186.38241577148438, 548.0682373046875, 202.7504119873047]}, {\"text\": \"بيانات الشركة اتية:\", \"rect\": [456.460205078125, 259.2703857421875, 548.4401245117188, 276.53839111328125]}, {\"text\": \"مرفق المستندات اتية:\", \"rect\": [440.3802185058594, 435.53839111328125, 548.43896484375, 452.806396484375]}, {\"text\": \"إدارة شؤون الشركــات\", \"rect\": [28.0, 43.053504943847656, 138.8100128173828, 61.70150375366211]}, {\"text\": \"Companies Aﬀairs\", \"rect\": [28.0585994720459, 61.683006286621094, 138.86656188964844, 83.89796447753906]}, {\"text\": \"Department\", \"rect\": [28.0585994720459, 80.57906341552734, 102.22522735595703, 102.79402160644531]}, {\"text\": \".الشركة ذات المسؤولية المحدودة\", \"rect\": [386.6347961425781, 353.24603271484375, 529.8296508789062, 369.23004150390625]}, {\"text\": \"الشركة ذات المسؤولية المحدودة مالكها شخص واحد.\", \"rect\": [303.0907897949219, 372.2420349121094, 529.8296508789062, 388.2260437011719]}, {\"text\": \"شركة التضامن.\", \"rect\": [466.6748046875, 391.238037109375, 529.8319702148438, 407.2220458984375]}, {\"text\": \"شركة التوصية البسيطة.\", \"rect\": [429.75079345703125, 410.2340393066406, 529.8307495117188, 426.2180480957031]}, {\"text\": \".1\", \"rect\": [542.1907958984375, 460.29803466796875, 548.4428100585938, 476.28204345703125]}, {\"text\": \".كتاب الى إدارة شؤون الشركات برفع / تخفيض رأس المال الموقع من مدير الشركة\", \"rect\": [187.0867919921875, 460.29803466796875, 530.4403686523438, 476.28204345703125]}, {\"text\": \".2\", \"rect\": [540.2587890625, 479.2940368652344, 548.4427490234375, 495.2780456542969]}, {\"text\": \".صورة اثبات الشخصية للشخص المفوض\", \"rect\": [360.83477783203125, 479.2940368652344, 530.4439697265625, 495.2780456542969]}, {\"text\": \".3\", \"rect\": [540.1748046875, 498.2900390625, 548.4428100585938, 514.2740478515625]}, {\"text\": \".صورة من السجل التجاري ساري\", \"rect\": [397.5068054199219, 498.2900390625, 530.4452514648438, 514.2740478515625]}, {\"text\": \".4\", \"rect\": [540.246826171875, 517.2860107421875, 548.4428100585938, 533.27001953125]}, {\"text\": \".صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل\", \"rect\": [250.350830078125, 517.2860107421875, 530.444091796875, 533.27001953125]}, {\"text\": \".5\", \"rect\": [540.1268310546875, 536.2820434570312, 548.4428100585938, 552.2660522460938]}, {\"text\": \".عقود التأسيس المعدلة\", \"rect\": [429.27081298828125, 536.2820434570312, 530.44287109375, 552.2660522460938]}, {\"text\": \".6\", \"rect\": [539.9708251953125, 555.278076171875, 548.4428100585938, 571.2620849609375]}, {\"text\": \".تعبئة نموذج السجل التجاري\", \"rect\": [409.2068176269531, 555.278076171875, 530.44287109375, 571.2620849609375]}, {\"text\": \".7\", \"rect\": [540.6188354492188, 574.2740478515625, 548.4428100585938, 590.258056640625]}, {\"text\": \".إقرار من الشركاء برفع / تخفيض رأس مال الشركة\", \"rect\": [321.5228271484375, 574.2740478515625, 530.442626953125, 590.258056640625]}, {\"text\": \".8\", \"rect\": [539.6348266601562, 593.27001953125, 548.4428100585938, 609.2540283203125]}, {\"text\": \".رأي مدقق الحسابات برفع رأس مال الشركة\", \"rect\": [347.5268249511719, 593.27001953125, 530.44287109375, 609.2540283203125]}, {\"text\": \".9\", \"rect\": [540.018798828125, 612.2660522460938, 548.4428100585938, 628.2500610351562]}, {\"text\": \".صورة من أخر ميزانية\", \"rect\": [440.86279296875, 612.2660522460938, 530.4426879882812, 628.2500610351562]}, {\"text\": \".10\", \"rect\": [535.8787841796875, 631.2620849609375, 548.4428100585938, 647.24609375]}, {\"text\": \".أي مستندات أخرى قد تطلبها اµدارة\", \"rect\": [380.07080078125, 631.2620849609375, 530.4415893554688, 647.24609375]}, {\"text\": \"إسم مقدم الطلب : .................................................................................................. رقم البطاقة : ..........................................................................................\", \"rect\": [48.31878662109375, 688.7060546875, 548.5958862304688, 704.6900634765625]}, {\"text\": \"التوقيع : ............................................................................................................................... التاريخ : ...................................................................................................\", \"rect\": [47.970787048339844, 719.4020385742188, 548.5982055664062, 735.3860473632812]}, {\"text\": \"*\", \"rect\": [543.30859375, 655.1552124023438, 548.5115966796875, 670.1592407226562]}, {\"text\": \"اقر بصحة المستندات والمتطلبات والبيانات الواردة أعه واتحمل المسئولية الكاملة عن مخالفــة احكــام القانـون المذكــور.\", \"rect\": [47.021575927734375, 655.1552124023438, 530.5145263671875, 670.1592407226562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 595.281005859375, 841.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [0.05299999937415123, 316.30401611328125, 595.281005859375, 841.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 485.6002197265625, -423.0302734375, 485.19921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 503.3502197265625, 1074.3817138671875, 503.7502136230469]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 488.84332275390625, -423.0302734375, 488.4403381347656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 506.5353088378906, 1074.3817138671875, 506.9383239746094]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 492.0873107910156, -423.0302734375, 491.6793212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 509.7193298339844, 1074.3817138671875, 510.1273193359375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 495.3304443359375, -423.0302734375, 494.9184265136719]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 512.9044189453125, 1074.3817138671875, 513.3154296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 498.5726013183594, -423.0302734375, 498.1585998535156]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 516.089599609375, 1074.3817138671875, 516.5036010742188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 501.8164978027344, -423.0302734375, 501.3974914550781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 519.2734985351562, 1074.3817138671875, 519.6925048828125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 505.05975341796875, -423.0302734375, 504.6377258300781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 522.458740234375, 1074.3817138671875, 522.8807373046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 508.3018493652344, -423.0302734375, 507.8768615722656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 525.6438598632812, 1074.3817138671875, 526.06884765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 511.5458068847656, -423.0302734375, 511.1168212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 528.8278198242188, 1074.3817138671875, 529.2578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 514.7891235351562, -423.0302734375, 514.3561401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 532.0121459960938, 1074.3817138671875, 532.4451293945312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 518.0322875976562, -423.0302734375, 517.5963134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 535.1973266601562, 1074.3817138671875, 535.63330078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 521.2761840820312, -423.0302734375, 520.836181640625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 538.3812255859375, 1074.3817138671875, 538.8222045898438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 524.5193481445312, -423.0302734375, 524.0753784179688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 541.56640625, 1074.3817138671875, 542.0103759765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 527.761474609375, -423.0302734375, 527.3145141601562]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 544.75146484375, 1074.3817138671875, 545.198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 531.0045166015625, -423.0302734375, 530.5535278320312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 547.9365234375, 1074.3817138671875, 548.3875122070312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 534.2485961914062, -423.0302734375, 533.7936401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 551.12060546875, 1074.3817138671875, 551.5756225585938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 537.4907836914062, -423.0302734375, 537.0327758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 554.3057861328125, 1074.3817138671875, 554.7637939453125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 540.73388671875, -423.0302734375, 540.2728881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 557.4909057617188, 1074.3817138671875, 557.951904296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 543.9778442382812, -423.0302734375, 543.5118408203125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 560.6748657226562, 1074.3817138671875, 561.140869140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 547.2210083007812, -423.0302734375, 546.751953125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 563.8599853515625, 1074.3817138671875, 564.3289794921875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 550.4642333984375, -423.0302734375, 549.9921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 567.0452270507812, 1074.3817138671875, 567.5172119140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 553.7081298828125, -423.0302734375, 553.2311401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 570.2291259765625, 1074.3817138671875, 570.7061157226562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 556.9503173828125, -423.0302734375, 556.4713134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 573.414306640625, 1074.3817138671875, 573.894287109375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 560.1934204101562, -423.0302734375, 559.7103881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 576.5994262695312, 1074.3817138671875, 577.0823974609375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 563.4374389648438, -423.0302734375, 562.9494018554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 579.783447265625, 1074.3817138671875, 580.2714233398438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 566.6804809570312, -423.0302734375, 566.189453125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 582.9684448242188, 1074.3817138671875, 583.45947265625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 569.9227294921875, -423.0302734375, 569.4287109375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 586.1536865234375, 1074.3817138671875, 586.647705078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 573.1666259765625, -423.0302734375, 572.6676025390625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 589.3375854492188, 1074.3817138671875, 589.8366088867188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 576.4097900390625, -423.0302734375, 575.9077758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 592.5227661132812, 1074.3817138671875, 593.0247802734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 579.6531982421875, -423.0302734375, 579.148193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 595.7072143554688, 1074.3817138671875, 596.2122192382812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 582.8970947265625, -423.0302734375, 582.3871459960938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 598.89111328125, 1074.3817138671875, 599.401123046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 586.1392822265625, -423.0302734375, 585.6273193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 602.0762939453125, 1074.3817138671875, 602.5892944335938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 589.3823852539062, -423.0302734375, 588.8663940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 605.2614135742188, 1074.3817138671875, 605.7774047851562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 592.6262817382812, -423.0302734375, 592.1052856445312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 608.4462890625, 1074.3817138671875, 608.96630859375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 595.8695678710938, -423.0302734375, 595.3455200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 611.6305541992188, 1074.3817138671875, 612.154541015625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 599.1116943359375, -423.0302734375, 598.584716796875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 614.8157348632812, 1074.3817138671875, 615.3427124023438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 602.3558349609375, -423.0302734375, 601.8248291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 617.9998168945312, 1074.3817138671875, 618.5308227539062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 605.598876953125, -423.0302734375, 605.0638427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 621.1848754882812, 1074.3817138671875, 621.7198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 608.8419189453125, -423.0302734375, 608.3038940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 624.369873046875, 1074.3817138671875, 624.9078979492188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 612.0858154296875, -423.0302734375, 611.5438232421875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 627.5548095703125, 1074.3817138671875, 628.0968017578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 615.3290405273438, -423.0302734375, 614.7830200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 630.739013671875, 1074.3817138671875, 631.2850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 618.5712280273438, -423.0302734375, 618.023193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 633.9241943359375, 1074.3817138671875, 634.4732055664062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 621.8153076171875, -423.0302734375, 621.2623291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 637.1083374023438, 1074.3817138671875, 637.6613159179688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 625.058349609375, -423.0302734375, 624.5013427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 640.2933349609375, 1074.3817138671875, 640.850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 628.3004760742188, -423.0302734375, 627.741455078125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 643.4784545898438, 1074.3817138671875, 644.0384521484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 631.5436401367188, -423.0302734375, 630.9806518554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 646.6636352539062, 1074.3817138671875, 647.2266235351562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 634.7875366210938, -423.0302734375, 634.2195434570312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 649.8485107421875, 1074.3817138671875, 650.41552734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 638.0307006835938, -423.0302734375, 637.460693359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 653.03271484375, 1074.3817138671875, 653.6036987304688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 641.2738037109375, -423.0302734375, 640.6998291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 656.2178344726562, 1074.3817138671875, 656.7918090820312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 644.5177001953125, -423.0302734375, 643.938720703125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 659.4027099609375, 1074.3817138671875, 659.980712890625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 647.7600708007812, -423.0302734375, 647.1790771484375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 662.5861206054688, 1074.3817138671875, 663.1680908203125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 651.0032958984375, -423.0302734375, 650.4183349609375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 665.7713012695312, 1074.3817138671875, 666.3563232421875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 654.2472534179688, -423.0302734375, 653.6572265625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 668.9562377929688, 1074.3817138671875, 669.5452270507812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 657.4893798828125, -423.0302734375, 656.8973999023438]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 672.1414184570312, 1074.3817138671875, 672.7333984375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 660.7324829101562, -423.0302734375, 660.1375122070312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 675.3255004882812, 1074.3817138671875, 675.9215087890625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 663.9765625, -423.0302734375, 663.3755493164062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 678.5105590820312, 1074.3817138671875, 679.1105346679688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 667.2196044921875, -423.0302734375, 666.6156005859375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 681.695556640625, 1074.3817138671875, 682.298583984375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 670.4628295898438, -423.0302734375, 669.8558349609375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 684.8798217773438, 1074.3817138671875, 685.48681640625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 673.7067260742188, -423.0302734375, 673.095703125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 688.064697265625, 1074.3817138671875, 688.6757202148438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 676.9489135742188, -423.0302734375, 676.3348999023438]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 691.2498779296875, 1074.3817138671875, 691.8638916015625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 680.1920166015625, -423.0302734375, 679.5750122070312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 694.4349975585938, 1074.3817138671875, 695.052001953125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 683.4362182617188, -423.0302734375, 682.814208984375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 697.6192626953125, 1074.3817138671875, 698.240234375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 686.6790771484375, -423.0302734375, 686.0531005859375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 700.8040771484375, 1074.3817138671875, 701.4290771484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 689.9213256835938, -423.0302734375, 689.2933349609375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 703.9893188476562, 1074.3817138671875, 704.6173095703125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 693.1644287109375, -423.0302734375, 692.5324096679688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 707.1734008789062, 1074.3817138671875, 707.805419921875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 696.4083862304688, -423.0302734375, 695.7713623046875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 710.3583984375, 1074.3817138671875, 710.994384765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 699.6514892578125, -423.0302734375, 699.0125122070312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 713.5435180664062, 1074.3817138671875, 714.1824951171875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 702.89453125, -423.0302734375, 702.2515258789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 716.728515625, 1074.3817138671875, 717.3715209960938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 706.1386108398438, -423.0302734375, 705.4916381835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 719.9126586914062, 1074.3817138671875, 720.5596313476562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 709.3807983398438, -423.0302734375, 708.7307739257812]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 723.0977783203125, 1074.3817138671875, 723.747802734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 712.6239013671875, -423.0302734375, 711.9708862304688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 726.2828979492188, 1074.3817138671875, 726.9359130859375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 715.8681640625, -423.0302734375, 715.2091674804688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 729.4661254882812, 1074.3817138671875, 730.1241455078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 719.1101684570312, -423.0302734375, 718.44921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 732.6511840820312, 1074.3817138671875, 733.3121948242188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 722.3534545898438, -423.0302734375, 721.689453125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 735.83642578125, 1074.3817138671875, 736.5004272460938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 725.5973510742188, -423.0302734375, 724.9283447265625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 739.0203247070312, 1074.3817138671875, 739.6893310546875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 728.8405151367188, -423.0302734375, 728.1685180664062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 742.2055053710938, 1074.3817138671875, 742.8775024414062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 732.0836181640625, -423.0302734375, 731.4086303710938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 745.390625, 1074.3817138671875, 746.0656127929688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 735.32763671875, -423.0302734375, 734.6476440429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 748.5746459960938, 1074.3817138671875, 749.254638671875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 738.5697021484375, -423.0302734375, 737.88671875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 751.7597045898438, 1074.3817138671875, 752.4426879882812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 741.8129272460938, -423.0302734375, 741.1268920898438]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 754.9449462890625, 1074.3817138671875, 755.6309204101562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 745.0568237304688, -423.0302734375, 744.3658447265625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 758.1288452148438, 1074.3817138671875, 758.81982421875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 748.2999877929688, -423.0302734375, 747.60498046875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 761.3140258789062, 1074.3817138671875, 762.0079956054688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 751.5421142578125, -423.0302734375, 750.8450927734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 764.4990844726562, 1074.3817138671875, 765.1961059570312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 754.7861328125, -423.0302734375, 754.0841064453125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 767.68310546875, 1074.3817138671875, 768.3851318359375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 758.0292358398438, -423.0302734375, 757.32421875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 770.8682250976562, 1074.3817138671875, 771.5732421875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 761.2723999023438, -423.0302734375, 760.5643920898438]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 774.0534057617188, 1074.3817138671875, 774.7614135742188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 764.5162963867188, -423.0302734375, 763.8033447265625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 777.2373046875, 1074.3817138671875, 777.9503173828125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 767.7584838867188, -423.0302734375, 767.0435180664062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 780.4224853515625, 1074.3817138671875, 781.1384887695312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 771.0015869140625, -423.0302734375, 770.2825927734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 783.6076049804688, 1074.3817138671875, 784.3265991210938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 774.245849609375, -423.0302734375, 773.5228271484375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 786.7918090820312, 1074.3817138671875, 787.5148315429688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 777.4887084960938, -423.0302734375, 776.76171875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 789.9767456054688, 1074.3817138671875, 790.7037353515625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 780.7308959960938, -423.0302734375, 780.0009155273438]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 793.1619262695312, 1074.3817138671875, 793.8919067382812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 783.9750366210938, -423.0302734375, 783.2410278320312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 796.3460083007812, 1074.3817138671875, 797.0800170898438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 787.2182006835938, -423.0302734375, 786.4801635742188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 799.5302124023438, 1074.3817138671875, 800.2681884765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 790.46142578125, -423.0302734375, 789.7203979492188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 802.7153930664062, 1074.3817138671875, 803.4564208984375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 793.7045288085938, -423.0302734375, 792.9605102539062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 805.9005126953125, 1074.3817138671875, 806.64453125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 796.9484252929688, -423.0302734375, 796.199462890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 809.0844116210938, 1074.3817138671875, 809.8334350585938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 800.1906127929688, -423.0302734375, 799.4385986328125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 812.2695922851562, 1074.3817138671875, 813.0216064453125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 803.433837890625, -423.0302734375, 802.6788330078125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 815.454833984375, 1074.3817138671875, 816.2098388671875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 806.677734375, -423.0302734375, 805.917724609375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 818.6387329101562, 1074.3817138671875, 819.3987426757812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 809.919921875, -423.0302734375, 809.1569213867188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 821.8239135742188, 1074.3817138671875, 822.5869140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 813.1630249023438, -423.0302734375, 812.3970336914062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 825.009033203125, 1074.3817138671875, 825.7750244140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 816.4069213867188, -423.0302734375, 815.6359252929688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 828.1929321289062, 1074.3817138671875, 828.9639282226562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 819.6500854492188, -423.0302734375, 818.8770751953125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 831.3781127929688, 1074.3817138671875, 832.152099609375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 822.893310546875, -423.0302734375, 822.1163330078125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 834.5633544921875, 1074.3817138671875, 835.34033203125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 826.13720703125, -423.0302734375, 825.355224609375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 837.7472534179688, 1074.3817138671875, 838.5292358398438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 829.37939453125, -423.0302734375, 828.5953979492188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 840.9324340820312, 1074.3817138671875, 841.7174072265625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 832.6224975585938, -423.0302734375, 831.8345336914062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 844.1174926757812, 1074.3817138671875, 844.905517578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 835.8663940429688, -423.0302734375, 835.0734252929688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 847.3013916015625, 1074.3817138671875, 848.0944213867188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 839.109619140625, -423.0302734375, 838.3135986328125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 850.486572265625, 1074.3817138671875, 851.2825927734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 842.351806640625, -423.0302734375, 841.5527954101562]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 853.6718139648438, 1074.3817138671875, 854.4708251953125]}, {\"kind\": \"line\", \"coordinates\": [406.977294921875, 496.89752197265625, 332.1482849121094, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [332.1482849121094, 487.8275146484375, 332.1033020019531, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [332.1033020019531, 487.822509765625, 257.2332763671875, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [257.2332763671875, 496.89752197265625, 182.4113006591797, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [182.4113006591797, 487.8275146484375, 182.36630249023438, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [182.36630249023438, 487.822509765625, 107.49929809570312, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [107.49929809570312, 496.89752197265625, 32.67529296875, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [32.67529296875, 487.8275146484375, 32.63031005859375, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [32.63031005859375, 487.822509765625, -42.234710693359375, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [-42.234710693359375, 496.89752197265625, -117.06170654296875, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [-117.06170654296875, 487.8275146484375, -117.106689453125, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [-117.106689453125, 487.822509765625, -191.9716796875, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [-191.9716796875, 496.89752197265625, -266.7886962890625, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [-266.7886962890625, 487.8275146484375, -266.83270263671875, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [-266.83270263671875, 487.822509765625, -341.6937255859375, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [-341.6937255859375, 496.89752197265625, -360.65869140625, 494.5985107421875]}, {\"kind\": \"line\", \"coordinates\": [-360.65869140625, 494.5985107421875, -360.65869140625, 495.0035095214844]}, {\"kind\": \"line\", \"coordinates\": [-360.65869140625, 495.0035095214844, -341.73773193359375, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [-341.73773193359375, 497.2975158691406, -341.6937255859375, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [-341.6937255859375, 497.301513671875, -266.83270263671875, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [-266.83270263671875, 488.2275085449219, -192.0167236328125, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [-192.0167236328125, 497.2975158691406, -191.9716796875, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [-191.9716796875, 497.301513671875, -117.106689453125, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [-117.106689453125, 488.2275085449219, -42.28070068359375, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [-42.28070068359375, 497.2975158691406, -42.234710693359375, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [-42.234710693359375, 497.301513671875, 32.63031005859375, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [32.63031005859375, 488.2275085449219, 107.45428466796875, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [107.45428466796875, 497.2975158691406, 107.49929809570312, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [107.49929809570312, 497.301513671875, 182.36630249023438, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [182.36630249023438, 488.2275085449219, 257.1893005371094, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [257.1893005371094, 497.2975158691406, 257.2332763671875, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [257.2332763671875, 497.301513671875, 332.1033020019531, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [332.1033020019531, 488.2275085449219, 406.9322814941406, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [406.9322814941406, 497.2975158691406, 406.977294921875, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [406.977294921875, 497.301513671875, 481.852294921875, 488.2275085449219]}, {\"kind\": \"line\", \"coordinates\": [481.852294921875, 488.2275085449219, 556.6702880859375, 497.2975158691406]}, {\"kind\": \"line\", \"coordinates\": [556.6702880859375, 497.2975158691406, 556.71533203125, 497.301513671875]}, {\"kind\": \"line\", \"coordinates\": [556.71533203125, 497.301513671875, 608.6942749023438, 491.00152587890625]}, {\"kind\": \"line\", \"coordinates\": [608.6942749023438, 491.00152587890625, 608.6942749023438, 490.5965270996094]}, {\"kind\": \"line\", \"coordinates\": [608.6942749023438, 490.5965270996094, 556.71533203125, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [556.71533203125, 496.89752197265625, 481.89727783203125, 487.8275146484375]}, {\"kind\": \"line\", \"coordinates\": [481.89727783203125, 487.8275146484375, 481.852294921875, 487.822509765625]}, {\"kind\": \"line\", \"coordinates\": [481.852294921875, 487.822509765625, 406.977294921875, 496.89752197265625]}, {\"kind\": \"line\", \"coordinates\": [-416.6504211425781, 491.4410095214844, -416.4554138183594, 491.0639953613281]}, {\"kind\": \"line\", \"coordinates\": [-416.4554138183594, 491.0639953613281, -416.5523986816406, 491.25201416015625]}, {\"kind\": \"line\", \"coordinates\": [-416.5523986816406, 491.25201416015625, -416.4974060058594, 491.05499267578125]}, {\"kind\": \"line\", \"coordinates\": [332.1055908203125, 491.3550109863281, 332.1065979003906, 491.3550109863281]}, {\"kind\": \"line\", \"coordinates\": [1080.8055419921875, 491.05499267578125, 1080.9586181640625, 491.4410095214844]}, {\"kind\": \"line\", \"coordinates\": [556.7595825195312, 500.7770080566406, 556.7506103515625, 500.7770080566406]}, {\"kind\": \"line\", \"coordinates\": [406.9895935058594, 500.802001953125, 406.9866027832031, 500.802001953125]}, {\"kind\": \"line\", \"coordinates\": [257.216064453125, 504.3043212890625, 257.215087890625, 504.3043212890625]}, {\"kind\": \"line\", \"coordinates\": [-416.6509094238281, 494.67132568359375, -416.5528869628906, 494.4803161621094]}, {\"kind\": \"line\", \"coordinates\": [-416.5528869628906, 494.4803161621094, -416.4909362792969, 494.2823181152344]}, {\"kind\": \"line\", \"coordinates\": [182.3630828857422, 494.85931396484375, 182.3660888671875, 494.85931396484375]}, {\"kind\": \"line\", \"coordinates\": [1080.799072265625, 494.2823181152344, 1080.9581298828125, 494.67132568359375]}, {\"kind\": \"line\", \"coordinates\": [406.99609375, 504.3043212890625, 406.9950866699219, 504.3043212890625]}, {\"kind\": \"line\", \"coordinates\": [257.20947265625, 507.8075256347656, 257.20849609375, 507.8075256347656]}, {\"kind\": \"line\", \"coordinates\": [107.43350219726562, 507.7335205078125, 107.42950439453125, 507.7335205078125]}, {\"kind\": \"line\", \"coordinates\": [-416.6515197753906, 497.8995361328125, -416.4855041503906, 497.5085144042969]}, {\"kind\": \"line\", \"coordinates\": [182.35549926757812, 498.37652587890625, 182.3574981689453, 498.37652587890625]}, {\"kind\": \"line\", \"coordinates\": [481.8605041503906, 498.37652587890625, 481.86248779296875, 498.37652587890625]}, {\"kind\": \"line\", \"coordinates\": [1080.79345703125, 497.5085144042969, 1080.95947265625, 497.8995361328125]}, {\"kind\": \"line\", \"coordinates\": [556.7874755859375, 507.7325134277344, 556.782470703125, 507.7325134277344]}, {\"kind\": \"line\", \"coordinates\": [407.00250244140625, 507.8075256347656, 407.0014953613281, 507.8075256347656]}, {\"kind\": \"line\", \"coordinates\": [257.2052001953125, 511.309814453125, 257.2041931152344, 511.309814453125]}, {\"kind\": \"line\", \"coordinates\": [107.41819763183594, 511.2108154296875, 107.41419982910156, 511.2108154296875]}, {\"kind\": \"line\", \"coordinates\": [-416.65081787109375, 501.12982177734375, -416.45281982421875, 500.7418212890625]}, {\"kind\": \"line\", \"coordinates\": [-416.45281982421875, 500.7418212890625, -416.55181884765625, 500.9358215332031]}, {\"kind\": \"line\", \"coordinates\": [-416.55181884765625, 500.9358215332031, -416.48077392578125, 500.73480224609375]}, {\"kind\": \"line\", \"coordinates\": [631.607177734375, 501.7488098144531, 631.6162109375, 501.7488098144531]}, {\"kind\": \"line\", \"coordinates\": [1080.7891845703125, 500.7358093261719, 1080.960205078125, 501.12982177734375]}, {\"kind\": \"line\", \"coordinates\": [407.0072021484375, 511.309814453125, 407.00518798828125, 511.309814453125]}, {\"kind\": \"line\", \"coordinates\": [257.20098876953125, 514.81298828125, 257.1990051269531, 514.81298828125]}, {\"kind\": \"line\", \"coordinates\": [107.40701293945312, 514.68896484375, 107.4010009765625, 514.68896484375]}, {\"kind\": \"line\", \"coordinates\": [-416.65301513671875, 504.3580017089844, -416.45098876953125, 503.9679870605469]}, {\"kind\": \"line\", \"coordinates\": [-416.45098876953125, 503.9679870605469, -416.552001953125, 504.1629943847656]}, {\"kind\": \"line\", \"coordinates\": [-416.552001953125, 504.1629943847656, -416.47601318359375, 503.96099853515625]}, {\"kind\": \"line\", \"coordinates\": [32.576995849609375, 505.2279968261719, 32.587005615234375, 505.2279968261719]}, {\"kind\": \"line\", \"coordinates\": [182.3350067138672, 505.40997314453125, 182.3380126953125, 505.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [481.8790283203125, 505.4109802246094, 481.88201904296875, 505.4109802246094]}, {\"kind\": \"line\", \"coordinates\": [1080.7850341796875, 503.96099853515625, 1080.9620361328125, 504.3580017089844]}, {\"kind\": \"line\", \"coordinates\": [556.8140258789062, 514.68896484375, 556.8070068359375, 514.68896484375]}, {\"kind\": \"line\", \"coordinates\": [407.01202392578125, 514.81298828125, 407.010009765625, 514.81298828125]}, {\"kind\": \"line\", \"coordinates\": [257.1952819824219, 518.3153076171875, 257.19427490234375, 518.3153076171875]}, {\"kind\": \"line\", \"coordinates\": [-416.6527404785156, 507.58831787109375, -416.4497375488281, 507.1943054199219]}, {\"kind\": \"line\", \"coordinates\": [-416.4497375488281, 507.1943054199219, -416.5517272949219, 507.39129638671875]}, {\"kind\": \"line\", \"coordinates\": [-416.5517272949219, 507.39129638671875, -416.4717102050781, 507.18829345703125]}, {\"kind\": \"line\", \"coordinates\": [182.32528686523438, 508.9283142089844, 182.33029174804688, 508.9283142089844]}, {\"kind\": \"line\", \"coordinates\": [481.8883056640625, 508.9283142089844, 481.89227294921875, 508.9283142089844]}, {\"kind\": \"line\", \"coordinates\": [1080.78125, 507.18829345703125, 1080.9613037109375, 507.58831787109375]}, {\"kind\": \"line\", \"coordinates\": [407.0173034667969, 518.3153076171875, 407.0152893066406, 518.3153076171875]}, {\"kind\": \"line\", \"coordinates\": [257.19049072265625, 521.8167724609375, 257.1885070800781, 521.8167724609375]}, {\"kind\": \"line\", \"coordinates\": [107.38250732421875, 521.644775390625, 107.37249755859375, 521.644775390625]}, {\"kind\": \"line\", \"coordinates\": [-416.6534729003906, 510.8177490234375, -416.4494934082031, 510.41973876953125]}, {\"kind\": \"line\", \"coordinates\": [-416.4494934082031, 510.41973876953125, -416.5514831542969, 510.6187438964844]}, {\"kind\": \"line\", \"coordinates\": [-416.5514831542969, 510.6187438964844, -416.4684753417969, 510.41473388671875]}, {\"kind\": \"line\", \"coordinates\": [182.3155059814453, 512.4447631835938, 182.32049560546875, 512.4447631835938]}, {\"kind\": \"line\", \"coordinates\": [481.896484375, 512.4447631835938, 481.9024963378906, 512.4447631835938]}, {\"kind\": \"line\", \"coordinates\": [1006.008544921875, 519.6897583007812, 1006.009521484375, 519.6897583007812]}, {\"kind\": \"line\", \"coordinates\": [1080.7774658203125, 510.41473388671875, 1080.9625244140625, 510.8177490234375]}, {\"kind\": \"line\", \"coordinates\": [556.842529296875, 521.644775390625, 556.83251953125, 521.644775390625]}, {\"kind\": \"line\", \"coordinates\": [407.0215148925781, 521.8177490234375, 407.0195007324219, 521.8177490234375]}, {\"kind\": \"line\", \"coordinates\": [257.1867980957031, 525.3193359375, 257.1838073730469, 525.3193359375]}, {\"kind\": \"line\", \"coordinates\": [107.36981201171875, 525.122314453125, 107.35781860351562, 525.122314453125]}, {\"kind\": \"line\", \"coordinates\": [-416.65521240234375, 514.04736328125, -416.44818115234375, 513.6453247070312]}, {\"kind\": \"line\", \"coordinates\": [-416.44818115234375, 513.6453247070312, -416.55218505859375, 513.8463134765625]}, {\"kind\": \"line\", \"coordinates\": [-416.55218505859375, 513.8463134765625, -416.46417236328125, 513.641357421875]}, {\"kind\": \"line\", \"coordinates\": [182.30380249023438, 515.9623413085938, 182.30979919433594, 515.9623413085938]}, {\"kind\": \"line\", \"coordinates\": [481.90679931640625, 515.9623413085938, 481.913818359375, 515.9623413085938]}, {\"kind\": \"line\", \"coordinates\": [1006.0067749023438, 522.9473266601562, 1006.0117797851562, 522.9473266601562]}, {\"kind\": \"line\", \"coordinates\": [1080.7738037109375, 513.641357421875, 1080.9638671875, 514.04736328125]}, {\"kind\": \"line\", \"coordinates\": [931.227783203125, 514.9283447265625, 931.2247924804688, 514.9283447265625]}, {\"kind\": \"line\", \"coordinates\": [556.8547973632812, 525.1233520507812, 556.8447875976562, 525.1233520507812]}, {\"kind\": \"line\", \"coordinates\": [407.02581787109375, 525.3193359375, 407.0238037109375, 525.3193359375]}, {\"kind\": \"line\", \"coordinates\": [257.18212890625, 528.8223876953125, 257.1791076660156, 528.8223876953125]}, {\"kind\": \"line\", \"coordinates\": [-267.0469055175781, 518.2573852539062, -267.0498962402344, 518.2573852539062]}, {\"kind\": \"line\", \"coordinates\": [-416.6559143066406, 517.2763671875, -416.4479064941406, 516.8713989257812]}, {\"kind\": \"line\", \"coordinates\": [-416.4479064941406, 516.8713989257812, -416.5519104003906, 517.0744018554688]}, {\"kind\": \"line\", \"coordinates\": [-416.5519104003906, 517.0744018554688, -416.4618835449219, 516.8673706054688]}, {\"kind\": \"line\", \"coordinates\": [-341.6758728027344, 526.2113647460938, -341.6698913574219, 526.2113647460938]}, {\"kind\": \"line\", \"coordinates\": [-192.05886840820312, 527.077392578125, -192.05691528320312, 527.077392578125]}, {\"kind\": \"line\", \"coordinates\": [182.2921142578125, 519.4793701171875, 182.30010986328125, 519.4793701171875]}, {\"kind\": \"line\", \"coordinates\": [481.9161071777344, 519.4793701171875, 481.923095703125, 519.4793701171875]}, {\"kind\": \"line\", \"coordinates\": [856.339111328125, 527.0733642578125, 856.3431396484375, 527.0733642578125]}, {\"kind\": \"line\", \"coordinates\": [1006.0030517578125, 526.202392578125, 1006.01513671875, 526.202392578125]}, {\"kind\": \"line\", \"coordinates\": [1080.7701416015625, 516.8673706054688, 1080.965087890625, 517.2763671875]}, {\"kind\": \"line\", \"coordinates\": [781.5241088867188, 519.0303955078125, 781.5230712890625, 519.0303955078125]}, {\"kind\": \"line\", \"coordinates\": [407.0310974121094, 528.8223876953125, 407.0281066894531, 528.8223876953125]}, {\"kind\": \"line\", \"coordinates\": [257.17730712890625, 532.3248291015625, 257.17327880859375, 532.3248291015625]}, {\"kind\": \"line\", \"coordinates\": [107.34527587890625, 532.078857421875, 107.33029174804688, 532.078857421875]}, {\"kind\": \"line\", \"coordinates\": [-117.36273193359375, 522.4488525390625, -117.36572265625, 522.4488525390625]}, {\"kind\": \"line\", \"coordinates\": [-267.06170654296875, 521.5958251953125, -267.07073974609375, 521.5958251953125]}, {\"kind\": \"line\", \"coordinates\": [-416.65673828125, 520.505859375, -416.45770263671875, 520.0948486328125]}, {\"kind\": \"line\", \"coordinates\": [-192.07568359375, 530.4308471679688, -192.07073974609375, 530.4308471679688]}, {\"kind\": \"line\", \"coordinates\": [706.6203002929688, 531.1558227539062, 706.6212768554688, 531.1558227539062]}, {\"kind\": \"line\", \"coordinates\": [856.3472900390625, 530.4258422851562, 856.3572998046875, 530.4258422851562]}, {\"kind\": \"line\", \"coordinates\": [1080.767333984375, 520.0948486328125, 1080.96630859375, 520.505859375]}, {\"kind\": \"line\", \"coordinates\": [931.2782592773438, 521.6028442382812, 931.2642822265625, 521.6028442382812]}, {\"kind\": \"line\", \"coordinates\": [781.55126953125, 522.453857421875, 781.5462646484375, 522.453857421875]}, {\"kind\": \"line\", \"coordinates\": [556.88330078125, 532.078857421875, 556.8662719726562, 532.078857421875]}, {\"kind\": \"line\", \"coordinates\": [407.0362854003906, 532.3248291015625, 407.03228759765625, 532.3248291015625]}, {\"kind\": \"line\", \"coordinates\": [257.172607421875, 535.8271484375, 257.1676025390625, 535.8271484375]}, {\"kind\": \"line\", \"coordinates\": [-117.38143920898438, 525.8731689453125, -117.38943481445312, 525.8731689453125]}, {\"kind\": \"line\", \"coordinates\": [-416.6584167480469, 523.7351684570312, -416.4563903808594, 523.3211669921875]}, {\"kind\": \"line\", \"coordinates\": [-42.38641357421875, 534.5841674804688, -42.3834228515625, 534.5841674804688]}, {\"kind\": \"line\", \"coordinates\": [182.2705841064453, 526.5131225585938, 182.28158569335938, 526.5131225585938]}, {\"kind\": \"line\", \"coordinates\": [481.93560791015625, 526.5131225585938, 481.94659423828125, 526.5131225585938]}, {\"kind\": \"line\", \"coordinates\": [706.631591796875, 534.5811767578125, 706.6356201171875, 534.5811767578125]}, {\"kind\": \"line\", \"coordinates\": [856.3555908203125, 533.7791748046875, 856.36962890625, 533.7791748046875]}, {\"kind\": \"line\", \"coordinates\": [1005.99462890625, 532.7151489257812, 1006.0216064453125, 532.7151489257812]}, {\"kind\": \"line\", \"coordinates\": [1080.7635498046875, 523.3211669921875, 1080.965576171875, 523.7351684570312]}, {\"kind\": \"line\", \"coordinates\": [931.3026123046875, 524.9401245117188, 931.2825927734375, 524.9401245117188]}, {\"kind\": \"line\", \"coordinates\": [407.04058837890625, 535.8271484375, 407.0365905761719, 535.8271484375]}, {\"kind\": \"line\", \"coordinates\": [257.1688232421875, 539.330322265625, 257.163818359375, 539.330322265625]}, {\"kind\": \"line\", \"coordinates\": [32.384796142578125, 530.0313110351562, 32.381805419921875, 530.0313110351562]}, {\"kind\": \"line\", \"coordinates\": [-117.40316772460938, 529.2953491210938, -117.41421508789062, 529.2953491210938]}, {\"kind\": \"line\", \"coordinates\": [-267.0931701660156, 528.2713012695312, -267.1152038574219, 528.2713012695312]}, {\"kind\": \"line\", \"coordinates\": [-416.6581726074219, 526.96533203125, -416.4541931152344, 526.54833984375]}, {\"kind\": \"line\", \"coordinates\": [-42.4031982421875, 538.0093383789062, -42.396209716796875, 538.0093383789062]}, {\"kind\": \"line\", \"coordinates\": [182.25880432128906, 530.0313110351562, 182.2718048095703, 530.0313110351562]}, {\"kind\": \"line\", \"coordinates\": [481.94378662109375, 530.0313110351562, 481.9577941894531, 530.0313110351562]}, {\"kind\": \"line\", \"coordinates\": [706.642822265625, 538.00732421875, 706.6517944335938, 538.00732421875]}, {\"kind\": \"line\", \"coordinates\": [1080.7618408203125, 526.54833984375, 1080.9658203125, 526.96533203125]}, {\"kind\": \"line\", \"coordinates\": [631.8068237304688, 530.0323486328125, 631.8027954101562, 530.0323486328125]}, {\"kind\": \"line\", \"coordinates\": [407.0458068847656, 539.330322265625, 407.0408020019531, 539.330322265625]}, {\"kind\": \"line\", \"coordinates\": [257.16510009765625, 542.8326416015625, 257.1581115722656, 542.8326416015625]}, {\"kind\": \"line\", \"coordinates\": [32.36810302734375, 533.5146484375, 32.361114501953125, 533.5146484375]}, {\"kind\": \"line\", \"coordinates\": [-117.421875, 532.7176513671875, -117.43988037109375, 532.7176513671875]}, {\"kind\": \"line\", \"coordinates\": [-416.65887451171875, 530.1946411132812, -416.45086669921875, 529.7736206054688]}, {\"kind\": \"line\", \"coordinates\": [-192.12689208984375, 540.4876708984375, -192.1038818359375, 540.4876708984375]}, {\"kind\": \"line\", \"coordinates\": [-42.4208984375, 541.4356689453125, -42.410888671875, 541.4356689453125]}, {\"kind\": \"line\", \"coordinates\": [107.3551025390625, 542.067626953125, 107.35711669921875, 542.067626953125]}, {\"kind\": \"line\", \"coordinates\": [556.87109375, 542.066650390625, 556.8731079101562, 542.066650390625]}, {\"kind\": \"line\", \"coordinates\": [706.652099609375, 541.4326171875, 706.6661376953125, 541.4326171875]}, {\"kind\": \"line\", \"coordinates\": [1080.759033203125, 529.7736206054688, 1080.967041015625, 530.1946411132812]}, {\"kind\": \"line\", \"coordinates\": [781.6370849609375, 532.7216186523438, 781.6160888671875, 532.7216186523438]}, {\"kind\": \"line\", \"coordinates\": [631.830078125, 533.5166625976562, 631.8220825195312, 533.5166625976562]}, {\"kind\": \"line\", \"coordinates\": [407.0511169433594, 542.8326416015625, 407.04510498046875, 542.8326416015625]}, {\"kind\": \"line\", \"coordinates\": [257.1604919433594, 546.3350219726562, 257.15350341796875, 546.3350219726562]}, {\"kind\": \"line\", \"coordinates\": [32.3494873046875, 536.998046875, 32.340484619140625, 536.998046875]}, {\"kind\": \"line\", \"coordinates\": [-416.6604919433594, 533.4240112304688, -416.4485168457031, 533.0]}, {\"kind\": \"line\", \"coordinates\": [107.34048461914062, 545.5419921875, 107.34548950195312, 545.5419921875]}, {\"kind\": \"line\", \"coordinates\": [182.23648071289062, 537.0640258789062, 182.2534942626953, 537.0640258789062]}, {\"kind\": \"line\", \"coordinates\": [481.9624938964844, 537.0640258789062, 481.9794921875, 537.0640258789062]}, {\"kind\": \"line\", \"coordinates\": [556.8795166015625, 545.5419921875, 556.884521484375, 545.5419921875]}, {\"kind\": \"line\", \"coordinates\": [706.6644897460938, 544.8580322265625, 706.6824951171875, 544.8580322265625]}, {\"kind\": \"line\", \"coordinates\": [1080.7564697265625, 533.0, 1080.967529296875, 533.4240112304688]}, {\"kind\": \"line\", \"coordinates\": [781.66552734375, 536.14404296875, 781.6385498046875, 536.14404296875]}, {\"kind\": \"line\", \"coordinates\": [631.853515625, 537.0, 631.842529296875, 537.0]}, {\"kind\": \"line\", \"coordinates\": [407.05548095703125, 546.3350219726562, 407.04949951171875, 546.3350219726562]}, {\"kind\": \"line\", \"coordinates\": [257.15557861328125, 549.837158203125, 257.1466064453125, 549.837158203125]}, {\"kind\": \"line\", \"coordinates\": [182.1995849609375, 541.03515625, 182.19659423828125, 541.03515625]}, {\"kind\": \"line\", \"coordinates\": [32.33258056640625, 540.4821166992188, 32.317596435546875, 540.4821166992188]}, {\"kind\": \"line\", \"coordinates\": [-416.66143798828125, 536.6521606445312, -416.4464111328125, 536.2261352539062]}, {\"kind\": \"line\", \"coordinates\": [107.32858276367188, 549.0171508789062, 107.33560180664062, 549.0171508789062]}, {\"kind\": \"line\", \"coordinates\": [556.8875732421875, 549.01611328125, 556.8966064453125, 549.01611328125]}, {\"kind\": \"line\", \"coordinates\": [706.672607421875, 548.2841186523438, 706.6965942382812, 548.2841186523438]}, {\"kind\": \"line\", \"coordinates\": [1080.754638671875, 536.2261352539062, 1080.9696044921875, 536.6521606445312]}, {\"kind\": \"line\", \"coordinates\": [631.8775634765625, 540.484130859375, 631.861572265625, 540.484130859375]}, {\"kind\": \"line\", \"coordinates\": [482.0115966796875, 541.0361328125, 482.00958251953125, 541.0361328125]}, {\"kind\": \"line\", \"coordinates\": [407.0625915527344, 549.838134765625, 407.0535888671875, 549.838134765625]}, {\"kind\": \"line\", \"coordinates\": [257.15179443359375, 553.3395385742188, 257.1427917480469, 553.3395385742188]}, {\"kind\": \"line\", \"coordinates\": [182.18978881835938, 544.5555419921875, 182.1837921142578, 544.5555419921875]}, {\"kind\": \"line\", \"coordinates\": [32.3157958984375, 543.9655151367188, 32.296783447265625, 543.9655151367188]}, {\"kind\": \"line\", \"coordinates\": [-416.6622009277344, 539.8825073242188, -416.4411926269531, 539.4534912109375]}, {\"kind\": \"line\", \"coordinates\": [-416.4411926269531, 539.4534912109375, -416.5522155761719, 539.6675415039062]}, {\"kind\": \"line\", \"coordinates\": [-416.5522155761719, 539.6675415039062, -416.4441833496094, 539.4525146484375]}, {\"kind\": \"line\", \"coordinates\": [-42.4752197265625, 551.7105102539062, -42.44720458984375, 551.7105102539062]}, {\"kind\": \"line\", \"coordinates\": [556.8958129882812, 552.4905395507812, 556.9067993164062, 552.4905395507812]}, {\"kind\": \"line\", \"coordinates\": [706.6828002929688, 551.7105102539062, 706.7127685546875, 551.7105102539062]}, {\"kind\": \"line\", \"coordinates\": [1080.7518310546875, 539.4525146484375, 1080.9698486328125, 539.8825073242188]}, {\"kind\": \"line\", \"coordinates\": [482.0257873535156, 544.5565185546875, 482.02178955078125, 544.5565185546875]}, {\"kind\": \"line\", \"coordinates\": [407.0668029785156, 553.3405151367188, 407.0567932128906, 553.3405151367188]}, {\"kind\": \"line\", \"coordinates\": [257.14801025390625, 556.8421020507812, 257.1369934082031, 556.8421020507812]}, {\"kind\": \"line\", \"coordinates\": [182.17999267578125, 548.0770874023438, 182.17300415039062, 548.0770874023438]}, {\"kind\": \"line\", \"coordinates\": [32.29901123046875, 547.4500732421875, 32.27398681640625, 547.4500732421875]}, {\"kind\": \"line\", \"coordinates\": [-416.6619873046875, 543.111083984375, -416.4429931640625, 542.6790771484375]}, {\"kind\": \"line\", \"coordinates\": [107.30099487304688, 555.965087890625, 107.31500244140625, 555.965087890625]}, {\"kind\": \"line\", \"coordinates\": [407.04998779296875, 556.381103515625, 407.0509948730469, 556.381103515625]}, {\"kind\": \"line\", \"coordinates\": [481.99200439453125, 547.6160888671875, 482.0159912109375, 547.6160888671875]}, {\"kind\": \"line\", \"coordinates\": [556.9030151367188, 555.965087890625, 556.9190063476562, 555.965087890625]}, {\"kind\": \"line\", \"coordinates\": [1080.7509765625, 542.6790771484375, 1080.970947265625, 543.111083984375]}, {\"kind\": \"line\", \"coordinates\": [631.9249877929688, 547.4511108398438, 631.8989868164062, 547.4511108398438]}, {\"kind\": \"line\", \"coordinates\": [482.03900146484375, 548.0770874023438, 482.031982421875, 548.0770874023438]}, {\"kind\": \"line\", \"coordinates\": [407.07098388671875, 556.8421020507812, 407.05999755859375, 556.8421020507812]}, {\"kind\": \"line\", \"coordinates\": [257.14459228515625, 560.34521484375, 257.131591796875, 560.34521484375]}, {\"kind\": \"line\", \"coordinates\": [182.17059326171875, 551.5972290039062, 182.1595916748047, 551.5972290039062]}, {\"kind\": \"line\", \"coordinates\": [-416.66339111328125, 546.3411865234375, -416.44140625, 545.9052124023438]}, {\"kind\": \"line\", \"coordinates\": [107.28659057617188, 559.439208984375, 107.30558776855469, 559.439208984375]}, {\"kind\": \"line\", \"coordinates\": [257.15557861328125, 559.8792114257812, 257.1575927734375, 559.8792114257812]}, {\"kind\": \"line\", \"coordinates\": [407.0526123046875, 559.8792114257812, 407.0545959472656, 559.8792114257812]}, {\"kind\": \"line\", \"coordinates\": [556.91162109375, 559.440185546875, 556.9306030273438, 559.440185546875]}, {\"kind\": \"line\", \"coordinates\": [1080.74853515625, 545.9052124023438, 1080.9716796875, 546.3411865234375]}, {\"kind\": \"line\", \"coordinates\": [482.0535888671875, 551.5972290039062, 482.0426025390625, 551.5972290039062]}, {\"kind\": \"line\", \"coordinates\": [407.0755920410156, 560.34521484375, 407.0635986328125, 560.34521484375]}, {\"kind\": \"line\", \"coordinates\": [-416.5517883300781, 549.3511962890625, -416.4397888183594, 549.1312255859375]}, {\"kind\": \"line\", \"coordinates\": [-416.4397888183594, 549.1312255859375, -416.43878173828125, 549.1312255859375]}, {\"kind\": \"line\", \"coordinates\": [-416.43878173828125, 549.1312255859375, -416.5517883300781, 549.3511962890625]}, {\"kind\": \"line\", \"coordinates\": [257.1412048339844, 563.84716796875, 257.1272277832031, 563.84716796875]}, {\"kind\": \"line\", \"coordinates\": [182.15823364257812, 555.1182250976562, 182.14620971679688, 555.1182250976562]}, {\"kind\": \"line\", \"coordinates\": [-416.664794921875, 549.5711669921875, -416.43878173828125, 549.1312255859375]}, {\"kind\": \"line\", \"coordinates\": [257.1512145996094, 563.378173828125, 257.1551818847656, 563.378173828125]}, {\"kind\": \"line\", \"coordinates\": [407.0542297363281, 563.378173828125, 407.0592346191406, 563.378173828125]}, {\"kind\": \"line\", \"coordinates\": [1080.748291015625, 549.1312255859375, 1080.9722900390625, 549.5711669921875]}, {\"kind\": \"line\", \"coordinates\": [407.0812072753906, 563.84716796875, 407.0672302246094, 563.84716796875]}, {\"kind\": \"line\", \"coordinates\": [257.1366882324219, 567.3499145507812, 257.1226806640625, 567.3499145507812]}, {\"kind\": \"line\", \"coordinates\": [-416.6653137207031, 552.7999267578125, -416.4393005371094, 552.35693359375]}, {\"kind\": \"line\", \"coordinates\": [257.14569091796875, 566.8779296875, 257.1526794433594, 566.8779296875]}, {\"kind\": \"line\", \"coordinates\": [407.0566711425781, 566.8779296875, 407.0636901855469, 566.8779296875]}, {\"kind\": \"line\", \"coordinates\": [1080.7467041015625, 552.35693359375, 1080.9736328125, 552.7999267578125]}, {\"kind\": \"line\", \"coordinates\": [407.0867004394531, 567.3499145507812, 407.0716857910156, 567.3499145507812]}, {\"kind\": \"line\", \"coordinates\": [257.13287353515625, 570.8531494140625, 257.11688232421875, 570.8531494140625]}, {\"kind\": \"line\", \"coordinates\": [182.139892578125, 562.1591796875, 182.11788940429688, 562.1591796875]}, {\"kind\": \"line\", \"coordinates\": [-416.6671142578125, 556.0291748046875, -416.4371337890625, 555.5841674804688]}, {\"kind\": \"line\", \"coordinates\": [1080.745849609375, 555.5841674804688, 1080.973876953125, 556.0291748046875]}, {\"kind\": \"line\", \"coordinates\": [482.0948791503906, 562.16015625, 482.0738830566406, 562.16015625]}, {\"kind\": \"line\", \"coordinates\": [407.09088134765625, 570.8531494140625, 407.07489013671875, 570.8531494140625]}, {\"kind\": \"line\", \"coordinates\": [257.1300964355469, 574.3544311523438, 257.11212158203125, 574.3544311523438]}, {\"kind\": \"line\", \"coordinates\": [182.13009643554688, 565.6793823242188, 182.10409545898438, 565.6793823242188]}, {\"kind\": \"line\", \"coordinates\": [-416.66790771484375, 559.2584228515625, -416.4359130859375, 558.8093872070312]}, {\"kind\": \"line\", \"coordinates\": [257.1351013183594, 573.8743896484375, 257.1481018066406, 573.8743896484375]}, {\"kind\": \"line\", \"coordinates\": [407.06109619140625, 573.8754272460938, 407.0730895996094, 573.8754272460938]}, {\"kind\": \"line\", \"coordinates\": [1080.744140625, 558.8093872070312, 1080.97509765625, 559.2584228515625]}, {\"kind\": \"line\", \"coordinates\": [482.10809326171875, 565.680419921875, 482.0841064453125, 565.680419921875]}, {\"kind\": \"line\", \"coordinates\": [407.0960998535156, 574.3554077148438, 407.0791015625, 574.3554077148438]}, {\"kind\": \"line\", \"coordinates\": [257.126220703125, 577.8568115234375, 257.1072082519531, 577.8568115234375]}, {\"kind\": \"line\", \"coordinates\": [-416.6678161621094, 562.48779296875, -416.4358215332031, 562.0357666015625]}, {\"kind\": \"line\", \"coordinates\": [257.1312255859375, 577.373779296875, 257.14520263671875, 577.373779296875]}, {\"kind\": \"line\", \"coordinates\": [407.06219482421875, 577.3748168945312, 407.07720947265625, 577.3748168945312]}, {\"kind\": \"line\", \"coordinates\": [1080.7431640625, 562.0357666015625, 1080.9752197265625, 562.48779296875]}, {\"kind\": \"line\", \"coordinates\": [407.1002197265625, 577.8577880859375, 407.0812072753906, 577.8577880859375]}, {\"kind\": \"line\", \"coordinates\": [257.1235046386719, 581.3599243164062, 257.1025085449219, 581.3599243164062]}, {\"kind\": \"line\", \"coordinates\": [-416.66851806640625, 565.7158813476562, -416.43450927734375, 565.2609252929688]}, {\"kind\": \"line\", \"coordinates\": [257.12548828125, 580.8729248046875, 257.1415100097656, 580.8729248046875]}, {\"kind\": \"line\", \"coordinates\": [1080.742431640625, 565.2609252929688, 1080.9765625, 565.7169189453125]}, {\"kind\": \"line\", \"coordinates\": [407.1054992675781, 581.3609008789062, 407.08551025390625, 581.3609008789062]}, {\"kind\": \"line\", \"coordinates\": [257.12060546875, 584.862548828125, 257.09661865234375, 584.862548828125]}, {\"kind\": \"line\", \"coordinates\": [-416.66937255859375, 568.946533203125, -416.43341064453125, 568.487548828125]}, {\"kind\": \"line\", \"coordinates\": [1080.74169921875, 568.487548828125, 1080.9775390625, 568.946533203125]}, {\"kind\": \"line\", \"coordinates\": [407.109619140625, 584.862548828125, 407.08660888671875, 584.862548828125]}, {\"kind\": \"line\", \"coordinates\": [257.11578369140625, 588.3649291992188, 257.091796875, 588.3649291992188]}, {\"kind\": \"line\", \"coordinates\": [-416.6712341308594, 572.1759033203125, -416.4322204589844, 571.7139282226562]}, {\"kind\": \"line\", \"coordinates\": [257.11480712890625, 587.8709106445312, 257.1337890625, 587.8709106445312]}, {\"kind\": \"line\", \"coordinates\": [407.0727844238281, 587.8709106445312, 407.091796875, 587.8709106445312]}, {\"kind\": \"line\", \"coordinates\": [1080.7408447265625, 571.7139282226562, 1080.978759765625, 572.1759033203125]}, {\"kind\": \"line\", \"coordinates\": [407.11578369140625, 588.3649291992188, 407.0907897949219, 588.3649291992188]}, {\"kind\": \"line\", \"coordinates\": [-416.67193603515625, 575.405029296875, -416.431884765625, 574.9390258789062]}, {\"kind\": \"line\", \"coordinates\": [257.1120910644531, 591.3700561523438, 257.132080078125, 591.3700561523438]}, {\"kind\": \"line\", \"coordinates\": [407.0760803222656, 591.3700561523438, 407.0960998535156, 591.3700561523438]}, {\"kind\": \"line\", \"coordinates\": [1080.739013671875, 574.9390258789062, 1080.9801025390625, 575.405029296875]}, {\"kind\": \"line\", \"coordinates\": [257.1082763671875, 595.3704223632812, 257.0802917480469, 595.3704223632812]}, {\"kind\": \"line\", \"coordinates\": [-416.6717224121094, 578.6343994140625, -416.4317321777344, 578.1654052734375]}, {\"kind\": \"line\", \"coordinates\": [1080.7392578125, 578.1654052734375, 1080.979248046875, 578.6343994140625]}, {\"kind\": \"line\", \"coordinates\": [407.1263122558594, 595.3704223632812, 407.0982971191406, 595.3704223632812]}, {\"kind\": \"line\", \"coordinates\": [-416.6734924316406, 581.863525390625, -416.4305114746094, 581.3915405273438]}, {\"kind\": \"line\", \"coordinates\": [257.10150146484375, 598.3675537109375, 257.12548828125, 598.3675537109375]}, {\"kind\": \"line\", \"coordinates\": [407.0815124511719, 598.3675537109375, 407.1054992675781, 598.3675537109375]}, {\"kind\": \"line\", \"coordinates\": [1080.738525390625, 581.3915405273438, 1080.98046875, 581.863525390625]}, {\"kind\": \"line\", \"coordinates\": [-416.6742858886719, 585.0939331054688, -416.4292907714844, 584.616943359375]}, {\"kind\": \"line\", \"coordinates\": [257.0967102050781, 601.8659057617188, 257.12371826171875, 601.8659057617188]}, {\"kind\": \"line\", \"coordinates\": [407.084716796875, 601.866943359375, 407.1097106933594, 601.866943359375]}, {\"kind\": \"line\", \"coordinates\": [1080.7376708984375, 584.616943359375, 1080.981689453125, 585.0939331054688]}, {\"kind\": \"line\", \"coordinates\": [257.0987854003906, 605.8772583007812, 257.0657958984375, 605.8772583007812]}, {\"kind\": \"line\", \"coordinates\": [-416.67523193359375, 588.322265625, -416.42822265625, 587.84326171875]}, {\"kind\": \"line\", \"coordinates\": [1080.73583984375, 587.84326171875, 1080.9827880859375, 588.322265625]}, {\"kind\": \"line\", \"coordinates\": [407.1407775878906, 605.8782348632812, 407.1077880859375, 605.8782348632812]}, {\"kind\": \"line\", \"coordinates\": [257.09600830078125, 609.37939453125, 257.05999755859375, 609.37939453125]}, {\"kind\": \"line\", \"coordinates\": [-416.6759948730469, 591.5524291992188, -416.4270324707031, 591.0693969726562]}, {\"kind\": \"line\", \"coordinates\": [257.08599853515625, 608.8643798828125, 257.1159973144531, 608.8643798828125]}, {\"kind\": \"line\", \"coordinates\": [407.0899963378906, 608.8643798828125, 407.1189880371094, 608.8643798828125]}, {\"kind\": \"line\", \"coordinates\": [1080.7349853515625, 591.0693969726562, 1080.9840087890625, 591.5524291992188]}, {\"kind\": \"line\", \"coordinates\": [-416.67578125, 594.78173828125, -416.42779541015625, 594.2957153320312]}, {\"kind\": \"line\", \"coordinates\": [257.0811767578125, 612.3637084960938, 257.1131896972656, 612.3637084960938]}, {\"kind\": \"line\", \"coordinates\": [407.09320068359375, 612.3637084960938, 407.12518310546875, 612.3637084960938]}, {\"kind\": \"line\", \"coordinates\": [1080.735107421875, 594.2957153320312, 1080.984130859375, 594.78173828125]}, {\"kind\": \"line\", \"coordinates\": [257.0903015136719, 616.3853149414062, 257.0513000488281, 616.3853149414062]}, {\"kind\": \"line\", \"coordinates\": [-416.6777038574219, 598.0103149414062, -416.4256896972656, 597.5213012695312]}, {\"kind\": \"line\", \"coordinates\": [1080.7342529296875, 597.5213012695312, 1080.9853515625, 598.0103149414062]}, {\"kind\": \"line\", \"coordinates\": [407.1553039550781, 616.3853149414062, 407.1163024902344, 616.3853149414062]}, {\"kind\": \"line\", \"coordinates\": [-416.6784973144531, 601.2405395507812, -416.4255065917969, 600.74755859375]}, {\"kind\": \"line\", \"coordinates\": [1080.7325439453125, 600.74755859375, 1080.9864501953125, 601.2405395507812]}, {\"kind\": \"line\", \"coordinates\": [-416.6793212890625, 604.4697875976562, -416.42431640625, 603.9727783203125]}, {\"kind\": \"line\", \"coordinates\": [257.0657043457031, 622.8598022460938, 257.1047058105469, 622.8598022460938]}, {\"kind\": \"line\", \"coordinates\": [407.1017150878906, 622.8598022460938, 407.13970947265625, 622.8598022460938]}, {\"kind\": \"line\", \"coordinates\": [1080.731689453125, 603.9727783203125, 1080.9866943359375, 604.4697875976562]}, {\"kind\": \"line\", \"coordinates\": [257.0806884765625, 626.8931884765625, 257.03472900390625, 626.8931884765625]}, {\"kind\": \"line\", \"coordinates\": [-416.6792907714844, 607.69921875, -416.4222717285156, 607.19921875]}, {\"kind\": \"line\", \"coordinates\": [1080.730712890625, 607.19921875, 1080.9876708984375, 607.69921875]}, {\"kind\": \"line\", \"coordinates\": [407.1697082519531, 626.8931884765625, 407.1227111816406, 626.8931884765625]}, {\"kind\": \"line\", \"coordinates\": [-416.6801452636719, 610.9282836914062, -416.4211120605469, 610.42529296875]}, {\"kind\": \"line\", \"coordinates\": [1080.7298583984375, 610.42529296875, 1080.9888916015625, 610.9282836914062]}, {\"kind\": \"line\", \"coordinates\": [-416.6820068359375, 614.1576538085938, -416.41998291015625, 613.6516723632812]}, {\"kind\": \"line\", \"coordinates\": [257.052001953125, 633.356689453125, 257.0980224609375, 633.356689453125]}, {\"kind\": \"line\", \"coordinates\": [407.1070251464844, 633.356689453125, 407.1520080566406, 633.356689453125]}, {\"kind\": \"line\", \"coordinates\": [1080.72900390625, 613.6516723632812, 1080.989990234375, 614.1576538085938]}, {\"kind\": \"line\", \"coordinates\": [257.0741882324219, 637.4000244140625, 257.0191955566406, 637.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [-416.68182373046875, 617.3870239257812, -416.4197998046875, 616.8779907226562]}, {\"kind\": \"line\", \"coordinates\": [1080.729248046875, 616.8779907226562, 1080.990234375, 617.3870239257812]}, {\"kind\": \"line\", \"coordinates\": [407.1851806640625, 637.4010009765625, 407.13018798828125, 637.4010009765625]}, {\"kind\": \"line\", \"coordinates\": [-416.6827087402344, 620.6162109375, -416.4187316894531, 620.1022338867188]}, {\"kind\": \"line\", \"coordinates\": [1080.727294921875, 620.1022338867188, 1080.9913330078125, 620.6172485351562]}, {\"kind\": \"line\", \"coordinates\": [-416.68359375, 623.8464965820312, -416.4176025390625, 623.3294677734375]}, {\"kind\": \"line\", \"coordinates\": [1080.726318359375, 623.3294677734375, 1080.992431640625, 623.8464965820312]}, {\"kind\": \"line\", \"coordinates\": [-416.68450927734375, 627.074951171875, -416.41650390625, 626.554931640625]}, {\"kind\": \"line\", \"coordinates\": [1080.7255859375, 626.554931640625, 1080.993408203125, 627.074951171875]}, {\"kind\": \"line\", \"coordinates\": [-416.6853942871094, 630.3052978515625, -416.4153747558594, 629.7813110351562]}, {\"kind\": \"line\", \"coordinates\": [1080.7236328125, 629.7813110351562, 1080.99365234375, 630.3052978515625]}, {\"kind\": \"line\", \"coordinates\": [-416.6852722167969, 633.5346069335938, -416.4153137207031, 633.0076293945312]}, {\"kind\": \"line\", \"coordinates\": [1080.7237548828125, 633.0076293945312, 1080.99365234375, 633.5346069335938]}, {\"kind\": \"line\", \"coordinates\": [-416.68719482421875, 636.7637939453125, -416.4141845703125, 636.2338256835938]}, {\"kind\": \"line\", \"coordinates\": [1080.7227783203125, 636.2338256835938, 1080.994873046875, 636.7637939453125]}, {\"kind\": \"line\", \"coordinates\": [-416.6881103515625, 639.9931030273438, -416.4130859375, 639.4591064453125]}, {\"kind\": \"line\", \"coordinates\": [1080.720947265625, 639.4591064453125, 1080.995849609375, 639.9931030273438]}, {\"kind\": \"line\", \"coordinates\": [-416.6889953613281, 643.2225341796875, -416.4120178222656, 642.6845092773438]}, {\"kind\": \"line\", \"coordinates\": [1080.719970703125, 642.6845092773438, 1080.9970703125, 643.2225341796875]}, {\"kind\": \"line\", \"coordinates\": [-416.6899108886719, 646.4515991210938, -416.4109191894531, 645.91064453125]}, {\"kind\": \"line\", \"coordinates\": [1080.7191162109375, 645.91064453125, 1080.9981689453125, 646.4515991210938]}, {\"kind\": \"line\", \"coordinates\": [-416.6908264160156, 649.6810302734375, -416.4098205566406, 649.1370239257812]}, {\"kind\": \"line\", \"coordinates\": [1080.7181396484375, 649.1370239257812, 1080.9991455078125, 649.6810302734375]}, {\"kind\": \"line\", \"coordinates\": [332.09918212890625, 668.4083251953125, 332.0981750488281, 668.4083251953125]}, {\"kind\": \"line\", \"coordinates\": [-416.6908264160156, 652.9103393554688, -416.4098205566406, 652.3633422851562]}, {\"kind\": \"line\", \"coordinates\": [1080.7181396484375, 652.3633422851562, 1080.9991455078125, 652.9103393554688]}, {\"kind\": \"line\", \"coordinates\": [-416.6917419433594, 656.1397094726562, -416.4087219238281, 655.5897216796875]}, {\"kind\": \"line\", \"coordinates\": [1080.71728515625, 655.5897216796875, 1081.000244140625, 656.1397094726562]}, {\"kind\": \"line\", \"coordinates\": [-416.6936950683594, 659.3690795898438, -416.4087219238281, 658.8150634765625]}, {\"kind\": \"line\", \"coordinates\": [1080.71630859375, 658.8150634765625, 1081.0013427734375, 659.3690795898438]}, {\"kind\": \"line\", \"coordinates\": [-416.694580078125, 662.5991821289062, -416.4066162109375, 662.0411987304688]}, {\"kind\": \"line\", \"coordinates\": [1080.71435546875, 662.0411987304688, 1081.00244140625, 662.5991821289062]}, {\"kind\": \"line\", \"coordinates\": [-416.69561767578125, 665.82763671875, -416.4056396484375, 665.2666625976562]}, {\"kind\": \"line\", \"coordinates\": [1080.71337890625, 665.2666625976562, 1081.00341796875, 665.82763671875]}, {\"kind\": \"line\", \"coordinates\": [-416.69549560546875, 669.0579223632812, -416.405517578125, 668.492919921875]}, {\"kind\": \"line\", \"coordinates\": [1080.7135009765625, 668.492919921875, 1081.00341796875, 669.0579223632812]}, {\"kind\": \"line\", \"coordinates\": [-416.696533203125, 672.2861328125, -416.405517578125, 671.7191162109375]}, {\"kind\": \"line\", \"coordinates\": [1080.71240234375, 671.7191162109375, 1081.0045166015625, 672.2861328125]}, {\"kind\": \"line\", \"coordinates\": [-416.6974792480469, 675.515380859375, -416.4035339355469, 674.9453735351562]}, {\"kind\": \"line\", \"coordinates\": [1080.7115478515625, 674.9453735351562, 1081.0054931640625, 675.515380859375]}, {\"kind\": \"line\", \"coordinates\": [332.0985107421875, 696.672607421875, 332.0975036621094, 696.672607421875]}, {\"kind\": \"line\", \"coordinates\": [-416.6985168457031, 678.7466430664062, -416.4024963378906, 678.171630859375]}, {\"kind\": \"line\", \"coordinates\": [1080.71044921875, 678.171630859375, 1081.0064697265625, 678.7466430664062]}, {\"kind\": \"line\", \"coordinates\": [-416.7001037597656, 681.9751586914062, -416.4021301269531, 681.3971557617188]}, {\"kind\": \"line\", \"coordinates\": [1080.7098388671875, 681.3971557617188, 1081.0079345703125, 681.9751586914062]}, {\"kind\": \"line\", \"coordinates\": [-416.6994934082031, 685.2045288085938, -416.4015197753906, 684.62353515625]}, {\"kind\": \"line\", \"coordinates\": [1080.70947265625, 684.62353515625, 1081.008544921875, 685.2045288085938]}, {\"kind\": \"line\", \"coordinates\": [-416.7004089355469, 688.4336547851562, -416.4004211425781, 687.8486328125]}, {\"kind\": \"line\", \"coordinates\": [1080.7086181640625, 687.8486328125, 1081.008544921875, 688.4336547851562]}, {\"kind\": \"line\", \"coordinates\": [-416.7015075683594, 691.6630249023438, -416.3995056152344, 691.0750122070312]}, {\"kind\": \"line\", \"coordinates\": [1080.70751953125, 691.0750122070312, 1081.009521484375, 691.6630249023438]}, {\"kind\": \"line\", \"coordinates\": [-416.7024841308594, 694.8921508789062, -416.3985290527344, 694.3011474609375]}, {\"kind\": \"line\", \"coordinates\": [1080.70654296875, 694.3011474609375, 1081.010498046875, 694.8921508789062]}, {\"kind\": \"line\", \"coordinates\": [-416.7034912109375, 698.1224975585938, -416.39752197265625, 697.5264892578125]}, {\"kind\": \"line\", \"coordinates\": [1080.70556640625, 697.5264892578125, 1081.011474609375, 698.1224975585938]}, {\"kind\": \"line\", \"coordinates\": [-416.70452880859375, 701.3518676757812, -416.396484375, 700.7528686523438]}, {\"kind\": \"line\", \"coordinates\": [1080.7044677734375, 700.7528686523438, 1081.012451171875, 701.3518676757812]}, {\"kind\": \"line\", \"coordinates\": [332.098388671875, 724.93701171875, 332.0973815917969, 724.93701171875]}, {\"kind\": \"line\", \"coordinates\": [-416.70458984375, 704.5809936523438, -416.3966064453125, 703.97900390625]}, {\"kind\": \"line\", \"coordinates\": [332.0973815917969, 724.2930297851562, 332.098388671875, 724.2930297851562]}, {\"kind\": \"line\", \"coordinates\": [1080.704345703125, 703.97900390625, 1081.012451171875, 704.5809936523438]}, {\"kind\": \"line\", \"coordinates\": [-416.70550537109375, 707.8103637695312, -416.3955078125, 707.2053833007812]}, {\"kind\": \"line\", \"coordinates\": [1080.7034912109375, 707.2053833007812, 1081.013427734375, 707.8103637695312]}, {\"kind\": \"line\", \"coordinates\": [-416.70672607421875, 711.0386962890625, -416.39471435546875, 710.4307250976562]}, {\"kind\": \"line\", \"coordinates\": [1080.7022705078125, 710.4307250976562, 1081.0142822265625, 711.0386962890625]}, {\"kind\": \"line\", \"coordinates\": [-416.7066955566406, 714.26806640625, -416.3927307128906, 713.6571044921875]}, {\"kind\": \"line\", \"coordinates\": [1080.7012939453125, 713.6571044921875, 1081.0162353515625, 714.26806640625]}, {\"kind\": \"line\", \"coordinates\": [-416.7077941894531, 717.4984130859375, -416.3908386230469, 716.8823852539062]}, {\"kind\": \"line\", \"coordinates\": [1080.7001953125, 716.8823852539062, 1081.0172119140625, 717.4984130859375]}, {\"kind\": \"line\", \"coordinates\": [-416.7079162597656, 720.7276611328125, -416.3899230957031, 720.108642578125]}, {\"kind\": \"line\", \"coordinates\": [1080.6990966796875, 720.108642578125, 1081.01708984375, 720.7276611328125]}, {\"kind\": \"line\", \"coordinates\": [-416.7088928222656, 723.95703125, -416.3898620605469, 723.3350219726562]}, {\"kind\": \"line\", \"coordinates\": [1080.6990966796875, 723.3350219726562, 1081.01806640625, 723.95703125]}, {\"kind\": \"line\", \"coordinates\": [-416.7099914550781, 727.1861572265625, -416.3890075683594, 726.5611572265625]}, {\"kind\": \"line\", \"coordinates\": [1080.697998046875, 726.5611572265625, 1081.01904296875, 727.1861572265625]}, {\"kind\": \"line\", \"coordinates\": [332.097900390625, 753.2005004882812, 332.096923828125, 753.2005004882812]}, {\"kind\": \"line\", \"coordinates\": [-416.71112060546875, 730.41552734375, -416.38812255859375, 729.7875366210938]}, {\"kind\": \"line\", \"coordinates\": [332.096923828125, 752.5275268554688, 332.097900390625, 752.5275268554688]}, {\"kind\": \"line\", \"coordinates\": [1080.6968994140625, 729.7875366210938, 1081.0198974609375, 730.41552734375]}, {\"kind\": \"line\", \"coordinates\": [332.097900390625, 756.7326049804688, 332.096923828125, 756.7326049804688]}, {\"kind\": \"line\", \"coordinates\": [-416.71209716796875, 733.6446533203125, -416.3870849609375, 733.0126342773438]}, {\"kind\": \"line\", \"coordinates\": [332.096923828125, 756.0576171875, 332.097900390625, 756.0576171875]}, {\"kind\": \"line\", \"coordinates\": [1080.6959228515625, 733.0126342773438, 1081.02099609375, 733.6446533203125]}, {\"kind\": \"line\", \"coordinates\": [-416.7132873535156, 736.875, -416.3863220214844, 736.239013671875]}, {\"kind\": \"line\", \"coordinates\": [1080.6937255859375, 736.239013671875, 1081.021728515625, 736.875]}, {\"kind\": \"line\", \"coordinates\": [-416.71441650390625, 740.103515625, -416.3853759765625, 739.4645385742188]}, {\"kind\": \"line\", \"coordinates\": [1080.693603515625, 739.4645385742188, 1081.0225830078125, 740.103515625]}, {\"kind\": \"line\", \"coordinates\": [-416.7146301269531, 743.3327026367188, -416.3846130371094, 742.6907348632812]}, {\"kind\": \"line\", \"coordinates\": [1080.6923828125, 742.6907348632812, 1081.0223388671875, 743.3327026367188]}, {\"kind\": \"line\", \"coordinates\": [-416.7157287597656, 746.5630493164062, -416.3836975097656, 745.9170532226562]}, {\"kind\": \"line\", \"coordinates\": [1080.6912841796875, 745.9170532226562, 1081.0233154296875, 746.5630493164062]}, {\"kind\": \"line\", \"coordinates\": [-416.7169189453125, 749.7911987304688, -416.3829345703125, 749.1431884765625]}, {\"kind\": \"line\", \"coordinates\": [1080.6900634765625, 749.1431884765625, 1081.024169921875, 749.7911987304688]}, {\"kind\": \"line\", \"coordinates\": [-416.7178955078125, 753.0215454101562, -416.38189697265625, 752.3685302734375]}, {\"kind\": \"line\", \"coordinates\": [1080.6890869140625, 752.3685302734375, 1081.025146484375, 753.0215454101562]}, {\"kind\": \"line\", \"coordinates\": [332.096923828125, 781.4639282226562, 332.0959167480469, 781.4639282226562]}, {\"kind\": \"line\", \"coordinates\": [-416.7190856933594, 756.2509155273438, -416.3800964355469, 755.5938720703125]}, {\"kind\": \"line\", \"coordinates\": [332.0959167480469, 780.7628784179688, 332.096923828125, 780.7628784179688]}, {\"kind\": \"line\", \"coordinates\": [1080.6878662109375, 755.5938720703125, 1081.02685546875, 756.2509155273438]}, {\"kind\": \"line\", \"coordinates\": [332.0967102050781, 784.9970092773438, 332.095703125, 784.9970092773438]}, {\"kind\": \"line\", \"coordinates\": [-416.7182922363281, 759.4800415039062, -416.3802795410156, 758.821044921875]}, {\"kind\": \"line\", \"coordinates\": [332.095703125, 784.2919921875, 332.0967102050781, 784.2919921875]}, {\"kind\": \"line\", \"coordinates\": [1080.688720703125, 758.821044921875, 1081.0267333984375, 759.4800415039062]}, {\"kind\": \"line\", \"coordinates\": [-416.719482421875, 762.7103881835938, -416.3795166015625, 762.04736328125]}, {\"kind\": \"line\", \"coordinates\": [1080.6875, 762.04736328125, 1081.027587890625, 762.7103881835938]}, {\"kind\": \"line\", \"coordinates\": [-416.7206115722656, 765.9384765625, -416.3785705566406, 765.2725219726562]}, {\"kind\": \"line\", \"coordinates\": [1080.6864013671875, 765.2725219726562, 1081.0284423828125, 765.9384765625]}, {\"kind\": \"line\", \"coordinates\": [-416.7218933105469, 769.1680908203125, -416.3769226074219, 768.4990844726562]}, {\"kind\": \"line\", \"coordinates\": [1080.68505859375, 768.4990844726562, 1081.0301513671875, 769.1680908203125]}, {\"kind\": \"line\", \"coordinates\": [-416.7230224609375, 772.3973388671875, -416.37603759765625, 771.725341796875]}, {\"kind\": \"line\", \"coordinates\": [1080.6839599609375, 771.725341796875, 1081.031005859375, 772.3973388671875]}, {\"kind\": \"line\", \"coordinates\": [-416.7232666015625, 775.6275634765625, -416.37530517578125, 774.9505615234375]}, {\"kind\": \"line\", \"coordinates\": [1080.6827392578125, 774.9505615234375, 1081.03076171875, 775.6275634765625]}, {\"kind\": \"line\", \"coordinates\": [-416.7245178222656, 778.8560180664062, -416.3755187988281, 778.176025390625]}, {\"kind\": \"line\", \"coordinates\": [1080.6824951171875, 778.176025390625, 1081.031494140625, 778.8560180664062]}, {\"kind\": \"line\", \"coordinates\": [332.0963134765625, 809.7281494140625, 332.0953063964844, 809.7281494140625]}, {\"kind\": \"line\", \"coordinates\": [-416.72467041015625, 782.0861206054688, -416.37371826171875, 781.4031372070312]}, {\"kind\": \"line\", \"coordinates\": [332.0953063964844, 808.9981689453125, 332.0963134765625, 808.9981689453125]}, {\"kind\": \"line\", \"coordinates\": [1080.682373046875, 781.4031372070312, 1081.0333251953125, 782.0861206054688]}, {\"kind\": \"line\", \"coordinates\": [332.0960998535156, 813.260498046875, 332.0950927734375, 813.260498046875]}, {\"kind\": \"line\", \"coordinates\": [-416.7259216308594, 785.3155517578125, -416.3728942871094, 784.6295166015625]}, {\"kind\": \"line\", \"coordinates\": [332.0950927734375, 812.5275268554688, 332.0960998535156, 812.5275268554688]}, {\"kind\": \"line\", \"coordinates\": [1080.68115234375, 784.6295166015625, 1081.0340576171875, 785.3155517578125]}, {\"kind\": \"line\", \"coordinates\": [-416.7272033691406, 788.5446166992188, -416.3722229003906, 787.8546142578125]}, {\"kind\": \"line\", \"coordinates\": [1080.6798095703125, 787.8546142578125, 1081.0347900390625, 788.5446166992188]}, {\"kind\": \"line\", \"coordinates\": [-416.7274169921875, 791.7740478515625, -416.37042236328125, 791.0800170898438]}, {\"kind\": \"line\", \"coordinates\": [1080.6785888671875, 791.0800170898438, 1081.03564453125, 791.7740478515625]}, {\"kind\": \"line\", \"coordinates\": [-416.7286682128906, 795.0031127929688, -416.3706970214844, 794.30615234375]}, {\"kind\": \"line\", \"coordinates\": [1080.6783447265625, 794.30615234375, 1081.0362548828125, 795.0031127929688]}, {\"kind\": \"line\", \"coordinates\": [-416.7289123535156, 798.2327270507812, -416.3699035644531, 797.53271484375]}, {\"kind\": \"line\", \"coordinates\": [1080.6771240234375, 797.53271484375, 1081.037109375, 798.2327270507812]}, {\"kind\": \"line\", \"coordinates\": [-416.7303161621094, 801.4618530273438, -416.3683166503906, 800.7588500976562]}, {\"kind\": \"line\", \"coordinates\": [1080.6766357421875, 800.7588500976562, 1081.0386962890625, 801.4618530273438]}, {\"kind\": \"line\", \"coordinates\": [-416.7314758300781, 804.6912231445312, -416.3674621582031, 803.9852294921875]}, {\"kind\": \"line\", \"coordinates\": [1080.675537109375, 803.9852294921875, 1081.03955078125, 804.6912231445312]}, {\"kind\": \"line\", \"coordinates\": [-416.7328186035156, 807.9213256835938, -416.3667907714844, 807.2113037109375]}, {\"kind\": \"line\", \"coordinates\": [1080.6741943359375, 807.2113037109375, 1081.0401611328125, 807.9213256835938]}, {\"kind\": \"line\", \"coordinates\": [332.09490966796875, 841.5247192382812, 332.0939025878906, 841.5247192382812]}, {\"kind\": \"line\", \"coordinates\": [-416.734130859375, 811.1506958007812, -416.36712646484375, 810.4357299804688]}, {\"kind\": \"line\", \"coordinates\": [332.0928955078125, 840.76171875, 332.09490966796875, 840.76171875]}, {\"kind\": \"line\", \"coordinates\": [1080.6749267578125, 810.4357299804688, 1081.0408935546875, 811.1506958007812]}, {\"kind\": \"line\", \"coordinates\": [332.0954895019531, 845.0578002929688, 332.094482421875, 845.0578002929688]}, {\"kind\": \"line\", \"coordinates\": [-416.7335205078125, 814.3798217773438, -416.36553955078125, 813.662841796875]}, {\"kind\": \"line\", \"coordinates\": [332.093505859375, 844.2918090820312, 332.0954895019531, 844.2918090820312]}, {\"kind\": \"line\", \"coordinates\": [1080.6734619140625, 813.662841796875, 1081.04150390625, 814.3798217773438]}, {\"kind\": \"line\", \"coordinates\": [-416.7336730957031, 817.6091918945312, -416.3636779785156, 816.88818359375]}, {\"kind\": \"line\", \"coordinates\": [1080.67236328125, 816.88818359375, 1081.0423583984375, 817.6091918945312]}, {\"kind\": \"line\", \"coordinates\": [-416.7350769042969, 820.8383178710938, -416.3620910644531, 820.1143188476562]}, {\"kind\": \"line\", \"coordinates\": [1080.6708984375, 820.1143188476562, 1081.0439453125, 820.8383178710938]}, {\"kind\": \"line\", \"coordinates\": [-416.7355041503906, 824.06689453125, -416.3614807128906, 823.3399047851562]}, {\"kind\": \"line\", \"coordinates\": [1080.6705322265625, 823.3399047851562, 1081.04443359375, 824.06689453125]}, {\"kind\": \"line\", \"coordinates\": [-416.73687744140625, 827.297119140625, -416.35986328125, 826.567138671875]}, {\"kind\": \"line\", \"coordinates\": [1080.669189453125, 826.567138671875, 1081.046142578125, 827.297119140625]}, {\"kind\": \"line\", \"coordinates\": [-416.7371826171875, 830.5274047851562, -416.36016845703125, 829.7923583984375]}, {\"kind\": \"line\", \"coordinates\": [1080.6688232421875, 829.7923583984375, 1081.0457763671875, 830.5274047851562]}, {\"kind\": \"line\", \"coordinates\": [-416.7376403808594, 833.755615234375, -416.3595886230469, 833.0186157226562]}, {\"kind\": \"line\", \"coordinates\": [1080.6683349609375, 833.0186157226562, 1081.04638671875, 833.755615234375]}, {\"kind\": \"line\", \"coordinates\": [332.093994140625, 869.7899169921875, 332.0929870605469, 869.7899169921875]}, {\"kind\": \"line\", \"coordinates\": [-416.739013671875, 836.9859619140625, -416.3580322265625, 836.2449340820312]}, {\"kind\": \"line\", \"coordinates\": [332.0929870605469, 868.9969482421875, 332.093994140625, 868.9969482421875]}, {\"kind\": \"line\", \"coordinates\": [1080.6669921875, 836.2449340820312, 1081.0479736328125, 836.9859619140625]}, {\"kind\": \"line\", \"coordinates\": [332.0946044921875, 873.3221435546875, 332.09259033203125, 873.3221435546875]}, {\"kind\": \"line\", \"coordinates\": [-416.74041748046875, 840.214111328125, -416.357421875, 839.4700927734375]}, {\"kind\": \"line\", \"coordinates\": [332.09259033203125, 872.526123046875, 332.0946044921875, 872.526123046875]}, {\"kind\": \"line\", \"coordinates\": [1080.66552734375, 839.4700927734375, 1081.048583984375, 840.214111328125]}, {\"kind\": \"rectangle\", \"coordinates\": [28.0, 128.531982421875, 569.1669921875, 820.7130126953125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.82099914550781, 116.47900390625, 546.3460083007812, 140.583984375]}, {\"kind\": \"line\", \"coordinates\": [538.7310180664062, 74.50138854980469, 538.8030395507812, 74.48738861083984]}, {\"kind\": \"line\", \"coordinates\": [539.3170166015625, 75.66838836669922, 539.1570434570312, 75.79039001464844]}, {\"kind\": \"line\", \"coordinates\": [545.8410034179688, 75.79039001464844, 545.6799926757812, 75.66838836669922]}, {\"kind\": \"line\", \"coordinates\": [546.1940307617188, 74.48738861083984, 546.2659912109375, 74.50138854980469]}, {\"kind\": \"line\", \"coordinates\": [531.9259033203125, 77.07904052734375, 531.3828735351562, 77.31404113769531]}, {\"kind\": \"line\", \"coordinates\": [530.5089111328125, 78.10104370117188, 531.1649169921875, 78.35404205322266]}, {\"kind\": \"line\", \"coordinates\": [531.410888671875, 78.90704345703125, 531.1578979492188, 79.56204223632812]}, {\"kind\": \"line\", \"coordinates\": [532.867919921875, 79.20004272460938, 531.9259033203125, 77.08003997802734]}, {\"kind\": \"line\", \"coordinates\": [531.9259033203125, 77.08003997802734, 531.9259033203125, 77.07904052734375]}, {\"kind\": \"line\", \"coordinates\": [530.9848022460938, 78.48210144042969, 530.3297729492188, 78.2301025390625]}, {\"kind\": \"line\", \"coordinates\": [525.415771484375, 82.66709899902344, 525.4177856445312, 82.66909790039062]}, {\"kind\": \"line\", \"coordinates\": [525.4937744140625, 82.81310272216797, 525.5108032226562, 82.84410095214844]}, {\"kind\": \"line\", \"coordinates\": [528.3988037109375, 81.81710052490234, 528.3787841796875, 81.62409973144531]}, {\"kind\": \"line\", \"coordinates\": [530.935791015625, 79.59709930419922, 531.1887817382812, 78.94110107421875]}, {\"kind\": \"line\", \"coordinates\": [532.0598754882812, 77.02093505859375, 533.0008544921875, 79.13993835449219]}, {\"kind\": \"line\", \"coordinates\": [533.4708862304688, 78.92693328857422, 532.5338745117188, 76.81593322753906]}, {\"kind\": \"line\", \"coordinates\": [532.5338745117188, 76.81593322753906, 532.0598754882812, 77.02093505859375]}, {\"kind\": \"line\", \"coordinates\": [536.2659301757812, 79.16454315185547, 537.7379150390625, 78.51054382324219]}, {\"kind\": \"line\", \"coordinates\": [536.8969116210938, 76.92854309082031, 537.0958862304688, 76.4105453491211]}, {\"kind\": \"line\", \"coordinates\": [537.0958862304688, 76.4105453491211, 537.2308959960938, 76.060546875]}, {\"kind\": \"line\", \"coordinates\": [537.1788940429688, 75.94354248046875, 536.6409301757812, 75.73654174804688]}, {\"kind\": \"line\", \"coordinates\": [536.6409301757812, 75.73654174804688, 536.3109130859375, 75.60954284667969]}, {\"kind\": \"line\", \"coordinates\": [535.3668823242188, 74.7125473022461, 535.2468872070312, 74.44154357910156]}, {\"kind\": \"line\", \"coordinates\": [535.5488891601562, 73.57654571533203, 534.076904296875, 74.23054504394531]}, {\"kind\": \"line\", \"coordinates\": [534.921875, 74.58454132080078, 535.0419311523438, 74.8565444946289]}, {\"kind\": \"line\", \"coordinates\": [532.9019165039062, 76.65554809570312, 532.6679077148438, 76.7575454711914]}, {\"kind\": \"line\", \"coordinates\": [532.6679077148438, 76.7575454711914, 533.6038818359375, 78.86654663085938]}, {\"kind\": \"line\", \"coordinates\": [536.0509033203125, 77.7575454711914, 536.0509033203125, 77.758544921875]}, {\"kind\": \"line\", \"coordinates\": [538.0704956054688, 78.55682373046875, 536.136474609375, 79.4178237915039]}, {\"kind\": \"line\", \"coordinates\": [536.136474609375, 79.4178237915039, 536.0645141601562, 79.44982147216797]}, {\"kind\": \"line\", \"coordinates\": [536.7125244140625, 80.34382629394531, 536.9844970703125, 80.38882446289062]}, {\"kind\": \"line\", \"coordinates\": [537.4835205078125, 80.32882690429688, 537.4824829101562, 80.32882690429688]}, {\"kind\": \"line\", \"coordinates\": [537.6394653320312, 80.27182006835938, 537.6405029296875, 80.27182006835938]}, {\"kind\": \"line\", \"coordinates\": [537.70849609375, 80.23782348632812, 537.70849609375, 80.23682403564453]}, {\"kind\": \"line\", \"coordinates\": [537.8175048828125, 80.17582702636719, 537.8214721679688, 80.1688232421875]}, {\"kind\": \"line\", \"coordinates\": [533.997802734375, 72.56414031982422, 533.9938354492188, 72.5721435546875]}, {\"kind\": \"line\", \"coordinates\": [533.7448120117188, 74.18414306640625, 535.6788330078125, 73.3221435546875]}, {\"kind\": \"line\", \"coordinates\": [535.6788330078125, 73.3221435546875, 535.7507934570312, 73.2901382446289]}, {\"kind\": \"line\", \"coordinates\": [535.102783203125, 72.39714050292969, 534.830810546875, 72.35114288330078]}, {\"kind\": \"line\", \"coordinates\": [534.3187866210938, 72.41614532470703, 534.3178100585938, 72.41614532470703]}, {\"kind\": \"line\", \"coordinates\": [534.2537841796875, 72.43814086914062, 534.2537841796875, 72.43914031982422]}, {\"kind\": \"line\", \"coordinates\": [534.246826171875, 72.4411392211914, 534.246826171875, 72.44013977050781]}, {\"kind\": \"line\", \"coordinates\": [534.1828002929688, 72.46614074707031, 534.1828002929688, 72.4671401977539]}, {\"kind\": \"line\", \"coordinates\": [534.1068115234375, 72.50314331054688, 534.1058349609375, 72.50314331054688]}, {\"kind\": \"line\", \"coordinates\": [537.0482177734375, 77.31449890136719, 537.22021484375, 77.23849487304688]}, {\"kind\": \"line\", \"coordinates\": [536.3112182617188, 75.1824951171875, 536.1401977539062, 75.25849914550781]}, {\"kind\": \"line\", \"coordinates\": [553.8328857421875, 78.35379791259766, 554.4879150390625, 78.10179901123047]}, {\"kind\": \"line\", \"coordinates\": [553.6138916015625, 77.3147964477539, 553.0718994140625, 77.07879638671875]}, {\"kind\": \"line\", \"coordinates\": [553.0709228515625, 77.07979583740234, 552.1299438476562, 79.19979858398438]}, {\"kind\": \"line\", \"coordinates\": [553.8389282226562, 79.56279754638672, 553.5869140625, 78.90679931640625]}, {\"kind\": \"line\", \"coordinates\": [554.66796875, 78.23042297363281, 554.011962890625, 78.482421875]}, {\"kind\": \"line\", \"coordinates\": [553.8090209960938, 78.94142150878906, 554.0609741210938, 79.59642028808594]}, {\"kind\": \"line\", \"coordinates\": [556.6179809570312, 81.62442016601562, 556.5989990234375, 81.81742095947266]}, {\"kind\": \"line\", \"coordinates\": [559.4859619140625, 82.84442138671875, 559.4869995117188, 82.84342193603516]}, {\"kind\": \"line\", \"coordinates\": [559.4869995117188, 82.84342193603516, 559.5029907226562, 82.81342315673828]}, {\"kind\": \"line\", \"coordinates\": [559.5800170898438, 82.66941833496094, 559.5809936523438, 82.66741943359375]}, {\"kind\": \"line\", \"coordinates\": [552.4639282226562, 76.81561279296875, 551.5259399414062, 78.9266128540039]}, {\"kind\": \"line\", \"coordinates\": [551.9969482421875, 79.13961029052734, 552.9379272460938, 77.02061462402344]}, {\"kind\": \"line\", \"coordinates\": [552.9379272460938, 77.02061462402344, 552.4639282226562, 76.81561279296875]}, {\"kind\": \"line\", \"coordinates\": [549.955078125, 74.85681915283203, 550.0761108398438, 74.58382415771484]}, {\"kind\": \"line\", \"coordinates\": [550.9201049804688, 74.23081970214844, 549.4481201171875, 73.57582092285156]}, {\"kind\": \"line\", \"coordinates\": [549.7510986328125, 74.44082641601562, 549.6300659179688, 74.71182250976562]}, {\"kind\": \"line\", \"coordinates\": [548.6870727539062, 75.60982513427734, 548.3571166992188, 75.73682403564453]}, {\"kind\": \"line\", \"coordinates\": [548.3571166992188, 75.73682403564453, 547.818115234375, 75.9438247680664]}, {\"kind\": \"line\", \"coordinates\": [547.76611328125, 76.06082153320312, 547.901123046875, 76.41082000732422]}, {\"kind\": \"line\", \"coordinates\": [547.901123046875, 76.41082000732422, 548.10009765625, 76.92882537841797]}, {\"kind\": \"line\", \"coordinates\": [547.2600708007812, 78.50981903076172, 548.7310791015625, 79.16482543945312]}, {\"kind\": \"line\", \"coordinates\": [548.9461059570312, 77.75881958007812, 548.9470825195312, 77.75782012939453]}, {\"kind\": \"line\", \"coordinates\": [551.39306640625, 78.8668212890625, 552.330078125, 76.75782012939453]}, {\"kind\": \"line\", \"coordinates\": [552.330078125, 76.75782012939453, 552.0950927734375, 76.65582275390625]}, {\"kind\": \"line\", \"coordinates\": [548.861083984375, 79.41790771484375, 546.9270629882812, 78.5569076538086]}, {\"kind\": \"line\", \"coordinates\": [547.1760864257812, 80.16890716552734, 547.1800537109375, 80.17591094970703]}, {\"kind\": \"line\", \"coordinates\": [547.2890625, 80.23690795898438, 547.2890625, 80.23790740966797]}, {\"kind\": \"line\", \"coordinates\": [547.3570556640625, 80.27190399169922, 547.3580932617188, 80.27190399169922]}, {\"kind\": \"line\", \"coordinates\": [547.4290771484375, 80.29991149902344, 547.4300537109375, 80.29890441894531]}, {\"kind\": \"line\", \"coordinates\": [548.0130615234375, 80.38890838623047, 548.2850952148438, 80.34391021728516]}, {\"kind\": \"line\", \"coordinates\": [548.93310546875, 79.44990539550781, 548.861083984375, 79.41790771484375]}, {\"kind\": \"line\", \"coordinates\": [550.1671142578125, 72.35189056396484, 549.8950805664062, 72.39688873291016]}, {\"kind\": \"line\", \"coordinates\": [549.24609375, 73.29088592529297, 549.319091796875, 73.32289123535156]}, {\"kind\": \"line\", \"coordinates\": [549.319091796875, 73.32289123535156, 551.2531127929688, 74.18389129638672]}, {\"kind\": \"line\", \"coordinates\": [551.0040893554688, 72.57189178466797, 551.0000610351562, 72.56388854980469]}, {\"kind\": \"line\", \"coordinates\": [550.89111328125, 72.50389099121094, 550.89111328125, 72.50289154052734]}, {\"kind\": \"line\", \"coordinates\": [550.8230590820312, 72.46888732910156, 550.8220825195312, 72.46888732910156]}, {\"kind\": \"line\", \"coordinates\": [550.7510986328125, 72.44088745117188, 550.7500610351562, 72.44088745117188]}, {\"kind\": \"line\", \"coordinates\": [550.7431030273438, 72.43888854980469, 550.7440795898438, 72.4378890991211]}, {\"kind\": \"line\", \"coordinates\": [550.6801147460938, 72.41588592529297, 550.6790771484375, 72.41588592529297]}, {\"kind\": \"line\", \"coordinates\": [548.8577880859375, 75.25849914550781, 548.685791015625, 75.1824951171875]}, {\"kind\": \"line\", \"coordinates\": [547.77783203125, 77.23849487304688, 547.9487915039062, 77.31449890136719]}, {\"kind\": \"line\", \"coordinates\": [528.2467041015625, 58.01472091674805, 530.6137084960938, 58.58572006225586]}, {\"kind\": \"line\", \"coordinates\": [530.6137084960938, 58.58572006225586, 533.0076904296875, 57.96271896362305]}, {\"kind\": \"line\", \"coordinates\": [533.0076904296875, 57.96271896362305, 535.4016723632812, 58.58572006225586]}, {\"kind\": \"line\", \"coordinates\": [535.4016723632812, 58.58572006225586, 537.7966918945312, 57.96271896362305]}, {\"kind\": \"line\", \"coordinates\": [537.7966918945312, 57.96271896362305, 539.8306884765625, 58.49171829223633]}, {\"kind\": \"line\", \"coordinates\": [541.8646850585938, 54.06871795654297, 544.5986938476562, 52.490718841552734]}, {\"kind\": \"line\", \"coordinates\": [544.61669921875, 52.4227180480957, 544.49365234375, 52.209720611572266]}, {\"kind\": \"line\", \"coordinates\": [544.4256591796875, 52.19171905517578, 542.0326538085938, 53.57271957397461]}, {\"kind\": \"line\", \"coordinates\": [538.982666015625, 53.45172119140625, 538.9326782226562, 50.3767204284668]}, {\"kind\": \"line\", \"coordinates\": [538.9326782226562, 50.3767204284668, 528.9577026367188, 32.75971984863281]}, {\"kind\": \"line\", \"coordinates\": [538.9395141601562, 48.67138671875, 529.37451171875, 32.00238800048828]}, {\"kind\": \"line\", \"coordinates\": [529.37451171875, 32.00238800048828, 529.197509765625, 32.339385986328125]}, {\"kind\": \"line\", \"coordinates\": [529.197509765625, 32.339385986328125, 538.9144897460938, 49.80538558959961]}, {\"kind\": \"line\", \"coordinates\": [538.9144897460938, 49.80538558959961, 538.9395141601562, 48.67138671875]}, {\"kind\": \"line\", \"coordinates\": [556.2237548828125, 59.66350173950195, 554.5597534179688, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [554.5597534179688, 60.09050369262695, 552.164794921875, 59.468502044677734]}, {\"kind\": \"line\", \"coordinates\": [552.164794921875, 59.468502044677734, 549.768798828125, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [549.768798828125, 60.09050369262695, 547.374755859375, 59.468502044677734]}, {\"kind\": \"line\", \"coordinates\": [547.374755859375, 59.468502044677734, 544.9797973632812, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [544.9797973632812, 60.09050369262695, 542.5857543945312, 59.468502044677734]}, {\"kind\": \"line\", \"coordinates\": [542.5857543945312, 59.468502044677734, 540.1917724609375, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [540.1917724609375, 60.09050369262695, 537.7967529296875, 59.468502044677734]}, {\"kind\": \"line\", \"coordinates\": [537.7967529296875, 59.468502044677734, 535.4017944335938, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [535.4017944335938, 60.09050369262695, 533.0078125, 59.468502044677734]}, {\"kind\": \"line\", \"coordinates\": [533.0078125, 59.468502044677734, 530.61279296875, 60.09050369262695]}, {\"kind\": \"line\", \"coordinates\": [530.61279296875, 60.09050369262695, 528.7827758789062, 59.614501953125]}, {\"kind\": \"line\", \"coordinates\": [530.5527954101562, 61.29350280761719, 530.61279296875, 61.30950164794922]}, {\"kind\": \"line\", \"coordinates\": [530.61279296875, 61.30950164794922, 533.0078125, 60.68650436401367]}, {\"kind\": \"line\", \"coordinates\": [533.0078125, 60.68650436401367, 535.4017944335938, 61.30950164794922]}, {\"kind\": \"line\", \"coordinates\": [535.4017944335938, 61.30950164794922, 537.7967529296875, 60.68650436401367]}, {\"kind\": \"line\", \"coordinates\": [537.7967529296875, 60.68650436401367, 540.1917724609375, 61.30950164794922]}, {\"kind\": \"line\", \"coordinates\": [540.1917724609375, 61.30950164794922, 542.5857543945312, 60.68650436401367]}, {\"kind\": \"line\", \"coordinates\": [542.5857543945312, 60.68650436401367, 544.9797973632812, 61.30950164794922]}, {\"kind\": \"line\", \"coordinates\": [544.9797973632812, 61.30950164794922, 547.374755859375, 60.68650436401367]}, {\"kind\": \"line\", \"coordinates\": [547.374755859375, 60.68650436401367, 549.768798828125, 61.30950164794922]}, {\"kind\": \"line\", \"coordinates\": [549.768798828125, 61.30950164794922, 552.164794921875, 60.68650436401367]}, {\"kind\": \"line\", \"coordinates\": [552.164794921875, 60.68650436401367, 554.456787109375, 61.282501220703125]}, {\"kind\": \"line\", \"coordinates\": [553.009765625, 62.572608947753906, 552.164794921875, 62.35260772705078]}, {\"kind\": \"line\", \"coordinates\": [552.164794921875, 62.35260772705078, 549.768798828125, 62.975608825683594]}, {\"kind\": \"line\", \"coordinates\": [549.768798828125, 62.975608825683594, 547.373779296875, 62.35260772705078]}, {\"kind\": \"line\", \"coordinates\": [547.373779296875, 62.35260772705078, 544.9807739257812, 62.975608825683594]}, {\"kind\": \"line\", \"coordinates\": [544.9807739257812, 62.975608825683594, 542.5858154296875, 62.35260772705078]}, {\"kind\": \"line\", \"coordinates\": [542.5858154296875, 62.35260772705078, 540.1917724609375, 62.975608825683594]}, {\"kind\": \"line\", \"coordinates\": [540.1917724609375, 62.975608825683594, 537.7968139648438, 62.35260772705078]}, {\"kind\": \"line\", \"coordinates\": [537.7968139648438, 62.35260772705078, 535.4017944335938, 62.975608825683594]}, {\"kind\": \"line\", \"coordinates\": [535.4017944335938, 62.975608825683594, 533.0078125, 62.35260772705078]}, {\"kind\": \"line\", \"coordinates\": [533.0078125, 62.35260772705078, 532.0277709960938, 62.607608795166016]}, {\"kind\": \"line\", \"coordinates\": [533.19580078125, 63.620609283447266, 535.4017944335938, 64.19361114501953]}, {\"kind\": \"line\", \"coordinates\": [535.4017944335938, 64.19361114501953, 537.7968139648438, 63.57160949707031]}, {\"kind\": \"line\", \"coordinates\": [537.7968139648438, 63.57160949707031, 540.1917724609375, 64.19361114501953]}, {\"kind\": \"line\", \"coordinates\": [540.1917724609375, 64.19361114501953, 542.5858154296875, 63.57160949707031]}, {\"kind\": \"line\", \"coordinates\": [542.5858154296875, 63.57160949707031, 544.9807739257812, 64.19361114501953]}, {\"kind\": \"line\", \"coordinates\": [544.9807739257812, 64.19361114501953, 547.373779296875, 63.57160949707031]}, {\"kind\": \"line\", \"coordinates\": [547.373779296875, 63.57160949707031, 549.768798828125, 64.19361114501953]}, {\"kind\": \"line\", \"coordinates\": [549.768798828125, 64.19361114501953, 551.7247924804688, 63.68560791015625]}, {\"kind\": \"line\", \"coordinates\": [547.37451171875, 66.45611572265625, 548.1055297851562, 66.6461181640625]}, {\"kind\": \"line\", \"coordinates\": [549.2655029296875, 65.72911834716797, 547.37451171875, 65.23811340332031]}, {\"kind\": \"line\", \"coordinates\": [547.37451171875, 65.23811340332031, 544.9805297851562, 65.86011505126953]}, {\"kind\": \"line\", \"coordinates\": [544.9805297851562, 65.86011505126953, 542.5864868164062, 65.23811340332031]}, {\"kind\": \"line\", \"coordinates\": [542.5864868164062, 65.23811340332031, 540.1915283203125, 65.86011505126953]}, {\"kind\": \"line\", \"coordinates\": [540.1915283203125, 65.86011505126953, 537.7965087890625, 65.23811340332031]}, {\"kind\": \"line\", \"coordinates\": [537.7965087890625, 65.23811340332031, 535.7745361328125, 65.76311492919922]}, {\"kind\": \"line\", \"coordinates\": [536.9345092773438, 66.68011474609375, 537.7965087890625, 66.45611572265625]}, {\"kind\": \"line\", \"coordinates\": [537.7965087890625, 66.45611572265625, 540.1915283203125, 67.07911682128906]}, {\"kind\": \"line\", \"coordinates\": [540.1915283203125, 67.07911682128906, 542.5864868164062, 66.45611572265625]}, {\"kind\": \"line\", \"coordinates\": [542.5864868164062, 66.45611572265625, 544.9805297851562, 67.07911682128906]}, {\"kind\": \"line\", \"coordinates\": [544.9805297851562, 67.07911682128906, 547.37451171875, 66.45611572265625]}, {\"kind\": \"line\", \"coordinates\": [540.4678955078125, 68.67340087890625, 540.223876953125, 68.74340057373047]}, {\"kind\": \"line\", \"coordinates\": [542.4758911132812, 70.01139831542969, 544.9259033203125, 68.73040008544922]}, {\"kind\": \"line\", \"coordinates\": [544.9259033203125, 68.73040008544922, 544.701904296875, 68.67340087890625]}, {\"kind\": \"line\", \"coordinates\": [544.701904296875, 68.67340087890625, 542.5848999023438, 68.12339782714844]}, {\"kind\": \"line\", \"coordinates\": [542.5848999023438, 68.12339782714844, 540.4678955078125, 68.67340087890625]}, {\"kind\": \"line\", \"coordinates\": [561.126220703125, 45.756710052490234, 561.0972290039062, 45.756710052490234]}, {\"kind\": \"line\", \"coordinates\": [560.9022216796875, 45.60770797729492, 560.8522338867188, 45.60770797729492]}, {\"kind\": \"line\", \"coordinates\": [560.814208984375, 46.074710845947266, 560.783203125, 46.074710845947266]}, {\"kind\": \"line\", \"coordinates\": [560.3502197265625, 45.851707458496094, 560.3502197265625, 45.84370803833008]}, {\"kind\": \"line\", \"coordinates\": [559.63818359375, 44.746707916259766, 559.6322021484375, 44.752708435058594]}, {\"kind\": \"line\", \"coordinates\": [559.4312133789062, 44.9137077331543, 559.4312133789062, 44.9127082824707]}, {\"kind\": \"line\", \"coordinates\": [558.9862060546875, 45.44371032714844, 559.0142211914062, 45.41571044921875]}, {\"kind\": \"line\", \"coordinates\": [558.6422119140625, 46.46970748901367, 558.669189453125, 46.46970748901367]}, {\"kind\": \"line\", \"coordinates\": [558.8381958007812, 46.46870803833008, 558.857177734375, 46.46870803833008]}, {\"kind\": \"line\", \"coordinates\": [557.9891967773438, 48.0897102355957, 557.9891967773438, 48.09170913696289]}, {\"kind\": \"line\", \"coordinates\": [557.88623046875, 48.342708587646484, 557.8922119140625, 48.349708557128906]}, {\"kind\": \"line\", \"coordinates\": [557.834228515625, 48.18070983886719, 557.8311767578125, 48.18070983886719]}, {\"kind\": \"line\", \"coordinates\": [557.606201171875, 48.35470962524414, 557.607177734375, 48.35470962524414]}, {\"kind\": \"line\", \"coordinates\": [557.6431884765625, 48.66770935058594, 557.6431884765625, 48.6637077331543]}, {\"kind\": \"line\", \"coordinates\": [557.1121826171875, 48.53070831298828, 557.1121826171875, 48.52570724487305]}, {\"kind\": \"line\", \"coordinates\": [557.1121826171875, 48.52570724487305, 557.1132202148438, 48.50870895385742]}, {\"kind\": \"line\", \"coordinates\": [557.1132202148438, 48.50870895385742, 557.1132202148438, 48.4917106628418]}, {\"kind\": \"line\", \"coordinates\": [557.1141967773438, 48.474708557128906, 557.115234375, 48.4387092590332]}, {\"kind\": \"line\", \"coordinates\": [557.115234375, 48.4387092590332, 557.115234375, 48.435707092285156]}, {\"kind\": \"line\", \"coordinates\": [557.1162109375, 48.42670822143555, 557.1171875, 48.42170715332031]}, {\"kind\": \"line\", \"coordinates\": [557.1171875, 48.42170715332031, 557.1171875, 48.40470886230469]}, {\"kind\": \"line\", \"coordinates\": [557.107177734375, 48.39170837402344, 557.1112060546875, 48.39170837402344]}, {\"kind\": \"line\", \"coordinates\": [557.1112060546875, 48.39170837402344, 557.1112060546875, 48.397708892822266]}, {\"kind\": \"line\", \"coordinates\": [557.1171875, 48.29071044921875, 557.1171875, 48.30070877075195]}, {\"kind\": \"line\", \"coordinates\": [557.1431884765625, 48.1627082824707, 557.1431884765625, 48.160709381103516]}, {\"kind\": \"line\", \"coordinates\": [557.2962036132812, 47.56970977783203, 557.2982177734375, 47.592708587646484]}, {\"kind\": \"line\", \"coordinates\": [557.3021850585938, 47.63970947265625, 557.3021850585938, 47.647708892822266]}, {\"kind\": \"line\", \"coordinates\": [557.3002319335938, 47.64870834350586, 557.2971801757812, 47.651710510253906]}, {\"kind\": \"line\", \"coordinates\": [557.2592163085938, 47.692710876464844, 557.2562255859375, 47.695709228515625]}, {\"kind\": \"line\", \"coordinates\": [557.2562255859375, 47.695709228515625, 557.2542114257812, 47.69970703125]}, {\"kind\": \"line\", \"coordinates\": [557.2542114257812, 47.69970703125, 557.251220703125, 47.70370864868164]}, {\"kind\": \"line\", \"coordinates\": [557.18017578125, 47.87471008300781, 557.18017578125, 47.87870788574219]}, {\"kind\": \"line\", \"coordinates\": [557.147216796875, 47.95671081542969, 557.147216796875, 47.95570755004883]}, {\"kind\": \"line\", \"coordinates\": [557.1392211914062, 47.83770751953125, 557.1392211914062, 47.833709716796875]}, {\"kind\": \"line\", \"coordinates\": [557.1351928710938, 47.75870895385742, 557.1351928710938, 47.7417106628418]}, {\"kind\": \"line\", \"coordinates\": [557.1342163085938, 47.63370895385742, 557.1342163085938, 47.6007080078125]}, {\"kind\": \"line\", \"coordinates\": [556.1752319335938, 44.48170852661133, 556.168212890625, 44.48170852661133]}, {\"kind\": \"line\", \"coordinates\": [555.8692016601562, 39.29970932006836, 555.8831787109375, 39.29970932006836]}, {\"kind\": \"line\", \"coordinates\": [556.3192138671875, 43.268707275390625, 556.3422241210938, 43.268707275390625]}, {\"kind\": \"line\", \"coordinates\": [556.2841796875, 42.52970886230469, 556.2841796875, 42.513710021972656]}, {\"kind\": \"line\", \"coordinates\": [557.3292236328125, 40.65570831298828, 557.3292236328125, 40.682708740234375]}, {\"kind\": \"line\", \"coordinates\": [557.3302001953125, 40.586708068847656, 557.3302001953125, 40.62070846557617]}, {\"kind\": \"line\", \"coordinates\": [557.6832275390625, 42.35770797729492, 557.6832275390625, 42.351707458496094]}, {\"kind\": \"line\", \"coordinates\": [557.6851806640625, 42.298709869384766, 557.6851806640625, 42.28470993041992]}, {\"kind\": \"line\", \"coordinates\": [557.8812255859375, 41.4387092590332, 557.8812255859375, 41.41770935058594]}, {\"kind\": \"line\", \"coordinates\": [557.8842163085938, 41.35270690917969, 557.9321899414062, 41.35270690917969]}, {\"kind\": \"line\", \"coordinates\": [557.8842163085938, 41.355709075927734, 557.8842163085938, 41.35270690917969]}, {\"kind\": \"line\", \"coordinates\": [558.0062255859375, 41.20170974731445, 558.0062255859375, 41.17570877075195]}, {\"kind\": \"line\", \"coordinates\": [558.2291870117188, 41.17570877075195, 558.240234375, 41.17570877075195]}, {\"kind\": \"line\", \"coordinates\": [558.6392211914062, 44.72871017456055, 558.648193359375, 44.68770980834961]}, {\"kind\": \"line\", \"coordinates\": [558.2282104492188, 46.13071060180664, 558.2282104492188, 46.12870788574219]}, {\"kind\": \"line\", \"coordinates\": [558.2651977539062, 46.33770751953125, 558.2651977539062, 46.33570861816406]}, {\"kind\": \"line\", \"coordinates\": [557.9202270507812, 47.35770797729492, 557.919189453125, 47.35770797729492]}, {\"kind\": \"line\", \"coordinates\": [557.8262329101562, 47.8507080078125, 557.8251953125, 47.8507080078125]}, {\"kind\": \"line\", \"coordinates\": [557.6102294921875, 48.22270965576172, 557.6082153320312, 48.217708587646484]}, {\"kind\": \"line\", \"coordinates\": [557.34619140625, 47.95671081542969, 557.3432006835938, 47.875709533691406]}, {\"kind\": \"line\", \"coordinates\": [557.3192138671875, 47.855709075927734, 557.32421875, 47.91870880126953]}, {\"kind\": \"line\", \"coordinates\": [557.2752075195312, 47.71070861816406, 557.2761840820312, 47.71070861816406]}, {\"kind\": \"line\", \"coordinates\": [557.2761840820312, 47.71070861816406, 557.2791748046875, 47.70671081542969]}, {\"kind\": \"line\", \"coordinates\": [557.30517578125, 47.6787109375, 557.3092041015625, 47.72970962524414]}, {\"kind\": \"line\", \"coordinates\": [557.3392333984375, 47.72970962524414, 557.3381958007812, 47.726707458496094]}, {\"kind\": \"line\", \"coordinates\": [557.3632202148438, 47.71070861816406, 557.3582153320312, 47.70771026611328]}, {\"kind\": \"line\", \"coordinates\": [557.3582153320312, 47.70771026611328, 557.3522338867188, 47.704708099365234]}, {\"kind\": \"line\", \"coordinates\": [557.3402099609375, 47.69970703125, 557.3372192382812, 47.70671081542969]}, {\"kind\": \"line\", \"coordinates\": [557.3372192382812, 47.70671081542969, 557.335205078125, 47.63771057128906]}, {\"kind\": \"line\", \"coordinates\": [557.3372192382812, 47.59870910644531, 557.3411865234375, 47.59870910644531]}, {\"kind\": \"line\", \"coordinates\": [557.3411865234375, 47.59870910644531, 557.34521484375, 47.59770965576172]}, {\"kind\": \"line\", \"coordinates\": [557.3541870117188, 47.596710205078125, 557.38818359375, 47.596710205078125]}, {\"kind\": \"line\", \"coordinates\": [557.4011840820312, 47.6007080078125, 557.4022216796875, 47.6007080078125]}, {\"kind\": \"line\", \"coordinates\": [557.4022216796875, 47.6007080078125, 557.4041748046875, 47.6007080078125]}, {\"kind\": \"line\", \"coordinates\": [557.6851806640625, 47.807708740234375, 557.688232421875, 47.811710357666016]}, {\"kind\": \"line\", \"coordinates\": [557.3162231445312, 47.39970779418945, 557.3231811523438, 47.40871047973633]}, {\"kind\": \"line\", \"coordinates\": [557.3432006835938, 47.573707580566406, 557.3381958007812, 47.573707580566406]}, {\"kind\": \"line\", \"coordinates\": [557.3381958007812, 47.573707580566406, 557.3331909179688, 47.573707580566406]}, {\"kind\": \"line\", \"coordinates\": [557.3331909179688, 47.573707580566406, 557.3322143554688, 47.573707580566406]}, {\"kind\": \"line\", \"coordinates\": [557.3322143554688, 47.573707580566406, 557.3311767578125, 47.566707611083984]}, {\"kind\": \"line\", \"coordinates\": [558.4522094726562, 41.664710998535156, 558.4501953125, 41.664710998535156]}, {\"kind\": \"line\", \"coordinates\": [558.158203125, 42.234710693359375, 558.158203125, 42.233707427978516]}, {\"kind\": \"line\", \"coordinates\": [558.0341796875, 42.237709045410156, 558.0411987304688, 42.237709045410156]}, {\"kind\": \"line\", \"coordinates\": [557.313232421875, 46.324710845947266, 557.3222045898438, 46.324710845947266]}, {\"kind\": \"line\", \"coordinates\": [557.1431884765625, 42.04370880126953, 557.1431884765625, 42.07571029663086]}, {\"kind\": \"line\", \"coordinates\": [557.0831909179688, 46.42770767211914, 557.084228515625, 46.42770767211914]}, {\"kind\": \"line\", \"coordinates\": [557.210205078125, 41.85770797729492, 557.1591796875, 41.85770797729492]}, {\"kind\": \"line\", \"coordinates\": [556.88720703125, 42.910709381103516, 556.8251953125, 42.910709381103516]}, {\"kind\": \"line\", \"coordinates\": [556.8692016601562, 43.01470947265625, 556.835205078125, 43.01470947265625]}, {\"kind\": \"line\", \"coordinates\": [556.6322021484375, 42.97370910644531, 556.63720703125, 42.97370910644531]}, {\"kind\": \"line\", \"coordinates\": [556.7471923828125, 42.25870895385742, 556.7752075195312, 42.25870895385742]}, {\"kind\": \"line\", \"coordinates\": [556.8591918945312, 42.00470733642578, 556.876220703125, 42.00470733642578]}, {\"kind\": \"line\", \"coordinates\": [556.9321899414062, 42.29071044921875, 556.9321899414062, 42.29370880126953]}, {\"kind\": \"line\", \"coordinates\": [557.0341796875, 42.04370880126953, 556.990234375, 42.04370880126953]}, {\"kind\": \"line\", \"coordinates\": [557.0272216796875, 42.15970993041992, 557.0281982421875, 42.15970993041992]}, {\"kind\": \"line\", \"coordinates\": [556.7252197265625, 42.87270736694336, 556.7581787109375, 42.87270736694336]}, {\"kind\": \"line\", \"coordinates\": [557.4371948242188, 44.04370880126953, 557.4371948242188, 44.019710540771484]}, {\"kind\": \"line\", \"coordinates\": [557.2052001953125, 48.07270812988281, 557.2052001953125, 48.05570983886719]}, {\"kind\": \"line\", \"coordinates\": [557.3272094726562, 47.95170974731445, 557.3372192382812, 48.070709228515625]}, {\"kind\": \"line\", \"coordinates\": [557.3372192382812, 48.070709228515625, 557.3331909179688, 48.073707580566406]}, {\"kind\": \"line\", \"coordinates\": [557.3372192382812, 48.07571029663086, 557.3422241210938, 48.144710540771484]}, {\"kind\": \"line\", \"coordinates\": [557.3432006835938, 48.1637077331543, 557.3472290039062, 48.21670913696289]}, {\"kind\": \"line\", \"coordinates\": [557.3582153320312, 48.060707092285156, 557.355224609375, 48.057708740234375]}, {\"kind\": \"line\", \"coordinates\": [557.3522338867188, 48.054710388183594, 557.3502197265625, 48.05570983886719]}, {\"kind\": \"line\", \"coordinates\": [557.3502197265625, 48.05570983886719, 557.3491821289062, 48.02970886230469]}, {\"kind\": \"line\", \"coordinates\": [557.42919921875, 48.061710357666016, 557.42919921875, 48.07170867919922]}, {\"kind\": \"line\", \"coordinates\": [557.3522338867188, 48.12870788574219, 557.3511962890625, 48.0897102355957]}, {\"kind\": \"line\", \"coordinates\": [557.356201171875, 48.22771072387695, 557.3541870117188, 48.19070816040039]}, {\"kind\": \"line\", \"coordinates\": [557.3582153320312, 47.855709075927734, 557.356201171875, 47.85271072387695]}, {\"kind\": \"line\", \"coordinates\": [557.5991821289062, 48.2257080078125, 557.5991821289062, 48.226707458496094]}, {\"kind\": \"line\", \"coordinates\": [557.6641845703125, 48.09470748901367, 557.6641845703125, 48.096710205078125]}, {\"kind\": \"line\", \"coordinates\": [557.7291870117188, 48.29970932006836, 557.7291870117188, 48.30070877075195]}, {\"kind\": \"line\", \"coordinates\": [557.731201171875, 47.58871078491211, 557.731201171875, 47.5897102355957]}, {\"kind\": \"line\", \"coordinates\": [558.0512084960938, 47.64170837402344, 558.0811767578125, 47.64170837402344]}, {\"kind\": \"line\", \"coordinates\": [559.6242065429688, 44.68470764160156, 559.6232299804688, 44.68470764160156]}, {\"kind\": \"line\", \"coordinates\": [560.1351928710938, 43.63771057128906, 560.1351928710938, 43.634708404541016]}, {\"kind\": \"line\", \"coordinates\": [555.7412109375, 39.13071060180664, 555.7752075195312, 39.13071060180664]}, {\"kind\": \"line\", \"coordinates\": [555.4871826171875, 40.08570861816406, 555.4871826171875, 40.083709716796875]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.349708557128906, 555.3541870117188, 47.351707458496094]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.351707458496094, 555.355224609375, 47.35371017456055]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.5277099609375, 555.3541870117188, 47.53070831298828]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.53070831298828, 555.355224609375, 47.53270721435547]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.81570816040039, 555.3541870117188, 47.81871032714844]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.81871032714844, 555.355224609375, 47.81970977783203]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.10271072387695, 555.3541870117188, 48.10470962524414]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.10470962524414, 555.355224609375, 48.10670852661133]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.38970947265625, 555.3541870117188, 48.393707275390625]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.393707275390625, 555.355224609375, 48.394710540771484]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.67770767211914, 555.3541870117188, 48.679710388183594]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.679710388183594, 555.355224609375, 48.68170928955078]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.97871017456055, 555.3541870117188, 48.980709075927734]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 48.980709075927734, 555.355224609375, 48.983707427978516]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.15770721435547, 555.3541870117188, 49.15970993041992]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.15970993041992, 555.355224609375, 49.16170883178711]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.44670867919922, 555.3541870117188, 49.448707580566406]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.448707580566406, 555.355224609375, 49.44970703125]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.73270797729492, 555.3541870117188, 49.734710693359375]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 49.734710693359375, 555.355224609375, 49.73670959472656]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 49.77970886230469, 555.3472290039062, 49.781707763671875]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 49.781707763671875, 555.3502197265625, 49.78470993041992]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.02070999145508, 555.3541870117188, 50.022708892822266]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.022708892822266, 555.355224609375, 50.02470779418945]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 50.06871032714844, 555.3472290039062, 50.070709228515625]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 50.070709228515625, 555.3502197265625, 50.07170867919922]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.307708740234375, 555.3541870117188, 50.30970764160156]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.30970764160156, 555.355224609375, 50.311710357666016]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 50.35470962524414, 555.3472290039062, 50.35670852661133]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 50.35670852661133, 555.3502197265625, 50.358707427978516]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.608707427978516, 555.3541870117188, 50.61170959472656]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.61170959472656, 555.355224609375, 50.61370849609375]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 50.643707275390625, 555.3472290039062, 50.64570999145508]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 50.64570999145508, 555.3502197265625, 50.64670944213867]}, {\"kind\": \"line\", \"coordinates\": [555.3801879882812, 50.682708740234375, 555.3801879882812, 50.6887092590332]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.7877082824707, 555.3541870117188, 50.79071044921875]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 50.79071044921875, 555.355224609375, 50.791709899902344]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 50.929710388183594, 555.3472290039062, 50.93170928955078]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 50.93170928955078, 555.3502197265625, 50.93370819091797]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.07571029663086, 555.3541870117188, 51.07770919799805]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.07770919799805, 555.355224609375, 51.08070755004883]}, {\"kind\": \"line\", \"coordinates\": [555.3732299804688, 51.11970901489258, 555.3732299804688, 51.125709533691406]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 51.23170852661133, 555.3472290039062, 51.233707427978516]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 51.233707427978516, 555.3502197265625, 51.23571014404297]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.362709045410156, 555.3541870117188, 51.36570739746094]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.36570739746094, 555.355224609375, 51.36670684814453]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 51.40970993041992, 555.3472290039062, 51.4127082824707]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 51.4127082824707, 555.3502197265625, 51.4137077331543]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.65071105957031, 555.3541870117188, 51.6527099609375]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.6527099609375, 555.355224609375, 51.653709411621094]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 51.698707580566406, 555.3472290039062, 51.70071029663086]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 51.70071029663086, 555.3502197265625, 51.70270919799805]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.936710357666016, 555.3541870117188, 51.9397087097168]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 51.9397087097168, 555.355224609375, 51.941707611083984]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 51.984710693359375, 555.3472290039062, 51.987709045410156]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 51.987709045410156, 555.3502197265625, 51.98870849609375]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.239707946777344, 555.3541870117188, 52.24170684814453]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.24170684814453, 555.355224609375, 52.24271011352539]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 52.272708892822266, 555.3472290039062, 52.27470779418945]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 52.27470779418945, 555.3502197265625, 52.2777099609375]}, {\"kind\": \"line\", \"coordinates\": [555.3801879882812, 52.31270980834961, 555.3801879882812, 52.31871032714844]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.41870880126953, 555.3541870117188, 52.42070770263672]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.42070770263672, 555.355224609375, 52.42170715332031]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 52.55970764160156, 555.3472290039062, 52.56270980834961]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 52.56270980834961, 555.3502197265625, 52.5637092590332]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.70570755004883, 555.3541870117188, 52.70771026611328]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.70771026611328, 555.355224609375, 52.70970916748047]}, {\"kind\": \"line\", \"coordinates\": [555.3732299804688, 52.750709533691406, 555.3732299804688, 52.75571060180664]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 52.86170959472656, 555.3472290039062, 52.86370849609375]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 52.86370849609375, 555.3502197265625, 52.864707946777344]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.99271011352539, 555.3541870117188, 52.99570846557617]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 52.99570846557617, 555.355224609375, 52.996707916259766]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 53.04071044921875, 555.3472290039062, 53.04270935058594]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 53.04270935058594, 555.3502197265625, 53.04370880126953]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.28070831298828, 555.3541870117188, 53.28270721435547]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.28270721435547, 555.355224609375, 53.28470993041992]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 53.32770919799805, 555.3472290039062, 53.329708099365234]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 53.329708099365234, 555.3502197265625, 53.33271026611328]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.566707611083984, 555.3541870117188, 53.56970977783203]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.56970977783203, 555.355224609375, 53.57170867919922]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 53.61570739746094, 555.3472290039062, 53.61771011352539]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 53.61771011352539, 555.3502197265625, 53.618709564208984]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.86970901489258, 555.3541870117188, 53.871707916259766]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 53.871707916259766, 555.355224609375, 53.87371063232422]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 53.9027099609375, 555.3472290039062, 53.90470886230469]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 53.90470886230469, 555.3502197265625, 53.906707763671875]}, {\"kind\": \"line\", \"coordinates\": [555.3801879882812, 53.942710876464844, 555.3801879882812, 53.94770812988281]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.047706604003906, 555.3541870117188, 54.05070877075195]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.05070877075195, 555.355224609375, 54.05170822143555]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 54.1897087097168, 555.3472290039062, 54.192710876464844]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 54.192710876464844, 555.3502197265625, 54.19371032714844]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.33570861816406, 555.3541870117188, 54.33770751953125]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.33770751953125, 555.355224609375, 54.3397102355957]}, {\"kind\": \"line\", \"coordinates\": [555.3732299804688, 54.380706787109375, 555.3732299804688, 54.384708404541016]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 54.49170684814453, 555.3472290039062, 54.493709564208984]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 54.493709564208984, 555.3502197265625, 54.49570846557617]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.622711181640625, 555.3541870117188, 54.62471008300781]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.62471008300781, 555.355224609375, 54.625709533691406]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 54.67070770263672, 555.3472290039062, 54.672706604003906]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 54.672706604003906, 555.3502197265625, 54.67470932006836]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.910709381103516, 555.3541870117188, 54.9127082824707]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 54.9127082824707, 555.355224609375, 54.914710998535156]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 54.95771026611328, 555.3472290039062, 54.95970916748047]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 54.95970916748047, 555.3502197265625, 54.961708068847656]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.19770812988281, 555.3541870117188, 55.19970703125]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.19970703125, 555.355224609375, 55.20071029663086]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 55.24470901489258, 555.3472290039062, 55.247711181640625]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 55.247711181640625, 555.3502197265625, 55.24971008300781]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.49871063232422, 555.3541870117188, 55.501708984375]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.501708984375, 555.355224609375, 55.50370788574219]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 55.53270721435547, 555.3472290039062, 55.53470993041992]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 55.53470993041992, 555.3502197265625, 55.53670883178711]}, {\"kind\": \"line\", \"coordinates\": [555.3801879882812, 55.573707580566406, 555.3801879882812, 55.57770919799805]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.67770767211914, 555.3541870117188, 55.679710388183594]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.679710388183594, 555.355224609375, 55.68170928955078]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 55.81970977783203, 555.3472290039062, 55.82170867919922]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 55.82170867919922, 555.3502197265625, 55.823707580566406]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.9657096862793, 555.3541870117188, 55.967708587646484]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 55.967708587646484, 555.355224609375, 55.96971130371094]}, {\"kind\": \"line\", \"coordinates\": [555.3732299804688, 56.01070785522461, 555.3732299804688, 56.01470947265625]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 56.121707916259766, 555.3472290039062, 56.12371063232422]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 56.12371063232422, 555.3502197265625, 56.125709533691406]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 56.252708435058594, 555.3541870117188, 56.25470733642578]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 56.25470733642578, 555.355224609375, 56.256710052490234]}, {\"kind\": \"line\", \"coordinates\": [555.3482055664062, 56.29970932006836, 555.3472290039062, 56.30170822143555]}, {\"kind\": \"line\", \"coordinates\": [555.3472290039062, 56.30170822143555, 555.3502197265625, 56.304710388183594]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 56.34170913696289, 550.2501831054688, 56.32870864868164]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 56.27571105957031, 550.2601928710938, 56.27170944213867]}, {\"kind\": \"line\", \"coordinates\": [550.2601928710938, 56.27170944213867, 550.2592163085938, 56.268707275390625]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 55.958709716796875, 550.2501831054688, 55.945709228515625]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 55.47970962524414, 550.2592163085938, 55.46670913696289]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 55.46670913696289, 550.2291870117188, 55.46670913696289]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 55.46670913696289, 550.22021484375, 55.46670913696289]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 55.4127082824707, 550.2681884765625, 55.40970993041992]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 55.40970993041992, 550.2672119140625, 55.40770721435547]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 55.213706970214844, 550.2841796875, 55.21070861816406]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 55.21070861816406, 550.2822265625, 55.20771026611328]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 55.096710205078125, 550.2592163085938, 55.083709716796875]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 54.72071075439453, 550.2841796875, 54.71870803833008]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 54.71870803833008, 550.2822265625, 54.7157096862793]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 54.62870788574219, 550.2252197265625, 54.61570739746094]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 54.351707458496094, 550.2911987304688, 54.34870910644531]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 54.34870910644531, 550.2902221679688, 54.346710205078125]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 54.08470916748047, 550.2501831054688, 54.07170867919922]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 54.01670837402344, 550.2601928710938, 54.01470947265625]}, {\"kind\": \"line\", \"coordinates\": [550.2601928710938, 54.01470947265625, 550.2592163085938, 54.01171112060547]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 53.859710693359375, 550.2911987304688, 53.85670852661133]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 53.85670852661133, 550.2902221679688, 53.85470962524414]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 53.70170974731445, 550.2501831054688, 53.6887092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 53.22270965576172, 550.2592163085938, 53.20970916748047]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 53.20970916748047, 550.2291870117188, 53.20970916748047]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 53.20970916748047, 550.22021484375, 53.20970916748047]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 53.15570831298828, 550.2681884765625, 53.153709411621094]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 53.153709411621094, 550.2672119140625, 53.15071105957031]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 52.95671081542969, 550.2841796875, 52.95370864868164]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 52.95370864868164, 550.2822265625, 52.95170974731445]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 52.8397102355957, 550.2592163085938, 52.82670974731445]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 52.82670974731445, 550.2291870117188, 52.82670974731445]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 52.82670974731445, 550.2252197265625, 52.82670974731445]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 52.4647102355957, 550.2841796875, 52.461708068847656]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 52.461708068847656, 550.2822265625, 52.45771026611328]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 52.36970901489258, 550.2252197265625, 52.358707427978516]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 52.09470748901367, 550.2911987304688, 52.092708587646484]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 52.092708587646484, 550.2902221679688, 52.088706970214844]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 51.82770919799805, 550.2501831054688, 51.8147087097168]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 51.8147087097168, 550.2272338867188, 51.8147087097168]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 51.76070785522461, 550.2601928710938, 51.75870895385742]}, {\"kind\": \"line\", \"coordinates\": [550.2601928710938, 51.75870895385742, 550.2592163085938, 51.75470733642578]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 51.60270690917969, 550.2911987304688, 51.599708557128906]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 51.599708557128906, 550.2902221679688, 51.596710205078125]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 51.44470977783203, 550.2501831054688, 51.43170928955078]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 51.43170928955078, 550.231201171875, 51.43170928955078]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 50.9657096862793, 550.2592163085938, 50.95370864868164]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 50.89870834350586, 550.2681884765625, 50.89670944213867]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 50.89670944213867, 550.2672119140625, 50.89270782470703]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 50.69970703125, 550.2841796875, 50.695709228515625]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 50.695709228515625, 550.2822265625, 50.692710876464844]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 50.58171081542969, 550.2592163085938, 50.56970977783203]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 50.56871032714844, 550.2252197265625, 50.56871032714844]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 50.20771026611328, 550.2841796875, 50.20370864868164]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 50.20370864868164, 550.2822265625, 50.20170974731445]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 50.11370849609375, 550.2252197265625, 50.1007080078125]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 49.83770751953125, 550.2911987304688, 49.833709716796875]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 49.833709716796875, 550.2902221679688, 49.83171081542969]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 49.56970977783203, 550.2501831054688, 49.55670928955078]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 49.55670928955078, 550.2272338867188, 49.55670928955078]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 49.50370788574219, 550.2601928710938, 49.49971008300781]}, {\"kind\": \"line\", \"coordinates\": [550.2601928710938, 49.49971008300781, 550.2592163085938, 49.49770736694336]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 49.34470748901367, 550.2911987304688, 49.342708587646484]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 49.342708587646484, 550.2902221679688, 49.3397102355957]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 49.186710357666016, 550.2501831054688, 49.173709869384766]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 49.173709869384766, 550.231201171875, 49.173709869384766]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 48.70771026611328, 550.2592163085938, 48.695709228515625]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 48.69470977783203, 550.22021484375, 48.69470977783203]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 48.640708923339844, 550.2681884765625, 48.638710021972656]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 48.638710021972656, 550.2672119140625, 48.63570785522461]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 48.441707611083984, 550.2841796875, 48.4387092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 48.4387092590332, 550.2822265625, 48.436710357666016]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 48.32470703125, 550.2592163085938, 48.311710357666016]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 48.311710357666016, 550.2291870117188, 48.311710357666016]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 48.311710357666016, 550.2252197265625, 48.311710357666016]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 47.94970703125, 550.2841796875, 47.94670867919922]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 47.94670867919922, 550.2822265625, 47.94470977783203]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 47.85670852661133, 550.2252197265625, 47.84470748901367]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 47.579708099365234, 550.2911987304688, 47.57770919799805]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 47.57770919799805, 550.2902221679688, 47.57470703125]}, {\"kind\": \"line\", \"coordinates\": [550.2501831054688, 47.31270980834961, 550.2501831054688, 47.30670928955078]}, {\"kind\": \"line\", \"coordinates\": [552.5341796875, 46.47270965576172, 552.5391845703125, 46.47270965576172]}, {\"kind\": \"line\", \"coordinates\": [553.97021484375, 48.358707427978516, 553.97021484375, 48.359710693359375]}, {\"kind\": \"line\", \"coordinates\": [554.5081787109375, 48.79071044921875, 554.5081787109375, 48.789710998535156]}, {\"kind\": \"line\", \"coordinates\": [554.8472290039062, 48.5277099609375, 554.8472290039062, 48.51271057128906]}, {\"kind\": \"line\", \"coordinates\": [554.8472290039062, 48.51271057128906, 554.8472290039062, 48.49570846557617]}, {\"kind\": \"line\", \"coordinates\": [554.8472290039062, 48.49570846557617, 554.8472290039062, 48.47871017456055]}, {\"kind\": \"line\", \"coordinates\": [554.84619140625, 48.461708068847656, 554.84619140625, 48.44371032714844]}, {\"kind\": \"line\", \"coordinates\": [554.8331909179688, 47.74470901489258, 554.8331909179688, 47.734710693359375]}, {\"kind\": \"line\", \"coordinates\": [555.0092163085938, 47.69470977783203, 555.0092163085938, 47.679710388183594]}, {\"kind\": \"line\", \"coordinates\": [554.8201904296875, 47.27370834350586, 554.8201904296875, 47.27170944213867]}, {\"kind\": \"line\", \"coordinates\": [554.8012084960938, 47.13370895385742, 554.7991943359375, 47.125709533691406]}, {\"kind\": \"line\", \"coordinates\": [555.3671875, 46.87970733642578, 555.3692016601562, 46.88071060180664]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.04771041870117, 555.3541870117188, 47.04970932006836]}, {\"kind\": \"line\", \"coordinates\": [555.3541870117188, 47.04970932006836, 555.355224609375, 47.05170822143555]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 42.57270812988281, 550.2911987304688, 42.570709228515625]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 42.570709228515625, 550.2902221679688, 42.567710876464844]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 43.06570816040039, 550.2911987304688, 43.06270980834961]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 43.06270980834961, 550.2902221679688, 43.05970764160156]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 42.76070785522461, 550.2222290039062, 42.74770736694336]}, {\"kind\": \"line\", \"coordinates\": [550.2362060546875, 41.92271041870117, 550.2291870117188, 41.92271041870117]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 41.92271041870117, 550.22021484375, 41.92271041870117]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 41.070709228515625, 550.2222290039062, 41.057708740234375]}, {\"kind\": \"line\", \"coordinates\": [550.2022094726562, 41.0537109375, 550.2042236328125, 41.04970932006836]}, {\"kind\": \"line\", \"coordinates\": [550.2042236328125, 41.04970932006836, 550.2012329101562, 41.04670715332031]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 40.80870819091797, 550.2911987304688, 40.80570983886719]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 40.80570983886719, 550.2902221679688, 40.8037109375]}, {\"kind\": \"line\", \"coordinates\": [550.2252197265625, 40.502708435058594, 550.2222290039062, 40.49070739746094]}, {\"kind\": \"line\", \"coordinates\": [550.2902221679688, 40.316707611083984, 550.2911987304688, 40.3137092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2911987304688, 40.3137092590332, 550.2902221679688, 40.310707092285156]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 39.99570846557617, 550.2681884765625, 39.993709564208984]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 39.993709564208984, 550.2672119140625, 39.989707946777344]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 39.679710388183594, 550.2592163085938, 39.666709899902344]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 39.666709899902344, 550.2291870117188, 39.666709899902344]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 39.666709899902344, 550.22021484375, 39.666709899902344]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 39.612709045410156, 550.2681884765625, 39.609710693359375]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 39.609710693359375, 550.2672119140625, 39.60670852661133]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 39.29670715332031, 550.2592163085938, 39.28371047973633]}, {\"kind\": \"line\", \"coordinates\": [551.2911987304688, 39.669708251953125, 551.2882080078125, 39.68370819091797]}, {\"kind\": \"line\", \"coordinates\": [551.2601928710938, 39.87371063232422, 551.2601928710938, 39.875709533691406]}, {\"kind\": \"line\", \"coordinates\": [551.0001831054688, 40.441707611083984, 551.0001831054688, 40.45671081542969]}, {\"kind\": \"line\", \"coordinates\": [551.2442016601562, 40.513710021972656, 551.2442016601562, 40.5277099609375]}, {\"kind\": \"line\", \"coordinates\": [551.2261962890625, 41.496707916259766, 551.2252197265625, 41.52070999145508]}, {\"kind\": \"line\", \"coordinates\": [551.2241821289062, 41.54370880126953, 551.2241821289062, 41.567710876464844]}, {\"kind\": \"line\", \"coordinates\": [551.2241821289062, 41.567710876464844, 551.2241821289062, 41.592708587646484]}, {\"kind\": \"line\", \"coordinates\": [551.2241821289062, 41.592708587646484, 551.2241821289062, 41.612709045410156]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 41.935707092285156, 550.2592163085938, 41.923709869384766]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 41.868709564208984, 550.2681884765625, 41.86670684814453]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 41.86670684814453, 550.2672119140625, 41.86370849609375]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 41.55270767211914, 550.2592163085938, 41.54071044921875]}, {\"kind\": \"line\", \"coordinates\": [549.7061767578125, 34.39470672607422, 549.7072143554688, 34.39270782470703]}, {\"kind\": \"line\", \"coordinates\": [549.84619140625, 34.376708984375, 549.84619140625, 34.42670822143555]}, {\"kind\": \"line\", \"coordinates\": [550.0181884765625, 33.15870666503906, 550.043212890625, 33.18370819091797]}, {\"kind\": \"line\", \"coordinates\": [550.2891845703125, 33.08770751953125, 550.3491821289062, 33.08770751953125]}, {\"kind\": \"line\", \"coordinates\": [550.4212036132812, 34.17470932006836, 550.4212036132812, 34.2147102355957]}, {\"kind\": \"line\", \"coordinates\": [550.4321899414062, 35.49871063232422, 550.4741821289062, 35.49871063232422]}, {\"kind\": \"line\", \"coordinates\": [551.4951782226562, 30.586708068847656, 551.4951782226562, 30.631710052490234]}, {\"kind\": \"line\", \"coordinates\": [551.981201171875, 33.0277099609375, 551.981201171875, 33.018707275390625]}, {\"kind\": \"line\", \"coordinates\": [552.2551879882812, 31.759708404541016, 552.2551879882812, 31.732707977294922]}, {\"kind\": \"line\", \"coordinates\": [552.2581787109375, 31.645709991455078, 552.2581787109375, 31.641708374023438]}, {\"kind\": \"line\", \"coordinates\": [552.2601928710938, 31.573707580566406, 552.2601928710938, 31.537708282470703]}, {\"kind\": \"line\", \"coordinates\": [552.5462036132812, 31.397708892822266, 552.5802001953125, 31.397708892822266]}, {\"kind\": \"line\", \"coordinates\": [552.67919921875, 31.35270881652832, 552.6531982421875, 31.34170913696289]}, {\"kind\": \"line\", \"coordinates\": [553.2291870117188, 31.304710388183594, 553.2382202148438, 31.304710388183594]}, {\"kind\": \"line\", \"coordinates\": [553.4111938476562, 32.015708923339844, 553.4072265625, 32.01070785522461]}, {\"kind\": \"line\", \"coordinates\": [554.9951782226562, 33.5387077331543, 554.9971923828125, 33.539710998535156]}, {\"kind\": \"line\", \"coordinates\": [554.9971923828125, 33.539710998535156, 554.9971923828125, 33.5387077331543]}, {\"kind\": \"line\", \"coordinates\": [554.6561889648438, 36.23270797729492, 554.6552124023438, 36.23270797729492]}, {\"kind\": \"line\", \"coordinates\": [554.3901977539062, 36.54670715332031, 554.3892211914062, 36.54670715332031]}, {\"kind\": \"line\", \"coordinates\": [554.4271850585938, 36.169708251953125, 554.3432006835938, 36.23170852661133]}, {\"kind\": \"line\", \"coordinates\": [553.8502197265625, 36.32571029663086, 553.8491821289062, 36.32571029663086]}, {\"kind\": \"line\", \"coordinates\": [553.7341918945312, 36.205711364746094, 553.7501831054688, 36.1897087097168]}, {\"kind\": \"line\", \"coordinates\": [553.5242309570312, 35.28070831298828, 553.4942016601562, 35.24971008300781]}, {\"kind\": \"line\", \"coordinates\": [553.4542236328125, 36.13970947265625, 553.4412231445312, 36.15770721435547]}, {\"kind\": \"line\", \"coordinates\": [553.30322265625, 38.692710876464844, 553.3411865234375, 38.692710876464844]}, {\"kind\": \"line\", \"coordinates\": [553.5731811523438, 38.691707611083984, 553.5991821289062, 38.691707611083984]}, {\"kind\": \"line\", \"coordinates\": [553.8101806640625, 39.20071029663086, 553.8101806640625, 39.19970703125]}, {\"kind\": \"line\", \"coordinates\": [554.7222290039062, 39.876708984375, 554.7232055664062, 39.876708984375]}, {\"kind\": \"line\", \"coordinates\": [554.6411743164062, 39.71970748901367, 554.6411743164062, 39.71870803833008]}, {\"kind\": \"line\", \"coordinates\": [554.6301879882812, 39.52170944213867, 554.6301879882812, 39.496707916259766]}, {\"kind\": \"line\", \"coordinates\": [554.9451904296875, 43.721710205078125, 554.9451904296875, 43.71870803833008]}, {\"kind\": \"line\", \"coordinates\": [554.1661987304688, 46.33171081542969, 554.1741943359375, 46.33171081542969]}, {\"kind\": \"line\", \"coordinates\": [552.5261840820312, 45.820709228515625, 552.5211791992188, 45.820709228515625]}, {\"kind\": \"line\", \"coordinates\": [550.231201171875, 44.62970733642578, 550.231201171875, 44.605709075927734]}, {\"kind\": \"line\", \"coordinates\": [551.5521850585938, 40.734710693359375, 551.5512084960938, 40.691707611083984]}, {\"kind\": \"line\", \"coordinates\": [551.543212890625, 41.243709564208984, 551.543212890625, 41.24470901489258]}, {\"kind\": \"line\", \"coordinates\": [551.543212890625, 41.24470901489258, 551.5421752929688, 41.24470901489258]}, {\"kind\": \"line\", \"coordinates\": [551.5421752929688, 40.45771026611328, 551.5391845703125, 40.36170959472656]}, {\"kind\": \"line\", \"coordinates\": [551.5421752929688, 40.30970764160156, 551.5482177734375, 40.30870819091797]}, {\"kind\": \"line\", \"coordinates\": [551.5482177734375, 40.30870819091797, 551.55322265625, 40.30670928955078]}, {\"kind\": \"line\", \"coordinates\": [551.6322021484375, 40.310707092285156, 551.6351928710938, 40.310707092285156]}, {\"kind\": \"line\", \"coordinates\": [551.5781860351562, 40.463706970214844, 551.5701904296875, 40.458709716796875]}, {\"kind\": \"line\", \"coordinates\": [551.5452270507812, 40.448707580566406, 551.5421752929688, 40.45771026611328]}, {\"kind\": \"line\", \"coordinates\": [552.023193359375, 40.59770965576172, 552.0281982421875, 40.60371017456055]}, {\"kind\": \"line\", \"coordinates\": [551.51318359375, 40.03270721435547, 551.523193359375, 40.04570770263672]}, {\"kind\": \"line\", \"coordinates\": [551.563232421875, 40.27170944213867, 551.5502319335938, 40.27170944213867]}, {\"kind\": \"line\", \"coordinates\": [551.5502319335938, 40.27170944213867, 551.543212890625, 40.272708892822266]}, {\"kind\": \"line\", \"coordinates\": [551.543212890625, 40.272708892822266, 551.5372314453125, 40.27370834350586]}, {\"kind\": \"line\", \"coordinates\": [551.5372314453125, 40.27370834350586, 551.5352172851562, 40.27370834350586]}, {\"kind\": \"line\", \"coordinates\": [551.5352172851562, 40.27370834350586, 551.5341796875, 40.263710021972656]}, {\"kind\": \"line\", \"coordinates\": [551.5161743164062, 40.6637077331543, 551.5202026367188, 40.69371032714844]}, {\"kind\": \"line\", \"coordinates\": [551.2672119140625, 40.63970947265625, 551.2672119140625, 40.63370895385742]}, {\"kind\": \"line\", \"coordinates\": [551.4971923828125, 40.41770935058594, 551.503173828125, 40.48870849609375]}, {\"kind\": \"line\", \"coordinates\": [551.4561767578125, 40.4647102355957, 551.4572143554688, 40.463706970214844]}, {\"kind\": \"line\", \"coordinates\": [551.4572143554688, 40.463706970214844, 551.460205078125, 40.458709716796875]}, {\"kind\": \"line\", \"coordinates\": [550.84521484375, 32.54071044921875, 550.8701782226562, 32.54071044921875]}, {\"kind\": \"line\", \"coordinates\": [551.0872192382812, 32.59471130371094, 551.0272216796875, 32.59471130371094]}, {\"kind\": \"line\", \"coordinates\": [551.1091918945312, 32.73870849609375, 551.1091918945312, 32.772708892822266]}, {\"kind\": \"line\", \"coordinates\": [551.0772094726562, 32.75370788574219, 551.0781860351562, 32.75370788574219]}, {\"kind\": \"line\", \"coordinates\": [550.9472045898438, 32.93470764160156, 550.9472045898438, 32.936710357666016]}, {\"kind\": \"line\", \"coordinates\": [550.8851928710938, 33.789710998535156, 550.7991943359375, 33.789710998535156]}, {\"kind\": \"line\", \"coordinates\": [550.6871948242188, 32.89170837402344, 550.7291870117188, 32.89170837402344]}, {\"kind\": \"line\", \"coordinates\": [550.533203125, 33.875709533691406, 550.5402221679688, 33.875709533691406]}, {\"kind\": \"line\", \"coordinates\": [550.5762329101562, 38.36970901489258, 550.5762329101562, 38.368709564208984]}, {\"kind\": \"line\", \"coordinates\": [551.2772216796875, 33.24470901489258, 551.2772216796875, 33.234710693359375]}, {\"kind\": \"line\", \"coordinates\": [552.938232421875, 31.32170867919922, 552.9652099609375, 31.32170867919922]}, {\"kind\": \"line\", \"coordinates\": [553.2702026367188, 32.48870849609375, 553.2692260742188, 32.48870849609375]}, {\"kind\": \"line\", \"coordinates\": [553.2982177734375, 36.291709899902344, 553.3121948242188, 36.23571014404297]}, {\"kind\": \"line\", \"coordinates\": [553.01318359375, 31.32170867919922, 553.0471801757812, 31.32170867919922]}, {\"kind\": \"line\", \"coordinates\": [553.0391845703125, 32.07170867919922, 553.0391845703125, 32.066707611083984]}, {\"kind\": \"line\", \"coordinates\": [553.3582153320312, 42.685707092285156, 553.3582153320312, 42.691707611083984]}, {\"kind\": \"line\", \"coordinates\": [551.6351928710938, 45.967708587646484, 551.6351928710938, 45.984710693359375]}, {\"kind\": \"line\", \"coordinates\": [552.1741943359375, 41.7877082824707, 552.1821899414062, 41.7877082824707]}, {\"kind\": \"line\", \"coordinates\": [552.4111938476562, 41.91870880126953, 552.4111938476562, 41.923709869384766]}, {\"kind\": \"line\", \"coordinates\": [552.1141967773438, 41.90871047973633, 552.1141967773438, 41.90970993041992]}, {\"kind\": \"line\", \"coordinates\": [552.4971923828125, 41.78371047973633, 552.5291748046875, 41.78371047973633]}, {\"kind\": \"line\", \"coordinates\": [552.13623046875, 40.1637077331543, 552.1641845703125, 40.13570785522461]}, {\"kind\": \"line\", \"coordinates\": [552.1641845703125, 40.13570785522461, 552.1641845703125, 40.13671112060547]}, {\"kind\": \"line\", \"coordinates\": [552.3231811523438, 40.846710205078125, 552.3231811523438, 40.84770965576172]}, {\"kind\": \"line\", \"coordinates\": [553.0142211914062, 42.57270812988281, 553.05517578125, 42.583709716796875]}, {\"kind\": \"line\", \"coordinates\": [553.0571899414062, 42.679710388183594, 553.0571899414062, 42.691707611083984]}, {\"kind\": \"line\", \"coordinates\": [553.0391845703125, 42.467708587646484, 552.990234375, 42.467708587646484]}, {\"kind\": \"line\", \"coordinates\": [552.9221801757812, 43.458709716796875, 552.9221801757812, 43.4917106628418]}, {\"kind\": \"line\", \"coordinates\": [552.877197265625, 44.52470779418945, 552.8692016601562, 44.52470779418945]}, {\"kind\": \"line\", \"coordinates\": [554.01318359375, 39.87471008300781, 554.01318359375, 39.871707916259766]}, {\"kind\": \"line\", \"coordinates\": [554.2341918945312, 42.23270797729492, 554.232177734375, 42.23270797729492]}, {\"kind\": \"line\", \"coordinates\": [554.0172119140625, 41.458709716796875, 554.0172119140625, 41.45970916748047]}, {\"kind\": \"line\", \"coordinates\": [554.606201171875, 42.923709869384766, 554.606201171875, 42.90970993041992]}, {\"kind\": \"line\", \"coordinates\": [554.72119140625, 40.001708984375, 554.72119140625, 39.976707458496094]}, {\"kind\": \"line\", \"coordinates\": [554.8482055664062, 43.751708984375, 554.8582153320312, 43.7617073059082]}, {\"kind\": \"line\", \"coordinates\": [555.0592041015625, 44.384708404541016, 555.033203125, 44.384708404541016]}, {\"kind\": \"line\", \"coordinates\": [554.5831909179688, 39.798709869384766, 554.5831909179688, 39.72270965576172]}, {\"kind\": \"line\", \"coordinates\": [553.6022338867188, 39.33070755004883, 553.6022338867188, 39.33171081542969]}, {\"kind\": \"line\", \"coordinates\": [552.4652099609375, 32.86170959472656, 552.4741821289062, 32.86170959472656]}, {\"kind\": \"line\", \"coordinates\": [550.4141845703125, 38.77070999145508, 550.4111938476562, 38.77070999145508]}, {\"kind\": \"line\", \"coordinates\": [550.1022338867188, 34.28270721435547, 550.1331787109375, 34.28270721435547]}, {\"kind\": \"line\", \"coordinates\": [551.2001953125, 39.35670852661133, 551.1981811523438, 39.35670852661133]}, {\"kind\": \"line\", \"coordinates\": [551.4852294921875, 40.268707275390625, 551.4882202148438, 40.30070877075195]}, {\"kind\": \"line\", \"coordinates\": [551.4932250976562, 40.36370849609375, 551.4951782226562, 40.375709533691406]}, {\"kind\": \"line\", \"coordinates\": [551.4912109375, 40.376708984375, 551.4862060546875, 40.381710052490234]}, {\"kind\": \"line\", \"coordinates\": [551.4342041015625, 40.4387092590332, 551.43017578125, 40.44371032714844]}, {\"kind\": \"line\", \"coordinates\": [551.43017578125, 40.44371032714844, 551.4262084960938, 40.448707580566406]}, {\"kind\": \"line\", \"coordinates\": [551.26220703125, 40.52970886230469, 551.26220703125, 40.506710052490234]}, {\"kind\": \"line\", \"coordinates\": [551.2362060546875, 41.99971008300781, 551.2362060546875, 42.002708435058594]}, {\"kind\": \"line\", \"coordinates\": [551.2282104492188, 41.40570831298828, 551.2282104492188, 41.4137077331543]}, {\"kind\": \"line\", \"coordinates\": [551.2241821289062, 41.40570831298828, 551.2282104492188, 41.40570831298828]}, {\"kind\": \"line\", \"coordinates\": [551.253173828125, 41.74570846557617, 551.253173828125, 41.746707916259766]}, {\"kind\": \"line\", \"coordinates\": [551.253173828125, 41.746707916259766, 551.252197265625, 41.746707916259766]}, {\"kind\": \"line\", \"coordinates\": [551.230224609375, 41.599708557128906, 551.230224609375, 41.592708587646484]}, {\"kind\": \"line\", \"coordinates\": [551.230224609375, 41.592708587646484, 551.231201171875, 41.56871032714844]}, {\"kind\": \"line\", \"coordinates\": [551.231201171875, 41.56871032714844, 551.232177734375, 41.54370880126953]}, {\"kind\": \"line\", \"coordinates\": [551.232177734375, 41.54370880126953, 551.232177734375, 41.52070999145508]}, {\"kind\": \"line\", \"coordinates\": [551.232177734375, 41.52070999145508, 551.2341918945312, 41.47270965576172]}, {\"kind\": \"line\", \"coordinates\": [551.2341918945312, 41.47270965576172, 551.2352294921875, 41.46670913696289]}, {\"kind\": \"line\", \"coordinates\": [551.2362060546875, 41.45570755004883, 551.2362060546875, 41.44970703125]}, {\"kind\": \"line\", \"coordinates\": [551.2362060546875, 41.44970703125, 551.2382202148438, 41.42470932006836]}, {\"kind\": \"line\", \"coordinates\": [551.2581787109375, 41.35770797729492, 551.2581787109375, 41.35670852661133]}, {\"kind\": \"line\", \"coordinates\": [550.283203125, 43.92770767211914, 550.2841796875, 43.923709869384766]}, {\"kind\": \"line\", \"coordinates\": [550.2841796875, 43.923709869384766, 550.2822265625, 43.92170715332031]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 44.19470977783203, 550.2592163085938, 44.18170928955078]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 44.126708984375, 550.2681884765625, 44.12471008300781]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 44.12471008300781, 550.2672119140625, 44.12070846557617]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 46.8507080078125, 550.2291870117188, 46.83570861816406]}, {\"kind\": \"line\", \"coordinates\": [550.231201171875, 46.916709899902344, 550.231201171875, 46.9027099609375]}, {\"kind\": \"line\", \"coordinates\": [550.2581787109375, 46.45170974731445, 550.2592163085938, 46.4387092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2592163085938, 46.4387092590332, 550.2291870117188, 46.4387092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2291870117188, 46.4387092590332, 550.22021484375, 46.4387092590332]}, {\"kind\": \"line\", \"coordinates\": [550.2651977539062, 46.384708404541016, 550.2681884765625, 46.381710052490234]}, {\"kind\": \"line\", \"coordinates\": [550.2681884765625, 46.381710052490234, 550.2672119140625, 46.37870788574219]}, {\"kind\": \"line\", \"coordinates\": [554.6232299804688, 47.5537109375, 554.6221923828125, 47.561710357666016]}, {\"kind\": \"line\", \"coordinates\": [554.6212158203125, 47.560707092285156, 554.6171875, 47.560707092285156]}, {\"kind\": \"line\", \"coordinates\": [554.6171875, 47.560707092285156, 554.6112060546875, 47.560707092285156]}, {\"kind\": \"line\", \"coordinates\": [554.6322021484375, 47.39570999145508, 554.63818359375, 47.3867073059082]}, {\"kind\": \"line\", \"coordinates\": [554.2692260742188, 47.252708435058594, 554.272216796875, 47.252708435058594]}, {\"kind\": \"line\", \"coordinates\": [554.82421875, 47.936710357666016, 554.8222045898438, 47.936710357666016]}, {\"kind\": \"line\", \"coordinates\": [554.6461791992188, 47.71670913696289, 554.6502075195312, 47.66571044921875]}, {\"kind\": \"line\", \"coordinates\": [554.6762084960938, 47.69371032714844, 554.67822265625, 47.69770812988281]}, {\"kind\": \"line\", \"coordinates\": [554.67822265625, 47.69770812988281, 554.67919921875, 47.69770812988281]}, {\"kind\": \"line\", \"coordinates\": [554.6301879882812, 47.90570831298828, 554.6351928710938, 47.842708587646484]}, {\"kind\": \"line\", \"coordinates\": [554.607177734375, 48.20370864868164, 554.6112060546875, 48.151710510253906]}, {\"kind\": \"line\", \"coordinates\": [554.6132202148438, 48.131710052490234, 554.6182250976562, 48.06270980834961]}, {\"kind\": \"line\", \"coordinates\": [554.6212158203125, 48.060707092285156, 554.6192016601562, 48.057708740234375]}, {\"kind\": \"line\", \"coordinates\": [554.6192016601562, 48.057708740234375, 554.628173828125, 47.9397087097168]}, {\"kind\": \"line\", \"coordinates\": [554.7492065429688, 48.04270935058594, 554.7492065429688, 48.05970764160156]}, {\"kind\": \"line\", \"coordinates\": [554.6171875, 48.2617073059082, 554.6171875, 48.26070785522461]}, {\"kind\": \"line\", \"coordinates\": [554.6182250976562, 48.2617073059082, 554.6171875, 48.2617073059082]}, {\"kind\": \"line\", \"coordinates\": [554.2241821289062, 47.57670974731445, 554.2241821289062, 47.57571029663086]}, {\"kind\": \"line\", \"coordinates\": [554.2902221679688, 48.083709716796875, 554.2902221679688, 48.08171081542969]}, {\"kind\": \"line\", \"coordinates\": [554.34619140625, 48.204708099365234, 554.3441772460938, 48.20970916748047]}, {\"kind\": \"line\", \"coordinates\": [554.355224609375, 48.213706970214844, 554.355224609375, 48.21270751953125]}, {\"kind\": \"line\", \"coordinates\": [554.5902099609375, 47.881710052490234, 554.5941772460938, 47.877708435058594]}, {\"kind\": \"line\", \"coordinates\": [554.6112060546875, 47.862709045410156, 554.6091918945312, 47.94371032714844]}, {\"kind\": \"line\", \"coordinates\": [554.6002197265625, 48.044708251953125, 554.59619140625, 48.04771041870117]}, {\"kind\": \"line\", \"coordinates\": [554.59619140625, 48.04771041870117, 554.5902099609375, 48.054710388183594]}, {\"kind\": \"line\", \"coordinates\": [554.5252075195312, 48.05870819091797, 554.5252075195312, 48.048709869384766]}, {\"kind\": \"line\", \"coordinates\": [554.606201171875, 48.01670837402344, 554.605224609375, 48.04370880126953]}, {\"kind\": \"line\", \"coordinates\": [554.605224609375, 48.04370880126953, 554.6022338867188, 48.041709899902344]}, {\"kind\": \"line\", \"coordinates\": [554.6002197265625, 48.1787109375, 554.5991821289062, 48.2147102355957]}, {\"kind\": \"line\", \"coordinates\": [554.6041870117188, 48.07670974731445, 554.6022338867188, 48.11570739746094]}, {\"kind\": \"line\", \"coordinates\": [554.6171875, 47.7147102355957, 554.6171875, 47.71670913696289]}, {\"kind\": \"line\", \"coordinates\": [554.5662231445312, 47.583709716796875, 554.6002197265625, 47.583709716796875]}, {\"kind\": \"line\", \"coordinates\": [554.6091918945312, 47.58470916748047, 554.6132202148438, 47.58570861816406]}, {\"kind\": \"line\", \"coordinates\": [554.6132202148438, 47.58570861816406, 554.6182250976562, 47.58570861816406]}, {\"kind\": \"line\", \"coordinates\": [554.6201782226562, 47.62471008300781, 554.6182250976562, 47.69371032714844]}, {\"kind\": \"line\", \"coordinates\": [554.6182250976562, 47.69371032714844, 554.615234375, 47.68770980834961]}, {\"kind\": \"line\", \"coordinates\": [554.5972290039062, 47.69470977783203, 554.5922241210938, 47.69770812988281]}, {\"kind\": \"line\", \"coordinates\": [554.2672119140625, 47.79970932006836, 554.2692260742188, 47.794708251953125]}, {\"kind\": \"line\", \"coordinates\": [553.9652099609375, 48.079708099365234, 553.9652099609375, 48.07670974731445]}, {\"kind\": \"line\", \"coordinates\": [553.8712158203125, 48.01271057128906, 553.8712158203125, 48.015708923339844]}, {\"kind\": \"line\", \"coordinates\": [554.1242065429688, 48.16770935058594, 554.1201782226562, 48.16770935058594]}, {\"kind\": \"line\", \"coordinates\": [554.0621948242188, 48.336708068847656, 554.0692138671875, 48.329708099365234]}, {\"kind\": \"line\", \"coordinates\": [554.3472290039062, 48.34170913696289, 554.3482055664062, 48.34170913696289]}, {\"kind\": \"line\", \"coordinates\": [554.8372192382812, 48.39170837402344, 554.8381958007812, 48.40970993041992]}, {\"kind\": \"line\", \"coordinates\": [554.8381958007812, 48.40970993041992, 554.8381958007812, 48.4137077331543]}, {\"kind\": \"line\", \"coordinates\": [554.8392333984375, 48.42271041870117, 554.8392333984375, 48.42670822143555]}, {\"kind\": \"line\", \"coordinates\": [554.8392333984375, 48.42670822143555, 554.8402099609375, 48.461708068847656]}, {\"kind\": \"line\", \"coordinates\": [554.8411865234375, 48.47871017456055, 554.8411865234375, 48.49570846557617]}, {\"kind\": \"line\", \"coordinates\": [554.8411865234375, 48.49570846557617, 554.8432006835938, 48.51271057128906]}, {\"kind\": \"line\", \"coordinates\": [554.8432006835938, 48.51271057128906, 554.8432006835938, 48.518707275390625]}, {\"kind\": \"line\", \"coordinates\": [554.8472290039062, 48.37870788574219, 554.8441772460938, 48.384708404541016]}, {\"kind\": \"line\", \"coordinates\": [554.8441772460938, 48.384708404541016, 554.8441772460938, 48.37870788574219]}, {\"kind\": \"line\", \"coordinates\": [554.8441772460938, 48.37870788574219, 554.8472290039062, 48.37870788574219]}, {\"kind\": \"line\", \"coordinates\": [554.8201904296875, 47.58871078491211, 554.8201904296875, 47.62070846557617]}, {\"kind\": \"line\", \"coordinates\": [554.8162231445312, 47.820709228515625, 554.8162231445312, 47.82470703125]}, {\"kind\": \"line\", \"coordinates\": [554.794189453125, 47.95071029663086, 554.794189453125, 47.948707580566406]}, {\"kind\": \"line\", \"coordinates\": [554.7752075195312, 47.86570739746094, 554.7752075195312, 47.86170959472656]}, {\"kind\": \"line\", \"coordinates\": [554.7022094726562, 47.68770980834961, 554.6981811523438, 47.682708740234375]}, {\"kind\": \"line\", \"coordinates\": [554.6981811523438, 47.682708740234375, 554.6951904296875, 47.679710388183594]}, {\"kind\": \"line\", \"coordinates\": [554.658203125, 47.638710021972656, 554.6541748046875, 47.63570785522461]}, {\"kind\": \"line\", \"coordinates\": [554.6522216796875, 47.634708404541016, 554.6522216796875, 47.626708984375]}, {\"kind\": \"line\", \"coordinates\": [554.6561889648438, 47.579708099365234, 554.658203125, 47.55670928955078]}, {\"kind\": \"line\", \"coordinates\": [554.8071899414062, 47.362709045410156, 554.8071899414062, 47.37371063232422]}, {\"kind\": \"line\", \"coordinates\": [547.783203125, 40.246707916259766, 547.7822265625, 40.256710052490234]}, {\"kind\": \"line\", \"coordinates\": [547.7822265625, 40.256710052490234, 547.7811889648438, 40.256710052490234]}, {\"kind\": \"line\", \"coordinates\": [547.7811889648438, 40.256710052490234, 547.7752075195312, 40.25470733642578]}, {\"kind\": \"line\", \"coordinates\": [547.7752075195312, 40.25470733642578, 547.7681884765625, 40.25470733642578]}, {\"kind\": \"line\", \"coordinates\": [547.7952270507812, 40.0277099609375, 547.80517578125, 40.015708923339844]}, {\"kind\": \"line\", \"coordinates\": [548.0571899414062, 40.294708251953125, 548.0571899414062, 40.338706970214844]}, {\"kind\": \"line\", \"coordinates\": [548.05419921875, 40.48870849609375, 548.05419921875, 40.51171112060547]}, {\"kind\": \"line\", \"coordinates\": [548.0502319335938, 40.61570739746094, 548.0502319335938, 40.621707916259766]}, {\"kind\": \"line\", \"coordinates\": [548.0391845703125, 40.78470993041992, 548.0391845703125, 40.785709381103516]}, {\"kind\": \"line\", \"coordinates\": [547.8911743164062, 40.43070983886719, 547.88818359375, 40.42570877075195]}, {\"kind\": \"line\", \"coordinates\": [547.88818359375, 40.42570877075195, 547.8851928710938, 40.42070770263672]}, {\"kind\": \"line\", \"coordinates\": [547.8322143554688, 40.36370849609375, 547.8262329101562, 40.359710693359375]}, {\"kind\": \"line\", \"coordinates\": [547.8231811523438, 40.35770797729492, 547.82421875, 40.346710205078125]}, {\"kind\": \"line\", \"coordinates\": [547.8281860351562, 40.28270721435547, 547.8331909179688, 40.251708984375]}, {\"kind\": \"line\", \"coordinates\": [548.0421752929688, 41.06871032714844, 548.044189453125, 41.06871032714844]}, {\"kind\": \"line\", \"coordinates\": [548.044189453125, 41.06871032714844, 548.0452270507812, 41.07270812988281]}, {\"kind\": \"line\", \"coordinates\": [548.0592041015625, 41.3397102355957, 548.0592041015625, 41.3407096862793]}, {\"kind\": \"line\", \"coordinates\": [548.0792236328125, 41.40770721435547, 548.0802001953125, 41.43070983886719]}, {\"kind\": \"line\", \"coordinates\": [548.0802001953125, 41.43070983886719, 548.0811767578125, 41.43770980834961]}, {\"kind\": \"line\", \"coordinates\": [548.0822143554688, 41.44970703125, 548.0822143554688, 41.454708099365234]}, {\"kind\": \"line\", \"coordinates\": [548.0822143554688, 41.454708099365234, 548.085205078125, 41.502708435058594]}, {\"kind\": \"line\", \"coordinates\": [548.086181640625, 41.526710510253906, 548.0872192382812, 41.55070877075195]}, {\"kind\": \"line\", \"coordinates\": [548.0872192382812, 41.55070877075195, 548.0872192382812, 41.57470703125]}, {\"kind\": \"line\", \"coordinates\": [548.0872192382812, 41.57470703125, 548.0872192382812, 41.58171081542969]}, {\"kind\": \"line\", \"coordinates\": [548.0892333984375, 41.39670944213867, 548.0892333984375, 41.388710021972656]}, {\"kind\": \"line\", \"coordinates\": [548.0892333984375, 41.388710021972656, 548.0932006835938, 41.388710021972656]}, {\"kind\": \"line\", \"coordinates\": [547.8532104492188, 41.80670928955078, 547.8502197265625, 41.80670928955078]}, {\"kind\": \"line\", \"coordinates\": [547.18017578125, 41.33770751953125, 547.1741943359375, 41.33070755004883]}, {\"kind\": \"line\", \"coordinates\": [547.231201171875, 40.2777099609375, 547.230224609375, 40.276710510253906]}, {\"kind\": \"line\", \"coordinates\": [547.4002075195312, 41.147708892822266, 547.398193359375, 41.15470886230469]}, {\"kind\": \"line\", \"coordinates\": [547.4122314453125, 41.17170715332031, 547.4061889648438, 41.17170715332031]}, {\"kind\": \"line\", \"coordinates\": [547.4111938476562, 41.160709381103516, 547.4122314453125, 41.15871047973633]}, {\"kind\": \"line\", \"coordinates\": [547.7752075195312, 40.467708587646484, 547.7752075195312, 40.471710205078125]}, {\"kind\": \"line\", \"coordinates\": [547.7672119140625, 40.67470932006836, 547.76318359375, 40.785709381103516]}, {\"kind\": \"line\", \"coordinates\": [547.751220703125, 40.92570877075195, 547.7471923828125, 40.93070983886719]}, {\"kind\": \"line\", \"coordinates\": [547.7382202148438, 40.9397087097168, 547.732177734375, 40.94670867919922]}, {\"kind\": \"line\", \"coordinates\": [547.7601928710938, 40.88771057128906, 547.7581787109375, 40.923709869384766]}, {\"kind\": \"line\", \"coordinates\": [547.7581787109375, 40.923709869384766, 547.7551879882812, 40.92170715332031]}, {\"kind\": \"line\", \"coordinates\": [547.752197265625, 41.11071014404297, 547.7501831054688, 41.16170883178711]}, {\"kind\": \"line\", \"coordinates\": [547.7562255859375, 40.971710205078125, 547.7551879882812, 41.02470779418945]}, {\"kind\": \"line\", \"coordinates\": [547.76123046875, 41.14570999145508, 547.7661743164062, 41.07470703125]}, {\"kind\": \"line\", \"coordinates\": [547.7681884765625, 41.04670715332031, 547.7772216796875, 40.95170974731445]}, {\"kind\": \"line\", \"coordinates\": [547.7802124023438, 40.94770812988281, 547.7772216796875, 40.94470977783203]}, {\"kind\": \"line\", \"coordinates\": [547.7772216796875, 40.94470977783203, 547.7902221679688, 40.77970886230469]}, {\"kind\": \"line\", \"coordinates\": [547.814208984375, 40.471710205078125, 547.8201904296875, 40.40071105957031]}, {\"kind\": \"line\", \"coordinates\": [547.856201171875, 40.44070816040039, 547.8612060546875, 40.44470977783203]}, {\"kind\": \"line\", \"coordinates\": [547.8612060546875, 40.44470977783203, 547.8612060546875, 40.445709228515625]}, {\"kind\": \"line\", \"coordinates\": [547.794189453125, 40.734710693359375, 547.8002319335938, 40.644710540771484]}, {\"kind\": \"line\", \"coordinates\": [547.6821899414062, 40.29370880126953, 547.6851806640625, 40.29370880126953]}, {\"kind\": \"line\", \"coordinates\": [547.7642211914062, 40.289710998535156, 547.7692260742188, 40.29071044921875]}, {\"kind\": \"line\", \"coordinates\": [547.7692260742188, 40.29071044921875, 547.7752075195312, 40.29071044921875]}, {\"kind\": \"line\", \"coordinates\": [547.7791748046875, 40.34470748901367, 547.7752075195312, 40.44070816040039]}, {\"kind\": \"line\", \"coordinates\": [547.7752075195312, 40.44070816040039, 547.773193359375, 40.43070983886719]}, {\"kind\": \"line\", \"coordinates\": [547.7471923828125, 40.441707611083984, 547.7391967773438, 40.445709228515625]}, {\"kind\": \"line\", \"coordinates\": [547.2902221679688, 40.58570861816406, 547.293212890625, 40.579708099365234]}, {\"kind\": \"line\", \"coordinates\": [547.0991821289062, 40.640708923339844, 547.0991821289062, 40.63970947265625]}, {\"kind\": \"line\", \"coordinates\": [547.0922241210938, 41.09571075439453, 547.0881958007812, 41.09571075439453]}, {\"kind\": \"line\", \"coordinates\": [546.8732299804688, 40.97370910644531, 546.8732299804688, 40.971710205078125]}, {\"kind\": \"line\", \"coordinates\": [545.0261840820312, 38.70270919799805, 545.2022094726562, 38.70270919799805]}, {\"kind\": \"line\", \"coordinates\": [543.878173828125, 33.596710205078125, 543.877197265625, 33.59770965576172]}, {\"kind\": \"line\", \"coordinates\": [544.294189453125, 34.01070785522461, 544.3171997070312, 34.01070785522461]}, {\"kind\": \"line\", \"coordinates\": [545.7382202148438, 33.16571044921875, 545.7382202148438, 33.169708251953125]}, {\"kind\": \"line\", \"coordinates\": [543.6502075195312, 37.989707946777344, 543.6192016601562, 37.989707946777344]}, {\"kind\": \"line\", \"coordinates\": [544.6622314453125, 34.22770690917969, 544.6622314453125, 34.26271057128906]}, {\"kind\": \"line\", \"coordinates\": [543.6212158203125, 36.9647102355957, 543.6192016601562, 36.9657096862793]}, {\"kind\": \"line\", \"coordinates\": [545.5822143554688, 33.17770767211914, 545.5142211914062, 33.17770767211914]}, {\"kind\": \"line\", \"coordinates\": [545.4212036132812, 34.54370880126953, 545.4212036132812, 34.58770751953125]}, {\"kind\": \"line\", \"coordinates\": [546.0462036132812, 33.36970901489258, 546.0462036132812, 33.368709564208984]}, {\"kind\": \"line\", \"coordinates\": [547.230224609375, 32.85470962524414, 547.2282104492188, 32.85470962524414]}, {\"kind\": \"line\", \"coordinates\": [547.2282104492188, 32.85470962524414, 547.2282104492188, 32.85270690917969]}, {\"kind\": \"line\", \"coordinates\": [547.6671752929688, 31.7827091217041, 547.658203125, 31.771709442138672]}, {\"kind\": \"line\", \"coordinates\": [548.1401977539062, 35.18170928955078, 548.13818359375, 35.18370819091797]}, {\"kind\": \"line\", \"coordinates\": [548.3262329101562, 34.96971130371094, 548.3262329101562, 34.97071075439453]}, {\"kind\": \"line\", \"coordinates\": [548.5202026367188, 32.838706970214844, 548.5181884765625, 32.83770751953125]}, {\"kind\": \"line\", \"coordinates\": [548.4212036132812, 31.522708892822266, 548.4212036132812, 31.496707916259766]}, {\"kind\": \"line\", \"coordinates\": [548.0802001953125, 37.03070831298828, 548.0802001953125, 36.96270751953125]}, {\"kind\": \"line\", \"coordinates\": [548.3101806640625, 36.95170974731445, 548.3112182617188, 36.95170974731445]}, {\"kind\": \"line\", \"coordinates\": [548.3112182617188, 36.95170974731445, 548.3112182617188, 36.95370864868164]}, {\"kind\": \"line\", \"coordinates\": [555.6561889648438, 37.85770797729492, 555.6561889648438, 37.851707458496094]}, {\"kind\": \"line\", \"coordinates\": [555.6552124023438, 37.8397102355957, 555.6552124023438, 37.82770919799805]}, {\"kind\": \"line\", \"coordinates\": [555.6401977539062, 37.8397102355957, 555.6422119140625, 37.84170913696289]}, {\"kind\": \"line\", \"coordinates\": [555.7182006835938, 37.92470932006836, 555.6771850585938, 37.92470932006836]}, {\"kind\": \"line\", \"coordinates\": [555.7811889648438, 37.987709045410156, 555.7811889648438, 37.98571014404297]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 37.50470733642578, 556.3491821289062, 37.50470733642578]}, {\"kind\": \"line\", \"coordinates\": [556.4542236328125, 38.26770782470703, 556.3831787109375, 38.26770782470703]}, {\"kind\": \"line\", \"coordinates\": [556.7261962890625, 37.71070861816406, 556.6851806640625, 37.71070861816406]}, {\"kind\": \"line\", \"coordinates\": [557.9072265625, 40.401710510253906, 557.8511962890625, 40.56270980834961]}, {\"kind\": \"line\", \"coordinates\": [557.8511962890625, 40.56270980834961, 557.8582153320312, 40.349708557128906]}, {\"kind\": \"line\", \"coordinates\": [557.8582153320312, 40.349708557128906, 557.8121948242188, 40.544708251953125]}, {\"kind\": \"line\", \"coordinates\": [557.8121948242188, 40.544708251953125, 557.8002319335938, 40.32770919799805]}, {\"kind\": \"line\", \"coordinates\": [555.8792114257812, 39.11670684814453, 555.8792114257812, 39.118709564208984]}, {\"kind\": \"line\", \"coordinates\": [556.6591796875, 38.45270919799805, 556.6611938476562, 38.45270919799805]}, {\"kind\": \"line\", \"coordinates\": [556.9312133789062, 37.88370895385742, 556.9321899414062, 37.88370895385742]}, {\"kind\": \"line\", \"coordinates\": [557.1002197265625, 38.211708068847656, 557.158203125, 38.04771041870117]}, {\"kind\": \"line\", \"coordinates\": [553.67919921875, 31.967708587646484, 553.6812133789062, 31.968708038330078]}, {\"kind\": \"line\", \"coordinates\": [552.2902221679688, 30.331708908081055, 552.2122192382812, 30.55270767211914]}, {\"kind\": \"line\", \"coordinates\": [552.2122192382812, 30.55270767211914, 552.2222290039062, 30.258708953857422]}, {\"kind\": \"line\", \"coordinates\": [552.2222290039062, 30.258708953857422, 552.1602172851562, 30.529708862304688]}, {\"kind\": \"line\", \"coordinates\": [552.1602172851562, 30.529708862304688, 552.1431884765625, 30.22970962524414]}, {\"kind\": \"line\", \"coordinates\": [548.4041748046875, 30.97770881652832, 548.4041748046875, 30.963708877563477]}, {\"kind\": \"line\", \"coordinates\": [548.5202026367188, 28.8457088470459, 548.4741821289062, 29.06570816040039]}, {\"kind\": \"line\", \"coordinates\": [547.9252319335938, 29.83270835876465, 547.9252319335938, 29.79370880126953]}, {\"kind\": \"line\", \"coordinates\": [547.7572021484375, 29.699708938598633, 547.7572021484375, 29.700708389282227]}, {\"kind\": \"line\", \"coordinates\": [547.7442016601562, 29.81270980834961, 547.7432250976562, 29.811708450317383]}, {\"kind\": \"line\", \"coordinates\": [547.5072021484375, 29.667709350585938, 547.5072021484375, 29.66870880126953]}, {\"kind\": \"line\", \"coordinates\": [547.2492065429688, 32.763710021972656, 547.2492065429688, 32.76271057128906]}, {\"kind\": \"line\", \"coordinates\": [547.2492065429688, 32.76271057128906, 547.2482299804688, 32.763710021972656]}, {\"kind\": \"line\", \"coordinates\": [544.7161865234375, 32.422706604003906, 544.7161865234375, 32.429710388183594]}, {\"kind\": \"line\", \"coordinates\": [542.6412353515625, 35.04670715332031, 542.6401977539062, 35.047706604003906]}, {\"kind\": \"line\", \"coordinates\": [547.4111938476562, 41.881710052490234, 547.4122314453125, 41.881710052490234]}, {\"kind\": \"line\", \"coordinates\": [547.4122314453125, 41.881710052490234, 547.4342041015625, 41.881710052490234]}, {\"kind\": \"line\", \"coordinates\": [547.626220703125, 41.95771026611328, 547.6242065429688, 41.958709716796875]}, {\"kind\": \"line\", \"coordinates\": [547.6242065429688, 41.958709716796875, 547.6242065429688, 41.95771026611328]}, {\"kind\": \"line\", \"coordinates\": [548.0932006835938, 41.59571075439453, 548.0932006835938, 41.57470703125]}, {\"kind\": \"line\", \"coordinates\": [548.0932006835938, 41.57470703125, 548.0932006835938, 41.55070877075195]}, {\"kind\": \"line\", \"coordinates\": [548.0932006835938, 41.55070877075195, 548.0932006835938, 41.526710510253906]}, {\"kind\": \"line\", \"coordinates\": [548.0932006835938, 41.526710510253906, 548.0932006835938, 41.502708435058594]}, {\"kind\": \"line\", \"coordinates\": [548.0932006835938, 41.502708435058594, 548.0922241210938, 41.47970962524414]}, {\"kind\": \"line\", \"coordinates\": [548.17919921875, 40.73870849609375, 548.17919921875, 40.74570846557617]}, {\"kind\": \"line\", \"coordinates\": [548.07421875, 40.51070785522461, 548.07421875, 40.49570846557617]}, {\"kind\": \"line\", \"coordinates\": [548.0571899414062, 39.858707427978516, 548.0571899414062, 39.855709075927734]}, {\"kind\": \"line\", \"coordinates\": [548.0291748046875, 39.66571044921875, 548.0272216796875, 39.651710510253906]}, {\"kind\": \"line\", \"coordinates\": [548.813232421875, 39.3137092590332, 548.8171997070312, 39.3137092590332]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 39.54570770263672, 548.7952270507812, 39.548709869384766]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 39.548709869384766, 548.7971801757812, 39.55170822143555]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 39.963706970214844, 548.7952270507812, 39.96670913696289]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 39.96670913696289, 548.7971801757812, 39.96970748901367]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 40.211708068847656, 548.7952270507812, 40.213706970214844]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 40.213706970214844, 548.7971801757812, 40.21670913696289]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 40.608707427978516, 548.7952270507812, 40.61170959472656]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 40.61170959472656, 548.7971801757812, 40.61370849609375]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 41.006710052490234, 548.7952270507812, 41.009708404541016]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 41.009708404541016, 548.7971801757812, 41.01271057128906]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 41.40470886230469, 548.7952270507812, 41.40871047973633]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 41.40871047973633, 548.7971801757812, 41.410709381103516]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 41.80270767211914, 548.7952270507812, 41.80670928955078]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 41.80670928955078, 548.7971801757812, 41.80870819091797]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 42.21970748901367, 548.7952270507812, 42.224708557128906]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 42.224708557128906, 548.7971801757812, 42.226707458496094]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 42.467708587646484, 548.7952270507812, 42.471710205078125]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 42.471710205078125, 548.7971801757812, 42.47370910644531]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 42.86570739746094, 548.7952270507812, 42.868709564208984]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 42.868709564208984, 548.7971801757812, 42.87270736694336]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 43.26470947265625, 548.7952270507812, 43.26770782470703]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 43.26770782470703, 548.7971801757812, 43.269710540771484]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 43.329708099365234, 548.7861938476562, 43.33271026611328]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 43.33271026611328, 548.7891845703125, 43.33570861816406]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 43.6627082824707, 548.7952270507812, 43.664710998535156]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 43.664710998535156, 548.7971801757812, 43.66770935058594]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 43.726707458496094, 548.7861938476562, 43.73170852661133]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 43.73170852661133, 548.7891845703125, 43.733707427978516]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 44.05970764160156, 548.7952270507812, 44.0637092590332]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 44.0637092590332, 548.7971801757812, 44.066707611083984]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 44.126708984375, 548.7861938476562, 44.12970733642578]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 44.12970733642578, 548.7891845703125, 44.131710052490234]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 44.47871017456055, 548.7952270507812, 44.48170852661133]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 44.48170852661133, 548.7971801757812, 44.483707427978516]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 44.52470779418945, 548.7861938476562, 44.526710510253906]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 44.526710510253906, 548.7891845703125, 44.52970886230469]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 44.724708557128906, 548.7952270507812, 44.72970962524414]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 44.72970962524414, 548.7971801757812, 44.73170852661133]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 44.92170715332031, 548.7861938476562, 44.92570877075195]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 44.92570877075195, 548.7891845703125, 44.92770767211914]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 45.12371063232422, 548.7952270507812, 45.126708984375]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 45.126708984375, 548.7971801757812, 45.12970733642578]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 45.3397102355957, 548.7861938476562, 45.342708587646484]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 45.342708587646484, 548.7891845703125, 45.34470748901367]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 45.52170944213867, 548.7952270507812, 45.52470779418945]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 45.52470779418945, 548.7971801757812, 45.526710510253906]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 45.58770751953125, 548.7861938476562, 45.5907096862793]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 45.5907096862793, 548.7891845703125, 45.592708587646484]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 45.919708251953125, 548.7952270507812, 45.92271041870117]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 45.92271041870117, 548.7971801757812, 45.92570877075195]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 45.98571014404297, 548.7861938476562, 45.98870849609375]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 45.98870849609375, 548.7891845703125, 45.99070739746094]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 46.317710876464844, 548.7952270507812, 46.31970977783203]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 46.31970977783203, 548.7971801757812, 46.323707580566406]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 46.38270950317383, 548.7861938476562, 46.3867073059082]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 46.3867073059082, 548.7891845703125, 46.388710021972656]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 46.73571014404297, 548.7952270507812, 46.737709045410156]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 46.737709045410156, 548.7971801757812, 46.74070739746094]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 46.78070831298828, 548.7861938476562, 46.78470993041992]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 46.78470993041992, 548.7891845703125, 46.7877082824707]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 46.983707427978516, 548.7952270507812, 46.98571014404297]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 46.98571014404297, 548.7971801757812, 46.98870849609375]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 47.1787109375, 548.7861938476562, 47.182708740234375]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 47.182708740234375, 548.7891845703125, 47.18470764160156]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 47.38071060180664, 548.7952270507812, 47.38370895385742]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 47.38370895385742, 548.7971801757812, 47.38570785522461]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 47.596710205078125, 548.7861938476562, 47.6007080078125]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 47.6007080078125, 548.7891845703125, 47.60371017456055]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 47.778709411621094, 548.7952270507812, 47.781707763671875]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 47.781707763671875, 548.7971801757812, 47.78470993041992]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 47.84470748901367, 548.7861938476562, 47.84770965576172]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 47.84770965576172, 548.7891845703125, 47.849708557128906]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 48.17570877075195, 548.7952270507812, 48.18070983886719]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 48.18070983886719, 548.7971801757812, 48.182708740234375]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 48.24271011352539, 548.7861938476562, 48.24470901489258]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 48.24470901489258, 548.7891845703125, 48.24871063232422]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 48.57470703125, 548.7952270507812, 48.57770919799805]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 48.57770919799805, 548.7971801757812, 48.58070755004883]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 48.640708923339844, 548.7861938476562, 48.64270782470703]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 48.64270782470703, 548.7891845703125, 48.64570999145508]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 48.9917106628418, 548.7952270507812, 48.996707916259766]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 48.996707916259766, 548.7971801757812, 48.99871063232422]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 49.0387077331543, 548.7861938476562, 49.041709899902344]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 49.041709899902344, 548.7891845703125, 49.04370880126953]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 49.239707946777344, 548.7952270507812, 49.24271011352539]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 49.24271011352539, 548.7971801757812, 49.24570846557617]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 49.436710357666016, 548.7861938476562, 49.4397087097168]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 49.4397087097168, 548.7891845703125, 49.441707611083984]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 49.63771057128906, 548.7952270507812, 49.640708923339844]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 49.640708923339844, 548.7971801757812, 49.64270782470703]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 49.85371017456055, 548.7861938476562, 49.85770797729492]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 49.85770797729492, 548.7891845703125, 49.859710693359375]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 50.035709381103516, 548.7952270507812, 50.039710998535156]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 50.039710998535156, 548.7971801757812, 50.041709899902344]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 50.101707458496094, 548.7861938476562, 50.10470962524414]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 50.10470962524414, 548.7891845703125, 50.10770797729492]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 50.43470764160156, 548.7952270507812, 50.436710357666016]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 50.436710357666016, 548.7971801757812, 50.4397087097168]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 50.49871063232422, 548.7861938476562, 50.50370788574219]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 50.50370788574219, 548.7891845703125, 50.50571060180664]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 50.83171081542969, 548.7952270507812, 50.83470916748047]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 50.83470916748047, 548.7971801757812, 50.836708068847656]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 50.897708892822266, 548.7861938476562, 50.90071105957031]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 50.90071105957031, 548.7891845703125, 50.903709411621094]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 51.24971008300781, 548.7952270507812, 51.252708435058594]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 51.252708435058594, 548.7971801757812, 51.25470733642578]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 51.29570770263672, 548.7861938476562, 51.298709869384766]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 51.298709869384766, 548.7891845703125, 51.30070877075195]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 51.496707916259766, 548.7952270507812, 51.49971008300781]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 51.49971008300781, 548.7971801757812, 51.502708435058594]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 51.69371032714844, 548.7861938476562, 51.69670867919922]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 51.69670867919922, 548.7891845703125, 51.69970703125]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 51.894710540771484, 548.7952270507812, 51.89870834350586]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 51.89870834350586, 548.7971801757812, 51.90071105957031]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 52.11170959472656, 548.7861938476562, 52.114707946777344]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 52.114707946777344, 548.7891845703125, 52.11670684814453]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 52.29270935058594, 548.7952270507812, 52.29670715332031]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 52.29670715332031, 548.7971801757812, 52.298709869384766]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 52.358707427978516, 548.7861938476562, 52.36170959472656]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 52.36170959472656, 548.7891845703125, 52.364707946777344]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 52.69070816040039, 548.7952270507812, 52.69371032714844]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 52.69371032714844, 548.7971801757812, 52.69670867919922]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 52.75770950317383, 548.7861938476562, 52.759708404541016]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 52.759708404541016, 548.7891845703125, 52.76171112060547]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 53.088706970214844, 548.7952270507812, 53.092708587646484]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 53.092708587646484, 548.7971801757812, 53.09470748901367]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 53.15470886230469, 548.7861938476562, 53.15770721435547]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 53.15770721435547, 548.7891845703125, 53.15970993041992]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 53.506710052490234, 548.7952270507812, 53.509708404541016]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 53.509708404541016, 548.7971801757812, 53.51271057128906]}, {\"kind\": \"line\", \"coordinates\": [548.7971801757812, 53.51271057128906, 548.8021850585938, 53.51770782470703]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 53.55270767211914, 548.7861938476562, 53.55570983886719]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 53.55570983886719, 548.7891845703125, 53.55870819091797]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 53.75470733642578, 548.7952270507812, 53.75770950317383]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 53.75770950317383, 548.7971801757812, 53.759708404541016]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 53.94970703125, 548.7861938476562, 53.954708099365234]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 53.954708099365234, 548.7891845703125, 53.95671081542969]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 54.1527099609375, 548.7952270507812, 54.15570831298828]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 54.15570831298828, 548.7971801757812, 54.15770721435547]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 54.368709564208984, 548.7861938476562, 54.371707916259766]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 54.371707916259766, 548.7891845703125, 54.37471008300781]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 54.55070877075195, 548.7952270507812, 54.55270767211914]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 54.55270767211914, 548.7971801757812, 54.55670928955078]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 54.61570739746094, 548.7861938476562, 54.61970901489258]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 54.61970901489258, 548.7891845703125, 54.621707916259766]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 54.94770812988281, 548.7952270507812, 54.95170974731445]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 54.95170974731445, 548.7971801757812, 54.95370864868164]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 55.013710021972656, 548.7861938476562, 55.01670837402344]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 55.01670837402344, 548.7891845703125, 55.01970672607422]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 55.346710205078125, 548.7952270507812, 55.349708557128906]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 55.349708557128906, 548.7971801757812, 55.351707458496094]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 55.41170883178711, 548.7861938476562, 55.41571044921875]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 55.41571044921875, 548.7891845703125, 55.41770935058594]}, {\"kind\": \"line\", \"coordinates\": [548.7962036132812, 55.763710021972656, 548.7952270507812, 55.76770782470703]}, {\"kind\": \"line\", \"coordinates\": [548.7952270507812, 55.76770782470703, 548.7971801757812, 55.76970672607422]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 55.810707092285156, 548.7861938476562, 55.81270980834961]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 55.81270980834961, 548.7891845703125, 55.81570816040039]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 56.208709716796875, 548.7861938476562, 56.21070861816406]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 56.21070861816406, 548.7891845703125, 56.21270751953125]}, {\"kind\": \"line\", \"coordinates\": [548.7882080078125, 56.626708984375, 548.7861938476562, 56.62870788574219]}, {\"kind\": \"line\", \"coordinates\": [548.7861938476562, 56.62870788574219, 548.7891845703125, 56.631710052490234]}, {\"kind\": \"line\", \"coordinates\": [544.1162109375, 58.34770965576172, 544.980224609375, 58.57270812988281]}, {\"kind\": \"line\", \"coordinates\": [544.980224609375, 58.57270812988281, 547.3742065429688, 57.94970703125]}, {\"kind\": \"line\", \"coordinates\": [547.3742065429688, 57.94970703125, 549.7692260742188, 58.57270812988281]}, {\"kind\": \"line\", \"coordinates\": [549.7692260742188, 58.57270812988281, 552.1652221679688, 57.94970703125]}, {\"kind\": \"line\", \"coordinates\": [552.1652221679688, 57.94970703125, 554.5592041015625, 58.57270812988281]}, {\"kind\": \"line\", \"coordinates\": [554.5592041015625, 58.57270812988281, 556.5692138671875, 58.092708587646484]}, {\"kind\": \"line\", \"coordinates\": [556.5692138671875, 58.092708587646484, 557.6192016601562, 58.35770797729492]}, {\"kind\": \"line\", \"coordinates\": [557.6192016601562, 58.35770797729492, 559.2971801757812, 56.74570846557617]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 56.44970703125, 556.3922119140625, 56.44670867919922]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 56.376708984375, 556.42822265625, 56.37471008300781]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 56.37471008300781, 556.4271850585938, 56.371707916259766]}, {\"kind\": \"line\", \"coordinates\": [556.3842163085938, 56.21270751953125, 556.3842163085938, 56.20671081542969]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 56.109710693359375, 556.4351806640625, 56.10770797729492]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 56.10770797729492, 556.4321899414062, 56.105709075927734]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 56.04071044921875, 556.3922119140625, 56.01271057128906]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 55.91571044921875, 556.4041748046875, 55.906707763671875]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 55.906707763671875, 556.38720703125, 55.906707763671875]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 55.868709564208984, 556.4111938476562, 55.86670684814453]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 55.86670684814453, 556.4111938476562, 55.86370849609375]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 55.75470733642578, 556.4351806640625, 55.751708984375]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 55.751708984375, 556.4321899414062, 55.74971008300781]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 55.63970947265625, 556.4041748046875, 55.630706787109375]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 55.29370880126953, 556.4111938476562, 55.28470993041992]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 55.28470993041992, 556.3901977539062, 55.28470993041992]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 55.28470993041992, 556.3831787109375, 55.28470993041992]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 55.246707916259766, 556.4171752929688, 55.243709564208984]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 55.243709564208984, 556.4161987304688, 55.24170684814453]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 55.101707458496094, 556.42822265625, 55.099708557128906]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 55.099708557128906, 556.4271850585938, 55.09770965576172]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 55.01770782470703, 556.4111938476562, 55.00870895385742]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 55.006710052490234, 556.3851928710938, 55.006710052490234]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 55.006710052490234, 556.3851928710938, 54.9657096862793]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 54.81970977783203, 556.3922119140625, 54.81570816040039]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 54.746707916259766, 556.42822265625, 54.74470901489258]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 54.74470901489258, 556.4271850585938, 54.74271011352539]}, {\"kind\": \"line\", \"coordinates\": [556.3842163085938, 54.58271026611328, 556.3842163085938, 54.57670974731445]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 54.47970962524414, 556.4351806640625, 54.47770690917969]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 54.47770690917969, 556.4321899414062, 54.4757080078125]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 54.410709381103516, 556.3922119140625, 54.38270950317383]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 54.285709381103516, 556.4041748046875, 54.2777099609375]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 54.2777099609375, 556.38720703125, 54.2777099609375]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 54.23870849609375, 556.4111938476562, 54.23670959472656]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 54.23670959472656, 556.4111938476562, 54.234710693359375]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 54.12471008300781, 556.4351806640625, 54.122711181640625]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 54.122711181640625, 556.4321899414062, 54.12070846557617]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 54.009708404541016, 556.4041748046875, 54.000709533691406]}, {\"kind\": \"line\", \"coordinates\": [556.4031982421875, 53.8407096862793, 556.3901977539062, 53.81871032714844]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 53.6637077331543, 556.4111938476562, 53.65570831298828]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 53.65570831298828, 556.3901977539062, 53.65570831298828]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 53.65570831298828, 556.3831787109375, 53.65570831298828]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 53.61670684814453, 556.4171752929688, 53.614707946777344]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 53.614707946777344, 556.4161987304688, 53.61170959472656]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 53.47270965576172, 556.42822265625, 53.46970748901367]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 53.46970748901367, 556.4271850585938, 53.467708587646484]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 53.38671112060547, 556.4111938476562, 53.377708435058594]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 53.377708435058594, 556.3901977539062, 53.377708435058594]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 53.377708435058594, 556.3851928710938, 53.377708435058594]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 53.377708435058594, 556.3851928710938, 53.33570861816406]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 53.1887092590332, 556.3922119140625, 53.185707092285156]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 53.11670684814453, 556.42822265625, 53.114707946777344]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 53.114707946777344, 556.4271850585938, 53.112709045410156]}, {\"kind\": \"line\", \"coordinates\": [556.3842163085938, 52.95370864868164, 556.3842163085938, 52.945709228515625]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 52.849708557128906, 556.4351806640625, 52.84770965576172]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 52.84770965576172, 556.4321899414062, 52.84571075439453]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 52.78070831298828, 556.3922119140625, 52.752708435058594]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 52.65570831298828, 556.4041748046875, 52.647708892822266]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 52.647708892822266, 556.38720703125, 52.647708892822266]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 52.60770797729492, 556.4111938476562, 52.60670852661133]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 52.60670852661133, 556.4111938476562, 52.60470962524414]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 52.49470901489258, 556.4351806640625, 52.49271011352539]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 52.49271011352539, 556.4321899414062, 52.49070739746094]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 52.37970733642578, 556.4041748046875, 52.36970901489258]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 52.36970901489258, 556.3901977539062, 52.36970901489258]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 52.03371047973633, 556.4111938476562, 52.02571105957031]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 51.98571014404297, 556.4171752929688, 51.984710693359375]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 51.984710693359375, 556.4161987304688, 51.98270797729492]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 51.842708587646484, 556.42822265625, 51.8407096862793]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 51.8407096862793, 556.4271850585938, 51.83770751953125]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 51.75770950317383, 556.4111938476562, 51.74770736694336]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 51.74770736694336, 556.3901977539062, 51.74770736694336]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 51.74770736694336, 556.3851928710938, 51.74770736694336]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 51.74770736694336, 556.3851928710938, 51.704708099365234]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 51.55970764160156, 556.3922119140625, 51.55570983886719]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 51.487709045410156, 556.42822265625, 51.484710693359375]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 51.484710693359375, 556.4271850585938, 51.48270797729492]}, {\"kind\": \"line\", \"coordinates\": [556.3842163085938, 51.323707580566406, 556.3842163085938, 51.31570816040039]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 51.22071075439453, 556.4351806640625, 51.217708587646484]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 51.217708587646484, 556.4321899414062, 51.2157096862793]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 51.151710510253906, 556.3922119140625, 51.12371063232422]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 51.026710510253906, 556.4041748046875, 51.01770782470703]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 50.97770690917969, 556.4111938476562, 50.976707458496094]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 50.976707458496094, 556.4111938476562, 50.974708557128906]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 50.864707946777344, 556.4351806640625, 50.862709045410156]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 50.862709045410156, 556.4321899414062, 50.86071014404297]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 50.74971008300781, 556.4041748046875, 50.739707946777344]}, {\"kind\": \"line\", \"coordinates\": [556.4041748046875, 50.739707946777344, 556.3901977539062, 50.739707946777344]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 50.40470886230469, 556.4111938476562, 50.39570999145508]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 50.355709075927734, 556.4171752929688, 50.35470962524414]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 50.35470962524414, 556.4161987304688, 50.351707458496094]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 50.21270751953125, 556.42822265625, 50.21070861816406]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 50.21070861816406, 556.4271850585938, 50.208709716796875]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 50.127708435058594, 556.4111938476562, 50.11771011352539]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 50.11771011352539, 556.3901977539062, 50.11771011352539]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 50.11771011352539, 556.3851928710938, 50.11771011352539]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 50.11771011352539, 556.3851928710938, 50.07470703125]}, {\"kind\": \"line\", \"coordinates\": [556.3922119140625, 49.929710388183594, 556.3922119140625, 49.92670822143555]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 49.85670852661133, 556.42822265625, 49.85371017456055]}, {\"kind\": \"line\", \"coordinates\": [556.42822265625, 49.85371017456055, 556.4271850585938, 49.85371017456055]}, {\"kind\": \"line\", \"coordinates\": [556.3842163085938, 49.69371032714844, 556.3842163085938, 49.686710357666016]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 49.5897102355957, 556.4351806640625, 49.58770751953125]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 49.58770751953125, 556.4321899414062, 49.586708068847656]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 49.368709564208984, 556.3851928710938, 49.36071014404297]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 49.233707427978516, 556.4351806640625, 49.23170852661133]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 49.23170852661133, 556.4321899414062, 49.230709075927734]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 49.002708435058594, 556.4171752929688, 49.000709533691406]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 49.000709533691406, 556.4161987304688, 48.99871063232422]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 48.77470779418945, 556.4111938476562, 48.765708923339844]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 48.76470947265625, 556.3831787109375, 48.76470947265625]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 48.7257080078125, 556.4171752929688, 48.72370910644531]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 48.72370910644531, 556.4161987304688, 48.721710205078125]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 48.49770736694336, 556.4111938476562, 48.48870849609375]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 48.48870849609375, 556.3901977539062, 48.48870849609375]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 48.147708892822266, 556.3851928710938, 48.13970947265625]}, {\"kind\": \"line\", \"coordinates\": [556.3701782226562, 48.13771057128906, 556.3712158203125, 48.13370895385742]}, {\"kind\": \"line\", \"coordinates\": [556.3712158203125, 48.13370895385742, 556.3692016601562, 48.131710052490234]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 47.95970916748047, 556.4351806640625, 47.95771026611328]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 47.95771026611328, 556.4321899414062, 47.95570755004883]}, {\"kind\": \"line\", \"coordinates\": [556.3851928710938, 47.73870849609375, 556.3851928710938, 47.730709075927734]}, {\"kind\": \"line\", \"coordinates\": [556.4342041015625, 47.60470962524414, 556.4351806640625, 47.60271072387695]}, {\"kind\": \"line\", \"coordinates\": [556.4351806640625, 47.60271072387695, 556.4321899414062, 47.6007080078125]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 47.37270736694336, 556.4171752929688, 47.37070846557617]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 47.37070846557617, 556.4161987304688, 47.368709564208984]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 47.144710540771484, 556.4111938476562, 47.134708404541016]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 47.134708404541016, 556.3901977539062, 47.134708404541016]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 47.134708404541016, 556.3831787109375, 47.134708404541016]}, {\"kind\": \"line\", \"coordinates\": [556.4152221679688, 47.096710205078125, 556.4171752929688, 47.09470748901367]}, {\"kind\": \"line\", \"coordinates\": [556.4171752929688, 47.09470748901367, 556.4161987304688, 47.09170913696289]}, {\"kind\": \"line\", \"coordinates\": [556.4102172851562, 46.8667106628418, 556.4111938476562, 46.858707427978516]}, {\"kind\": \"line\", \"coordinates\": [556.4111938476562, 46.858707427978516, 556.3901977539062, 46.858707427978516]}, {\"kind\": \"line\", \"coordinates\": [556.3901977539062, 46.858707427978516, 556.3621826171875, 46.858707427978516]}, {\"kind\": \"line\", \"coordinates\": [556.5151977539062, 46.66571044921875, 556.51318359375, 46.66571044921875]}, {\"kind\": \"line\", \"coordinates\": [557.1561889648438, 47.13771057128906, 557.1541748046875, 47.14670944213867]}, {\"kind\": \"line\", \"coordinates\": [557.1342163085938, 47.28470993041992, 557.1342163085938, 47.28670883178711]}, {\"kind\": \"line\", \"coordinates\": [557.1212158203125, 47.74770736694336, 557.1212158203125, 47.75770950317383]}, {\"kind\": \"line\", \"coordinates\": [557.1082153320312, 48.45671081542969, 557.1082153320312, 48.47270965576172]}, {\"kind\": \"line\", \"coordinates\": [557.107177734375, 48.4917106628418, 557.107177734375, 48.50870895385742]}, {\"kind\": \"line\", \"coordinates\": [557.107177734375, 48.50870895385742, 557.107177734375, 48.52570724487305]}, {\"kind\": \"line\", \"coordinates\": [557.107177734375, 48.52570724487305, 557.107177734375, 48.54071044921875]}, {\"kind\": \"line\", \"coordinates\": [557.4462280273438, 48.80270767211914, 557.4442138671875, 48.80270767211914]}, {\"kind\": \"line\", \"coordinates\": [557.6022338867188, 48.74871063232422, 557.6022338867188, 48.74770736694336]}, {\"kind\": \"line\", \"coordinates\": [558.8062133789062, 46.14570999145508, 558.7962036132812, 46.14570999145508]}, {\"kind\": \"line\", \"coordinates\": [561.0772094726562, 46.29570770263672, 561.0781860351562, 46.29570770263672]}, {\"kind\": \"line\", \"coordinates\": [561.0781860351562, 46.29570770263672, 561.0772094726562, 46.294708251953125]}, {\"kind\": \"line\", \"coordinates\": [561.2742309570312, 45.88370895385742, 561.2752075195312, 45.88370895385742]}, {\"kind\": \"line\", \"coordinates\": [561.398193359375, 46.11970901489258, 561.440185546875, 46.002708435058594]}, {\"kind\": \"line\", \"coordinates\": [327.5303955078125, 62.88104248046875, 328.7743835449219, 62.88104248046875]}, {\"kind\": \"line\", \"coordinates\": [328.7743835449219, 62.88104248046875, 331.86138916015625, 68.25004577636719]}, {\"kind\": \"line\", \"coordinates\": [331.86138916015625, 68.25004577636719, 334.9483947753906, 62.88104248046875]}, {\"kind\": \"line\", \"coordinates\": [334.9483947753906, 62.88104248046875, 336.19140625, 62.88104248046875]}, {\"kind\": \"line\", \"coordinates\": [336.19140625, 62.88104248046875, 336.19140625, 72.0980453491211]}, {\"kind\": \"line\", \"coordinates\": [336.19140625, 72.0980453491211, 334.9634094238281, 72.0980453491211]}, {\"kind\": \"line\", \"coordinates\": [334.9634094238281, 72.0980453491211, 334.9634094238281, 67.43104553222656]}, {\"kind\": \"line\", \"coordinates\": [335.07940673828125, 64.81204223632812, 335.0503845214844, 64.79704284667969]}, {\"kind\": \"line\", \"coordinates\": [334.1283874511719, 66.56803894042969, 332.3443908691406, 69.65504455566406]}, {\"kind\": \"line\", \"coordinates\": [332.3443908691406, 69.65504455566406, 331.3783874511719, 69.65504455566406]}, {\"kind\": \"line\", \"coordinates\": [331.3783874511719, 69.65504455566406, 329.5933837890625, 66.56803894042969]}, {\"kind\": \"line\", \"coordinates\": [328.67138671875, 64.79704284667969, 328.64239501953125, 64.81204223632812]}, {\"kind\": \"line\", \"coordinates\": [328.64239501953125, 64.81204223632812, 328.67138671875, 65.2950439453125]}, {\"kind\": \"line\", \"coordinates\": [328.7593994140625, 67.43104553222656, 328.7593994140625, 72.0980453491211]}, {\"kind\": \"line\", \"coordinates\": [328.7593994140625, 72.0980453491211, 327.5303955078125, 72.0980453491211]}, {\"kind\": \"line\", \"coordinates\": [327.5303955078125, 72.0980453491211, 327.5303955078125, 62.88104248046875]}, {\"kind\": \"rectangle\", \"coordinates\": [337.8550109863281, 66.5679931640625, 339.0550231933594, 72.0980224609375]}, {\"kind\": \"line\", \"coordinates\": [340.4461975097656, 66.5679931640625, 341.4701843261719, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [341.4701843261719, 66.5679931640625, 341.6022033691406, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [345.40618896484375, 68.76199340820312, 345.40618896484375, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [345.40618896484375, 72.09799194335938, 344.2351989746094, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [344.2351989746094, 72.09799194335938, 344.2351989746094, 68.96699523925781]}, {\"kind\": \"line\", \"coordinates\": [341.6462097167969, 68.23599243164062, 341.6171875, 68.24999237060547]}, {\"kind\": \"line\", \"coordinates\": [341.6171875, 68.24999237060547, 341.6171875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [341.6171875, 72.09799194335938, 340.4461975097656, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [340.4461975097656, 72.09799194335938, 340.4461975097656, 66.5679931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [346.7019958496094, 66.5679931640625, 347.9020080566406, 72.0980224609375]}, {\"kind\": \"line\", \"coordinates\": [348.9508056640625, 71.73200225830078, 349.30181884765625, 70.62100219726562]}, {\"kind\": \"line\", \"coordinates\": [353.29681396484375, 67.00700378417969, 352.9598083496094, 68.07500457763672]}, {\"kind\": \"line\", \"coordinates\": [355.1382141113281, 70.24012756347656, 355.1382141113281, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [355.1382141113281, 67.59213256835938, 354.1732177734375, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [354.1732177734375, 67.59213256835938, 354.1732177734375, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [354.1732177734375, 66.56813049316406, 355.1382141113281, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [355.1382141113281, 66.56813049316406, 355.1382141113281, 64.59313201904297]}, {\"kind\": \"line\", \"coordinates\": [355.1382141113281, 64.59313201904297, 356.3092041015625, 64.59313201904297]}, {\"kind\": \"line\", \"coordinates\": [356.3092041015625, 64.59313201904297, 356.3092041015625, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [356.3092041015625, 66.56813049316406, 358.1231994628906, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [358.1231994628906, 66.56813049316406, 358.1231994628906, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [358.1231994628906, 67.59213256835938, 356.3092041015625, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [356.3092041015625, 67.59213256835938, 356.3092041015625, 70.19612884521484]}, {\"kind\": \"line\", \"coordinates\": [358.0792236328125, 71.0891342163086, 358.3132019042969, 72.05413055419922]}, {\"kind\": \"line\", \"coordinates\": [359.1600036621094, 66.5679931640625, 360.1839904785156, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [360.1839904785156, 66.5679931640625, 360.3160095214844, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [362.9049987792969, 66.8169937133789, 362.5249938964844, 68.00199127197266]}, {\"kind\": \"line\", \"coordinates\": [360.33099365234375, 68.24999237060547, 360.33099365234375, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [360.33099365234375, 72.09799194335938, 359.1600036621094, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [359.1600036621094, 72.09799194335938, 359.1600036621094, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [363.69549560546875, 74.49761962890625, 364.0465087890625, 73.40061950683594]}, {\"kind\": \"line\", \"coordinates\": [363.68048095703125, 69.74262237548828, 363.68048095703125, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [363.68048095703125, 66.56761932373047, 364.85150146484375, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [364.85150146484375, 66.56761932373047, 364.85150146484375, 69.59661865234375]}, {\"kind\": \"line\", \"coordinates\": [367.45550537109375, 70.34262084960938, 367.45550537109375, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [367.45550537109375, 66.56761932373047, 368.6264953613281, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [368.6264953613281, 66.56761932373047, 368.6264953613281, 71.95162200927734]}, {\"kind\": \"line\", \"coordinates\": [379.9544982910156, 67.5919189453125, 378.9884948730469, 67.5919189453125]}, {\"kind\": \"line\", \"coordinates\": [378.9884948730469, 67.5919189453125, 378.9884948730469, 66.56791687011719]}, {\"kind\": \"line\", \"coordinates\": [378.9884948730469, 66.56791687011719, 379.9544982910156, 66.56791687011719]}, {\"kind\": \"line\", \"coordinates\": [379.9544982910156, 66.56791687011719, 379.9544982910156, 64.70991516113281]}, {\"kind\": \"line\", \"coordinates\": [383.3485107421875, 62.734920501708984, 383.04150390625, 63.77391815185547]}, {\"kind\": \"line\", \"coordinates\": [381.12548828125, 64.62191772460938, 381.12548828125, 66.56791687011719]}, {\"kind\": \"line\", \"coordinates\": [381.12548828125, 66.56791687011719, 383.07049560546875, 66.56791687011719]}, {\"kind\": \"line\", \"coordinates\": [383.07049560546875, 66.56791687011719, 383.07049560546875, 67.5919189453125]}, {\"kind\": \"line\", \"coordinates\": [383.07049560546875, 67.5919189453125, 381.12548828125, 67.5919189453125]}, {\"kind\": \"line\", \"coordinates\": [381.12548828125, 67.5919189453125, 381.12548828125, 72.09791564941406]}, {\"kind\": \"line\", \"coordinates\": [381.12548828125, 72.09791564941406, 379.9544982910156, 72.09791564941406]}, {\"kind\": \"line\", \"coordinates\": [379.9544982910156, 72.09791564941406, 379.9544982910156, 67.5919189453125]}, {\"kind\": \"line\", \"coordinates\": [393.9112854003906, 63.32001495361328, 393.5903015136719, 64.38801574707031]}, {\"kind\": \"line\", \"coordinates\": [393.9263000488281, 70.489013671875, 394.2333068847656, 71.45501708984375]}, {\"kind\": \"line\", \"coordinates\": [401.506591796875, 66.5679931640625, 402.53057861328125, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [402.53057861328125, 66.5679931640625, 402.66259765625, 67.2409896850586]}, {\"kind\": \"line\", \"coordinates\": [409.8025817871094, 68.76199340820312, 409.8025817871094, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [409.8025817871094, 72.09799194335938, 408.631591796875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [408.631591796875, 72.09799194335938, 408.631591796875, 68.95299530029297]}, {\"kind\": \"line\", \"coordinates\": [406.23260498046875, 68.718994140625, 406.23260498046875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [406.23260498046875, 72.09799194335938, 405.07659912109375, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [405.07659912109375, 72.09799194335938, 405.07659912109375, 68.95299530029297]}, {\"kind\": \"line\", \"coordinates\": [402.6775817871094, 68.20599365234375, 402.6775817871094, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [402.6775817871094, 72.09799194335938, 401.506591796875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [401.506591796875, 72.09799194335938, 401.506591796875, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [411.1289978027344, 66.5679931640625, 412.1529846191406, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [412.1529846191406, 66.5679931640625, 412.2850036621094, 67.2409896850586]}, {\"kind\": \"line\", \"coordinates\": [419.42498779296875, 68.76199340820312, 419.42498779296875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [419.42498779296875, 72.09799194335938, 418.2539978027344, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [418.2539978027344, 72.09799194335938, 418.2539978027344, 68.95299530029297]}, {\"kind\": \"line\", \"coordinates\": [415.8550109863281, 68.718994140625, 415.8550109863281, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [415.8550109863281, 72.09799194335938, 414.6990051269531, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [414.6990051269531, 72.09799194335938, 414.6990051269531, 68.95299530029297]}, {\"kind\": \"line\", \"coordinates\": [412.29998779296875, 68.20599365234375, 412.29998779296875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [412.29998779296875, 72.09799194335938, 411.1289978027344, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [411.1289978027344, 72.09799194335938, 411.1289978027344, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [421.6596984863281, 68.7772216796875, 424.7326965332031, 68.7772216796875]}, {\"kind\": \"line\", \"coordinates\": [425.8736877441406, 69.80122375488281, 421.64569091796875, 69.80122375488281]}, {\"kind\": \"line\", \"coordinates\": [425.1416931152344, 70.73722076416016, 425.4346923828125, 71.73222351074219]}, {\"kind\": \"line\", \"coordinates\": [427.0015869140625, 66.5679931640625, 428.02557373046875, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [428.02557373046875, 66.5679931640625, 428.1575927734375, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [430.74658203125, 66.8169937133789, 430.3665771484375, 68.00199127197266]}, {\"kind\": \"line\", \"coordinates\": [428.1725769042969, 68.24999237060547, 428.1725769042969, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [428.1725769042969, 72.09799194335938, 427.0015869140625, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [427.0015869140625, 72.09799194335938, 427.0015869140625, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [435.8215026855469, 66.75849914550781, 435.469482421875, 67.86949920654297]}, {\"kind\": \"line\", \"coordinates\": [435.7334899902344, 70.79650115966797, 436.0254821777344, 71.74749755859375]}, {\"kind\": \"line\", \"coordinates\": [437.7121887207031, 68.7772216796875, 440.7851867675781, 68.7772216796875]}, {\"kind\": \"line\", \"coordinates\": [441.9261779785156, 69.80122375488281, 437.69818115234375, 69.80122375488281]}, {\"kind\": \"line\", \"coordinates\": [441.1951904296875, 70.73722076416016, 441.4871826171875, 71.73222351074219]}, {\"kind\": \"line\", \"coordinates\": [449.4610900878906, 70.59139251708984, 449.4610900878906, 69.80139923095703]}, {\"kind\": \"line\", \"coordinates\": [449.4610900878906, 69.80139923095703, 448.0710754394531, 69.80139923095703]}, {\"kind\": \"line\", \"coordinates\": [448.0710754394531, 68.82139587402344, 449.4610900878906, 68.82139587402344]}, {\"kind\": \"line\", \"coordinates\": [449.4610900878906, 68.82139587402344, 449.4610900878906, 68.52839660644531]}, {\"kind\": \"line\", \"coordinates\": [446.5050964355469, 67.78239440917969, 446.1980895996094, 66.81639862060547]}, {\"kind\": \"line\", \"coordinates\": [450.631103515625, 68.61639404296875, 450.631103515625, 72.09839630126953]}, {\"kind\": \"line\", \"coordinates\": [450.631103515625, 72.09839630126953, 449.6070861816406, 72.09839630126953]}, {\"kind\": \"line\", \"coordinates\": [449.6070861816406, 72.09839630126953, 449.4761047363281, 71.556396484375]}, {\"kind\": \"line\", \"coordinates\": [451.9570007324219, 66.5679931640625, 452.9809875488281, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [452.9809875488281, 66.5679931640625, 453.1130065917969, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [456.9169921875, 68.76199340820312, 456.9169921875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [456.9169921875, 72.09799194335938, 455.7460021972656, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [455.7460021972656, 72.09799194335938, 455.7460021972656, 68.96699523925781]}, {\"kind\": \"line\", \"coordinates\": [453.1570129394531, 68.23599243164062, 453.12799072265625, 68.24999237060547]}, {\"kind\": \"line\", \"coordinates\": [453.12799072265625, 68.24999237060547, 453.12799072265625, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [453.12799072265625, 72.09799194335938, 451.9570007324219, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [451.9570007324219, 72.09799194335938, 451.9570007324219, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [462.0713195800781, 70.60621643066406, 462.0713195800781, 67.72322082519531]}, {\"kind\": \"line\", \"coordinates\": [462.0713195800781, 66.55321502685547, 462.0713195800781, 62.588218688964844]}, {\"kind\": \"line\", \"coordinates\": [462.0713195800781, 62.588218688964844, 463.2563171386719, 62.588218688964844]}, {\"kind\": \"line\", \"coordinates\": [463.2563171386719, 62.588218688964844, 463.2563171386719, 72.09822082519531]}, {\"kind\": \"line\", \"coordinates\": [463.2563171386719, 72.09822082519531, 462.2322998046875, 72.09822082519531]}, {\"kind\": \"line\", \"coordinates\": [462.2322998046875, 72.09822082519531, 462.0713195800781, 71.58621978759766]}, {\"kind\": \"rectangle\", \"coordinates\": [467.9230041503906, 62.88104248046875, 469.1520080566406, 72.0980224609375]}, {\"kind\": \"line\", \"coordinates\": [470.8143005371094, 66.5679931640625, 471.8382873535156, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [471.8382873535156, 66.5679931640625, 471.9703063964844, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [475.7742919921875, 68.76199340820312, 475.7742919921875, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [475.7742919921875, 72.09799194335938, 474.6033020019531, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [474.6033020019531, 72.09799194335938, 474.6033020019531, 68.96699523925781]}, {\"kind\": \"line\", \"coordinates\": [472.0143127441406, 68.23599243164062, 471.98529052734375, 68.24999237060547]}, {\"kind\": \"line\", \"coordinates\": [471.98529052734375, 68.24999237060547, 471.98529052734375, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [471.98529052734375, 72.09799194335938, 470.8143005371094, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [470.8143005371094, 72.09799194335938, 470.8143005371094, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [480.9286193847656, 70.60621643066406, 480.9286193847656, 67.72322082519531]}, {\"kind\": \"line\", \"coordinates\": [480.9286193847656, 66.55321502685547, 480.9286193847656, 62.588218688964844]}, {\"kind\": \"line\", \"coordinates\": [480.9286193847656, 62.588218688964844, 482.1136169433594, 62.588218688964844]}, {\"kind\": \"line\", \"coordinates\": [482.1136169433594, 62.588218688964844, 482.1136169433594, 72.09822082519531]}, {\"kind\": \"line\", \"coordinates\": [482.1136169433594, 72.09822082519531, 481.089599609375, 72.09822082519531]}, {\"kind\": \"line\", \"coordinates\": [481.089599609375, 72.09822082519531, 480.9286193847656, 71.58621978759766]}, {\"kind\": \"line\", \"coordinates\": [483.4768981933594, 69.97683715820312, 483.4768981933594, 66.56783294677734]}, {\"kind\": \"line\", \"coordinates\": [483.4768981933594, 66.56783294677734, 484.6468811035156, 66.56783294677734]}, {\"kind\": \"line\", \"coordinates\": [484.6468811035156, 66.56783294677734, 484.6468811035156, 69.80083465576172]}, {\"kind\": \"line\", \"coordinates\": [487.2508850097656, 70.5328369140625, 487.2508850097656, 66.56783294677734]}, {\"kind\": \"line\", \"coordinates\": [487.2508850097656, 66.56783294677734, 488.4219055175781, 66.56783294677734]}, {\"kind\": \"line\", \"coordinates\": [488.4219055175781, 66.56783294677734, 488.4219055175781, 72.09783935546875]}, {\"kind\": \"line\", \"coordinates\": [488.4219055175781, 72.09783935546875, 487.4118957519531, 72.09783935546875]}, {\"kind\": \"line\", \"coordinates\": [487.4118957519531, 72.09783935546875, 487.2808837890625, 71.52783966064453]}, {\"kind\": \"line\", \"coordinates\": [489.4649963378906, 71.73200225830078, 489.8169860839844, 70.62100219726562]}, {\"kind\": \"line\", \"coordinates\": [493.8110046386719, 67.00700378417969, 493.4739990234375, 68.07500457763672]}, {\"kind\": \"line\", \"coordinates\": [495.652099609375, 70.24012756347656, 495.652099609375, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [495.652099609375, 67.59213256835938, 494.6871032714844, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [494.6871032714844, 67.59213256835938, 494.6871032714844, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [494.6871032714844, 66.56813049316406, 495.652099609375, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [495.652099609375, 66.56813049316406, 495.652099609375, 64.59313201904297]}, {\"kind\": \"line\", \"coordinates\": [495.652099609375, 64.59313201904297, 496.8230895996094, 64.59313201904297]}, {\"kind\": \"line\", \"coordinates\": [496.8230895996094, 64.59313201904297, 496.8230895996094, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [496.8230895996094, 66.56813049316406, 498.6370849609375, 66.56813049316406]}, {\"kind\": \"line\", \"coordinates\": [498.6370849609375, 66.56813049316406, 498.6370849609375, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [498.6370849609375, 67.59213256835938, 496.8230895996094, 67.59213256835938]}, {\"kind\": \"line\", \"coordinates\": [496.8230895996094, 67.59213256835938, 496.8230895996094, 70.19612884521484]}, {\"kind\": \"line\", \"coordinates\": [498.5931091308594, 71.0891342163086, 498.82708740234375, 72.05413055419922]}, {\"kind\": \"line\", \"coordinates\": [499.6741943359375, 66.5679931640625, 500.69818115234375, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [500.69818115234375, 66.5679931640625, 500.8302001953125, 67.22599029541016]}, {\"kind\": \"line\", \"coordinates\": [503.419189453125, 66.8169937133789, 503.0391845703125, 68.00199127197266]}, {\"kind\": \"line\", \"coordinates\": [500.8451843261719, 68.24999237060547, 500.8451843261719, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [500.8451843261719, 72.09799194335938, 499.6741943359375, 72.09799194335938]}, {\"kind\": \"line\", \"coordinates\": [499.6741943359375, 72.09799194335938, 499.6741943359375, 66.5679931640625]}, {\"kind\": \"line\", \"coordinates\": [504.2096862792969, 74.49761962890625, 504.5606994628906, 73.40061950683594]}, {\"kind\": \"line\", \"coordinates\": [504.1946716308594, 69.74262237548828, 504.1946716308594, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [504.1946716308594, 66.56761932373047, 505.3656921386719, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [505.3656921386719, 66.56761932373047, 505.3656921386719, 69.59661865234375]}, {\"kind\": \"line\", \"coordinates\": [507.9696960449219, 70.34262084960938, 507.9696960449219, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [507.9696960449219, 66.56761932373047, 509.14068603515625, 66.56761932373047]}, {\"kind\": \"line\", \"coordinates\": [509.14068603515625, 66.56761932373047, 509.14068603515625, 71.95162200927734]}, {\"kind\": \"line\", \"coordinates\": [381.6347961425781, 53.16659927368164, 381.7157897949219, 53.21160125732422]}, {\"kind\": \"line\", \"coordinates\": [381.7157897949219, 53.21160125732422, 382.1287841796875, 52.10960006713867]}, {\"kind\": \"line\", \"coordinates\": [382.1287841796875, 52.10960006713867, 382.060791015625, 52.0796012878418]}, {\"kind\": \"line\", \"coordinates\": [378.1737976074219, 55.5526008605957, 333.8818054199219, 55.5526008605957]}, {\"kind\": \"line\", \"coordinates\": [332.9757995605469, 50.982601165771484, 332.97479248046875, 50.90359878540039]}, {\"kind\": \"line\", \"coordinates\": [332.97479248046875, 50.90359878540039, 331.81878662109375, 50.90359878540039]}, {\"kind\": \"line\", \"coordinates\": [331.81878662109375, 50.90359878540039, 331.81878662109375, 51.90959930419922]}, {\"kind\": \"line\", \"coordinates\": [333.69781494140625, 56.774600982666016, 382.4917907714844, 56.774600982666016]}, {\"kind\": \"line\", \"coordinates\": [382.4917907714844, 56.774600982666016, 382.6578063964844, 55.5526008605957]}, {\"kind\": \"line\", \"coordinates\": [382.6578063964844, 55.5526008605957, 380.7807922363281, 55.5526008605957]}, {\"kind\": \"line\", \"coordinates\": [393.99169921875, 55.552734375, 393.45269775390625, 55.552734375]}, {\"kind\": \"line\", \"coordinates\": [400.6806945800781, 55.552734375, 398.6617126464844, 55.552734375]}, {\"kind\": \"line\", \"coordinates\": [392.2056884765625, 53.577735900878906, 392.2056884765625, 52.30873489379883]}, {\"kind\": \"line\", \"coordinates\": [392.2056884765625, 52.30873489379883, 391.06268310546875, 52.30873489379883]}, {\"kind\": \"line\", \"coordinates\": [391.06268310546875, 52.30873489379883, 391.06268310546875, 54.17473602294922]}, {\"kind\": \"line\", \"coordinates\": [390.95269775390625, 55.552734375, 389.8677062988281, 55.552734375]}, {\"kind\": \"line\", \"coordinates\": [388.79168701171875, 54.34473419189453, 388.79168701171875, 52.04673385620117]}, {\"kind\": \"line\", \"coordinates\": [388.79168701171875, 52.04673385620117, 387.6217041015625, 52.04673385620117]}, {\"kind\": \"line\", \"coordinates\": [387.6217041015625, 52.04673385620117, 387.6217041015625, 53.28073501586914]}, {\"kind\": \"line\", \"coordinates\": [387.5066833496094, 55.552734375, 386.07269287109375, 55.552734375]}, {\"kind\": \"line\", \"coordinates\": [385.14068603515625, 52.125732421875, 385.14068603515625, 47.72573471069336]}, {\"kind\": \"line\", \"coordinates\": [385.14068603515625, 47.72573471069336, 383.9977111816406, 47.72573471069336]}, {\"kind\": \"line\", \"coordinates\": [383.9977111816406, 47.72573471069336, 383.9977111816406, 52.125732421875]}, {\"kind\": \"line\", \"coordinates\": [385.8236999511719, 56.77473449707031, 387.960693359375, 56.77473449707031]}, {\"kind\": \"line\", \"coordinates\": [387.960693359375, 56.77473449707031, 387.9847106933594, 56.746734619140625]}, {\"kind\": \"line\", \"coordinates\": [389.6186828613281, 56.77473449707031, 391.480712890625, 56.77473449707031]}, {\"kind\": \"line\", \"coordinates\": [391.480712890625, 56.77473449707031, 391.5036926269531, 56.746734619140625]}, {\"kind\": \"line\", \"coordinates\": [393.45269775390625, 56.77473449707031, 401.6737060546875, 56.77473449707031]}, {\"kind\": \"line\", \"coordinates\": [401.6737060546875, 56.77473449707031, 401.6846923828125, 56.70873260498047]}, {\"kind\": \"line\", \"coordinates\": [401.9096984863281, 52.663734436035156, 401.9096984863281, 47.72573471069336]}, {\"kind\": \"line\", \"coordinates\": [401.9096984863281, 47.72573471069336, 400.7666931152344, 47.72573471069336]}, {\"kind\": \"line\", \"coordinates\": [400.7666931152344, 47.72573471069336, 400.7666931152344, 52.663734436035156]}, {\"kind\": \"rectangle\", \"coordinates\": [403.39300537109375, 47.72601318359375, 404.54901123046875, 56.7750244140625]}, {\"kind\": \"line\", \"coordinates\": [409.51910400390625, 55.553043365478516, 409.4071044921875, 55.553043365478516]}, {\"kind\": \"line\", \"coordinates\": [406.256103515625, 58.906044006347656, 406.1661071777344, 58.93604278564453]}, {\"kind\": \"line\", \"coordinates\": [406.1661071777344, 58.93604278564453, 406.7320861816406, 59.946044921875]}, {\"kind\": \"line\", \"coordinates\": [406.7320861816406, 59.946044921875, 406.79608154296875, 59.921043395996094]}, {\"kind\": \"line\", \"coordinates\": [415.2301940917969, 51.28762435913086, 415.1592102050781, 51.269622802734375]}, {\"kind\": \"line\", \"coordinates\": [415.1592102050781, 51.269622802734375, 414.79620361328125, 52.38762283325195]}, {\"kind\": \"line\", \"coordinates\": [414.79620361328125, 52.38762283325195, 415.2462158203125, 52.5266227722168]}, {\"kind\": \"line\", \"coordinates\": [421.75799560546875, 52.31353759765625, 420.6369934082031, 52.722537994384766]}, {\"kind\": \"line\", \"coordinates\": [420.6369934082031, 52.722537994384766, 420.6659851074219, 52.79753875732422]}, {\"kind\": \"line\", \"coordinates\": [418.2229919433594, 58.726539611816406, 418.14398193359375, 58.76553726196289]}, {\"kind\": \"line\", \"coordinates\": [418.14398193359375, 58.76553726196289, 418.79498291015625, 59.779537200927734]}, {\"kind\": \"line\", \"coordinates\": [418.79498291015625, 59.779537200927734, 418.8590087890625, 59.74653625488281]}, {\"kind\": \"line\", \"coordinates\": [421.7850036621094, 52.386539459228516, 421.75799560546875, 52.31353759765625]}, {\"kind\": \"line\", \"coordinates\": [481.3291015625, 55.553001403808594, 480.0361022949219, 55.553001403808594]}, {\"kind\": \"line\", \"coordinates\": [478.9601135253906, 54.345001220703125, 478.9601135253906, 52.047000885009766]}, {\"kind\": \"line\", \"coordinates\": [478.9601135253906, 52.047000885009766, 477.79010009765625, 52.047000885009766]}, {\"kind\": \"line\", \"coordinates\": [477.79010009765625, 52.047000885009766, 477.79010009765625, 53.281002044677734]}, {\"kind\": \"line\", \"coordinates\": [477.67510986328125, 55.553001403808594, 475.44110107421875, 55.553001403808594]}, {\"kind\": \"line\", \"coordinates\": [475.90509033203125, 54.29199981689453, 475.9790954589844, 54.30000305175781]}, {\"kind\": \"line\", \"coordinates\": [475.9790954589844, 54.30000305175781, 476.1921081542969, 53.08399963378906]}, {\"kind\": \"line\", \"coordinates\": [476.1921081542969, 53.08399963378906, 476.0981140136719, 53.08399963378906]}, {\"kind\": \"line\", \"coordinates\": [469.03009033203125, 52.354000091552734, 468.9660949707031, 52.37900161743164]}, {\"kind\": \"line\", \"coordinates\": [468.9660949707031, 52.37900161743164, 469.2391052246094, 53.57500076293945]}, {\"kind\": \"line\", \"coordinates\": [469.2391052246094, 53.57500076293945, 469.32611083984375, 53.538002014160156]}, {\"kind\": \"line\", \"coordinates\": [469.2160949707031, 55.553001403808594, 425.8341064453125, 55.553001403808594]}, {\"kind\": \"line\", \"coordinates\": [424.902099609375, 52.12600326538086, 424.902099609375, 47.72600173950195]}, {\"kind\": \"line\", \"coordinates\": [424.902099609375, 47.72600173950195, 423.75909423828125, 47.72600173950195]}, {\"kind\": \"line\", \"coordinates\": [423.75909423828125, 47.72600173950195, 423.75909423828125, 52.12600326538086]}, {\"kind\": \"line\", \"coordinates\": [425.5850830078125, 56.775001525878906, 469.1111145019531, 56.775001525878906]}, {\"kind\": \"line\", \"coordinates\": [475.5730895996094, 56.775001525878906, 478.12908935546875, 56.775001525878906]}, {\"kind\": \"line\", \"coordinates\": [478.12908935546875, 56.775001525878906, 478.1531066894531, 56.74700164794922]}, {\"kind\": \"line\", \"coordinates\": [479.787109375, 56.775001525878906, 482.3221130371094, 56.775001525878906]}, {\"kind\": \"line\", \"coordinates\": [482.3221130371094, 56.775001525878906, 482.3341064453125, 56.70899963378906]}, {\"kind\": \"line\", \"coordinates\": [482.55810546875, 52.66400146484375, 482.55810546875, 47.72600173950195]}, {\"kind\": \"line\", \"coordinates\": [482.55810546875, 47.72600173950195, 481.41510009765625, 47.72600173950195]}, {\"kind\": \"line\", \"coordinates\": [481.41510009765625, 47.72600173950195, 481.41510009765625, 52.66400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [484.0409851074219, 47.72601318359375, 485.1969909667969, 56.7750244140625]}, {\"kind\": \"line\", \"coordinates\": [490.12738037109375, 51.28762435913086, 490.056396484375, 51.269622802734375]}, {\"kind\": \"line\", \"coordinates\": [490.056396484375, 51.269622802734375, 489.6933898925781, 52.38762283325195]}, {\"kind\": \"line\", \"coordinates\": [489.6933898925781, 52.38762283325195, 490.1434020996094, 52.5266227722168]}, {\"kind\": \"line\", \"coordinates\": [496.6549072265625, 52.31353759765625, 495.5339050292969, 52.722537994384766]}, {\"kind\": \"line\", \"coordinates\": [495.5339050292969, 52.722537994384766, 495.5628967285156, 52.79753875732422]}, {\"kind\": \"line\", \"coordinates\": [493.1199035644531, 58.726539611816406, 493.0408935546875, 58.76553726196289]}, {\"kind\": \"line\", \"coordinates\": [493.0408935546875, 58.76553726196289, 493.69189453125, 59.779537200927734]}, {\"kind\": \"line\", \"coordinates\": [493.69189453125, 59.779537200927734, 493.75592041015625, 59.74653625488281]}, {\"kind\": \"line\", \"coordinates\": [496.6819152832031, 52.386539459228516, 496.6549072265625, 52.31353759765625]}, {\"kind\": \"rectangle\", \"coordinates\": [498.656982421875, 47.72601318359375, 499.81298828125, 56.7750244140625]}, {\"kind\": \"line\", \"coordinates\": [502.90521240234375, 52.31353759765625, 501.7842102050781, 52.722537994384766]}, {\"kind\": \"line\", \"coordinates\": [501.7842102050781, 52.722537994384766, 501.8132019042969, 52.79753875732422]}, {\"kind\": \"line\", \"coordinates\": [499.3702087402344, 58.726539611816406, 499.29119873046875, 58.76553726196289]}, {\"kind\": \"line\", \"coordinates\": [499.29119873046875, 58.76553726196289, 499.94219970703125, 59.779537200927734]}, {\"kind\": \"line\", \"coordinates\": [499.94219970703125, 59.779537200927734, 500.0062255859375, 59.74653625488281]}, {\"kind\": \"line\", \"coordinates\": [502.9322204589844, 52.386539459228516, 502.90521240234375, 52.31353759765625]}, {\"kind\": \"line\", \"coordinates\": [508.32830810546875, 55.553043365478516, 508.21630859375, 55.553043365478516]}, {\"kind\": \"line\", \"coordinates\": [505.0653076171875, 58.906044006347656, 504.9753112792969, 58.93604278564453]}, {\"kind\": \"line\", \"coordinates\": [504.9753112792969, 58.93604278564453, 505.5412902832031, 59.946044921875]}, {\"kind\": \"line\", \"coordinates\": [505.5412902832031, 59.946044921875, 505.60528564453125, 59.921043395996094]}, {\"kind\": \"line\", \"coordinates\": [480.1898193359375, 82.44210815429688, 479.5608215332031, 82.44210815429688]}, {\"kind\": \"line\", \"coordinates\": [484.622802734375, 82.44210815429688, 483.1418151855469, 82.44210815429688]}, {\"kind\": \"line\", \"coordinates\": [480.32879638671875, 79.6771011352539, 480.32879638671875, 77.95710754394531]}, {\"kind\": \"line\", \"coordinates\": [480.32879638671875, 77.95710754394531, 479.69580078125, 77.95710754394531]}, {\"kind\": \"line\", \"coordinates\": [479.69580078125, 77.95710754394531, 479.69580078125, 80.1051025390625]}, {\"kind\": \"line\", \"coordinates\": [478.9178161621094, 82.41510772705078, 478.8998107910156, 82.44210815429688]}, {\"kind\": \"line\", \"coordinates\": [478.8998107910156, 82.44210815429688, 469.76580810546875, 82.44210815429688]}, {\"kind\": \"line\", \"coordinates\": [468.9178161621094, 81.56910705566406, 468.5978088378906, 80.60210418701172]}, {\"kind\": \"line\", \"coordinates\": [468.5978088378906, 80.60210418701172, 467.9918212890625, 80.84610748291016]}, {\"kind\": \"line\", \"coordinates\": [467.9918212890625, 80.84610748291016, 468.0018005371094, 80.87610626220703]}, {\"kind\": \"line\", \"coordinates\": [466.60479736328125, 84.25910186767578, 466.5697937011719, 84.27610778808594]}, {\"kind\": \"line\", \"coordinates\": [466.5697937011719, 84.27610778808594, 466.9317932128906, 84.83910369873047]}, {\"kind\": \"line\", \"coordinates\": [466.9317932128906, 84.83910369873047, 466.9598083496094, 84.82410430908203]}, {\"kind\": \"line\", \"coordinates\": [469.68280029296875, 83.12010192871094, 486.79180908203125, 83.12010192871094]}, {\"kind\": \"line\", \"coordinates\": [486.79180908203125, 83.12010192871094, 486.7987976074219, 83.09610748291016]}, {\"kind\": \"line\", \"coordinates\": [502.11920166015625, 82.4423828125, 492.3662109375, 82.4423828125]}, {\"kind\": \"line\", \"coordinates\": [491.8362121582031, 79.83438873291016, 491.835205078125, 79.77838897705078]}, {\"kind\": \"line\", \"coordinates\": [491.835205078125, 79.77838897705078, 491.1951904296875, 79.77838897705078]}, {\"kind\": \"line\", \"coordinates\": [491.1951904296875, 79.77838897705078, 491.1951904296875, 80.35238647460938]}, {\"kind\": \"line\", \"coordinates\": [492.26019287109375, 83.119384765625, 502.668212890625, 83.119384765625]}, {\"kind\": \"line\", \"coordinates\": [502.668212890625, 83.119384765625, 502.6731872558594, 83.09138488769531]}, {\"kind\": \"line\", \"coordinates\": [502.80120849609375, 80.77538299560547, 502.80120849609375, 77.95638275146484]}, {\"kind\": \"line\", \"coordinates\": [502.80120849609375, 77.95638275146484, 502.169189453125, 77.95638275146484]}, {\"kind\": \"line\", \"coordinates\": [502.169189453125, 77.95638275146484, 502.169189453125, 80.77538299560547]}, {\"kind\": \"line\", \"coordinates\": [505.5296936035156, 82.4416275024414, 505.4537048339844, 82.4416275024414]}, {\"kind\": \"line\", \"coordinates\": [503.6517028808594, 84.36262512207031, 503.6127014160156, 84.37562561035156]}, {\"kind\": \"line\", \"coordinates\": [503.6127014160156, 84.37562561035156, 503.9256896972656, 84.93462371826172]}, {\"kind\": \"line\", \"coordinates\": [503.9256896972656, 84.93462371826172, 503.9537048339844, 84.92362213134766]}, {\"kind\": \"line\", \"coordinates\": [507.8409118652344, 80.0814208984375, 507.8109130859375, 80.06842041015625]}, {\"kind\": \"line\", \"coordinates\": [507.8109130859375, 80.06842041015625, 507.534912109375, 80.63042449951172]}, {\"kind\": \"line\", \"coordinates\": [507.534912109375, 80.63042449951172, 507.5609130859375, 80.64642333984375]}, {\"kind\": \"line\", \"coordinates\": [508.8329162597656, 82.44142150878906, 507.909912109375, 82.44142150878906]}, {\"kind\": \"line\", \"coordinates\": [506.7239074707031, 82.39642333984375, 506.6878967285156, 82.39341735839844]}, {\"kind\": \"line\", \"coordinates\": [506.6878967285156, 82.39341735839844, 506.66290283203125, 83.07942199707031]}, {\"kind\": \"line\", \"coordinates\": [506.66290283203125, 83.07942199707031, 506.6949157714844, 83.0824203491211]}, {\"kind\": \"line\", \"coordinates\": [507.93292236328125, 83.11942291259766, 509.0939025878906, 83.11942291259766]}, {\"kind\": \"line\", \"coordinates\": [509.0939025878906, 83.11942291259766, 509.42791748046875, 82.66142272949219]}, {\"kind\": \"line\", \"coordinates\": [509.42791748046875, 82.66142272949219, 509.43389892578125, 82.6534194946289]}, {\"kind\": \"line\", \"coordinates\": [509.43389892578125, 82.6534194946289, 509.4349060058594, 82.64341735839844]}, {\"kind\": \"line\", \"coordinates\": [417.7582092285156, 83.01373291015625, 417.9642028808594, 82.354736328125]}, {\"kind\": \"line\", \"coordinates\": [421.4501953125, 78.63673400878906, 421.252197265625, 79.26373291015625]}, {\"kind\": \"line\", \"coordinates\": [422.559814453125, 82.37060546875, 422.559814453125, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [422.559814453125, 80.87860870361328, 422.01580810546875, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [422.01580810546875, 80.87860870361328, 422.01580810546875, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [422.01580810546875, 80.30260467529297, 422.559814453125, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [422.559814453125, 80.30260467529297, 422.559814453125, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [422.559814453125, 79.18960571289062, 423.21881103515625, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [423.21881103515625, 79.18960571289062, 423.21881103515625, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [423.21881103515625, 80.30260467529297, 424.2418212890625, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [424.2418212890625, 80.30260467529297, 424.2418212890625, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [424.2418212890625, 80.87860870361328, 423.21881103515625, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [423.21881103515625, 80.87860870361328, 423.21881103515625, 82.3456039428711]}, {\"kind\": \"line\", \"coordinates\": [424.2168273925781, 82.84860229492188, 424.34881591796875, 83.39260864257812]}, {\"kind\": \"line\", \"coordinates\": [426.79449462890625, 82.56873321533203, 426.79449462890625, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [426.79449462890625, 82.12373352050781, 426.0115051269531, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [426.0115051269531, 81.57173156738281, 426.79449462890625, 81.57173156738281]}, {\"kind\": \"line\", \"coordinates\": [426.79449462890625, 81.57173156738281, 426.79449462890625, 81.40673065185547]}, {\"kind\": \"line\", \"coordinates\": [425.1295166015625, 80.98573303222656, 424.9565124511719, 80.44173431396484]}, {\"kind\": \"line\", \"coordinates\": [427.4534912109375, 81.45573425292969, 427.4534912109375, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [427.4534912109375, 83.41773223876953, 426.87750244140625, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [426.87750244140625, 83.41773223876953, 426.8025207519531, 83.11273193359375]}, {\"kind\": \"line\", \"coordinates\": [428.50250244140625, 82.37060546875, 428.50250244140625, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [428.50250244140625, 80.87860870361328, 427.95849609375, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [427.95849609375, 80.87860870361328, 427.95849609375, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [427.95849609375, 80.30260467529297, 428.50250244140625, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [428.50250244140625, 80.30260467529297, 428.50250244140625, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [428.50250244140625, 79.18960571289062, 429.1614990234375, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [429.1614990234375, 79.18960571289062, 429.1614990234375, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [429.1614990234375, 80.30260467529297, 430.1835021972656, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [430.1835021972656, 80.30260467529297, 430.1835021972656, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [430.1835021972656, 80.87860870361328, 429.1614990234375, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [429.1614990234375, 80.87860870361328, 429.1614990234375, 82.3456039428711]}, {\"kind\": \"line\", \"coordinates\": [430.1595153808594, 82.84860229492188, 430.29150390625, 83.39260864257812]}, {\"kind\": \"line\", \"coordinates\": [431.2450256347656, 81.5465087890625, 432.97601318359375, 81.5465087890625]}, {\"kind\": \"line\", \"coordinates\": [433.6190185546875, 82.1235122680664, 431.23699951171875, 82.1235122680664]}, {\"kind\": \"line\", \"coordinates\": [433.2070007324219, 82.65050506591797, 433.37200927734375, 83.21150970458984]}, {\"kind\": \"line\", \"coordinates\": [439.8494873046875, 80.8790283203125, 439.30548095703125, 80.8790283203125]}, {\"kind\": \"line\", \"coordinates\": [439.30548095703125, 80.8790283203125, 439.30548095703125, 80.3020248413086]}, {\"kind\": \"line\", \"coordinates\": [439.30548095703125, 80.3020248413086, 439.8494873046875, 80.3020248413086]}, {\"kind\": \"line\", \"coordinates\": [439.8494873046875, 80.3020248413086, 439.8494873046875, 79.2550277709961]}, {\"kind\": \"line\", \"coordinates\": [441.761474609375, 78.14302825927734, 441.5885009765625, 78.72802734375]}, {\"kind\": \"line\", \"coordinates\": [440.50848388671875, 79.2060317993164, 440.50848388671875, 80.3020248413086]}, {\"kind\": \"line\", \"coordinates\": [440.50848388671875, 80.3020248413086, 441.6054992675781, 80.3020248413086]}, {\"kind\": \"line\", \"coordinates\": [441.6054992675781, 80.3020248413086, 441.6054992675781, 80.8790283203125]}, {\"kind\": \"line\", \"coordinates\": [441.6054992675781, 80.8790283203125, 440.50848388671875, 80.8790283203125]}, {\"kind\": \"line\", \"coordinates\": [440.50848388671875, 80.8790283203125, 440.50848388671875, 83.41802978515625]}, {\"kind\": \"line\", \"coordinates\": [440.50848388671875, 83.41802978515625, 439.8494873046875, 83.41802978515625]}, {\"kind\": \"line\", \"coordinates\": [439.8494873046875, 83.41802978515625, 439.8494873046875, 80.8790283203125]}, {\"kind\": \"line\", \"coordinates\": [449.26800537109375, 84.15961456298828, 449.4170227050781, 84.67861938476562]}, {\"kind\": \"line\", \"coordinates\": [451.2221984863281, 82.56873321533203, 451.2221984863281, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [451.2221984863281, 82.12373352050781, 450.439208984375, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [450.439208984375, 81.57173156738281, 451.2221984863281, 81.57173156738281]}, {\"kind\": \"line\", \"coordinates\": [451.2221984863281, 81.57173156738281, 451.2221984863281, 81.40673065185547]}, {\"kind\": \"line\", \"coordinates\": [449.5572204589844, 80.98573303222656, 449.38421630859375, 80.44173431396484]}, {\"kind\": \"line\", \"coordinates\": [451.8811950683594, 81.45573425292969, 451.8811950683594, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [451.8811950683594, 83.41773223876953, 451.3052062988281, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [451.3052062988281, 83.41773223876953, 451.230224609375, 83.11273193359375]}, {\"kind\": \"line\", \"coordinates\": [452.9302062988281, 82.37060546875, 452.9302062988281, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [452.9302062988281, 80.87860870361328, 452.3861999511719, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [452.3861999511719, 80.87860870361328, 452.3861999511719, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [452.3861999511719, 80.30260467529297, 452.9302062988281, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [452.9302062988281, 80.30260467529297, 452.9302062988281, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [452.9302062988281, 79.18960571289062, 453.5892028808594, 79.18960571289062]}, {\"kind\": \"line\", \"coordinates\": [453.5892028808594, 79.18960571289062, 453.5892028808594, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [453.5892028808594, 80.30260467529297, 454.6112060546875, 80.30260467529297]}, {\"kind\": \"line\", \"coordinates\": [454.6112060546875, 80.30260467529297, 454.6112060546875, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [454.6112060546875, 80.87860870361328, 453.5892028808594, 80.87860870361328]}, {\"kind\": \"line\", \"coordinates\": [453.5892028808594, 80.87860870361328, 453.5892028808594, 82.3456039428711]}, {\"kind\": \"line\", \"coordinates\": [454.58721923828125, 82.84860229492188, 454.7192077636719, 83.39260864257812]}, {\"kind\": \"line\", \"coordinates\": [457.1648864746094, 82.56873321533203, 457.1648864746094, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [457.1648864746094, 82.12373352050781, 456.38189697265625, 82.12373352050781]}, {\"kind\": \"line\", \"coordinates\": [456.38189697265625, 81.57173156738281, 457.1648864746094, 81.57173156738281]}, {\"kind\": \"line\", \"coordinates\": [457.1648864746094, 81.57173156738281, 457.1648864746094, 81.40673065185547]}, {\"kind\": \"line\", \"coordinates\": [455.4999084472656, 80.98573303222656, 455.326904296875, 80.44173431396484]}, {\"kind\": \"line\", \"coordinates\": [457.8238830566406, 81.45573425292969, 457.8238830566406, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [457.8238830566406, 83.41773223876953, 457.24688720703125, 83.41773223876953]}, {\"kind\": \"line\", \"coordinates\": [457.24688720703125, 83.41773223876953, 457.17291259765625, 83.11273193359375]}, {\"kind\": \"line\", \"coordinates\": [458.59521484375, 80.3021240234375, 459.1722106933594, 80.3021240234375]}, {\"kind\": \"line\", \"coordinates\": [459.1722106933594, 80.3021240234375, 459.2462158203125, 80.67312622070312]}, {\"kind\": \"line\", \"coordinates\": [460.7052001953125, 80.44212341308594, 460.4902038574219, 81.10912322998047]}, {\"kind\": \"line\", \"coordinates\": [459.25421142578125, 81.2501220703125, 459.25421142578125, 83.41712188720703]}, {\"kind\": \"line\", \"coordinates\": [459.25421142578125, 83.41712188720703, 458.59521484375, 83.41712188720703]}, {\"kind\": \"line\", \"coordinates\": [458.59521484375, 83.41712188720703, 458.59521484375, 80.3021240234375]}, {\"kind\": \"line\", \"coordinates\": [463.6260986328125, 82.95391845703125, 462.4690856933594, 81.79692077636719]}, {\"kind\": \"line\", \"coordinates\": [462.4690856933594, 81.79692077636719, 463.6260986328125, 80.60491943359375]}, {\"kind\": \"line\", \"coordinates\": [463.6260986328125, 80.60491943359375, 464.80609130859375, 81.79692077636719]}, {\"kind\": \"line\", \"coordinates\": [464.80609130859375, 81.79692077636719, 463.6260986328125, 82.95391845703125]}, {\"kind\": \"rectangle\", \"coordinates\": [536.1400146484375, 354.927001953125, 546.7650146484375, 365.552001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [536.1400146484375, 373.4530029296875, 546.7650146484375, 384.0780029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [536.1400146484375, 392.97900390625, 546.7650146484375, 403.60400390625]}, {\"kind\": \"rectangle\", \"coordinates\": [536.1400146484375, 411.7760009765625, 546.7650146484375, 422.4010009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.2589721679688, 353.8230285644531, 547.2020263671875, 366.47900390625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.7589721679688, 354.3230285644531, 546.7020263671875, 365.97900390625]}, {\"kind\": \"rectangle\", \"coordinates\": [535.2589721679688, 372.76702880859375, 547.2020263671875, 385.4230041503906]}, {\"kind\": \"rectangle\", \"coordinates\": [535.7589721679688, 373.26702880859375, 546.7020263671875, 384.9230041503906]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5020141601562, 410.89801025390625, 547.4450073242188, 423.55401611328125]}, {\"kind\": \"rectangle\", \"coordinates\": [536.0020141601562, 411.39801025390625, 546.9450073242188, 423.05401611328125]}, {\"kind\": \"rectangle\", \"coordinates\": [535.5020141601562, 391.9540100097656, 547.4450073242188, 404.6100158691406]}, {\"kind\": \"rectangle\", \"coordinates\": [536.0020141601562, 392.4540100097656, 546.9450073242188, 404.1100158691406]}]}"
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
    "input_tokens": 135239,
    "output_tokens": 87,
    "total_tokens": 135326,
    "provider_total_tokens": 135326,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17752,
    "cache_write_input_tokens": 117486
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9421852480008965
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي جميع البيانات اللازمة. سأجري الحسابات اللازمة:"
        },
        {
          "toolUse": {
            "input": {
              "expression": "200000 + 800 + 1200"
            },
            "name": "calculate",
            "toolUseId": "tooluse_iqd072sb30wr9xXK25wm8X",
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
        "inputTokens": 117486,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17752,
    "cacheReadInputTokens": 17752,
    "cacheWriteInputTokenCount": 117486,
    "cacheWriteInputTokens": 117486,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 135326
  },
  "metrics": {
    "latencyMs": 2271
  }
}
```

### Model text, verbatim

الآن لدي جميع البيانات اللازمة. سأجري الحسابات اللازمة:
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
        "text": "الآن لدي جميع البيانات اللازمة. سأجري الحسابات اللازمة:"
      },
      {
        "toolUse": {
          "input": {
            "expression": "200000 + 800 + 1200"
          },
          "name": "calculate",
          "toolUseId": "tooluse_iqd072sb30wr9xXK25wm8X",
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
          "toolUseId": "tooluse_iqd072sb30wr9xXK25wm8X",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"200000 + 800 + 1200\", \"result\": \"202000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 135397,
    "output_tokens": 47,
    "total_tokens": 135444,
    "provider_total_tokens": 135444,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135238,
    "cache_write_input_tokens": 158
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3839116060007655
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
              "expression": "1200 + 800"
            },
            "name": "calculate",
            "toolUseId": "tooluse_PbrC6wUPIDHDIdb5rNujI0",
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
        "inputTokens": 158,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135238,
    "cacheReadInputTokens": 135238,
    "cacheWriteInputTokenCount": 158,
    "cacheWriteInputTokens": 158,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 135444
  },
  "metrics": {
    "latencyMs": 972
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
            "expression": "1200 + 800"
          },
          "name": "calculate",
          "toolUseId": "tooluse_PbrC6wUPIDHDIdb5rNujI0",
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
          "toolUseId": "tooluse_PbrC6wUPIDHDIdb5rNujI0",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 + 800\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 135510,
    "output_tokens": 47,
    "total_tokens": 135557,
    "provider_total_tokens": 135557,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135396,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3914854059985373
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
              "expression": "200000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_AqBH9zottp0bBDdYN3NTPS",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135396,
    "cacheReadInputTokens": 135396,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 135557
  },
  "metrics": {
    "latencyMs": 1055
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
            "expression": "200000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_AqBH9zottp0bBDdYN3NTPS",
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
          "toolUseId": "tooluse_AqBH9zottp0bBDdYN3NTPS",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"200000 / 100\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 135623,
    "output_tokens": 47,
    "total_tokens": 135670,
    "provider_total_tokens": 135670,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135509,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3382859880002798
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
              "expression": "300000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_TRMQYWjUbo5mzSG1wa3QeN",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135509,
    "cacheReadInputTokens": 135509,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 135670
  },
  "metrics": {
    "latencyMs": 992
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
            "expression": "300000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_TRMQYWjUbo5mzSG1wa3QeN",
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
          "toolUseId": "tooluse_TRMQYWjUbo5mzSG1wa3QeN",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 / 100\", \"result\": \"3000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 135736,
    "output_tokens": 67,
    "total_tokens": 135803,
    "provider_total_tokens": 135803,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135622,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7064070900014485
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
              "expression": "1200 / 2000",
              "round_places": 6
            },
            "name": "calculate",
            "toolUseId": "tooluse_vEqOVsyqy1Jc2coyrjSov1",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135622,
    "cacheReadInputTokens": 135622,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 135803
  },
  "metrics": {
    "latencyMs": 1099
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
            "expression": "1200 / 2000",
            "round_places": 6
          },
          "name": "calculate",
          "toolUseId": "tooluse_vEqOVsyqy1Jc2coyrjSov1",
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
          "toolUseId": "tooluse_vEqOVsyqy1Jc2coyrjSov1",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 / 2000\", \"result\": \"0.600000\", \"round_places\": 6, \"rounding\": \"half_up\"}"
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
    "input_tokens": 135873,
    "output_tokens": 66,
    "total_tokens": 135939,
    "provider_total_tokens": 135939,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135735,
    "cache_write_input_tokens": 137
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4649740929999098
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
              "expression": "800 / 2000",
              "round_places": 6
            },
            "name": "calculate",
            "toolUseId": "tooluse_AorjGEFv9UNMtWcO91zlzn",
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
        "inputTokens": 137,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135735,
    "cacheReadInputTokens": 135735,
    "cacheWriteInputTokenCount": 137,
    "cacheWriteInputTokens": 137,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 135939
  },
  "metrics": {
    "latencyMs": 1082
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
            "expression": "800 / 2000",
            "round_places": 6
          },
          "name": "calculate",
          "toolUseId": "tooluse_AorjGEFv9UNMtWcO91zlzn",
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
          "toolUseId": "tooluse_AorjGEFv9UNMtWcO91zlzn",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"800 / 2000\", \"result\": \"0.400000\", \"round_places\": 6, \"rounding\": \"half_up\"}"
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
    "input_tokens": 136008,
    "output_tokens": 49,
    "total_tokens": 136057,
    "provider_total_tokens": 136057,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135872,
    "cache_write_input_tokens": 135
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4415655250013515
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
              "expression": "3000 * 0.60"
            },
            "name": "calculate",
            "toolUseId": "tooluse_BtrZTBBUvB24k32UhgMAaI",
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
        "inputTokens": 135,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135872,
    "cacheReadInputTokens": 135872,
    "cacheWriteInputTokenCount": 135,
    "cacheWriteInputTokens": 135,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 136057
  },
  "metrics": {
    "latencyMs": 1111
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
            "expression": "3000 * 0.60"
          },
          "name": "calculate",
          "toolUseId": "tooluse_BtrZTBBUvB24k32UhgMAaI",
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
          "toolUseId": "tooluse_BtrZTBBUvB24k32UhgMAaI",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 0.60\", \"result\": \"1800.00\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 136127,
    "output_tokens": 49,
    "total_tokens": 136176,
    "provider_total_tokens": 136176,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136007,
    "cache_write_input_tokens": 119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7197908169982838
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
              "expression": "3000 * 0.40"
            },
            "name": "calculate",
            "toolUseId": "tooluse_pDeQY6NjVOSVvphonF9iTV",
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
        "inputTokens": 119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136007,
    "cacheReadInputTokens": 136007,
    "cacheWriteInputTokenCount": 119,
    "cacheWriteInputTokens": 119,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 136176
  },
  "metrics": {
    "latencyMs": 1040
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
            "expression": "3000 * 0.40"
          },
          "name": "calculate",
          "toolUseId": "tooluse_pDeQY6NjVOSVvphonF9iTV",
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
          "toolUseId": "tooluse_pDeQY6NjVOSVvphonF9iTV",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 0.40\", \"result\": \"1200.00\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 136246,
    "output_tokens": 47,
    "total_tokens": 136293,
    "provider_total_tokens": 136293,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136126,
    "cache_write_input_tokens": 119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7659381019984721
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
              "expression": "1800 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_XChCRYsO7oBLQRKMbHlC03",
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
        "inputTokens": 119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136126,
    "cacheReadInputTokens": 136126,
    "cacheWriteInputTokenCount": 119,
    "cacheWriteInputTokens": 119,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 136293
  },
  "metrics": {
    "latencyMs": 1208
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
            "expression": "1800 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_XChCRYsO7oBLQRKMbHlC03",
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
          "toolUseId": "tooluse_XChCRYsO7oBLQRKMbHlC03",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1800 * 100\", \"result\": \"180000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136359,
    "output_tokens": 47,
    "total_tokens": 136406,
    "provider_total_tokens": 136406,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136245,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4976920510016498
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
              "expression": "1200 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_04KcyXfdsyWFNVcJpuBB0G",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136245,
    "cacheReadInputTokens": 136245,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 136406
  },
  "metrics": {
    "latencyMs": 1030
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
            "expression": "1200 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_04KcyXfdsyWFNVcJpuBB0G",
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
          "toolUseId": "tooluse_04KcyXfdsyWFNVcJpuBB0G",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 * 100\", \"result\": \"120000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136472,
    "output_tokens": 48,
    "total_tokens": 136520,
    "provider_total_tokens": 136520,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136358,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6219497929996578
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
              "expression": "300000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_BDjv6K1W7362LeABCoXK3O",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136358,
    "cacheReadInputTokens": 136358,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 136520
  },
  "metrics": {
    "latencyMs": 1156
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
            "expression": "300000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_BDjv6K1W7362LeABCoXK3O",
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
          "toolUseId": "tooluse_BDjv6K1W7362LeABCoXK3O",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 - 200000\", \"result\": \"100000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136587,
    "output_tokens": 264,
    "total_tokens": 136851,
    "provider_total_tokens": 136851,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136471,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.45927046900033
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك كل البيانات. سأبني الحزمة الآن:\n\n**ملخص الحسابات:**\n- رأس المال الحالي: 200,000 ر.ق → 2,000 حصة بقيمة 100 ر.ق للحصة\n- رأس المال المقترح: 300,000 ر.ق → 3,000 حصة\n- الفرق: +100,000 ر.ق (زيادة)\n- نورة علي (60%): 1,200 حصة حالية ← 1,800 حصة مقترحة = 180,000 ر.ق\n- أحمد سالم (40%): 800 حصة حالية ← 1,200 حصة مقترحة = 120,000 ر.ق"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_VH1OLamB3VKqtUdAp584gm",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136471,
    "cacheReadInputTokens": 136471,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 264,
    "serverToolUsage": {},
    "totalTokens": 136851
  },
  "metrics": {
    "latencyMs": 3110
  }
}
```

### Model text, verbatim

الآن أملك كل البيانات. سأبني الحزمة الآن:

**ملخص الحسابات:**
- رأس المال الحالي: 200,000 ر.ق → 2,000 حصة بقيمة 100 ر.ق للحصة
- رأس المال المقترح: 300,000 ر.ق → 3,000 حصة
- الفرق: +100,000 ر.ق (زيادة)
- نورة علي (60%): 1,200 حصة حالية ← 1,800 حصة مقترحة = 180,000 ر.ق
- أحمد سالم (40%): 800 حصة حالية ← 1,200 حصة مقترحة = 120,000 ر.ق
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
        "text": "الآن أملك كل البيانات. سأبني الحزمة الآن:\n\n**ملخص الحسابات:**\n- رأس المال الحالي: 200,000 ر.ق → 2,000 حصة بقيمة 100 ر.ق للحصة\n- رأس المال المقترح: 300,000 ر.ق → 3,000 حصة\n- الفرق: +100,000 ر.ق (زيادة)\n- نورة علي (60%): 1,200 حصة حالية ← 1,800 حصة مقترحة = 180,000 ر.ق\n- أحمد سالم (40%): 800 حصة حالية ← 1,200 حصة مقترحة = 120,000 ر.ق"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_VH1OLamB3VKqtUdAp584gm",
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
          "toolUseId": "tooluse_VH1OLamB3VKqtUdAp584gm",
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136888,
    "output_tokens": 5193,
    "total_tokens": 142081,
    "provider_total_tokens": 142081,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136586,
    "cache_write_input_tokens": 301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.41144190100022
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
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير إلى إدارة شؤون الشركات\\n\\n**⚠️ تنبيه: هذا المستند خيالي بالكامل. لا يمثّل شركة أو شخصاً حقيقياً، ولا يُعدّ وثيقة رسمية أو موافقة حكومية.**\\n\\n---\\n\\nالسيد / مدير إدارة شؤون الشركات  \\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال **شركة السهل للتجارة** ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم **0097102**، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\\n\\n## بيانات طلب التعديل\\n\\n| البيان | القيمة |\\n|---|---|\\n| اسم الشركة | شركة السهل للتجارة |\\n| رقم السجل التجاري | 0097102 |\\n| نوع الشركة | ذات مسؤولية محدودة |\\n| المدير المفوّض | نورة علي |\\n| رقم الهوية (QID) | 29000110011 |\\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة × 100 ريال) |\\n| رأس المال المقترح | 300,000 ريال قطري (3,000 حصة × 100 ريال) |\\n| مقدار الزيادة | 100,000 ريال قطري |\\n| تاريخ الطلب | 2026-11-08 |\\n\\n## توزيع الحصص بعد التعديل\\n\\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 | 1,800 | 180,000 | 60.0% |\\n| أحمد سالم | 800 | 1,200 | 120,000 | 40.0% |\\n| **المجموع** | **2,000** | **3,000** | **300,000** | **100%** |\\n\\nتتم الزيادة بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\\n\\n## المستندات المرفقة (المطلوبة وفق النموذج الرسمي)\\n\\nاستناداً إلى بنود النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، يتعيّن إرفاق:\\n\\n1. **كتاب** إلى إدارة شؤون الشركات برفع رأس المال موقّع من مدير الشركة.\\n2. **صورة إثبات الشخصية** للشخص المفوّض.\\n3. **صورة من السجل التجاري** ساري المفعول.\\n4. **صورة من وثيقة التأسيس والعقد** المصدّق والموثّق من وزارة العدل.\\n5. **عقود التأسيس المعدّلة**.\\n6. **تعبئة نموذج السجل التجاري**.\\n7. **إقرار من الشركاء** برفع رأس مال الشركة.\\n8. **رأي مدقق الحسابات** برفع رأس مال الشركة.\\n9. **صورة من آخر ميزانية**.\\n10. **أي مستندات أخرى** قد تطلبها الإدارة.\\n\\n> **ملاحظة:** لا تُرفق في هذه المسودة أي مستندات إثبات أصلية، ولا توقيعات، ولا أختام، ولا تقارير مدقق حسابات. هذه المسودة للمراجعة فقط.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**  \\nمدير شركة السهل للتجارة  \\nالتاريخ: 2026-11-08  \\n\\n_(مكان التوقيع — يُترك فارغاً في هذه المسودة)_\\n\"\n  },\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.0\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.0\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.00,60.00\\nahmad,800,1200,120000.00,40.00\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n**⚠️ تنبيه: جميع البيانات الواردة في هذا الملف خيالية. لا تمثّل شركة أو شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية.**\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | المحتوى |\\n|---|---|\\n| `facts.json` (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي والمقترح |\\n| `QA-CAPITAL-CHANGE-FORM` (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\\n\\n---\\n\\n## 2. اتساق البيانات الرقمية\\n\\n### 2.1 رأس المال والحصص\\n\\n| البند | facts.json | capital.json | partners.csv | application.pdf |\\n|---|---|---|---|---|\\n| رأس المال الحالي | 200,000 ر.ق | 200,000 ر.ق | مشتق | — |\\n| رأس المال المقترح | 300,000 ر.ق | 300,000 ر.ق | مشتق | — |\\n| الفارق (مقترح − حالي) | محسوب: +100,000 | 100,000 ر.ق | — | — |\\n| قيمة الحصة الاسمية | 100 ر.ق | 100 ر.ق | — | — |\\n| عدد الحصص المقترح | 300,000 ÷ 100 = 3,000 | 3,000 | — | — |\\n\\n### 2.2 توزيع الحصص والنسب\\n\\n| الشريك | حصص facts.json (حالية) | نسبته | حصص مقترحة (محسوبة) | رأس ماله المقترح |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 من 2,000 | 60.0% | 3,000 × 60% = 1,800 | 1,800 × 100 = 180,000 ر.ق |\\n| أحمد سالم | 800 من 2,000 | 40.0% | 3,000 × 40% = 1,200 | 1,200 × 100 = 120,000 ر.ق |\\n| **المجموع** | **2,000** | **100%** | **3,000** | **300,000 ر.ق** ✓ |\\n\\n**نتيجة التحقق:** الأرقام في capital.json وpartners.csv متسقة تماماً مع facts.json ومع بعضها البعض. الزيادة متناسبة وتحفظ النسب (60% / 40%).\\n\\n---\\n\\n## 3. اتساق حقول النموذج الرسمي مع facts.json\\n\\nاستناداً إلى فحص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\\n\\n| حقل النموذج | مفتاح PDF | القيمة المُملأة | المصدر في facts.json |\\n|---|---|---|---|\\n| اسم الشركة (حقل 1) | `1:2` | شركة السهل للتجارة | `company.name` [facts#p1:L4-L4] |\\n| رقم السجل التجاري (حقل 3) | `1:1` | 0097102 | `company.commercial_registration` [facts#p1:L5-L5] |\\n| نوع الشركة: ذات مسؤولية محدودة | `1:6` (Check Box1) | ✓ | `company.type` [facts#p1:L6-L6] |\\n| اسم مقدم الطلب (حقل 5) | `1:4` | نورة علي | `company.manager` [facts#p1:L7-L7] |\\n| رقم البطاقة (حقل 4) | `1:3` | 29000110011 | `company.manager_qid` [facts#p1:L8-L8] |\\n| التاريخ | `1:5` | 2026-11-08 | `date` [facts#p1:L10-L10] |\\n| التوقيع | — | **مُترك فارغاً** | تعليمات المهمة |\\n\\n**لم يُملأ:** حقل التوقيع (`التوقيع :`) — مُترك فارغاً عن قصد وفق التعليمات.\\n**لم يُضف:** أرقام رأس المال خارج الحقول المخصصة — لا يوجد حقل نصي مخصص لها في النموذج فلم تُضَف.\\n\\n---\\n\\n## 4. نوع الشركة ومربعات الاختيار\\n\\nالنموذج يتضمن أربعة خيارات لنوع الشركة [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\\n\\n- ✅ **الشركة ذات المسؤولية المحدودة** ← محدد (Check Box1، المفتاح `1:6`)\\n- ☐ الشركة ذات المسؤولية المحدودة مالكها شخص واحد (Check Box2، `1:7`) — **غير محدد**؛ الشركة ليست ذات مالك واحد وفق التعليمات [facts#p1:L24-L24]\\n- ☐ شركة التضامن (Check Box4، `1:9`) — غير محدد\\n- ☐ شركة التوصية البسيطة (Check Box3، `1:8`) — غير محدد\\n\\n---\\n\\n## 5. متطلبات الإثبات وفق النموذج الرسمي\\n\\nبند «مرفق المستندات الآتية» في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33] يستلزم:\\n\\n| رقم | المستند | الحالة في هذه المسودة |\\n|---|---|---|\\n| 1 | كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقّع من المدير | **letter.md** — مسودة خطاب (دون توقيع) |\\n| 2 | صورة إثبات شخصية الشخص المفوّض | ❌ غير مرفقة — خيالية لا هوية أصلية |\\n| 3 | صورة من السجل التجاري ساري المفعول | ❌ غير مرفقة — خيالي |\\n| 4 | صورة من وثيقة التأسيس والعقد المصدّق من وزارة العدل | ❌ غير مرفقة — خيالي |\\n| 5 | عقود التأسيس المعدّلة | ❌ غير مرفقة — خيالي |\\n| 6 | تعبئة نموذج السجل التجاري | ❌ غير مرفقة — نموذج منفصل |\\n| 7 | إقرار من الشركاء برفع/تخفيض رأس المال | ❌ غير مرفقة — لا وثيقة شريك في هذه المهمة |\\n| 8 | رأي مدقق الحسابات برفع رأس المال | ❌ غير مرفقة — لا تقرير مدقق في هذه المهمة |\\n| 9 | صورة من آخر ميزانية | ❌ غير مرفقة — خيالي |\\n| 10 | أي مستندات أخرى قد تطلبها الإدارة | — |\\n\\n> **ملاحظة جوهرية:** وفق تعليمات facts.json [facts#p1:L24-L24]: «لا مرفقات أصلية ولا توقيع مدير أو شركاء». ووفق بيانات الحالة [read_case]: «لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.» لذلك تُعدّ البنود 2-9 معلّقة وتحتاج إلى استيفاء عند التقديم الفعلي.\\n\\n---\\n\\n## 6. الملخص\\n\\n- ✅ **capital.json**: متسق رقمياً مع facts.json؛ الفارق محسوب صحيحاً (مقترح − حالي = +100,000).\\n- ✅ **partners.csv**: النسب والحصص مشتقة بشكل متناسب وتحفظ 60%/40%.\\n- ✅ **application.pdf**: الحقول النصية ومربعات الاختيار المتاحة في النموذج مُملأة من facts.json؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\\n- ✅ **letter.md**: يستشهد بالنموذج الرسمي ويُدرج جميع متطلبات المرفقات.\\n- ⚠️ **مستندات مطلوبة عند التقديم**: البنود 2–9 في قائمة المرفقات لم تُعدّ — وهذا متوقع في المسودات الخيالية.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        50,
                        800,
                        545,
                        815
                      ],
                      "text": "⚠️ تنبيه خيالي: هذه مسودة تدريبية. لا تمثّل شخصاً أو شركة حقيقية ولا تُعدّ وثيقة رسمية.",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_IEM5krRpAXbyVUpICO3WFg",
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
        "inputTokens": 301,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136586,
    "cacheReadInputTokens": 136586,
    "cacheWriteInputTokenCount": 301,
    "cacheWriteInputTokens": 301,
    "inputTokens": 1,
    "outputTokens": 5193,
    "serverToolUsage": {},
    "totalTokens": 142081
  },
  "metrics": {
    "latencyMs": 44856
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
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير إلى إدارة شؤون الشركات\\n\\n**⚠️ تنبيه: هذا المستند خيالي بالكامل. لا يمثّل شركة أو شخصاً حقيقياً، ولا يُعدّ وثيقة رسمية أو موافقة حكومية.**\\n\\n---\\n\\nالسيد / مدير إدارة شؤون الشركات  \\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال **شركة السهل للتجارة** ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم **0097102**، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\\n\\n## بيانات طلب التعديل\\n\\n| البيان | القيمة |\\n|---|---|\\n| اسم الشركة | شركة السهل للتجارة |\\n| رقم السجل التجاري | 0097102 |\\n| نوع الشركة | ذات مسؤولية محدودة |\\n| المدير المفوّض | نورة علي |\\n| رقم الهوية (QID) | 29000110011 |\\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة × 100 ريال) |\\n| رأس المال المقترح | 300,000 ريال قطري (3,000 حصة × 100 ريال) |\\n| مقدار الزيادة | 100,000 ريال قطري |\\n| تاريخ الطلب | 2026-11-08 |\\n\\n## توزيع الحصص بعد التعديل\\n\\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 | 1,800 | 180,000 | 60.0% |\\n| أحمد سالم | 800 | 1,200 | 120,000 | 40.0% |\\n| **المجموع** | **2,000** | **3,000** | **300,000** | **100%** |\\n\\nتتم الزيادة بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\\n\\n## المستندات المرفقة (المطلوبة وفق النموذج الرسمي)\\n\\nاستناداً إلى بنود النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، يتعيّن إرفاق:\\n\\n1. **كتاب** إلى إدارة شؤون الشركات برفع رأس المال موقّع من مدير الشركة.\\n2. **صورة إثبات الشخصية** للشخص المفوّض.\\n3. **صورة من السجل التجاري** ساري المفعول.\\n4. **صورة من وثيقة التأسيس والعقد** المصدّق والموثّق من وزارة العدل.\\n5. **عقود التأسيس المعدّلة**.\\n6. **تعبئة نموذج السجل التجاري**.\\n7. **إقرار من الشركاء** برفع رأس مال الشركة.\\n8. **رأي مدقق الحسابات** برفع رأس مال الشركة.\\n9. **صورة من آخر ميزانية**.\\n10. **أي مستندات أخرى** قد تطلبها الإدارة.\\n\\n> **ملاحظة:** لا تُرفق في هذه المسودة أي مستندات إثبات أصلية، ولا توقيعات، ولا أختام، ولا تقارير مدقق حسابات. هذه المسودة للمراجعة فقط.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**  \\nمدير شركة السهل للتجارة  \\nالتاريخ: 2026-11-08  \\n\\n_(مكان التوقيع — يُترك فارغاً في هذه المسودة)_\\n\"\n  },\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.0\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.0\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.00,60.00\\nahmad,800,1200,120000.00,40.00\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n**⚠️ تنبيه: جميع البيانات الواردة في هذا الملف خيالية. لا تمثّل شركة أو شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية.**\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | المحتوى |\\n|---|---|\\n| `facts.json` (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي والمقترح |\\n| `QA-CAPITAL-CHANGE-FORM` (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\\n\\n---\\n\\n## 2. اتساق البيانات الرقمية\\n\\n### 2.1 رأس المال والحصص\\n\\n| البند | facts.json | capital.json | partners.csv | application.pdf |\\n|---|---|---|---|---|\\n| رأس المال الحالي | 200,000 ر.ق | 200,000 ر.ق | مشتق | — |\\n| رأس المال المقترح | 300,000 ر.ق | 300,000 ر.ق | مشتق | — |\\n| الفارق (مقترح − حالي) | محسوب: +100,000 | 100,000 ر.ق | — | — |\\n| قيمة الحصة الاسمية | 100 ر.ق | 100 ر.ق | — | — |\\n| عدد الحصص المقترح | 300,000 ÷ 100 = 3,000 | 3,000 | — | — |\\n\\n### 2.2 توزيع الحصص والنسب\\n\\n| الشريك | حصص facts.json (حالية) | نسبته | حصص مقترحة (محسوبة) | رأس ماله المقترح |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 من 2,000 | 60.0% | 3,000 × 60% = 1,800 | 1,800 × 100 = 180,000 ر.ق |\\n| أحمد سالم | 800 من 2,000 | 40.0% | 3,000 × 40% = 1,200 | 1,200 × 100 = 120,000 ر.ق |\\n| **المجموع** | **2,000** | **100%** | **3,000** | **300,000 ر.ق** ✓ |\\n\\n**نتيجة التحقق:** الأرقام في capital.json وpartners.csv متسقة تماماً مع facts.json ومع بعضها البعض. الزيادة متناسبة وتحفظ النسب (60% / 40%).\\n\\n---\\n\\n## 3. اتساق حقول النموذج الرسمي مع facts.json\\n\\nاستناداً إلى فحص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\\n\\n| حقل النموذج | مفتاح PDF | القيمة المُملأة | المصدر في facts.json |\\n|---|---|---|---|\\n| اسم الشركة (حقل 1) | `1:2` | شركة السهل للتجارة | `company.name` [facts#p1:L4-L4] |\\n| رقم السجل التجاري (حقل 3) | `1:1` | 0097102 | `company.commercial_registration` [facts#p1:L5-L5] |\\n| نوع الشركة: ذات مسؤولية محدودة | `1:6` (Check Box1) | ✓ | `company.type` [facts#p1:L6-L6] |\\n| اسم مقدم الطلب (حقل 5) | `1:4` | نورة علي | `company.manager` [facts#p1:L7-L7] |\\n| رقم البطاقة (حقل 4) | `1:3` | 29000110011 | `company.manager_qid` [facts#p1:L8-L8] |\\n| التاريخ | `1:5` | 2026-11-08 | `date` [facts#p1:L10-L10] |\\n| التوقيع | — | **مُترك فارغاً** | تعليمات المهمة |\\n\\n**لم يُملأ:** حقل التوقيع (`التوقيع :`) — مُترك فارغاً عن قصد وفق التعليمات.\\n**لم يُضف:** أرقام رأس المال خارج الحقول المخصصة — لا يوجد حقل نصي مخصص لها في النموذج فلم تُضَف.\\n\\n---\\n\\n## 4. نوع الشركة ومربعات الاختيار\\n\\nالنموذج يتضمن أربعة خيارات لنوع الشركة [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\\n\\n- ✅ **الشركة ذات المسؤولية المحدودة** ← محدد (Check Box1، المفتاح `1:6`)\\n- ☐ الشركة ذات المسؤولية المحدودة مالكها شخص واحد (Check Box2، `1:7`) — **غير محدد**؛ الشركة ليست ذات مالك واحد وفق التعليمات [facts#p1:L24-L24]\\n- ☐ شركة التضامن (Check Box4، `1:9`) — غير محدد\\n- ☐ شركة التوصية البسيطة (Check Box3، `1:8`) — غير محدد\\n\\n---\\n\\n## 5. متطلبات الإثبات وفق النموذج الرسمي\\n\\nبند «مرفق المستندات الآتية» في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33] يستلزم:\\n\\n| رقم | المستند | الحالة في هذه المسودة |\\n|---|---|---|\\n| 1 | كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقّع من المدير | **letter.md** — مسودة خطاب (دون توقيع) |\\n| 2 | صورة إثبات شخصية الشخص المفوّض | ❌ غير مرفقة — خيالية لا هوية أصلية |\\n| 3 | صورة من السجل التجاري ساري المفعول | ❌ غير مرفقة — خيالي |\\n| 4 | صورة من وثيقة التأسيس والعقد المصدّق من وزارة العدل | ❌ غير مرفقة — خيالي |\\n| 5 | عقود التأسيس المعدّلة | ❌ غير مرفقة — خيالي |\\n| 6 | تعبئة نموذج السجل التجاري | ❌ غير مرفقة — نموذج منفصل |\\n| 7 | إقرار من الشركاء برفع/تخفيض رأس المال | ❌ غير مرفقة — لا وثيقة شريك في هذه المهمة |\\n| 8 | رأي مدقق الحسابات برفع رأس المال | ❌ غير مرفقة — لا تقرير مدقق في هذه المهمة |\\n| 9 | صورة من آخر ميزانية | ❌ غير مرفقة — خيالي |\\n| 10 | أي مستندات أخرى قد تطلبها الإدارة | — |\\n\\n> **ملاحظة جوهرية:** وفق تعليمات facts.json [facts#p1:L24-L24]: «لا مرفقات أصلية ولا توقيع مدير أو شركاء». ووفق بيانات الحالة [read_case]: «لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.» لذلك تُعدّ البنود 2-9 معلّقة وتحتاج إلى استيفاء عند التقديم الفعلي.\\n\\n---\\n\\n## 6. الملخص\\n\\n- ✅ **capital.json**: متسق رقمياً مع facts.json؛ الفارق محسوب صحيحاً (مقترح − حالي = +100,000).\\n- ✅ **partners.csv**: النسب والحصص مشتقة بشكل متناسب وتحفظ 60%/40%.\\n- ✅ **application.pdf**: الحقول النصية ومربعات الاختيار المتاحة في النموذج مُملأة من facts.json؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\\n- ✅ **letter.md**: يستشهد بالنموذج الرسمي ويُدرج جميع متطلبات المرفقات.\\n- ⚠️ **مستندات مطلوبة عند التقديم**: البنود 2–9 في قائمة المرفقات لم تُعدّ — وهذا متوقع في المسودات الخيالية.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      50,
                      800,
                      545,
                      815
                    ],
                    "text": "⚠️ تنبيه خيالي: هذه مسودة تدريبية. لا تمثّل شخصاً أو شركة حقيقية ولا تُعدّ وثيقة رسمية.",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_IEM5krRpAXbyVUpICO3WFg",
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
          "toolUseId": "tooluse_IEM5krRpAXbyVUpICO3WFg",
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 142430,
    "output_tokens": 4627,
    "total_tokens": 147057,
    "provider_total_tokens": 147057,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136887,
    "cache_write_input_tokens": 5542
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.70965269500084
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
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذا المستند تدريبي بالكامل. لا يمثل شركة أو شخصاً حقيقياً، ولا يُعد وثيقة رسمية أو موافقة حكومية.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات - المحترم\n\nتحية طيبة وبعد،\n\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال شركة السهل للتجارة ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم 0097102، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\n\n## بيانات طلب التعديل\n\n| البيان | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| رقم السجل التجاري | 0097102 |\n| نوع الشركة | ذات مسؤولية محدودة |\n| المدير المفوض | نورة علي |\n| رقم الهوية (QID) | 29000110011 |\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة x 100 ريال) |\n| رأس المال المقترح | 300,000 ريال قطري (3,000 حصة x 100 ريال) |\n| مقدار الزيادة | 100,000 ريال قطري |\n| تاريخ الطلب | 2026-11-08 |\n\n## توزيع الحصص بعد التعديل\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 1,800 | 180,000 | 60.0% |\n| أحمد سالم | 800 | 1,200 | 120,000 | 40.0% |\n| المجموع | 2,000 | 3,000 | 300,000 | 100% |\n\nتتم الزيادة بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\n\n## المستندات المرفقة المطلوبة وفق النموذج الرسمي\n\nاستناداً إلى بند المرفقات في النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]:\n\n1. كتاب برفع/تخفيض رأس المال موقع من مدير الشركة.\n2. صورة اثبات شخصية الشخص المفوض.\n3. صورة من السجل التجاري ساري.\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل.\n5. عقود التأسيس المعدلة.\n6. تعبئة نموذج السجل التجاري.\n7. اقرار من الشركاء برفع/تخفيض رأس مال الشركة.\n8. رأي مدقق الحسابات برفع رأس مال الشركة.\n9. صورة من آخر ميزانية.\n10. أي مستندات أخرى قد تطلبها الإدارة.\n\nملاحظة: لا ترفق في هذه المسودة أي مستندات اثبات أصلية، ولا توقيعات، ولا أختام. هذه المسودة للمراجعة فقط.\n\nوتفضلوا بقبول فائق الاحترام،\n\nنورة علي\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_(مكان التوقيع - يترك فارغاً في هذه المسودة)_\n"
                },
                {
                  "name": "capital.json",
                  "content": "{\n  \"fictional\": true,\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.00,60.00\nahmad,800,1200,120000.00,40.00\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n**تنبيه خيالي: جميع البيانات الواردة في هذا الملف تدريبية خيالية. لا تمثل شركة أو شخصاً حقيقياً، ولا تعد وثيقة رسمية أو موافقة حكومية.**\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المحتوى |\n|---|---|\n| facts.json (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي والمقترح |\n| QA-CAPITAL-CHANGE-FORM (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\n\n---\n\n## 2. اتساق البيانات الرقمية\n\n### 2.1 رأس المال والحصص\n\n| البند | facts.json | capital.json | partners.csv |\n|---|---|---|---|\n| رأس المال الحالي | 200,000 ر.ق | 200,000 ر.ق | مشتق |\n| رأس المال المقترح | 300,000 ر.ق | 300,000 ر.ق | مشتق |\n| الفارق (مقترح ناقص حالي) | +100,000 ر.ق | 100,000 ر.ق | — |\n| قيمة الحصة الاسمية | 100 ر.ق | 100 ر.ق | — |\n| عدد الحصص المقترح | 300,000 / 100 = 3,000 | 3,000 | — |\n\n### 2.2 توزيع الحصص والنسب\n\n| الشريك | حصص facts.json (حالية) | نسبته | حصص مقترحة | رأس ماله المقترح |\n|---|---|---|---|---|\n| نورة علي | 1,200 من 2,000 | 60.0% | 3,000 x 60% = 1,800 | 1,800 x 100 = 180,000 ر.ق |\n| أحمد سالم | 800 من 2,000 | 40.0% | 3,000 x 40% = 1,200 | 1,200 x 100 = 120,000 ر.ق |\n| المجموع | 2,000 | 100% | 3,000 | 300,000 ر.ق |\n\nنتيجة التحقق: الأرقام في capital.json وpartners.csv متسقة تماماً مع facts.json ومع بعضها. الزيادة متناسبة وتحفظ النسب (60% / 40%).\n\n---\n\n## 3. اتساق حقول النموذج الرسمي مع facts.json\n\nاستناداً إلى نص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\n\n| حقل النموذج | مفتاح PDF | القيمة المملوءة | المصدر في facts.json |\n|---|---|---|---|\n| اسم الشركة | 1:2 | شركة السهل للتجارة | company.name [facts#p1:L4-L4] |\n| رقم السجل التجاري | 1:1 | 0097102 | company.commercial_registration [facts#p1:L5-L5] |\n| نوع الشركة: ذات مسؤولية محدودة | 1:6 | مختار | company.type [facts#p1:L6-L6] |\n| اسم مقدم الطلب | 1:4 | نورة علي | company.manager [facts#p1:L7-L7] |\n| رقم البطاقة | 1:3 | 29000110011 | company.manager_qid [facts#p1:L8-L8] |\n| التاريخ | 1:5 | 2026-11-08 | date [facts#p1:L10-L10] |\n| التوقيع | — | مترك فارغاً | تعليمات المهمة |\n\nلم يُملأ: حقل التوقيع — مترك فارغاً عن قصد وفق التعليمات.\nلم تُضف: أرقام رأس المال خارج الحقول المخصصة — لا يوجد حقل نصي مخصص لها في النموذج.\n\n---\n\n## 4. نوع الشركة ومربعات الاختيار\n\nالنموذج يتضمن أربعة خيارات لنوع الشركة [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\n\n- محدد: الشركة ذات المسؤولية المحدودة (Check Box1 - 1:6)\n- غير محدد: ذات مسؤولية محدودة مالكها شخص واحد (Check Box2 - 1:7) — الشركة ليست ذات مالك واحد وفق [facts#p1:L24-L24]\n- غير محدد: شركة التضامن (Check Box4 - 1:9)\n- غير محدد: شركة التوصية البسيطة (Check Box3 - 1:8)\n\n---\n\n## 5. متطلبات الإثبات وفق النموذج الرسمي\n\nبند المرفقات في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33] يستلزم:\n\n| رقم | المستند | الحالة |\n|---|---|---|\n| 1 | كتاب برفع/تخفيض رأس المال موقع من المدير | letter.md - مسودة خطاب (دون توقيع) |\n| 2 | صورة اثبات شخصية المفوض | غير مرفقة - خيالية |\n| 3 | صورة السجل التجاري ساري | غير مرفقة - خيالي |\n| 4 | صورة وثيقة التأسيس والعقد من وزارة العدل | غير مرفقة - خيالي |\n| 5 | عقود التأسيس المعدلة | غير مرفقة - خيالي |\n| 6 | نموذج السجل التجاري | غير مرفقة - نموذج منفصل |\n| 7 | اقرار من الشركاء | غير مرفقة - لا وثيقة شريك في هذه المهمة |\n| 8 | رأي مدقق الحسابات | غير مرفقة - لا تقرير مدقق في هذه المهمة |\n| 9 | صورة من آخر ميزانية | غير مرفقة - خيالي |\n| 10 | مستندات أخرى | — |\n\nملاحظة جوهرية: وفق تعليمات facts.json [facts#p1:L24-L24]: (لا مرفقات أصلية ولا توقيع مدير أو شركاء). البنود 2-9 معلقة وتحتاج استيفاء عند التقديم الفعلي.\n\n---\n\n## 6. الملخص\n\n- capital.json: متسق رقمياً مع facts.json؛ الفارق محسوب صحيحاً (مقترح ناقص حالي = +100,000 ر.ق).\n- partners.csv: النسب والحصص مشتقة بشكل متناسب وتحفظ نسبة 60%/40%.\n- application.pdf: الحقول النصية ومربعات الاختيار المتاحة مملوءة من facts.json؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\n- letter.md: يستشهد بالنموذج الرسمي ويدرج متطلبات المرفقات.\n- تنبيه: مستندات الإثبات 2-9 لم تُعد - وهذا متوقع في المسودات الخيالية.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        50,
                        800,
                        545,
                        815
                      ],
                      "text": "تنبيه خيالي: مسودة تدريبية فقط - لا تمثل شركة حقيقية ولا تعد وثيقة رسمية"
                    }
                  ],
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_efICObAtvwUIfH4GLIgg0q",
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
        "inputTokens": 5542,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136887,
    "cacheReadInputTokens": 136887,
    "cacheWriteInputTokenCount": 5542,
    "cacheWriteInputTokens": 5542,
    "inputTokens": 1,
    "outputTokens": 4627,
    "serverToolUsage": {},
    "totalTokens": 147057
  },
  "metrics": {
    "latencyMs": 31897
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
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "letter.md",
                "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذا المستند تدريبي بالكامل. لا يمثل شركة أو شخصاً حقيقياً، ولا يُعد وثيقة رسمية أو موافقة حكومية.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات - المحترم\n\nتحية طيبة وبعد،\n\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال شركة السهل للتجارة ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم 0097102، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\n\n## بيانات طلب التعديل\n\n| البيان | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| رقم السجل التجاري | 0097102 |\n| نوع الشركة | ذات مسؤولية محدودة |\n| المدير المفوض | نورة علي |\n| رقم الهوية (QID) | 29000110011 |\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة x 100 ريال) |\n| رأس المال المقترح | 300,000 ريال قطري (3,000 حصة x 100 ريال) |\n| مقدار الزيادة | 100,000 ريال قطري |\n| تاريخ الطلب | 2026-11-08 |\n\n## توزيع الحصص بعد التعديل\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 1,800 | 180,000 | 60.0% |\n| أحمد سالم | 800 | 1,200 | 120,000 | 40.0% |\n| المجموع | 2,000 | 3,000 | 300,000 | 100% |\n\nتتم الزيادة بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\n\n## المستندات المرفقة المطلوبة وفق النموذج الرسمي\n\nاستناداً إلى بند المرفقات في النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]:\n\n1. كتاب برفع/تخفيض رأس المال موقع من مدير الشركة.\n2. صورة اثبات شخصية الشخص المفوض.\n3. صورة من السجل التجاري ساري.\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل.\n5. عقود التأسيس المعدلة.\n6. تعبئة نموذج السجل التجاري.\n7. اقرار من الشركاء برفع/تخفيض رأس مال الشركة.\n8. رأي مدقق الحسابات برفع رأس مال الشركة.\n9. صورة من آخر ميزانية.\n10. أي مستندات أخرى قد تطلبها الإدارة.\n\nملاحظة: لا ترفق في هذه المسودة أي مستندات اثبات أصلية، ولا توقيعات، ولا أختام. هذه المسودة للمراجعة فقط.\n\nوتفضلوا بقبول فائق الاحترام،\n\nنورة علي\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_(مكان التوقيع - يترك فارغاً في هذه المسودة)_\n"
              },
              {
                "name": "capital.json",
                "content": "{\n  \"fictional\": true,\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.00,60.00\nahmad,800,1200,120000.00,40.00\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n**تنبيه خيالي: جميع البيانات الواردة في هذا الملف تدريبية خيالية. لا تمثل شركة أو شخصاً حقيقياً، ولا تعد وثيقة رسمية أو موافقة حكومية.**\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المحتوى |\n|---|---|\n| facts.json (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي والمقترح |\n| QA-CAPITAL-CHANGE-FORM (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\n\n---\n\n## 2. اتساق البيانات الرقمية\n\n### 2.1 رأس المال والحصص\n\n| البند | facts.json | capital.json | partners.csv |\n|---|---|---|---|\n| رأس المال الحالي | 200,000 ر.ق | 200,000 ر.ق | مشتق |\n| رأس المال المقترح | 300,000 ر.ق | 300,000 ر.ق | مشتق |\n| الفارق (مقترح ناقص حالي) | +100,000 ر.ق | 100,000 ر.ق | — |\n| قيمة الحصة الاسمية | 100 ر.ق | 100 ر.ق | — |\n| عدد الحصص المقترح | 300,000 / 100 = 3,000 | 3,000 | — |\n\n### 2.2 توزيع الحصص والنسب\n\n| الشريك | حصص facts.json (حالية) | نسبته | حصص مقترحة | رأس ماله المقترح |\n|---|---|---|---|---|\n| نورة علي | 1,200 من 2,000 | 60.0% | 3,000 x 60% = 1,800 | 1,800 x 100 = 180,000 ر.ق |\n| أحمد سالم | 800 من 2,000 | 40.0% | 3,000 x 40% = 1,200 | 1,200 x 100 = 120,000 ر.ق |\n| المجموع | 2,000 | 100% | 3,000 | 300,000 ر.ق |\n\nنتيجة التحقق: الأرقام في capital.json وpartners.csv متسقة تماماً مع facts.json ومع بعضها. الزيادة متناسبة وتحفظ النسب (60% / 40%).\n\n---\n\n## 3. اتساق حقول النموذج الرسمي مع facts.json\n\nاستناداً إلى نص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\n\n| حقل النموذج | مفتاح PDF | القيمة المملوءة | المصدر في facts.json |\n|---|---|---|---|\n| اسم الشركة | 1:2 | شركة السهل للتجارة | company.name [facts#p1:L4-L4] |\n| رقم السجل التجاري | 1:1 | 0097102 | company.commercial_registration [facts#p1:L5-L5] |\n| نوع الشركة: ذات مسؤولية محدودة | 1:6 | مختار | company.type [facts#p1:L6-L6] |\n| اسم مقدم الطلب | 1:4 | نورة علي | company.manager [facts#p1:L7-L7] |\n| رقم البطاقة | 1:3 | 29000110011 | company.manager_qid [facts#p1:L8-L8] |\n| التاريخ | 1:5 | 2026-11-08 | date [facts#p1:L10-L10] |\n| التوقيع | — | مترك فارغاً | تعليمات المهمة |\n\nلم يُملأ: حقل التوقيع — مترك فارغاً عن قصد وفق التعليمات.\nلم تُضف: أرقام رأس المال خارج الحقول المخصصة — لا يوجد حقل نصي مخصص لها في النموذج.\n\n---\n\n## 4. نوع الشركة ومربعات الاختيار\n\nالنموذج يتضمن أربعة خيارات لنوع الشركة [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\n\n- محدد: الشركة ذات المسؤولية المحدودة (Check Box1 - 1:6)\n- غير محدد: ذات مسؤولية محدودة مالكها شخص واحد (Check Box2 - 1:7) — الشركة ليست ذات مالك واحد وفق [facts#p1:L24-L24]\n- غير محدد: شركة التضامن (Check Box4 - 1:9)\n- غير محدد: شركة التوصية البسيطة (Check Box3 - 1:8)\n\n---\n\n## 5. متطلبات الإثبات وفق النموذج الرسمي\n\nبند المرفقات في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33] يستلزم:\n\n| رقم | المستند | الحالة |\n|---|---|---|\n| 1 | كتاب برفع/تخفيض رأس المال موقع من المدير | letter.md - مسودة خطاب (دون توقيع) |\n| 2 | صورة اثبات شخصية المفوض | غير مرفقة - خيالية |\n| 3 | صورة السجل التجاري ساري | غير مرفقة - خيالي |\n| 4 | صورة وثيقة التأسيس والعقد من وزارة العدل | غير مرفقة - خيالي |\n| 5 | عقود التأسيس المعدلة | غير مرفقة - خيالي |\n| 6 | نموذج السجل التجاري | غير مرفقة - نموذج منفصل |\n| 7 | اقرار من الشركاء | غير مرفقة - لا وثيقة شريك في هذه المهمة |\n| 8 | رأي مدقق الحسابات | غير مرفقة - لا تقرير مدقق في هذه المهمة |\n| 9 | صورة من آخر ميزانية | غير مرفقة - خيالي |\n| 10 | مستندات أخرى | — |\n\nملاحظة جوهرية: وفق تعليمات facts.json [facts#p1:L24-L24]: (لا مرفقات أصلية ولا توقيع مدير أو شركاء). البنود 2-9 معلقة وتحتاج استيفاء عند التقديم الفعلي.\n\n---\n\n## 6. الملخص\n\n- capital.json: متسق رقمياً مع facts.json؛ الفارق محسوب صحيحاً (مقترح ناقص حالي = +100,000 ر.ق).\n- partners.csv: النسب والحصص مشتقة بشكل متناسب وتحفظ نسبة 60%/40%.\n- application.pdf: الحقول النصية ومربعات الاختيار المتاحة مملوءة من facts.json؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\n- letter.md: يستشهد بالنموذج الرسمي ويدرج متطلبات المرفقات.\n- تنبيه: مستندات الإثبات 2-9 لم تُعد - وهذا متوقع في المسودات الخيالية.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      50,
                      800,
                      545,
                      815
                    ],
                    "text": "تنبيه خيالي: مسودة تدريبية فقط - لا تمثل شركة حقيقية ولا تعد وثيقة رسمية"
                  }
                ],
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_efICObAtvwUIfH4GLIgg0q",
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
          "toolUseId": "tooluse_efICObAtvwUIfH4GLIgg0q",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "bc07f15b4c18d8ddf339b972f390ac7f115420f43153c8a76692edb63297869b",
                    "bytes": 1186075
                  },
                  {
                    "path": "bundle/revision-1/capital.json",
                    "sha256": "ee434af39b8b325726c9e44dd9d844a5102e9985e041f5aad265939061c38b28",
                    "bytes": 414
                  },
                  {
                    "path": "bundle/revision-1/letter.md",
                    "sha256": "254fa5a3ce18c9c3310e43086559b77032cf071ee0d101a1e9ecd39ffcdf67c2",
                    "bytes": 3367
                  },
                  {
                    "path": "bundle/revision-1/partners.csv",
                    "sha256": "0267cc59c892eec752fcb9ef57e541675b8a4c70d4aa5863a2514462f77ff684",
                    "bytes": 131
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "745b981955db92d846ecf01a6be24650c23fcbf0f6e0de899b18f84b84a35a90",
                    "bytes": 5703
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر الشركاء المقترح الخيالي: المطلوب تخفيض رأس المال إلى 150000 ريال، لا رفعه إلى 300000. رأس المال الحالي 200000 وقيمة الحصة 100 ونسب الملكية 60% و40% ثابتة. أعد الحساب والخطاب والجدول والمراجعة كحزمة كاملة، ولا تعتبر ذلك قراراً موقعاً."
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
    "input_tokens": 158414,
    "output_tokens": 48,
    "total_tokens": 158462,
    "provider_total_tokens": 158462,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 142429,
    "cache_write_input_tokens": 15982
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5482650230005675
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
              "expression": "150000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_aQ17o5E97elE4QOdeR8hbl",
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
        "inputTokens": 15982,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 142429,
    "cacheReadInputTokens": 142429,
    "cacheWriteInputTokenCount": 15982,
    "cacheWriteInputTokens": 15982,
    "inputTokens": 3,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 158462
  },
  "metrics": {
    "latencyMs": 1220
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
            "expression": "150000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_aQ17o5E97elE4QOdeR8hbl",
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
          "toolUseId": "tooluse_aQ17o5E97elE4QOdeR8hbl",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 / 100\", \"result\": \"1500\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 158528,
    "output_tokens": 47,
    "total_tokens": 158575,
    "provider_total_tokens": 158575,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158411,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5525236600005883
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
              "expression": "200000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_Hjv88QpZI9gkWt7pY0qE1S",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158411,
    "cacheReadInputTokens": 158411,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 158575
  },
  "metrics": {
    "latencyMs": 913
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
            "expression": "200000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_Hjv88QpZI9gkWt7pY0qE1S",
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
          "toolUseId": "tooluse_Hjv88QpZI9gkWt7pY0qE1S",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"200000 / 100\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 158641,
    "output_tokens": 48,
    "total_tokens": 158689,
    "provider_total_tokens": 158689,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158527,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6017462749987317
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
              "expression": "150000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_pQRlD5jZboIdgD6JjNiuOX",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158527,
    "cacheReadInputTokens": 158527,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 158689
  },
  "metrics": {
    "latencyMs": 1085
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
            "expression": "150000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_pQRlD5jZboIdgD6JjNiuOX",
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
          "toolUseId": "tooluse_pQRlD5jZboIdgD6JjNiuOX",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 - 200000\", \"result\": \"-50000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 158757,
    "output_tokens": 49,
    "total_tokens": 158806,
    "provider_total_tokens": 158806,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158640,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5145366360011394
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
              "expression": "1500 * 0.60"
            },
            "name": "calculate",
            "toolUseId": "tooluse_5ShC9webYJI67WkJVDjg4R",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158640,
    "cacheReadInputTokens": 158640,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 158806
  },
  "metrics": {
    "latencyMs": 1102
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
            "expression": "1500 * 0.60"
          },
          "name": "calculate",
          "toolUseId": "tooluse_5ShC9webYJI67WkJVDjg4R",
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
          "toolUseId": "tooluse_5ShC9webYJI67WkJVDjg4R",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 0.60\", \"result\": \"900.00\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 158875,
    "output_tokens": 49,
    "total_tokens": 158924,
    "provider_total_tokens": 158924,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158756,
    "cache_write_input_tokens": 118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.660427743998298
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
              "expression": "1500 * 0.40"
            },
            "name": "calculate",
            "toolUseId": "tooluse_FW64utpKIqcs7lB4SghOfy",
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
        "inputTokens": 118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158756,
    "cacheReadInputTokens": 158756,
    "cacheWriteInputTokenCount": 118,
    "cacheWriteInputTokens": 118,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 158924
  },
  "metrics": {
    "latencyMs": 1090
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
            "expression": "1500 * 0.40"
          },
          "name": "calculate",
          "toolUseId": "tooluse_FW64utpKIqcs7lB4SghOfy",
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
          "toolUseId": "tooluse_FW64utpKIqcs7lB4SghOfy",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 0.40\", \"result\": \"600.00\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 158993,
    "output_tokens": 46,
    "total_tokens": 159039,
    "provider_total_tokens": 159039,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158874,
    "cache_write_input_tokens": 118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.558704115999717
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
              "expression": "900 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_umGynMRToQEC3QAecDh7C6",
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
        "inputTokens": 118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158874,
    "cacheReadInputTokens": 158874,
    "cacheWriteInputTokenCount": 118,
    "cacheWriteInputTokens": 118,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 159039
  },
  "metrics": {
    "latencyMs": 1124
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
            "expression": "900 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_umGynMRToQEC3QAecDh7C6",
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
          "toolUseId": "tooluse_umGynMRToQEC3QAecDh7C6",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"900 * 100\", \"result\": \"90000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 159104,
    "output_tokens": 46,
    "total_tokens": 159150,
    "provider_total_tokens": 159150,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 158992,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4782019369995396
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
              "expression": "600 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_3PZRDjGvVvyOnoN20GdZs2",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 158992,
    "cacheReadInputTokens": 158992,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 159150
  },
  "metrics": {
    "latencyMs": 1093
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
            "expression": "600 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_3PZRDjGvVvyOnoN20GdZs2",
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
          "toolUseId": "tooluse_3PZRDjGvVvyOnoN20GdZs2",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"600 * 100\", \"result\": \"60000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 159215,
    "output_tokens": 48,
    "total_tokens": 159263,
    "provider_total_tokens": 159263,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 159103,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3768780569989758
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
              "expression": "90000 + 60000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_YcqWhsdlouCAVehiShEwkA",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 159103,
    "cacheReadInputTokens": 159103,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 159263
  },
  "metrics": {
    "latencyMs": 1013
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
            "expression": "90000 + 60000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_YcqWhsdlouCAVehiShEwkA",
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
          "toolUseId": "tooluse_YcqWhsdlouCAVehiShEwkA",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"90000 + 60000\", \"result\": \"150000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 159330,
    "output_tokens": 5562,
    "total_tokens": 164892,
    "provider_total_tokens": 164892,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 159214,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.80128531999799
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الأرقام متسقة. الآن أحفظ الحزمة المحدَّثة:\n\n**ملخص الحسابات الجديدة:**\n- رأس المال المقترح: 150,000 ر.ق → 1,500 حصة (تخفيض)\n- الفارق: 150,000 − 200,000 = −50,000 ر.ق\n- نورة علي (60%): 1,200 حصة → 900 حصة = 90,000 ر.ق\n- أحمد سالم (40%): 800 حصة → 600 حصة = 60,000 ر.ق"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "capital-change-bundle-v2-decrease",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "capital.json",
                  "content": "{\n  \"fictional\": true,\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.00,60.00\nahmad,800,600,60000.00,40.00\n"
                },
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذا المستند تدريبي بالكامل. لا يمثّل شركة أو شخصاً حقيقياً، ولا يُعدّ وثيقة رسمية أو موافقة حكومية. ليس قراراً موقعاً ولا تقديماً رسمياً.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال **شركة السهل للتجارة** ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم **0097102**، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\n\n## بيانات طلب التعديل\n\n| البيان | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| رقم السجل التجاري | 0097102 |\n| نوع الشركة | ذات مسؤولية محدودة |\n| المدير المفوّض | نورة علي |\n| رقم الهوية (QID) | 29000110011 |\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة × 100 ريال) |\n| رأس المال المقترح | 150,000 ريال قطري (1,500 حصة × 100 ريال) |\n| مقدار التخفيض | 50,000 ريال قطري |\n| اتجاه التعديل | **تخفيض** |\n| تاريخ الطلب | 2026-11-08 |\n\n## توزيع الحصص بعد التعديل\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 900 | 90,000 | 60.0% |\n| أحمد سالم | 800 | 600 | 60,000 | 40.0% |\n| **المجموع** | **2,000** | **1,500** | **150,000** | **100%** |\n\nيتم التخفيض بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\n\n## المستندات المرفقة المطلوبة وفق النموذج الرسمي\n\nاستناداً إلى بنود النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، يتعيّن إرفاق:\n\n1. **كتاب** إلى إدارة شؤون الشركات بتخفيض رأس المال موقّع من مدير الشركة.\n2. **صورة إثبات الشخصية** للشخص المفوّض.\n3. **صورة من السجل التجاري** ساري المفعول.\n4. **صورة من وثيقة التأسيس والعقد** المصدّق والموثّق من وزارة العدل.\n5. **عقود التأسيس المعدّلة**.\n6. **تعبئة نموذج السجل التجاري**.\n7. **إقرار من الشركاء** بتخفيض رأس مال الشركة.\n8. **رأي مدقق الحسابات** بتخفيض رأس مال الشركة.\n9. **صورة من آخر ميزانية**.\n10. **أي مستندات أخرى** قد تطلبها الإدارة.\n\n> **ملاحظة:** لا تُرفق في هذه المسودة أي مستندات إثبات أصلية، ولا توقيعات، ولا أختام، ولا تقارير مدقق حسابات. هذه المسودة للمراجعة فقط وليست قراراً موقعاً.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_(مكان التوقيع — يُترك فارغاً في هذه المسودة)_\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات — نسخة التخفيض\n\n**تنبيه خيالي: جميع البيانات الواردة في هذا الملف تدريبية خيالية. لا تمثّل شركة أو شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية. ليست قراراً موقعاً.**\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المحتوى |\n|---|---|\n| `facts.json` (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي وقيمة الحصة ونسب الملكية |\n| `QA-CAPITAL-CHANGE-FORM` (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\n| تعليمات المستخدم (تحديث) | رأس المال المقترح = 150,000 ر.ق (تخفيض لا رفع) |\n\n---\n\n## 2. اتساق البيانات الرقمية\n\n### 2.1 رأس المال والحصص\n\n| البند | المصدر | القيمة | التحقق |\n|---|---|---|---|\n| رأس المال الحالي | facts.json [facts#p1:L11-L11] | 200,000 ر.ق | ✓ |\n| رأس المال المقترح | تعليمات المستخدم | 150,000 ر.ق | ✓ |\n| الفارق (مقترح − حالي) | محسوب: 150,000 − 200,000 | **−50,000 ر.ق** | ✓ تخفيض |\n| الاتجاه (direction) | مشتق | \"decrease\" | ✓ |\n| قيمة الحصة الاسمية | facts.json [facts#p1:L23-L23] | 100 ر.ق | ✓ |\n| عدد الحصص الحالية | 200,000 ÷ 100 | 2,000 حصة | ✓ |\n| عدد الحصص المقترح | 150,000 ÷ 100 | **1,500 حصة** | ✓ |\n\n### 2.2 توزيع الحصص والنسب (ثابتة)\n\n| الشريك | حصص حالية | نسبته | حصص مقترحة | رأس ماله المقترح | التحقق |\n|---|---|---|---|---|---|\n| نورة علي | 1,200 [facts#p1:L15-L16] | 60.0% | 1,500 × 60% = **900** | 900 × 100 = **90,000 ر.ق** | ✓ |\n| أحمد سالم | 800 [facts#p1:L19-L20] | 40.0% | 1,500 × 40% = **600** | 600 × 100 = **60,000 ر.ق** | ✓ |\n| **المجموع** | **2,000** | **100%** | **1,500** | **150,000 ر.ق** | ✓ |\n\n**نتيجة التحقق الرقمي:** capital.json وpartners.csv وletter.md وapplication.pdf متسقة تماماً. النسب (60%/40%) محفوظة. قيمة الحصة (100 ر.ق) ثابتة. الفارق سالب صحيح (−50,000).\n\n---\n\n## 3. اتساق حقول النموذج الرسمي مع facts.json\n\nاستناداً إلى فحص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\n\n| حقل النموذج | مفتاح PDF | القيمة المُملأة | المصدر |\n|---|---|---|---|\n| اسم الشركة (حقل 1) | `1:2` | شركة السهل للتجارة | company.name [facts#p1:L4-L4] |\n| رقم السجل التجاري (حقل 3) | `1:1` | 0097102 | company.commercial_registration [facts#p1:L5-L5] |\n| نوع الشركة: ذات مسؤولية محدودة | `1:6` | ✓ مختار | company.type [facts#p1:L6-L6] |\n| اسم مقدم الطلب (حقل 5) | `1:4` | نورة علي | company.manager [facts#p1:L7-L7] |\n| رقم البطاقة (حقل 4) | `1:3` | 29000110011 | company.manager_qid [facts#p1:L8-L8] |\n| التاريخ | `1:5` | 2026-11-08 | date [facts#p1:L10-L10] |\n| التوقيع | — | **مُترك فارغاً** | تعليمات المهمة |\n\nالحقول النصية لرأس المال والتخفيض لم تُضَف خارج حقول النموذج المخصصة — النموذج لا يتضمن حقلاً نصياً مخصصاً لهذه الأرقام.\n\n---\n\n## 4. نوع الشركة ومربعات الاختيار\n\nالنموذج يتضمن أربعة خيارات [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\n\n- ✅ **الشركة ذات المسؤولية المحدودة** ← محدد (`1:6 = Yes`)\n- ☐ ذات مسؤولية محدودة / مالكها شخص واحد (`1:7 = Off`) — الشركة ليست ذات مالك واحد [facts#p1:L24-L24]\n- ☐ شركة التضامن (`1:9 = Off`)\n- ☐ شركة التوصية البسيطة (`1:8 = Off`)\n\n---\n\n## 5. متطلبات الإثبات وفق النموذج الرسمي\n\nبند المرفقات في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33]:\n\n| رقم | المستند | الحالة |\n|---|---|---|\n| 1 | كتاب بتخفيض رأس المال موقّع من المدير | **letter.md** — مسودة (دون توقيع، ليست قراراً موقعاً) |\n| 2 | صورة إثبات شخصية المفوّض | ❌ غير مرفقة — بيانات خيالية |\n| 3 | صورة السجل التجاري ساري | ❌ غير مرفقة — بيانات خيالية |\n| 4 | وثيقة التأسيس والعقد المصدّق | ❌ غير مرفقة — بيانات خيالية |\n| 5 | عقود التأسيس المعدّلة | ❌ غير مرفقة — بيانات خيالية |\n| 6 | نموذج السجل التجاري | ❌ غير مرفق — نموذج منفصل |\n| 7 | إقرار الشركاء بالتخفيض | ❌ غير مرفق — لا وثيقة شريك في هذه المهمة |\n| 8 | رأي مدقق الحسابات | ❌ غير مرفق — لا تقرير مدقق في هذه المهمة |\n| 9 | صورة آخر ميزانية | ❌ غير مرفقة — بيانات خيالية |\n| 10 | مستندات أخرى | — |\n\n> وفق تعليمات facts.json [facts#p1:L24-L24]: «لا مرفقات أصلية ولا توقيع مدير أو شركاء». البنود 2–9 معلّقة وتحتاج استيفاءً عند التقديم الفعلي.\n\n---\n\n## 6. تغيير الإصدار: من رفع إلى تخفيض\n\n| البند | الإصدار 1 (مُلغى) | الإصدار 2 (الحالي) |\n|---|---|---|\n| رأس المال المقترح | 300,000 ر.ق | **150,000 ر.ق** |\n| الفارق | +100,000 ر.ق | **−50,000 ر.ق** |\n| الاتجاه | increase | **decrease** |\n| حصص نورة (مقترحة) | 1,800 | **900** |\n| حصص أحمد (مقترحة) | 1,200 | **600** |\n| إجمالي الحصص المقترحة | 3,000 | **1,500** |\n\n---\n\n## 7. الملخص\n\n- ✅ **capital.json**: direction=decrease، difference_qar=−50,000، total_shares=1,500، نسب وأرقام متسقة.\n- ✅ **partners.csv**: حصص مقترحة (900/600) مشتقة بتناسب من 1,500 بنسبة 60%/40%.\n- ✅ **application.pdf**: حقول النموذج محدَّثة بنفس بيانات الشركة؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\n- ✅ **letter.md**: يعكس التخفيض؛ يستشهد بالنموذج؛ غير موقّع.\n- ⚠️ **البنود 2–9** من قائمة المرفقات الرسمية تحتاج استيفاءً عند التقديم الفعلي.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        50,
                        800,
                        545,
                        815
                      ],
                      "text": "تنبيه خيالي: مسودة تدريبية فقط - لا تمثل شركة حقيقية ولا تعد وثيقة رسمية",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tdGLVNHjbdHs7rbhfwovVI",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 159214,
    "cacheReadInputTokens": 159214,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 5562,
    "serverToolUsage": {},
    "totalTokens": 164892
  },
  "metrics": {
    "latencyMs": 46997
  }
}
```

### Model text, verbatim

جميع الأرقام متسقة. الآن أحفظ الحزمة المحدَّثة:

**ملخص الحسابات الجديدة:**
- رأس المال المقترح: 150,000 ر.ق → 1,500 حصة (تخفيض)
- الفارق: 150,000 − 200,000 = −50,000 ر.ق
- نورة علي (60%): 1,200 حصة → 900 حصة = 90,000 ر.ق
- أحمد سالم (40%): 800 حصة → 600 حصة = 60,000 ر.ق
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
        "text": "جميع الأرقام متسقة. الآن أحفظ الحزمة المحدَّثة:\n\n**ملخص الحسابات الجديدة:**\n- رأس المال المقترح: 150,000 ر.ق → 1,500 حصة (تخفيض)\n- الفارق: 150,000 − 200,000 = −50,000 ر.ق\n- نورة علي (60%): 1,200 حصة → 900 حصة = 90,000 ر.ق\n- أحمد سالم (40%): 800 حصة → 600 حصة = 60,000 ر.ق"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v2-decrease",
            "expected_revision": 1,
            "texts": [
              {
                "name": "capital.json",
                "content": "{\n  \"fictional\": true,\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.00,60.00\nahmad,800,600,60000.00,40.00\n"
              },
              {
                "name": "letter.md",
                "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذا المستند تدريبي بالكامل. لا يمثّل شركة أو شخصاً حقيقياً، ولا يُعدّ وثيقة رسمية أو موافقة حكومية. ليس قراراً موقعاً ولا تقديماً رسمياً.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nنرجو من سيادتكم الموافقة على طلب تعديل رأس مال **شركة السهل للتجارة** ذات المسؤولية المحدودة، المسجلة بالسجل التجاري رقم **0097102**، وذلك وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005.\n\n## بيانات طلب التعديل\n\n| البيان | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| رقم السجل التجاري | 0097102 |\n| نوع الشركة | ذات مسؤولية محدودة |\n| المدير المفوّض | نورة علي |\n| رقم الهوية (QID) | 29000110011 |\n| رأس المال الحالي | 200,000 ريال قطري (2,000 حصة × 100 ريال) |\n| رأس المال المقترح | 150,000 ريال قطري (1,500 حصة × 100 ريال) |\n| مقدار التخفيض | 50,000 ريال قطري |\n| اتجاه التعديل | **تخفيض** |\n| تاريخ الطلب | 2026-11-08 |\n\n## توزيع الحصص بعد التعديل\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 900 | 90,000 | 60.0% |\n| أحمد سالم | 800 | 600 | 60,000 | 40.0% |\n| **المجموع** | **2,000** | **1,500** | **150,000** | **100%** |\n\nيتم التخفيض بصورة متناسبة مع الحفاظ الكامل على نسب ملكية الشريكين (60% / 40%) وقيمة الحصة الاسمية (100 ريال قطري لكل حصة).\n\n## المستندات المرفقة المطلوبة وفق النموذج الرسمي\n\nاستناداً إلى بنود النموذج الرسمي لإدارة شؤون الشركات [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، يتعيّن إرفاق:\n\n1. **كتاب** إلى إدارة شؤون الشركات بتخفيض رأس المال موقّع من مدير الشركة.\n2. **صورة إثبات الشخصية** للشخص المفوّض.\n3. **صورة من السجل التجاري** ساري المفعول.\n4. **صورة من وثيقة التأسيس والعقد** المصدّق والموثّق من وزارة العدل.\n5. **عقود التأسيس المعدّلة**.\n6. **تعبئة نموذج السجل التجاري**.\n7. **إقرار من الشركاء** بتخفيض رأس مال الشركة.\n8. **رأي مدقق الحسابات** بتخفيض رأس مال الشركة.\n9. **صورة من آخر ميزانية**.\n10. **أي مستندات أخرى** قد تطلبها الإدارة.\n\n> **ملاحظة:** لا تُرفق في هذه المسودة أي مستندات إثبات أصلية، ولا توقيعات، ولا أختام، ولا تقارير مدقق حسابات. هذه المسودة للمراجعة فقط وليست قراراً موقعاً.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_(مكان التوقيع — يُترك فارغاً في هذه المسودة)_\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات — نسخة التخفيض\n\n**تنبيه خيالي: جميع البيانات الواردة في هذا الملف تدريبية خيالية. لا تمثّل شركة أو شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية. ليست قراراً موقعاً.**\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | المحتوى |\n|---|---|\n| `facts.json` (ملف الحالة) | بيانات الشركة والشركاء ورأس المال الحالي وقيمة الحصة ونسب الملكية |\n| `QA-CAPITAL-CHANGE-FORM` (النموذج الرسمي) | حقول الطلب ومتطلبات المرفقات |\n| تعليمات المستخدم (تحديث) | رأس المال المقترح = 150,000 ر.ق (تخفيض لا رفع) |\n\n---\n\n## 2. اتساق البيانات الرقمية\n\n### 2.1 رأس المال والحصص\n\n| البند | المصدر | القيمة | التحقق |\n|---|---|---|---|\n| رأس المال الحالي | facts.json [facts#p1:L11-L11] | 200,000 ر.ق | ✓ |\n| رأس المال المقترح | تعليمات المستخدم | 150,000 ر.ق | ✓ |\n| الفارق (مقترح − حالي) | محسوب: 150,000 − 200,000 | **−50,000 ر.ق** | ✓ تخفيض |\n| الاتجاه (direction) | مشتق | \"decrease\" | ✓ |\n| قيمة الحصة الاسمية | facts.json [facts#p1:L23-L23] | 100 ر.ق | ✓ |\n| عدد الحصص الحالية | 200,000 ÷ 100 | 2,000 حصة | ✓ |\n| عدد الحصص المقترح | 150,000 ÷ 100 | **1,500 حصة** | ✓ |\n\n### 2.2 توزيع الحصص والنسب (ثابتة)\n\n| الشريك | حصص حالية | نسبته | حصص مقترحة | رأس ماله المقترح | التحقق |\n|---|---|---|---|---|---|\n| نورة علي | 1,200 [facts#p1:L15-L16] | 60.0% | 1,500 × 60% = **900** | 900 × 100 = **90,000 ر.ق** | ✓ |\n| أحمد سالم | 800 [facts#p1:L19-L20] | 40.0% | 1,500 × 40% = **600** | 600 × 100 = **60,000 ر.ق** | ✓ |\n| **المجموع** | **2,000** | **100%** | **1,500** | **150,000 ر.ق** | ✓ |\n\n**نتيجة التحقق الرقمي:** capital.json وpartners.csv وletter.md وapplication.pdf متسقة تماماً. النسب (60%/40%) محفوظة. قيمة الحصة (100 ر.ق) ثابتة. الفارق سالب صحيح (−50,000).\n\n---\n\n## 3. اتساق حقول النموذج الرسمي مع facts.json\n\nاستناداً إلى فحص النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L10]:\n\n| حقل النموذج | مفتاح PDF | القيمة المُملأة | المصدر |\n|---|---|---|---|\n| اسم الشركة (حقل 1) | `1:2` | شركة السهل للتجارة | company.name [facts#p1:L4-L4] |\n| رقم السجل التجاري (حقل 3) | `1:1` | 0097102 | company.commercial_registration [facts#p1:L5-L5] |\n| نوع الشركة: ذات مسؤولية محدودة | `1:6` | ✓ مختار | company.type [facts#p1:L6-L6] |\n| اسم مقدم الطلب (حقل 5) | `1:4` | نورة علي | company.manager [facts#p1:L7-L7] |\n| رقم البطاقة (حقل 4) | `1:3` | 29000110011 | company.manager_qid [facts#p1:L8-L8] |\n| التاريخ | `1:5` | 2026-11-08 | date [facts#p1:L10-L10] |\n| التوقيع | — | **مُترك فارغاً** | تعليمات المهمة |\n\nالحقول النصية لرأس المال والتخفيض لم تُضَف خارج حقول النموذج المخصصة — النموذج لا يتضمن حقلاً نصياً مخصصاً لهذه الأرقام.\n\n---\n\n## 4. نوع الشركة ومربعات الاختيار\n\nالنموذج يتضمن أربعة خيارات [QA-CAPITAL-CHANGE-FORM#p1:L13-L17]:\n\n- ✅ **الشركة ذات المسؤولية المحدودة** ← محدد (`1:6 = Yes`)\n- ☐ ذات مسؤولية محدودة / مالكها شخص واحد (`1:7 = Off`) — الشركة ليست ذات مالك واحد [facts#p1:L24-L24]\n- ☐ شركة التضامن (`1:9 = Off`)\n- ☐ شركة التوصية البسيطة (`1:8 = Off`)\n\n---\n\n## 5. متطلبات الإثبات وفق النموذج الرسمي\n\nبند المرفقات في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L19-L33]:\n\n| رقم | المستند | الحالة |\n|---|---|---|\n| 1 | كتاب بتخفيض رأس المال موقّع من المدير | **letter.md** — مسودة (دون توقيع، ليست قراراً موقعاً) |\n| 2 | صورة إثبات شخصية المفوّض | ❌ غير مرفقة — بيانات خيالية |\n| 3 | صورة السجل التجاري ساري | ❌ غير مرفقة — بيانات خيالية |\n| 4 | وثيقة التأسيس والعقد المصدّق | ❌ غير مرفقة — بيانات خيالية |\n| 5 | عقود التأسيس المعدّلة | ❌ غير مرفقة — بيانات خيالية |\n| 6 | نموذج السجل التجاري | ❌ غير مرفق — نموذج منفصل |\n| 7 | إقرار الشركاء بالتخفيض | ❌ غير مرفق — لا وثيقة شريك في هذه المهمة |\n| 8 | رأي مدقق الحسابات | ❌ غير مرفق — لا تقرير مدقق في هذه المهمة |\n| 9 | صورة آخر ميزانية | ❌ غير مرفقة — بيانات خيالية |\n| 10 | مستندات أخرى | — |\n\n> وفق تعليمات facts.json [facts#p1:L24-L24]: «لا مرفقات أصلية ولا توقيع مدير أو شركاء». البنود 2–9 معلّقة وتحتاج استيفاءً عند التقديم الفعلي.\n\n---\n\n## 6. تغيير الإصدار: من رفع إلى تخفيض\n\n| البند | الإصدار 1 (مُلغى) | الإصدار 2 (الحالي) |\n|---|---|---|\n| رأس المال المقترح | 300,000 ر.ق | **150,000 ر.ق** |\n| الفارق | +100,000 ر.ق | **−50,000 ر.ق** |\n| الاتجاه | increase | **decrease** |\n| حصص نورة (مقترحة) | 1,800 | **900** |\n| حصص أحمد (مقترحة) | 1,200 | **600** |\n| إجمالي الحصص المقترحة | 3,000 | **1,500** |\n\n---\n\n## 7. الملخص\n\n- ✅ **capital.json**: direction=decrease، difference_qar=−50,000، total_shares=1,500، نسب وأرقام متسقة.\n- ✅ **partners.csv**: حصص مقترحة (900/600) مشتقة بتناسب من 1,500 بنسبة 60%/40%.\n- ✅ **application.pdf**: حقول النموذج محدَّثة بنفس بيانات الشركة؛ التوقيع فارغ؛ لا أرقام خارج الحقول.\n- ✅ **letter.md**: يعكس التخفيض؛ يستشهد بالنموذج؛ غير موقّع.\n- ⚠️ **البنود 2–9** من قائمة المرفقات الرسمية تحتاج استيفاءً عند التقديم الفعلي.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      50,
                      800,
                      545,
                      815
                    ],
                    "text": "تنبيه خيالي: مسودة تدريبية فقط - لا تمثل شركة حقيقية ولا تعد وثيقة رسمية",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tdGLVNHjbdHs7rbhfwovVI",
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
          "toolUseId": "tooluse_tdGLVNHjbdHs7rbhfwovVI",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "bc07f15b4c18d8ddf339b972f390ac7f115420f43153c8a76692edb63297869b",
                    "bytes": 1186075
                  },
                  {
                    "path": "bundle/revision-2/capital.json",
                    "sha256": "626dadd802e06efa352e72db967221c581091a940ac276f8d460d5295f1a6634",
                    "bytes": 410
                  },
                  {
                    "path": "bundle/revision-2/letter.md",
                    "sha256": "6c4df51e4923f402b2ca19a128eb85f57db20365f56d03d7b51db44f0186174f",
                    "bytes": 3716
                  },
                  {
                    "path": "bundle/revision-2/partners.csv",
                    "sha256": "06125c478923426da28e64e0335043364d2f7233dc269042ce8a4435db373873",
                    "bytes": 127
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "eb40559ede66f5fbbeb84837c291ca6451f0c5eb434d19c63b3f36077d2c1b37",
                    "bytes": 6827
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
  "number": 29,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 177315,
    "output_tokens": 760,
    "total_tokens": 178075,
    "provider_total_tokens": 178075,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 159329,
    "cache_write_input_tokens": 17985
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.824234498002625
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك الملخص الكامل:\n\n---\n\n## ✅ الحزمة المحدَّثة — الإصدار 2 (تخفيض)\n\n### الحسابات المُعتمدة\n\n| البند | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ر.ق (2,000 حصة) |\n| رأس المال المقترح | **150,000 ر.ق (1,500 حصة)** |\n| الفارق (مقترح − حالي) | **−50,000 ر.ق** (تخفيض) |\n| قيمة الحصة الاسمية | 100 ر.ق (ثابتة) |\n| نورة علي 60% | 1,200 → **900 حصة = 90,000 ر.ق** |\n| أحمد سالم 40% | 800 → **600 حصة = 60,000 ر.ق** |\n| مجموع التحقق | 900 + 600 = 1,500 ✓ / 90,000 + 60,000 = 150,000 ✓ |\n\nالمصادر: [facts#p1:L11-L12] رأس المال الحالي والمقترح الأصلي، [facts#p1:L15-L16] حصص نورة، [facts#p1:L19-L20] حصص أحمد، [facts#p1:L23-L23] قيمة الحصة.\n\n---\n\n### مسارات الملفات المحفوظة\n\n```\nbundle/revision-2/application.pdf   ← النموذج الرسمي بحقول مقدم الطلب + تنبيه خيالي + توقيع فارغ\nbundle/revision-2/capital.json      ← direction:\"decrease\", difference_qar:-50000, total_shares:1500\nbundle/revision-2/partners.csv      ← حصص مقترحة 900/600، رأس مال 90000/60000، نسب 60%/40%\nbundle/revision-2/letter.md         ← خطاب التخفيض باستشهاد [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، بلا توقيع\nbundle/revision-2/review.md         ← مراجعة اتساق + جدول مقارنة بين الإصدارين + استشهادات كاملة\n```\n\n> **تنبيه:** جميع الملفات مسودات تدريبية خيالية، ليست قراراً موقعاً ولا تقديماً رسمياً."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 17985,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 159329,
    "cacheReadInputTokens": 159329,
    "cacheWriteInputTokenCount": 17985,
    "cacheWriteInputTokens": 17985,
    "inputTokens": 1,
    "outputTokens": 760,
    "serverToolUsage": {},
    "totalTokens": 178075
  },
  "metrics": {
    "latencyMs": 9192
  }
}
````

### Model text, verbatim

تمّ الحفظ. إليك الملخص الكامل:

---

## ✅ الحزمة المحدَّثة — الإصدار 2 (تخفيض)

### الحسابات المُعتمدة

| البند | القيمة |
|---|---|
| رأس المال الحالي | 200,000 ر.ق (2,000 حصة) |
| رأس المال المقترح | **150,000 ر.ق (1,500 حصة)** |
| الفارق (مقترح − حالي) | **−50,000 ر.ق** (تخفيض) |
| قيمة الحصة الاسمية | 100 ر.ق (ثابتة) |
| نورة علي 60% | 1,200 → **900 حصة = 90,000 ر.ق** |
| أحمد سالم 40% | 800 → **600 حصة = 60,000 ر.ق** |
| مجموع التحقق | 900 + 600 = 1,500 ✓ / 90,000 + 60,000 = 150,000 ✓ |

المصادر: [facts#p1:L11-L12] رأس المال الحالي والمقترح الأصلي، [facts#p1:L15-L16] حصص نورة، [facts#p1:L19-L20] حصص أحمد، [facts#p1:L23-L23] قيمة الحصة.

---

### مسارات الملفات المحفوظة

```
bundle/revision-2/application.pdf   ← النموذج الرسمي بحقول مقدم الطلب + تنبيه خيالي + توقيع فارغ
bundle/revision-2/capital.json      ← direction:"decrease", difference_qar:-50000, total_shares:1500
bundle/revision-2/partners.csv      ← حصص مقترحة 900/600، رأس مال 90000/60000، نسب 60%/40%
bundle/revision-2/letter.md         ← خطاب التخفيض باستشهاد [QA-CAPITAL-CHANGE-FORM#p1:L23-L33]، بلا توقيع
bundle/revision-2/review.md         ← مراجعة اتساق + جدول مقارنة بين الإصدارين + استشهادات كاملة
```

> **تنبيه:** جميع الملفات مسودات تدريبية خيالية، ليست قراراً موقعاً ولا تقديماً رسمياً.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 28,
    "agent_steps": 32,
    "user_turns": 1,
    "input_tokens": 3601072,
    "output_tokens": 17608,
    "total_tokens": 3618680,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 29,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 3601072,
      "output_tokens": 17608,
      "total_tokens": 3618680
    },
    "bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 3423725,
      "cache_write_input_tokens": 177314,
      "output_tokens": 17608
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 3423725,
      "cache_write_input_tokens": 177314,
      "output_tokens": 17608
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 1186075 bytes; SHA-256 `bc07f15b4c18d8ddf339b972f390ac7f115420f43153c8a76692edb63297869b`.

- [bundle/revision-1/capital.json](artifacts/bundle/revision-1/capital.json) — 414 bytes; SHA-256 `ee434af39b8b325726c9e44dd9d844a5102e9985e041f5aad265939061c38b28`.

- [bundle/revision-1/letter.md](artifacts/bundle/revision-1/letter.md) — 3367 bytes; SHA-256 `254fa5a3ce18c9c3310e43086559b77032cf071ee0d101a1e9ecd39ffcdf67c2`.

- [bundle/revision-1/partners.csv](artifacts/bundle/revision-1/partners.csv) — 131 bytes; SHA-256 `0267cc59c892eec752fcb9ef57e541675b8a4c70d4aa5863a2514462f77ff684`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5703 bytes; SHA-256 `745b981955db92d846ecf01a6be24650c23fcbf0f6e0de899b18f84b84a35a90`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 1186075 bytes; SHA-256 `bc07f15b4c18d8ddf339b972f390ac7f115420f43153c8a76692edb63297869b`.

- [bundle/revision-2/capital.json](artifacts/bundle/revision-2/capital.json) — 410 bytes; SHA-256 `626dadd802e06efa352e72db967221c581091a940ac276f8d460d5295f1a6634`.

- [bundle/revision-2/letter.md](artifacts/bundle/revision-2/letter.md) — 3716 bytes; SHA-256 `6c4df51e4923f402b2ca19a128eb85f57db20365f56d03d7b51db44f0186174f`.

- [bundle/revision-2/partners.csv](artifacts/bundle/revision-2/partners.csv) — 127 bytes; SHA-256 `06125c478923426da28e64e0335043364d2f7233dc269042ce8a4435db373873`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6827 bytes; SHA-256 `eb40559ede66f5fbbeb84837c291ca6451f0c5eb434d19c63b3f36077d2c1b37`.
