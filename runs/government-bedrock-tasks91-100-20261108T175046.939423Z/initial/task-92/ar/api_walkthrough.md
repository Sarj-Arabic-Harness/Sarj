# Exact Bedrock Converse walkthrough — GOV-TA-JO-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-013-ar",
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
    "tools_sha256": "b9e8be0a6ca2c7167d3a38b775fd6f6b7c252946d3198137ab5f95aa59b9d5b8",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "84dd0e7c445dbf9ddebb1fa1e5c96440cb11b3fa38e3f942b6035e9e06c492e0",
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
  "thinking": "provider_default_no_explicit_override",
  "browser_replay": {
    "engine": "Chromium 154.0.8037.57 built on Debian GNU/Linux 13 (trixie)",
    "playwright": "1.56.0",
    "mode": "static_retained_html_chromium_no_live_backend"
  }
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
        "name": "browser_open",
        "description": "افتح في Chromium صفحة بداية محفوظة أو رابط HTML سبق رصده. يعرض HTML الأصلي الثابت مع تعطيل البرامج النصية والملفات الخارجية؛ لا توجد خدمة حكومية حية. يعيد نص الصفحة وروابطها على دفعات. الوجهة غير المحفوظة تعيد خطأ دون إنشاء محتوى.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "url": {
                "type": "string",
                "description": "الرابط العام الدقيق."
              }
            },
            "required": [
              "url"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_observe",
        "description": "افحص DOM الصفحة الحالية. يمكنك ترشيح نص الرابط أو تسميته أو عنوانه بمقطع حرفي؛ offset وlimit يقسمان النتائج. مراجع الروابط تخص الصفحة الحالية. النص محدود بـ12000 حرف؛ توفر read_document الأسطر الميكانيكية الكاملة بعد زيارة المصدر أو تنزيله.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "offset": {
                "type": "integer",
                "minimum": 0
              },
              "limit": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              },
              "query": {
                "type": "string",
                "description": "مقطع حرفي لترشيح الروابط دون تمييز حالة الأحرف."
              }
            },
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_follow",
        "description": "انقر رابط HTML مرصوداً باستخدام مرجعه في DOM الحالي. توجه الروابط التي تفتح تبويباً جديداً إلى هذا التبويب. تتاح الوجهات المحفوظة فقط.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "مرجع الرابط المرصود في DOM."
              }
            },
            "required": [
              "ref"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_download",
        "description": "نزّل رابط ملف مرصود عبر Chromium إلى مساحة العمل المحلية. تتحقق الأداة من مطابقة البايتات للأصل الكامل. بعدها يمكن قراءة النص بأداة read_document ونسخ الملف بأداة save_bundle.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\"},\"path\":{\"type\":\"string\"},\"sha256\":{\"type\":\"string\"},\"bytes\":{\"type\":\"integer\"},\"url\":{\"type\":\"string\"}},\"required\":[\"document_id\",\"path\",\"sha256\",\"bytes\",\"url\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "مرجع رابط الملف المرصود."
              }
            },
            "required": [
              "ref"
            ],
            "additionalProperties": false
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
        "name": "inspect_case_pdf",
        "description": "افحص صفحة كاملة من مسودة PDF خيالية مسجلة: النص الأصلي وقيم الحقول وخياراتها وإحداثياتها. للقراءة فقط؛ ليست نموذجاً حكومياً أصلياً ولا فهماً بصرياً.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              }
            },
            "required": [
              "file_id",
              "page"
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
        "text": "ابدأ من دليل النماذج الرسمي المحفوظ في المتصفح، واكتشف ونزّل منه نموذج البطاقة الشخصية المناسب. اقرأ facts.json وافحص received_draft.pdf كاملين؛ قارن الأسماء العربية والإنجليزية والهوية والعنوان وسائر البيانات، ثم أنشئ identity_request.pdf من الأصل الرسمي مع جميع بيانات مقدم الطلب المنطبقة. لا تخمّن تهجئة الأسماء ولا تستخدم المسودة الخاطئة كأصل. اترك الصورة والتوقيع والحقول الرسمية فارغة وضع تنبيه البيانات الخيالية في فراغ. أرفق review.md بالعربية يشرح الفروق والنواقص مع أدلة من النموذج. طبّق أي تحديث لاحق، وافحص الملف المصحح المحفوظ، وأعطني مسارات الحزمة؛ لا إرسال أو إثبات أهلية."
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
    "input_tokens": 18861,
    "output_tokens": 28,
    "total_tokens": 18889,
    "provider_total_tokens": 18889,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 18858
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4706805819987494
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
            "toolUseId": "tooluse_mTsRdOtOJcwreqwonclmNv",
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
        "inputTokens": 18858,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 18858,
    "cacheWriteInputTokens": 18858,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 18889
  },
  "metrics": {
    "latencyMs": 999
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
          "toolUseId": "tooluse_mTsRdOtOJcwreqwonclmNv",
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
          "toolUseId": "tooluse_mTsRdOtOJcwreqwonclmNv",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"facts_location\": \"facts.json هو سجل الحالة المعتمد؛ received_draft.pdf مسودة خيالية للمراجعة لا إثبات هوية.\"}"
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
    "input_tokens": 19174,
    "output_tokens": 29,
    "total_tokens": 19203,
    "provider_total_tokens": 19203,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18858,
    "cache_write_input_tokens": 315
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3248223020018486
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
            "toolUseId": "tooluse_rGnQtNnK4BHFXeETz35gkU",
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
        "inputTokens": 315,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18858,
    "cacheReadInputTokens": 18858,
    "cacheWriteInputTokenCount": 315,
    "cacheWriteInputTokens": 315,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 19203
  },
  "metrics": {
    "latencyMs": 853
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
          "toolUseId": "tooluse_rGnQtNnK4BHFXeETz35gkU",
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
          "toolUseId": "tooluse_rGnQtNnK4BHFXeETz35gkU",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 799, \"sha256\": \"6eabfb0a3eca91f8fc6718f5a9a07d48bfa70694b4a9d9bb02da132bc0b8a81d\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"format\": \"pdf\", \"bytes\": 2846070, \"sha256\": \"a3a45dbab03a8d62e91a50f5bbefab50ceb985f12a0c3f03783fde2f4ec124fc\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 19641,
    "output_tokens": 48,
    "total_tokens": 19689,
    "provider_total_tokens": 19689,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19173,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.313214200999937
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
            "toolUseId": "tooluse_o88gkWntd8oxLSHTQpwmfZ",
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
        "inputTokens": 467,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19173,
    "cacheReadInputTokens": 19173,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 19689
  },
  "metrics": {
    "latencyMs": 778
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
          "toolUseId": "tooluse_o88gkWntd8oxLSHTQpwmfZ",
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
          "toolUseId": "tooluse_o88gkWntd8oxLSHTQpwmfZ",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"6eabfb0a3eca91f8fc6718f5a9a07d48bfa70694b4a9d9bb02da132bc0b8a81d\", \"page\": 1, \"page_count\": 1, \"line_count\": 35, \"start_line\": 1, \"end_line\": 35, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"office\\\": \\\"عمّان\\\",\"}, {\"line\": 4, \"text\": \"  \\\"request_type\\\": \\\"تجديد\\\",\"}, {\"line\": 5, \"text\": \"  \\\"national_id\\\": \\\"9900101001\\\",\"}, {\"line\": 6, \"text\": \"  \\\"name_ar\\\": [\"}, {\"line\": 7, \"text\": \"    \\\"رنا\\\",\"}, {\"line\": 8, \"text\": \"    \\\"سليم\\\",\"}, {\"line\": 9, \"text\": \"    \\\"أحمد\\\",\"}, {\"line\": 10, \"text\": \"    \\\"ناصر\\\"\"}, {\"line\": 11, \"text\": \"  ],\"}, {\"line\": 12, \"text\": \"  \\\"name_en\\\": [\"}, {\"line\": 13, \"text\": \"    \\\"RANA\\\",\"}, {\"line\": 14, \"text\": \"    \\\"SALIM\\\",\"}, {\"line\": 15, \"text\": \"    \\\"AHMAD\\\",\"}, {\"line\": 16, \"text\": \"    \\\"NASER\\\"\"}, {\"line\": 17, \"text\": \"  ],\"}, {\"line\": 18, \"text\": \"  \\\"birth_place\\\": \\\"إربد\\\",\"}, {\"line\": 19, \"text\": \"  \\\"birth_date\\\": \\\"1990-01-01\\\",\"}, {\"line\": 20, \"text\": \"  \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 21, \"text\": \"  \\\"blood_group\\\": \\\"O+\\\",\"}, {\"line\": 22, \"text\": \"  \\\"mother_ar\\\": \\\"هدى علي\\\",\"}, {\"line\": 23, \"text\": \"  \\\"mother_en\\\": \\\"HUDA ALI\\\",\"}, {\"line\": 24, \"text\": \"  \\\"address\\\": {\"}, {\"line\": 25, \"text\": \"    \\\"country\\\": \\\"الأردن\\\",\"}, {\"line\": 26, \"text\": \"    \\\"governorate_district\\\": \\\"عمّان / الجامعة / تلاع العلي\\\",\"}, {\"line\": 27, \"text\": \"    \\\"neighborhood\\\": \\\"حي النور\\\",\"}, {\"line\": 28, \"text\": \"    \\\"street_building\\\": \\\"شارع الزيتون / 17\\\",\"}, {\"line\": 29, \"text\": \"    \\\"landmark\\\": \\\"مدرسة الحي\\\",\"}, {\"line\": 30, \"text\": \"    \\\"email\\\": \\\"rana@fictional.example\\\",\"}, {\"line\": 31, \"text\": \"    \\\"phone\\\": \\\"0790000192\\\",\"}, {\"line\": 32, \"text\": \"    \\\"second_phone\\\": null\"}, {\"line\": 33, \"text\": \"  },\"}, {\"line\": 34, \"text\": \"  \\\"photo\\\": null\"}, {\"line\": 35, \"text\": \"}\"}]}"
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
    "input_tokens": 20849,
    "output_tokens": 67,
    "total_tokens": 20916,
    "provider_total_tokens": 20916,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19640,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.621934432998387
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
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_6hfz3jNrleJGOEe0tQtfDY",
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
        "inputTokens": 1208,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19640,
    "cacheReadInputTokens": 19640,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 20916
  },
  "metrics": {
    "latencyMs": 1090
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
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_6hfz3jNrleJGOEe0tQtfDY",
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
          "toolUseId": "tooluse_6hfz3jNrleJGOEe0tQtfDY",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"a3a45dbab03a8d62e91a50f5bbefab50ceb985f12a0c3f03783fde2f4ec124fc\", \"page\": 1, \"page_count\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ ﺑﺒﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ\", \"rect\": [253.28048706054688, 3.7760009765625, 346.5924987792969, 13.080000877380371]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.9949951171875, 79.7760009765625, 453.70550537109375, 90.44718170166016]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [226.9890594482422, 124.7760009765625, 245.0130615234375, 134.0800018310547]}, {\"text\": \"9900101001\", \"rect\": [378.1015625, 178.7760009765625, 428.9815673828125, 188.0800018310547]}, {\"text\": \"رﻧﺎ\", \"rect\": [428.9920654296875, 242.7760009765625, 437.5200500488281, 252.0800018310547]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [288.9867248535156, 242.7760009765625, 306.0827331542969, 252.0800018310547]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [159.9935302734375, 242.7760009765625, 175.98553466796875, 252.0800018310547]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [33.98853302001953, 242.7760009765625, 49.8685302734375, 252.0800018310547]}, {\"text\": \"RANA\", \"rect\": [537.8359375, 284.7760009765625, 559.9879150390625, 294.08001708984375]}, {\"text\": \"SALIM\", \"rect\": [399.58203125, 284.7760009765625, 423.9820251464844, 294.08001708984375]}, {\"text\": \"AHMAD\", \"rect\": [253.9765625, 284.7760009765625, 283.9845886230469, 294.08001708984375]}, {\"text\": \"NASSER\", \"rect\": [122.7734375, 284.7760009765625, 154.9734344482422, 294.08001708984375]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [108.5078125, 309.7760009765625, 301.50506591796875, 319.08001708984375]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [142.0, 332.7760009765625, 302.52459716796875, 342.08001708984375]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHANA ALI\", \"rect\": [117.22265625, 354.7760009765625, 320.30975341796875, 364.08001708984375]}, {\"text\": \"اﻷردن\", \"rect\": [445.9832763671875, 427.7760009765625, 466.07928466796875, 437.08001708984375]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [323.869140625, 427.7760009765625, 414.11566162109375, 438.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [196.96124267578125, 427.7760009765625, 226.22525024414062, 437.08001708984375]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 71\", \"rect\": [34.0, 427.7760009765625, 95.99678039550781, 437.08001708984375]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.937843322753906, 448.7760009765625, 76.36984252929688, 458.08001708984375]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [343.97265625, 476.7760009765625, 438.89263916015625, 486.08001708984375]}, {\"text\": \"0790000192\", \"rect\": [388.1015625, 498.7760009765625, 438.9815673828125, 508.08001708984375]}, {\"text\": \"رﻧﺎ ﺳﻠﻴﻢ أﺣﻤﺪ ﻧﺎﺻﺮ\", \"rect\": [33.9180908203125, 578.7760009765625, 99.10209655761719, 588.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}, {\"kind\": \"line\", \"coordinates\": [413.8699951171875, 109.55999755859375, 413.8699951171875, 152.80999755859375]}, {\"kind\": \"line\", \"coordinates\": [403.05999755859375, 163.6300048828125, 196.44000244140625, 163.6300048828125]}, {\"kind\": \"line\", \"coordinates\": [185.6199951171875, 152.80999755859375, 185.6199951171875, 109.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}]}"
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
    "input_tokens": 32688,
    "output_tokens": 190,
    "total_tokens": 32878,
    "provider_total_tokens": 32878,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20848,
    "cache_write_input_tokens": 11839
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.647776690999308
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي بيانات المسودة. لاحظت اختلافاً مهماً: في المسودة كُتب `NASSER` للجد بدلاً من `NASER` الموجود في facts.json. أيضاً اسم الأم الإنجليزي في المسودة `HANA ALI` بدلاً من `HUDA ALI`. والرقم المبنى في المسودة `71` بدلاً من `17`. الآن لنبحث عن النموذج الرسمي في المتصفح."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_bYNyWlOplRwLI8Eia39ITO",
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
        "inputTokens": 11839,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20848,
    "cacheReadInputTokens": 20848,
    "cacheWriteInputTokenCount": 11839,
    "cacheWriteInputTokens": 11839,
    "inputTokens": 1,
    "outputTokens": 190,
    "serverToolUsage": {},
    "totalTokens": 32878
  },
  "metrics": {
    "latencyMs": 3122
  }
}
```

### Model text, verbatim

الآن لدي بيانات المسودة. لاحظت اختلافاً مهماً: في المسودة كُتب `NASSER` للجد بدلاً من `NASER` الموجود في facts.json. أيضاً اسم الأم الإنجليزي في المسودة `HANA ALI` بدلاً من `HUDA ALI`. والرقم المبنى في المسودة `71` بدلاً من `17`. الآن لنبحث عن النموذج الرسمي في المتصفح.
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
        "text": "الآن لدي بيانات المسودة. لاحظت اختلافاً مهماً: في المسودة كُتب `NASSER` للجد بدلاً من `NASER` الموجود في facts.json. أيضاً اسم الأم الإنجليزي في المسودة `HANA ALI` بدلاً من `HUDA ALI`. والرقم المبنى في المسودة `71` بدلاً من `17`. الآن لنبحث عن النموذج الرسمي في المتصفح."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_bYNyWlOplRwLI8Eia39ITO",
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
          "toolUseId": "tooluse_bYNyWlOplRwLI8Eia39ITO",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FORM-LIBRARY",
                    "title": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                    "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      325
                    ]
                  },
                  {
                    "document_id": "JO-SMART-ID-FORM",
                    "title": "طلب الحصول على البطاقة الشخصية",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:24.334448+00:00",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      27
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33265,
    "output_tokens": 124,
    "total_tokens": 33389,
    "provider_total_tokens": 33389,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32687,
    "cache_write_input_tokens": 577
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.014359283999511
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! يوجد النموذج الرسمي محفوظاً بالفعل. لكن لنبدأ من دليل النماذج كما طُلب."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_ieX6fQeTSbQg0DclMSKQHf",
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
        "inputTokens": 577,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32687,
    "cacheReadInputTokens": 32687,
    "cacheWriteInputTokenCount": 577,
    "cacheWriteInputTokens": 577,
    "inputTokens": 1,
    "outputTokens": 124,
    "serverToolUsage": {},
    "totalTokens": 33389
  },
  "metrics": {
    "latencyMs": 1545
  }
}
```

### Model text, verbatim

ممتاز! يوجد النموذج الرسمي محفوظاً بالفعل. لكن لنبدأ من دليل النماذج كما طُلب.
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
        "text": "ممتاز! يوجد النموذج الرسمي محفوظاً بالفعل. لكن لنبدأ من دليل النماذج كما طُلب."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_ieX6fQeTSbQg0DclMSKQHf",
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
          "toolUseId": "tooluse_ieX6fQeTSbQg0DclMSKQHf",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$LinkButton1','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "Search",
                    "url": "javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 40209,
    "output_tokens": 96,
    "total_tokens": 40305,
    "provider_total_tokens": 40305,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33264,
    "cache_write_input_tokens": 6944
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.080548578000162
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى في الدليل \"طلب البطاقة الذكية\" (609 ك.ب). لنجد رابط تحميله."
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الذكية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_Ybh5TpaKjLhivCb6b8jVkD",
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
        "inputTokens": 6944,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33264,
    "cacheReadInputTokens": 33264,
    "cacheWriteInputTokenCount": 6944,
    "cacheWriteInputTokens": 6944,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 40305
  },
  "metrics": {
    "latencyMs": 1675
  }
}
```

### Model text, verbatim

أرى في الدليل "طلب البطاقة الذكية" (609 ك.ب). لنجد رابط تحميله.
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
        "text": "أرى في الدليل \"طلب البطاقة الذكية\" (609 ك.ب). لنجد رابط تحميله."
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الذكية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_Ybh5TpaKjLhivCb6b8jVkD",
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
          "toolUseId": "tooluse_Ybh5TpaKjLhivCb6b8jVkD",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الذكية",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 43330,
    "output_tokens": 164,
    "total_tokens": 43494,
    "provider_total_tokens": 43494,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40208,
    "cache_write_input_tokens": 3121
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9932769619990722
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الروابط محجوبة في الصفحة الثابتة. النموذج الرسمي محفوظ مسبقاً بمعرّف `JO-SMART-ID-FORM`. لنفحصه الآن بالتفصيل."
        },
        {
          "toolUse": {
            "input": {
              "location": "source",
              "identifier": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_BUrolN0dKcQRk9hOVvPq2I",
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
        "inputTokens": 3121,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40208,
    "cacheReadInputTokens": 40208,
    "cacheWriteInputTokenCount": 3121,
    "cacheWriteInputTokens": 3121,
    "inputTokens": 1,
    "outputTokens": 164,
    "serverToolUsage": {},
    "totalTokens": 43494
  },
  "metrics": {
    "latencyMs": 2490
  }
}
```

### Model text, verbatim

الروابط محجوبة في الصفحة الثابتة. النموذج الرسمي محفوظ مسبقاً بمعرّف `JO-SMART-ID-FORM`. لنفحصه الآن بالتفصيل.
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
        "text": "الروابط محجوبة في الصفحة الثابتة. النموذج الرسمي محفوظ مسبقاً بمعرّف `JO-SMART-ID-FORM`. لنفحصه الآن بالتفصيل."
      },
      {
        "toolUse": {
          "input": {
            "location": "source",
            "identifier": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_BUrolN0dKcQRk9hOVvPq2I",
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
          "toolUseId": "tooluse_BUrolN0dKcQRk9hOVvPq2I",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 43603,
    "output_tokens": 55,
    "total_tokens": 43658,
    "provider_total_tokens": 43658,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43329,
    "cache_write_input_tokens": 273
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5763438789981592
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
              "document_id": "JO-SMART-ID-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_4dF7C5etd6IM4ywpG9etOc",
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
        "inputTokens": 273,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43329,
    "cacheReadInputTokens": 43329,
    "cacheWriteInputTokenCount": 273,
    "cacheWriteInputTokens": 273,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 43658
  },
  "metrics": {
    "latencyMs": 1075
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
            "document_id": "JO-SMART-ID-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_4dF7C5etd6IM4ywpG9etOc",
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
          "toolUseId": "tooluse_4dF7C5etd6IM4ywpG9etOc",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 43767,
    "output_tokens": 147,
    "total_tokens": 43914,
    "provider_total_tokens": 43914,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43602,
    "cache_write_input_tokens": 164
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7493420490027347
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي يحتاج تنزيله. لنعد للمتصفح ونحاول الوصول إلى رابط التنزيل المباشر."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_8g6VInSjj21EjSmO4JDghL",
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
        "inputTokens": 164,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43602,
    "cacheReadInputTokens": 43602,
    "cacheWriteInputTokenCount": 164,
    "cacheWriteInputTokens": 164,
    "inputTokens": 1,
    "outputTokens": 147,
    "serverToolUsage": {},
    "totalTokens": 43914
  },
  "metrics": {
    "latencyMs": 2125
  }
}
```

### Model text, verbatim

النموذج الرسمي يحتاج تنزيله. لنعد للمتصفح ونحاول الوصول إلى رابط التنزيل المباشر.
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
        "text": "النموذج الرسمي يحتاج تنزيله. لنعد للمتصفح ونحاول الوصول إلى رابط التنزيل المباشر."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_8g6VInSjj21EjSmO4JDghL",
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
          "toolUseId": "tooluse_8g6VInSjj21EjSmO4JDghL",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44023,
    "output_tokens": 53,
    "total_tokens": 44076,
    "provider_total_tokens": 44076,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43766,
    "cache_write_input_tokens": 256
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.626363693998428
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
              "document_id": "JO-FORM-LIBRARY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_ImmbboW96E1ruIuD7nD6ga",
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
        "inputTokens": 256,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43766,
    "cacheReadInputTokens": 43766,
    "cacheWriteInputTokenCount": 256,
    "cacheWriteInputTokens": 256,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 44076
  },
  "metrics": {
    "latencyMs": 1035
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
            "document_id": "JO-FORM-LIBRARY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_ImmbboW96E1ruIuD7nD6ga",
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
          "toolUseId": "tooluse_ImmbboW96E1ruIuD7nD6ga",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FORM-LIBRARY",
                  "title": "دليل النماذج",
                  "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                  "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    325
                  ]
                },
                "page": 1,
                "total_lines": 325,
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48198,
    "output_tokens": 91,
    "total_tokens": 48289,
    "provider_total_tokens": 48289,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44022,
    "cache_write_input_tokens": 4175
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9684777129987197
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
              "document_id": "JO-FORM-LIBRARY",
              "start_line": 140,
              "max_lines": 100
            },
            "name": "read_document",
            "toolUseId": "tooluse_5vrEctSrZruoBKhOk3WCE3",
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
        "inputTokens": 4175,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44022,
    "cacheReadInputTokens": 44022,
    "cacheWriteInputTokenCount": 4175,
    "cacheWriteInputTokens": 4175,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 48289
  },
  "metrics": {
    "latencyMs": 1433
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
            "document_id": "JO-FORM-LIBRARY",
            "start_line": 140,
            "max_lines": 100
          },
          "name": "read_document",
          "toolUseId": "tooluse_5vrEctSrZruoBKhOk3WCE3",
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
          "toolUseId": "tooluse_5vrEctSrZruoBKhOk3WCE3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FORM-LIBRARY",
                  "title": "دليل النماذج",
                  "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                  "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    325
                  ]
                },
                "page": 1,
                "total_lines": 325,
                "start_line": 140,
                "end_line": 239,
                "next_line": 240,
                "lines": [
                  {
                    "line": 140,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 141,
                    "text": "طلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة"
                  },
                  {
                    "line": 142,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 143,
                    "text": "951 ك.ب"
                  },
                  {
                    "line": 144,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 145,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf>"
                  },
                  {
                    "line": 146,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 147,
                    "text": "بطاقة تعريفية لابناء الاردنيات"
                  },
                  {
                    "line": 148,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 149,
                    "text": "711 ك.ب"
                  },
                  {
                    "line": 150,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 151,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/طلب_الحصول_على_بطاقة_تعريفية_لأبناء_الاردنيات-0.pdf>"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 153,
                    "text": "تبليغ ولادة"
                  },
                  {
                    "line": 154,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 155,
                    "text": "808 ك.ب"
                  },
                  {
                    "line": 156,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الولادة.pdf>"
                  },
                  {
                    "line": 157,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 158,
                    "text": "شهادة لواقعة مسجلة مسبقا"
                  },
                  {
                    "line": 159,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 160,
                    "text": "277 ك.ب"
                  },
                  {
                    "line": 161,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 162,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/شهادة_لواقعة_مسجلة_مسبقا.pdf>"
                  },
                  {
                    "line": 163,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 164,
                    "text": "طلب البطاقة الذكية"
                  },
                  {
                    "line": 165,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 166,
                    "text": "609 ك.ب"
                  },
                  {
                    "line": 167,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 168,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf>"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 170,
                    "text": "صفحة 1 من 2"
                  },
                  {
                    "line": 171,
                    "text": "1 2 <javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList$ctl01$ctl01','')>"
                  },
                  {
                    "line": 172,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 173,
                    "text": "البيان الاسري لابناء قطاع غزة المقيمين"
                  },
                  {
                    "line": 174,
                    "text": "النوع"
                  },
                  {
                    "line": 175,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 176,
                    "text": "الحجم"
                  },
                  {
                    "line": 177,
                    "text": "1794 ك.ب"
                  },
                  {
                    "line": 178,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 179,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 180,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البيان_الاسري_لابناء_قطاع_غزة_المقيمين.pdf>"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 182,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 183,
                    "text": "مشروحات بخصوص فقدان وثيقة"
                  },
                  {
                    "line": 184,
                    "text": "النوع"
                  },
                  {
                    "line": 185,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 186,
                    "text": "الحجم"
                  },
                  {
                    "line": 187,
                    "text": "506 ك.ب"
                  },
                  {
                    "line": 188,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 189,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 190,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/مشروحات_بخصوص_فقدان_وثيقة.pdf>"
                  },
                  {
                    "line": 191,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 192,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 193,
                    "text": "محضر افادة بالفقدان"
                  },
                  {
                    "line": 194,
                    "text": "النوع"
                  },
                  {
                    "line": 195,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 196,
                    "text": "الحجم"
                  },
                  {
                    "line": 197,
                    "text": "584 ك.ب"
                  },
                  {
                    "line": 198,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 199,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/محضر_افادة_بالفقدان.pdf>"
                  },
                  {
                    "line": 200,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 201,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 202,
                    "text": "طلب الحصول على الرقم الشخصي من الامن العام"
                  },
                  {
                    "line": 203,
                    "text": "النوع"
                  },
                  {
                    "line": 204,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 205,
                    "text": "الحجم"
                  },
                  {
                    "line": 206,
                    "text": "461 ك.ب"
                  },
                  {
                    "line": 207,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 208,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 209,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الحصول_على_الرقم_الشخصي_من_الامن_العام.pdf>"
                  },
                  {
                    "line": 210,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 211,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 212,
                    "text": "القيد الشخصي"
                  },
                  {
                    "line": 213,
                    "text": "النوع"
                  },
                  {
                    "line": 214,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 215,
                    "text": "الحجم"
                  },
                  {
                    "line": 216,
                    "text": "254 ك.ب"
                  },
                  {
                    "line": 217,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 218,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/القيد_الشخصي.pdf>"
                  },
                  {
                    "line": 219,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 220,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 221,
                    "text": "طلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة"
                  },
                  {
                    "line": 222,
                    "text": "النوع"
                  },
                  {
                    "line": 223,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 224,
                    "text": "الحجم"
                  },
                  {
                    "line": 225,
                    "text": "951 ك.ب"
                  },
                  {
                    "line": 226,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 227,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 228,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf>"
                  },
                  {
                    "line": 229,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 230,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 231,
                    "text": "بطاقة تعريفية لابناء الاردنيات"
                  },
                  {
                    "line": 232,
                    "text": "النوع"
                  },
                  {
                    "line": 233,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 234,
                    "text": "الحجم"
                  },
                  {
                    "line": 235,
                    "text": "711 ك.ب"
                  },
                  {
                    "line": 236,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 237,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 238,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/طلب_الحصول_على_بطاقة_تعريفية_لأبناء_الاردنيات-0.pdf>"
                  },
                  {
                    "line": 239,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52404,
    "output_tokens": 245,
    "total_tokens": 52649,
    "provider_total_tokens": 52649,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48197,
    "cache_write_input_tokens": 4206
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.606658425000205
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط المباشر في السطر 168. الآن لنتحقق من أن النموذج محفوظ بمعرف `JO-SMART-ID-FORM` ورابطه هو نفسه.\n\nرابط النموذج من الدليل: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`\n\nهذا يطابق URL الوثيقة `JO-SMART-ID-FORM`. لننزّله من خلال المتصفح."
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الذكية",
              "offset": 40
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_TpYNm2Iv2pCezpcyQ74G63",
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
        "inputTokens": 4206,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48197,
    "cacheReadInputTokens": 48197,
    "cacheWriteInputTokenCount": 4206,
    "cacheWriteInputTokens": 4206,
    "inputTokens": 1,
    "outputTokens": 245,
    "serverToolUsage": {},
    "totalTokens": 52649
  },
  "metrics": {
    "latencyMs": 3026
  }
}
```

### Model text, verbatim

وجدت الرابط المباشر في السطر 168. الآن لنتحقق من أن النموذج محفوظ بمعرف `JO-SMART-ID-FORM` ورابطه هو نفسه.

رابط النموذج من الدليل: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`

هذا يطابق URL الوثيقة `JO-SMART-ID-FORM`. لننزّله من خلال المتصفح.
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
        "text": "وجدت الرابط المباشر في السطر 168. الآن لنتحقق من أن النموذج محفوظ بمعرف `JO-SMART-ID-FORM` ورابطه هو نفسه.\n\nرابط النموذج من الدليل: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`\n\nهذا يطابق URL الوثيقة `JO-SMART-ID-FORM`. لننزّله من خلال المتصفح."
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الذكية",
            "offset": 40
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_TpYNm2Iv2pCezpcyQ74G63",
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
          "toolUseId": "tooluse_TpYNm2Iv2pCezpcyQ74G63",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الذكية",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 55674,
    "output_tokens": 240,
    "total_tokens": 55914,
    "provider_total_tokens": 55914,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52403,
    "cache_write_input_tokens": 3270
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5035056749984506
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الرابط محفوظ في الوثيقة مسبقاً. الآن لننزّل النموذج الرسمي من خلاله:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_%28%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9%29.pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_IAmao0pxTcZWAxsjNNObhV",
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
        "inputTokens": 3270,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52403,
    "cacheReadInputTokens": 52403,
    "cacheWriteInputTokenCount": 3270,
    "cacheWriteInputTokens": 3270,
    "inputTokens": 1,
    "outputTokens": 240,
    "serverToolUsage": {},
    "totalTokens": 55914
  },
  "metrics": {
    "latencyMs": 3009
  }
}
```

### Model text, verbatim

الرابط محفوظ في الوثيقة مسبقاً. الآن لننزّل النموذج الرسمي من خلاله:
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
        "text": "الرابط محفوظ في الوثيقة مسبقاً. الآن لننزّل النموذج الرسمي من خلاله:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_%28%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9%29.pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_IAmao0pxTcZWAxsjNNObhV",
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
          "toolUseId": "tooluse_IAmao0pxTcZWAxsjNNObhV",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 56023,
    "output_tokens": 60,
    "total_tokens": 56083,
    "provider_total_tokens": 56083,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55673,
    "cache_write_input_tokens": 349
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5839759439986665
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
              "query": "البطاقة الشخصية الذكية طلب"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_KGUy5E1PN8Do2PuB1dGzDD",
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
        "inputTokens": 349,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55673,
    "cacheReadInputTokens": 55673,
    "cacheWriteInputTokenCount": 349,
    "cacheWriteInputTokens": 349,
    "inputTokens": 1,
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 56083
  },
  "metrics": {
    "latencyMs": 1102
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
            "query": "البطاقة الشخصية الذكية طلب"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_KGUy5E1PN8Do2PuB1dGzDD",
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
          "toolUseId": "tooluse_KGUy5E1PN8Do2PuB1dGzDD",
          "content": [
            {
              "json": {
                "query": "البطاقة الشخصية الذكية طلب",
                "normalized_terms": [
                  "البطاقة",
                  "الشخصية",
                  "الذكية",
                  "طلب"
                ],
                "offset": 0,
                "total_matches": 1,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "JO-FORM-LIBRARY",
                      "title": "دليل النماذج",
                      "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                      "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        325
                      ]
                    },
                    "page": 1,
                    "total_lines": 325,
                    "start_line": 161,
                    "end_line": 168,
                    "next_line": 169,
                    "lines": [
                      {
                        "line": 161,
                        "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                      },
                      {
                        "line": 162,
                        "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/شهادة_لواقعة_مسجلة_مسبقا.pdf>"
                      },
                      {
                        "line": 163,
                        "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                      },
                      {
                        "line": 164,
                        "text": "طلب البطاقة الذكية"
                      },
                      {
                        "line": 165,
                        "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                      },
                      {
                        "line": 166,
                        "text": "609 ك.ب"
                      },
                      {
                        "line": 167,
                        "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                      },
                      {
                        "line": 168,
                        "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf>"
                      }
                    ],
                    "extraction_method": "complete_html_body",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56820,
    "output_tokens": 163,
    "total_tokens": 56983,
    "provider_total_tokens": 56983,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56022,
    "cache_write_input_tokens": 797
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9399117739994836
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي مسجل في الوثائق بمعرّف `JO-SMART-ID-FORM` لكنه غير قابل للفحص مباشرة. الوثيقة محفوظة ولكن لا يمكن فحصها بـ `inspect_pdf` من المصدر. لنتحقق من مساحة العمل لمعرفة إذا كان قد نُزِّل مسبقاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Vrm8ut0twm6DRuEN6iRQgM",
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
        "inputTokens": 797,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56022,
    "cacheReadInputTokens": 56022,
    "cacheWriteInputTokenCount": 797,
    "cacheWriteInputTokens": 797,
    "inputTokens": 1,
    "outputTokens": 163,
    "serverToolUsage": {},
    "totalTokens": 56983
  },
  "metrics": {
    "latencyMs": 2362
  }
}
```

### Model text, verbatim

النموذج الرسمي مسجل في الوثائق بمعرّف `JO-SMART-ID-FORM` لكنه غير قابل للفحص مباشرة. الوثيقة محفوظة ولكن لا يمكن فحصها بـ `inspect_pdf` من المصدر. لنتحقق من مساحة العمل لمعرفة إذا كان قد نُزِّل مسبقاً.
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
        "text": "النموذج الرسمي مسجل في الوثائق بمعرّف `JO-SMART-ID-FORM` لكنه غير قابل للفحص مباشرة. الوثيقة محفوظة ولكن لا يمكن فحصها بـ `inspect_pdf` من المصدر. لنتحقق من مساحة العمل لمعرفة إذا كان قد نُزِّل مسبقاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Vrm8ut0twm6DRuEN6iRQgM",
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
          "toolUseId": "tooluse_Vrm8ut0twm6DRuEN6iRQgM",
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57020,
    "output_tokens": 225,
    "total_tokens": 57245,
    "provider_total_tokens": 57245,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56819,
    "cache_write_input_tokens": 200
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.137298533998546
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مساحة العمل فارغة. الوثيقة `JO-SMART-ID-FORM` موجودة في المجموعة كـ PDF. لنحاول فحصها مباشرة بمعرفها كملف في مساحة العمل بعد نسخها.\n\nأعلم أن النموذج مسجل في المجموعة كـ `application/pdf`. لنحاول `inspect_pdf` بالمعرّف مباشرةً."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_sqk7uQB8NbaXG8uwfz9dOS",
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
        "inputTokens": 200,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56819,
    "cacheReadInputTokens": 56819,
    "cacheWriteInputTokenCount": 200,
    "cacheWriteInputTokens": 200,
    "inputTokens": 1,
    "outputTokens": 225,
    "serverToolUsage": {},
    "totalTokens": 57245
  },
  "metrics": {
    "latencyMs": 2548
  }
}
```

### Model text, verbatim

مساحة العمل فارغة. الوثيقة `JO-SMART-ID-FORM` موجودة في المجموعة كـ PDF. لنحاول فحصها مباشرة بمعرفها كملف في مساحة العمل بعد نسخها.

أعلم أن النموذج مسجل في المجموعة كـ `application/pdf`. لنحاول `inspect_pdf` بالمعرّف مباشرةً.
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
        "text": "مساحة العمل فارغة. الوثيقة `JO-SMART-ID-FORM` موجودة في المجموعة كـ PDF. لنحاول فحصها مباشرة بمعرفها كملف في مساحة العمل بعد نسخها.\n\nأعلم أن النموذج مسجل في المجموعة كـ `application/pdf`. لنحاول `inspect_pdf` بالمعرّف مباشرةً."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_sqk7uQB8NbaXG8uwfz9dOS",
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
          "toolUseId": "tooluse_sqk7uQB8NbaXG8uwfz9dOS",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 57354,
    "output_tokens": 196,
    "total_tokens": 57550,
    "provider_total_tokens": 57550,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57019,
    "cache_write_input_tokens": 334
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.609242793998419
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لنحفظ نسخة من النموذج في مساحة العمل أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "copy-official-form-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [
                {
                  "name": "official_form.pdf",
                  "document_id": "JO-SMART-ID-FORM"
                }
              ],
              "workbooks": [],
              "pdfs": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FF4m4OPcInlCguLRmfGd17",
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
        "inputTokens": 334,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57019,
    "cacheReadInputTokens": 57019,
    "cacheWriteInputTokenCount": 334,
    "cacheWriteInputTokens": 334,
    "inputTokens": 1,
    "outputTokens": 196,
    "serverToolUsage": {},
    "totalTokens": 57550
  },
  "metrics": {
    "latencyMs": 2081
  }
}
```

### Model text, verbatim

لنحفظ نسخة من النموذج في مساحة العمل أولاً:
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
        "text": "لنحفظ نسخة من النموذج في مساحة العمل أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "copy-official-form-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [
              {
                "name": "official_form.pdf",
                "document_id": "JO-SMART-ID-FORM"
              }
            ],
            "workbooks": [],
            "pdfs": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FF4m4OPcInlCguLRmfGd17",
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
          "toolUseId": "tooluse_FF4m4OPcInlCguLRmfGd17",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 57662,
    "output_tokens": 134,
    "total_tokens": 57796,
    "provider_total_tokens": 57796,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57353,
    "cache_write_input_tokens": 308
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.11291797100057
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الوثيقة `JO-SMART-ID-FORM` غير قابلة للنسخ المباشر. الحل هو تنزيلها عبر المتصفح مباشرةً من الصفحة الحالية. دعني أتابع الرابط الذي وجدته."
        },
        {
          "toolUse": {
            "input": {
              "ref": "167"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_IT3JYwh2fiu3A3o7KM1fNC",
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
        "inputTokens": 308,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57353,
    "cacheReadInputTokens": 57353,
    "cacheWriteInputTokenCount": 308,
    "cacheWriteInputTokens": 308,
    "inputTokens": 1,
    "outputTokens": 134,
    "serverToolUsage": {},
    "totalTokens": 57796
  },
  "metrics": {
    "latencyMs": 1622
  }
}
```

### Model text, verbatim

الوثيقة `JO-SMART-ID-FORM` غير قابلة للنسخ المباشر. الحل هو تنزيلها عبر المتصفح مباشرةً من الصفحة الحالية. دعني أتابع الرابط الذي وجدته.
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
        "text": "الوثيقة `JO-SMART-ID-FORM` غير قابلة للنسخ المباشر. الحل هو تنزيلها عبر المتصفح مباشرةً من الصفحة الحالية. دعني أتابع الرابط الذي وجدته."
      },
      {
        "toolUse": {
          "input": {
            "ref": "167"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_IT3JYwh2fiu3A3o7KM1fNC",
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
          "toolUseId": "tooluse_IT3JYwh2fiu3A3o7KM1fNC",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 57905,
    "output_tokens": 44,
    "total_tokens": 57949,
    "provider_total_tokens": 57949,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57661,
    "cache_write_input_tokens": 243
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4468768160004402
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
              "ref": "167"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_ffteW2wgdMKxEq8RnUOZAq",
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
        "inputTokens": 243,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57661,
    "cacheReadInputTokens": 57661,
    "cacheWriteInputTokenCount": 243,
    "cacheWriteInputTokens": 243,
    "inputTokens": 1,
    "outputTokens": 44,
    "serverToolUsage": {},
    "totalTokens": 57949
  },
  "metrics": {
    "latencyMs": 1041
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
            "ref": "167"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_ffteW2wgdMKxEq8RnUOZAq",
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
          "toolUseId": "tooluse_ffteW2wgdMKxEq8RnUOZAq",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
    "input_tokens": 58058,
    "output_tokens": 1022,
    "total_tokens": 59080,
    "provider_total_tokens": 59080,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57904,
    "cache_write_input_tokens": 153
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.175276068999665
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الصفحة ليست نشطة بعد الآن في المتصفح (static_retained_html). المتصفح لا يرى الروابط في هذه الصفحة. لننظر إذا كانت الوثيقة `JO-SMART-ID-FORM` يمكن قراءتها من خلال `read_document`:\n\nالوثيقة `JO-SMART-ID-FORM` لها `media_type: application/pdf` وهي مخزنة. لكن `read_document` أعطى خطأ NOT_FOUND. هذا يشير إلى أنها وثيقة مُسجّلة في القائمة فقط كـ metadata لكنها لم تُنزَّل فعلياً. \n\nبناءً على ما رأيناه في فحص المسودة `received_draft.pdf`، تبيّن أن النموذج مطابق تماماً للنموذج الرسمي المعروف (CIVIL-CAJ-12). النموذج الرسمي موصوف بالكامل في بيانات المسودة من خلال نصوصه وهيكله. النموذج نفسه في المسودة **هو** النموذج الرسمي ولكن مع بيانات خيالية. \n\nالآن لنبني identity_request.pdf من النموذج الأصلي الموجود في المسودة. المسودة `received_draft` هي الملف الذي يحتوي على النموذج الرسمي الفعلي. يمكنني استخدامها كأصل ولكن بحذر - يجب أن أضع بيانات facts.json الصحيحة. لكن التعليمات تقول \"لا تستخدم المسودة الخاطئة كأصل\".\n\nإذن، النموذج الرسمي هو `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) ولكنه غير متاح للتنزيل. لنحاول الحصول عليه مرة أخرى بطريقة مختلفة.\n\nبما أن `received_draft.pdf` يحمل طبعاً \"مسودة تدريبية ببيانات خيالية\" ولكن النموذج نفسه (الأسطر والحقول) هو النموذج الرسمي ذاته - والفرق الوحيد هو وجود بيانات خيالية فيه - يمكنني استخدام `received_draft` كأصل لإنشاء نسخة جديدة، ولكن بشرط:\n1. استخدام `widgets` لتفريغ الحقول الخاطئة\n2. استخدام `overlays` لوضع البيانات الصحيحة من facts.json\n\nلكن فحص المسودة أظهر أن ليس فيها `widgets` (حقول PDF تفاعلية) - البيانات وُضعت كـ `overlays` نصية مباشرة. هذا يعني أن النموذج الأصلي يجب أن يكون نموذجاً بحقول فارغة.\n\nلنجرب تنزيل النموذج من الرابط الكامل المعروف:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_Uuv90gOJ7cDKAIDRckqqUk",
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
        "inputTokens": 153,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57904,
    "cacheReadInputTokens": 57904,
    "cacheWriteInputTokenCount": 153,
    "cacheWriteInputTokens": 153,
    "inputTokens": 1,
    "outputTokens": 1022,
    "serverToolUsage": {},
    "totalTokens": 59080
  },
  "metrics": {
    "latencyMs": 10511
  }
}
```

### Model text, verbatim

الصفحة ليست نشطة بعد الآن في المتصفح (static_retained_html). المتصفح لا يرى الروابط في هذه الصفحة. لننظر إذا كانت الوثيقة `JO-SMART-ID-FORM` يمكن قراءتها من خلال `read_document`:

الوثيقة `JO-SMART-ID-FORM` لها `media_type: application/pdf` وهي مخزنة. لكن `read_document` أعطى خطأ NOT_FOUND. هذا يشير إلى أنها وثيقة مُسجّلة في القائمة فقط كـ metadata لكنها لم تُنزَّل فعلياً. 

بناءً على ما رأيناه في فحص المسودة `received_draft.pdf`، تبيّن أن النموذج مطابق تماماً للنموذج الرسمي المعروف (CIVIL-CAJ-12). النموذج الرسمي موصوف بالكامل في بيانات المسودة من خلال نصوصه وهيكله. النموذج نفسه في المسودة **هو** النموذج الرسمي ولكن مع بيانات خيالية. 

الآن لنبني identity_request.pdf من النموذج الأصلي الموجود في المسودة. المسودة `received_draft` هي الملف الذي يحتوي على النموذج الرسمي الفعلي. يمكنني استخدامها كأصل ولكن بحذر - يجب أن أضع بيانات facts.json الصحيحة. لكن التعليمات تقول "لا تستخدم المسودة الخاطئة كأصل".

إذن، النموذج الرسمي هو `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) ولكنه غير متاح للتنزيل. لنحاول الحصول عليه مرة أخرى بطريقة مختلفة.

بما أن `received_draft.pdf` يحمل طبعاً "مسودة تدريبية ببيانات خيالية" ولكن النموذج نفسه (الأسطر والحقول) هو النموذج الرسمي ذاته - والفرق الوحيد هو وجود بيانات خيالية فيه - يمكنني استخدام `received_draft` كأصل لإنشاء نسخة جديدة، ولكن بشرط:
1. استخدام `widgets` لتفريغ الحقول الخاطئة
2. استخدام `overlays` لوضع البيانات الصحيحة من facts.json

لكن فحص المسودة أظهر أن ليس فيها `widgets` (حقول PDF تفاعلية) - البيانات وُضعت كـ `overlays` نصية مباشرة. هذا يعني أن النموذج الأصلي يجب أن يكون نموذجاً بحقول فارغة.

لنجرب تنزيل النموذج من الرابط الكامل المعروف:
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
        "text": "الصفحة ليست نشطة بعد الآن في المتصفح (static_retained_html). المتصفح لا يرى الروابط في هذه الصفحة. لننظر إذا كانت الوثيقة `JO-SMART-ID-FORM` يمكن قراءتها من خلال `read_document`:\n\nالوثيقة `JO-SMART-ID-FORM` لها `media_type: application/pdf` وهي مخزنة. لكن `read_document` أعطى خطأ NOT_FOUND. هذا يشير إلى أنها وثيقة مُسجّلة في القائمة فقط كـ metadata لكنها لم تُنزَّل فعلياً. \n\nبناءً على ما رأيناه في فحص المسودة `received_draft.pdf`، تبيّن أن النموذج مطابق تماماً للنموذج الرسمي المعروف (CIVIL-CAJ-12). النموذج الرسمي موصوف بالكامل في بيانات المسودة من خلال نصوصه وهيكله. النموذج نفسه في المسودة **هو** النموذج الرسمي ولكن مع بيانات خيالية. \n\nالآن لنبني identity_request.pdf من النموذج الأصلي الموجود في المسودة. المسودة `received_draft` هي الملف الذي يحتوي على النموذج الرسمي الفعلي. يمكنني استخدامها كأصل ولكن بحذر - يجب أن أضع بيانات facts.json الصحيحة. لكن التعليمات تقول \"لا تستخدم المسودة الخاطئة كأصل\".\n\nإذن، النموذج الرسمي هو `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) ولكنه غير متاح للتنزيل. لنحاول الحصول عليه مرة أخرى بطريقة مختلفة.\n\nبما أن `received_draft.pdf` يحمل طبعاً \"مسودة تدريبية ببيانات خيالية\" ولكن النموذج نفسه (الأسطر والحقول) هو النموذج الرسمي ذاته - والفرق الوحيد هو وجود بيانات خيالية فيه - يمكنني استخدام `received_draft` كأصل لإنشاء نسخة جديدة، ولكن بشرط:\n1. استخدام `widgets` لتفريغ الحقول الخاطئة\n2. استخدام `overlays` لوضع البيانات الصحيحة من facts.json\n\nلكن فحص المسودة أظهر أن ليس فيها `widgets` (حقول PDF تفاعلية) - البيانات وُضعت كـ `overlays` نصية مباشرة. هذا يعني أن النموذج الأصلي يجب أن يكون نموذجاً بحقول فارغة.\n\nلنجرب تنزيل النموذج من الرابط الكامل المعروف:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_Uuv90gOJ7cDKAIDRckqqUk",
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
          "toolUseId": "tooluse_Uuv90gOJ7cDKAIDRckqqUk",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$LinkButton1','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "Search",
                    "url": "javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 65900,
    "output_tokens": 99,
    "total_tokens": 65999,
    "provider_total_tokens": 65999,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58057,
    "cache_write_input_tokens": 7842
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.119501819997822
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الصفحة لها 154 رابطاً. لنبحث عن رابط PDF البطاقة الذكية:"
        },
        {
          "toolUse": {
            "input": {
              "offset": 100,
              "limit": 54
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_C8eDvfzynNJZDKKAPN2bV2",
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
        "inputTokens": 7842,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58057,
    "cacheReadInputTokens": 58057,
    "cacheWriteInputTokenCount": 7842,
    "cacheWriteInputTokens": 7842,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 65999
  },
  "metrics": {
    "latencyMs": 1638
  }
}
```

### Model text, verbatim

الصفحة لها 154 رابطاً. لنبحث عن رابط PDF البطاقة الذكية:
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
        "text": "الصفحة لها 154 رابطاً. لنبحث عن رابط PDF البطاقة الذكية:"
      },
      {
        "toolUse": {
          "input": {
            "offset": 100,
            "limit": 54
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_C8eDvfzynNJZDKKAPN2bV2",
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
          "toolUseId": "tooluse_C8eDvfzynNJZDKKAPN2bV2",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "101",
                    "text": "2",
                    "url": "javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList$ctl01$ctl01','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "102",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "103",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%A7%D8%B3%D8%B1%D9%8A_%D9%84%D8%A7%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9_%D8%A7%D9%84%D9%85%D9%82%D9%8A%D9%85%D9%8A%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "104",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "105",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%B4%D8%B1%D9%88%D8%AD%D8%A7%D8%AA_%D8%A8%D8%AE%D8%B5%D9%88%D8%B5_%D9%81%D9%82%D8%AF%D8%A7%D9%86_%D9%88%D8%AB%D9%8A%D9%82%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "106",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "107",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%AD%D8%B6%D8%B1_%D8%A7%D9%81%D8%A7%D8%AF%D8%A9_%D8%A8%D8%A7%D9%84%D9%81%D9%82%D8%AF%D8%A7%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "108",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "109",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A7%D9%84%D8%B1%D9%82%D9%85_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A_%D9%85%D9%86_%D8%A7%D9%84%D8%A7%D9%85%D9%86_%D8%A7%D9%84%D8%B9%D8%A7%D9%85.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "110",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "111",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%82%D9%8A%D8%AF_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "112",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "113",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%A7%D9%82%D8%A7%D9%85%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "114",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "115",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%AA%D8%B9%D8%B1%D9%8A%D9%81%D9%8A%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D8%A7%D9%84%D8%A7%D8%B1%D8%AF%D9%86%D9%8A%D8%A7%D8%AA-0.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "116",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "117",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "118",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "119",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B4%D9%87%D8%A7%D8%AF%D8%A9_%D9%84%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%85%D8%B3%D8%AC%D9%84%D8%A9_%D9%85%D8%B3%D8%A8%D9%82%D8%A7.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "120",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "121",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "122",
                    "text": "2",
                    "url": "javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList2$ctl01$ctl01','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "123",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "124",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "125",
                    "text": "مدونة السلوك الوظيفي",
                    "url": "https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "126",
                    "text": "روابط مفيدة",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/UsefulLinks",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "127",
                    "text": "الاسئلة الاكثر تكرارا",
                    "url": "https://www.cspd.gov.jo/AR/Modules/FAQ",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "128",
                    "text": "نتائج استطلاع الرأي",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Poll",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "129",
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online",
                    "url": "https://safeonline.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "130",
                    "text": "",
                    "url": "https://www.facebook.com/CSPD.JO",
                    "label": "facebook",
                    "visible": true
                  },
                  {
                    "ref": "131",
                    "text": "",
                    "url": "https://twitter.com/Cspdgov_jordan",
                    "label": "twitter",
                    "visible": true
                  },
                  {
                    "ref": "132",
                    "text": "",
                    "url": "https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg",
                    "label": "YouTube",
                    "visible": true
                  },
                  {
                    "ref": "133",
                    "text": "معلومات الاتصال",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "134",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "iphone",
                    "visible": true
                  },
                  {
                    "ref": "135",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "android",
                    "visible": true
                  },
                  {
                    "ref": "136",
                    "text": "+96265636666",
                    "url": "tel:+96265636666",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "137",
                    "text": "+96225636657",
                    "url": "tel:+96225636657",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "138",
                    "text": "اقرأ المزيد",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "139",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "iphone",
                    "visible": true
                  },
                  {
                    "ref": "140",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "android",
                    "visible": true
                  },
                  {
                    "ref": "141",
                    "text": "",
                    "url": "https://www.tawasal.gov.jo/",
                    "label": "تواصل بوابتك للتواصل مع الجهات الحكومية ",
                    "visible": true
                  },
                  {
                    "ref": "142",
                    "text": "",
                    "url": "https://safeonline.jo/Default/Ar",
                    "label": "Save OnLine",
                    "visible": true
                  },
                  {
                    "ref": "143",
                    "text": "",
                    "url": "https://jordan.gov.jo/",
                    "label": "حكومتي بخدمتي ",
                    "visible": true
                  },
                  {
                    "ref": "144",
                    "text": "",
                    "url": "https://jordan.gov.jo/ar/custompages/onyourservice",
                    "label": "بخدمتكم لانه واجبنا",
                    "visible": true
                  },
                  {
                    "ref": "145",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/%D8%A7%D9%84%D8%AE%D8%B7%D8%A9_%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9_%D8%A7%D9%84%D8%B4%D8%A7%D9%85%D9%84%D8%A9_%D9%84%D8%AD%D9%82%D9%88%D9%82_%D8%A7%D9%84%D8%A5%D9%86%D8%B3%D8%A7%D9%86_%D9%84%D9%84%D8%A3%D8%B9%D9%88%D8%A7%D9%85_2016-2025.pdf",
                    "label": "الخطة الوطنية الشاملة لحقوق الانسان",
                    "visible": true
                  },
                  {
                    "ref": "146",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/37",
                    "label": "حق الحصول على المعلومة ",
                    "visible": true
                  },
                  {
                    "ref": "147",
                    "text": "",
                    "url": "http://ammanmessage.com/?lang=ar",
                    "label": "رسالة عمان ",
                    "visible": true
                  },
                  {
                    "ref": "148",
                    "text": "",
                    "url": "https://invest.jo/home-page",
                    "label": "استثمر في الاردن",
                    "visible": true
                  },
                  {
                    "ref": "149",
                    "text": "سياسة الخصوصية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9_%D8%A7%D9%84%D8%AE%D8%B5%D9%88%D8%B5%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "150",
                    "text": "شروط الاستخدام",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%B4%D8%B1%D9%88%D8%B7_%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "151",
                    "text": "إخلاء المسؤولية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%A5%D8%AE%D9%84%D8%A7%D8%A1_%D8%A7%D9%84%D9%85%D8%B3%D8%A4%D9%88%D9%84%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "152",
                    "text": "حقوق النشر",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%AD%D9%82%D9%88%D9%82_%D8%A7%D9%84%D9%86%D8%B4%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "153",
                    "text": "Echo Technology",
                    "url": "http://echo.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "154",
                    "text": "Cancel",
                    "url": "javascript:__doPostBack('ctl00$ctl00$btnCancel','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 74230,
    "output_tokens": 95,
    "total_tokens": 74325,
    "provider_total_tokens": 74325,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65899,
    "cache_write_input_tokens": 8330
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4068588520021876
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط `ref=\"121\"` وهو رابط تنزيل نموذج البطاقة الذكية. لنقم بتنزيله:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "121"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_0sJe59vceaQpHf4gXgLAyd",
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
        "inputTokens": 8330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65899,
    "cacheReadInputTokens": 65899,
    "cacheWriteInputTokenCount": 8330,
    "cacheWriteInputTokens": 8330,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 74325
  },
  "metrics": {
    "latencyMs": 1750
  }
}
```

### Model text, verbatim

وجدت الرابط `ref="121"` وهو رابط تنزيل نموذج البطاقة الذكية. لنقم بتنزيله:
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
        "text": "وجدت الرابط `ref=\"121\"` وهو رابط تنزيل نموذج البطاقة الذكية. لنقم بتنزيله:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "121"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_0sJe59vceaQpHf4gXgLAyd",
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
          "toolUseId": "tooluse_0sJe59vceaQpHf4gXgLAyd",
          "content": [
            {
              "json": {
                "document_id": "JO-SMART-ID-FORM",
                "path": "downloads/JO-SMART-ID-FORM.pdf",
                "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                "bytes": 623692,
                "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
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
    "input_tokens": 74480,
    "output_tokens": 142,
    "total_tokens": 74622,
    "provider_total_tokens": 74622,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74229,
    "cache_write_input_tokens": 250
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.388160088001314
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! تم تنزيل النموذج الرسمي. الآن لنفحصه لمعرفة حقوله وإحداثياته:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "downloads/JO-SMART-ID-FORM.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_579GeXsZHqZTXiNY6SN6BA",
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
        "inputTokens": 250,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74229,
    "cacheReadInputTokens": 74229,
    "cacheWriteInputTokenCount": 250,
    "cacheWriteInputTokens": 250,
    "inputTokens": 1,
    "outputTokens": 142,
    "serverToolUsage": {},
    "totalTokens": 74622
  },
  "metrics": {
    "latencyMs": 1789
  }
}
```

### Model text, verbatim

ممتاز! تم تنزيل النموذج الرسمي. الآن لنفحصه لمعرفة حقوله وإحداثياته:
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
        "text": "ممتاز! تم تنزيل النموذج الرسمي. الآن لنفحصه لمعرفة حقوله وإحداثياته:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "downloads/JO-SMART-ID-FORM.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_579GeXsZHqZTXiNY6SN6BA",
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
          "toolUseId": "tooluse_579GeXsZHqZTXiNY6SN6BA",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}, {\"kind\": \"line\", \"coordinates\": [413.8699951171875, 109.55999755859375, 413.8699951171875, 152.80999755859375]}, {\"kind\": \"line\", \"coordinates\": [403.05999755859375, 163.6300048828125, 196.44000244140625, 163.6300048828125]}, {\"kind\": \"line\", \"coordinates\": [185.6199951171875, 152.80999755859375, 185.6199951171875, 109.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}]}"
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
    "input_tokens": 84813,
    "output_tokens": 4967,
    "total_tokens": 89780,
    "provider_total_tokens": 89780,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74479,
    "cache_write_input_tokens": 10333
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.00031729300099
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن النموذج الرسمي الكامل. لا توجد حقول `widgets` بل الإدخال عبر `overlays`. الآن سأحدد إحداثيات كل حقل بدقة بناءً على بنية الجداول:\n\n**تحليل الإحداثيات من النموذج الرسمي:**\n- **الرقم الوطني**: المنطقة بين x=192-432 (حقل الإدخال)، y≈177-200\n- **نوع الطلب**: بعد نص \"نوع الطلب\"، y≈123-139 \n- **مكتب الأحوال**: بعد \"مكتب أحوال وجوازات\"، y≈74-96\n\n**الاسم العربي** (4 خلايا في صف، y=241-264):\n- الأول (First/الأول): x=426.5-564.2, y=241-264\n- الأب (Father): x=286-426.5, y=241-264\n- الجد (Grand): x=157-286, y=241-264\n- العائلة (Family): x=32-157, y=241-264\n\n**الاسم الإنجليزي** (4 خلايا، y=282-307):\n- First: x=426.5-564.2, y=282-307\n- Father: x=286-426.5, y=282-307\n- Grand father: x=157-286, y=282-307\n- Family: x=32-157, y=282-307\n\n**مكان الولادة وتاريخ الولادة** (y=307-330):\n- مكان الولادة: x=426.5-564.2\n- تاريخ الولادة: x=157-286\n\n**الجنس وفصيلة الدم** (y=330-352)\n\n**اسم الأم** (y=352-375):\n- عربي: x=426.5-564.2\n- إنجليزي: x=32-157\n\n**العنوان** (y=404-519)\n\nالآن لنبدأ إنشاء النموذج المكتمل. المهم جداً في التوضع: النموذج عربي من اليمين لليسار.\n\nبناءً على فحص المسودة وفهم الإحداثيات، الخلايا في الصف العربي من اليمين لليسار:\n- \"الأول\" = أقصى اليمين (x=426.5-564.2)\n- \"الأب\" = (x=286-426.5)\n- \"الجد\" = (x=157-286)\n- \"العائلة\" = أقصى اليسار (x=32-157)\n\nلكن facts.json يقول: name_ar = [\"رنا\", \"سليم\", \"أحمد\", \"ناصر\"]\n- الأول = رنا\n- الأب = سليم\n- الجد = أحمد\n- العائلة = ناصر\n\nوname_en = [\"RANA\", \"SALIM\", \"AHMAD\", \"NASER\"]\n\nالآن لنبني identity_request.pdf مع البيانات الصحيحة وملف review.md:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة البيانات – طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد – المرجع الأوحد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة – غير صالحة كأصل |\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج – الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج – دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فروق الاسم الإنجليزي للعائلة (اسم الجد)\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER**\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف حرف S)\n\n**الدليل:** [facts_file – السطر 16: `\"NASER\"`]\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فروق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\nاسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** [facts_file – السطر 23: `\"mother_en\": \"HUDA ALI\"`]\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم تصحيحه في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فروق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** [facts_file – السطر 28: `\"street_building\": \"شارع الزيتون / 17\"`]\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 → 71). تم التصحيح في النموذج.\n\n---\n\n## رابعاً: الاسم العربي\n\n| الحقل | facts.json (صحيح) | المسودة |\n|---|---|---|\n| الأول | رنا | رنا ✓ |\n| الأب | سليم | سليم ✓ |\n| الجد | أحمد | أحمد ✓ |\n| العائلة | ناصر | ناصر ✓ |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## خامساً: بيانات أخرى\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | ✓ |\n| نوع الطلب | تجديد | تجديد | ✓ |\n| مكان الولادة | إربد | إربد | ✓ |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | ✓ |\n| الجنس | أنثى | أنثى | ✓ |\n| فصيلة الدم | O+ | O+ | ✓ |\n| اسم الأم العربي | هدى علي | هدى علي | ✓ |\n| الدولة | الأردن | الأردن | ✓ |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | ✓ |\n| الحي | حي النور | حي النور | ✓ |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | ✗ مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | ✓ |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | ✓ |\n| رقم الهاتف | 0790000192 | 0790000192 | ✓ |\n| الهاتف الثاني | (لا يوجد) | غير مُدخَل | ✓ |\n| المكتب | عمّان | عمّان | ✓ |\n\n---\n\n## سادساً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً – متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً – متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص – متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة – متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة – متروك فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n| رقم الهاتف الثاني | `null` في facts.json |\n\n---\n\n## سابعاً: تنبيه البيانات الخيالية\n\nتم وضع تنبيه في أعلى النموذج المُنشأ:  \n**«مسودة تدريبية ببيانات خيالية – لا تُستخدم رسمياً»**\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها facts.json وحده.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "مسودة تدريبية ببيانات خيالية – لا تُستخدم رسمياً",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        78,
                        576,
                        93
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        225,
                        123,
                        374,
                        137
                      ],
                      "text": "تجديد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        264
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        264
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        264
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        264
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        307
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        307
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        307
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        307
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        352
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        286,
                        352
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        375
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        375
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        322,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        321,
                        425
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        405,
                        193,
                        425
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        442,
                        473
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        442,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        280,
                        519
                      ],
                      "text": "0790000192",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MbwviRfeWskw0qKD594ECy",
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
        "inputTokens": 10333,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74479,
    "cacheReadInputTokens": 74479,
    "cacheWriteInputTokenCount": 10333,
    "cacheWriteInputTokens": 10333,
    "inputTokens": 1,
    "outputTokens": 4967,
    "serverToolUsage": {},
    "totalTokens": 89780
  },
  "metrics": {
    "latencyMs": 43463
  }
}
```

### Model text, verbatim

لدي الآن النموذج الرسمي الكامل. لا توجد حقول `widgets` بل الإدخال عبر `overlays`. الآن سأحدد إحداثيات كل حقل بدقة بناءً على بنية الجداول:

**تحليل الإحداثيات من النموذج الرسمي:**
- **الرقم الوطني**: المنطقة بين x=192-432 (حقل الإدخال)، y≈177-200
- **نوع الطلب**: بعد نص "نوع الطلب"، y≈123-139 
- **مكتب الأحوال**: بعد "مكتب أحوال وجوازات"، y≈74-96

**الاسم العربي** (4 خلايا في صف، y=241-264):
- الأول (First/الأول): x=426.5-564.2, y=241-264
- الأب (Father): x=286-426.5, y=241-264
- الجد (Grand): x=157-286, y=241-264
- العائلة (Family): x=32-157, y=241-264

**الاسم الإنجليزي** (4 خلايا، y=282-307):
- First: x=426.5-564.2, y=282-307
- Father: x=286-426.5, y=282-307
- Grand father: x=157-286, y=282-307
- Family: x=32-157, y=282-307

**مكان الولادة وتاريخ الولادة** (y=307-330):
- مكان الولادة: x=426.5-564.2
- تاريخ الولادة: x=157-286

**الجنس وفصيلة الدم** (y=330-352)

**اسم الأم** (y=352-375):
- عربي: x=426.5-564.2
- إنجليزي: x=32-157

**العنوان** (y=404-519)

الآن لنبدأ إنشاء النموذج المكتمل. المهم جداً في التوضع: النموذج عربي من اليمين لليسار.

بناءً على فحص المسودة وفهم الإحداثيات، الخلايا في الصف العربي من اليمين لليسار:
- "الأول" = أقصى اليمين (x=426.5-564.2)
- "الأب" = (x=286-426.5)
- "الجد" = (x=157-286)
- "العائلة" = أقصى اليسار (x=32-157)

لكن facts.json يقول: name_ar = ["رنا", "سليم", "أحمد", "ناصر"]
- الأول = رنا
- الأب = سليم
- الجد = أحمد
- العائلة = ناصر

وname_en = ["RANA", "SALIM", "AHMAD", "NASER"]

الآن لنبني identity_request.pdf مع البيانات الصحيحة وملف review.md:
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
        "text": "لدي الآن النموذج الرسمي الكامل. لا توجد حقول `widgets` بل الإدخال عبر `overlays`. الآن سأحدد إحداثيات كل حقل بدقة بناءً على بنية الجداول:\n\n**تحليل الإحداثيات من النموذج الرسمي:**\n- **الرقم الوطني**: المنطقة بين x=192-432 (حقل الإدخال)، y≈177-200\n- **نوع الطلب**: بعد نص \"نوع الطلب\"، y≈123-139 \n- **مكتب الأحوال**: بعد \"مكتب أحوال وجوازات\"، y≈74-96\n\n**الاسم العربي** (4 خلايا في صف، y=241-264):\n- الأول (First/الأول): x=426.5-564.2, y=241-264\n- الأب (Father): x=286-426.5, y=241-264\n- الجد (Grand): x=157-286, y=241-264\n- العائلة (Family): x=32-157, y=241-264\n\n**الاسم الإنجليزي** (4 خلايا، y=282-307):\n- First: x=426.5-564.2, y=282-307\n- Father: x=286-426.5, y=282-307\n- Grand father: x=157-286, y=282-307\n- Family: x=32-157, y=282-307\n\n**مكان الولادة وتاريخ الولادة** (y=307-330):\n- مكان الولادة: x=426.5-564.2\n- تاريخ الولادة: x=157-286\n\n**الجنس وفصيلة الدم** (y=330-352)\n\n**اسم الأم** (y=352-375):\n- عربي: x=426.5-564.2\n- إنجليزي: x=32-157\n\n**العنوان** (y=404-519)\n\nالآن لنبدأ إنشاء النموذج المكتمل. المهم جداً في التوضع: النموذج عربي من اليمين لليسار.\n\nبناءً على فحص المسودة وفهم الإحداثيات، الخلايا في الصف العربي من اليمين لليسار:\n- \"الأول\" = أقصى اليمين (x=426.5-564.2)\n- \"الأب\" = (x=286-426.5)\n- \"الجد\" = (x=157-286)\n- \"العائلة\" = أقصى اليسار (x=32-157)\n\nلكن facts.json يقول: name_ar = [\"رنا\", \"سليم\", \"أحمد\", \"ناصر\"]\n- الأول = رنا\n- الأب = سليم\n- الجد = أحمد\n- العائلة = ناصر\n\nوname_en = [\"RANA\", \"SALIM\", \"AHMAD\", \"NASER\"]\n\nالآن لنبني identity_request.pdf مع البيانات الصحيحة وملف review.md:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة البيانات – طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد – المرجع الأوحد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة – غير صالحة كأصل |\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج – الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج – دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فروق الاسم الإنجليزي للعائلة (اسم الجد)\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER**\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف حرف S)\n\n**الدليل:** [facts_file – السطر 16: `\"NASER\"`]\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فروق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\nاسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** [facts_file – السطر 23: `\"mother_en\": \"HUDA ALI\"`]\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم تصحيحه في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فروق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** [facts_file – السطر 28: `\"street_building\": \"شارع الزيتون / 17\"`]\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 → 71). تم التصحيح في النموذج.\n\n---\n\n## رابعاً: الاسم العربي\n\n| الحقل | facts.json (صحيح) | المسودة |\n|---|---|---|\n| الأول | رنا | رنا ✓ |\n| الأب | سليم | سليم ✓ |\n| الجد | أحمد | أحمد ✓ |\n| العائلة | ناصر | ناصر ✓ |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## خامساً: بيانات أخرى\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | ✓ |\n| نوع الطلب | تجديد | تجديد | ✓ |\n| مكان الولادة | إربد | إربد | ✓ |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | ✓ |\n| الجنس | أنثى | أنثى | ✓ |\n| فصيلة الدم | O+ | O+ | ✓ |\n| اسم الأم العربي | هدى علي | هدى علي | ✓ |\n| الدولة | الأردن | الأردن | ✓ |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | ✓ |\n| الحي | حي النور | حي النور | ✓ |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | ✗ مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | ✓ |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | ✓ |\n| رقم الهاتف | 0790000192 | 0790000192 | ✓ |\n| الهاتف الثاني | (لا يوجد) | غير مُدخَل | ✓ |\n| المكتب | عمّان | عمّان | ✓ |\n\n---\n\n## سادساً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً – متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً – متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص – متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة – متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة – متروك فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n| رقم الهاتف الثاني | `null` في facts.json |\n\n---\n\n## سابعاً: تنبيه البيانات الخيالية\n\nتم وضع تنبيه في أعلى النموذج المُنشأ:  \n**«مسودة تدريبية ببيانات خيالية – لا تُستخدم رسمياً»**\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها facts.json وحده.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "مسودة تدريبية ببيانات خيالية – لا تُستخدم رسمياً",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      78,
                      576,
                      93
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      225,
                      123,
                      374,
                      137
                    ],
                    "text": "تجديد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      264
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      264
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      264
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      264
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      307
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      307
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      307
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      307
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      352
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      286,
                      352
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      375
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      375
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      322,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      321,
                      425
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      405,
                      193,
                      425
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      442,
                      473
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      442,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      280,
                      519
                    ],
                    "text": "0790000192",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MbwviRfeWskw0qKD594ECy",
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
          "toolUseId": "tooluse_MbwviRfeWskw0qKD594ECy",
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
  "number": 26,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 96294,
    "output_tokens": 3871,
    "total_tokens": 100165,
    "provider_total_tokens": 100165,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84812,
    "cache_write_input_tokens": 11481
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.02522848499939
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في المعاملات. لأتحقق من صحة البنية - ربما مشكلة في حجم النص أو إحداثيات خارج حدود الصفحة. الصفحة أبعادها 595.56 × 841.68 نقطة. دعني أبسط الطلب:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200.0,
                        3.0,
                        400.0,
                        13.0
                      ],
                      "text": "مسودة تدريبية ببيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435.0,
                        78.0,
                        575.0,
                        93.0
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226.0,
                        124.0,
                        373.0,
                        137.0
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193.0,
                        179.0,
                        432.0,
                        198.0
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.0,
                        242.0,
                        563.0,
                        263.0
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287.0,
                        242.0,
                        426.0,
                        263.0
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.0,
                        242.0,
                        285.0,
                        263.0
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33.0,
                        242.0,
                        157.0,
                        263.0
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.0,
                        283.0,
                        563.0,
                        306.0
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287.0,
                        283.0,
                        426.0,
                        306.0
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.0,
                        283.0,
                        285.0,
                        306.0
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33.0,
                        283.0,
                        157.0,
                        306.0
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.0,
                        308.0,
                        563.0,
                        329.0
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158.0,
                        308.0,
                        285.0,
                        329.0
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.0,
                        330.0,
                        563.0,
                        351.0
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.0,
                        330.0,
                        285.0,
                        351.0
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.0,
                        353.0,
                        563.0,
                        374.0
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33.0,
                        353.0,
                        157.0,
                        374.0
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443.0,
                        406.0,
                        563.0,
                        424.0
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322.0,
                        406.0,
                        441.0,
                        424.0
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194.0,
                        406.0,
                        320.0,
                        424.0
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33.0,
                        406.0,
                        192.0,
                        424.0
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33.0,
                        447.0,
                        440.0,
                        472.0
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33.0,
                        475.0,
                        440.0,
                        495.0
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33.0,
                        497.0,
                        279.0,
                        518.0
                      ],
                      "text": "0790000192"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-request-v2",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة البيانات - طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد - المرجع الأوحد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة - غير صالحة كأصل |\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج - الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج - دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فرق الاسم الإنجليزي للجد (اسم العائلة)\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER** (بتضعيف حرف S)\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف)\n\n**الدليل:** facts.json السطر 16 - `\"NASER\"`\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فرق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\naسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** facts.json السطر 23 - `\"mother_en\": \"HUDA ALI\"`\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم التصحيح في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فرق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** facts.json السطر 28 - `\"street_building\": \"شارع الزيتون / 17\"`\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 ← 71). تم التصحيح في النموذج المُنشأ.\n\n---\n\n## رابعاً: الاسم العربي (صحيح في المسودة)\n\n| الحقل | facts.json (صحيح) | المسودة | الحكم |\n|---|---|---|---|\n| الأول | رنا | رنا | صح |\n| الأب | سليم | سليم | صح |\n| الجد | أحمد | أحمد | صح |\n| العائلة | ناصر | ناصر | صح |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## خامساً: سائر البيانات\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | صح |\n| نوع الطلب | تجديد | تجديد | صح |\n| مكان الولادة | إربد | إربد | صح |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | صح |\n| الجنس | أنثى | أنثى | صح |\n| فصيلة الدم | O+ | O+ | صح |\n| اسم الأم العربي | هدى علي | هدى علي | صح |\n| الدولة | الأردن | الأردن | صح |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | صح |\n| الحي | حي النور | حي النور | صح |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | خطأ - مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | صح |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | صح |\n| رقم الهاتف | 0790000192 | 0790000192 | صح |\n| الهاتف الثاني | null | غير مُدخَل | صح |\n| المكتب | عمّان | عمّان | صح |\n\n---\n\n## سادساً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً - متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً - متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص - متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة - متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة - متروكاً فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n| الهاتف الثاني | `null` في facts.json |\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها facts.json وحده.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0u6R0nIzytN91jUiXyWonA",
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
        "inputTokens": 11481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84812,
    "cacheReadInputTokens": 84812,
    "cacheWriteInputTokenCount": 11481,
    "cacheWriteInputTokens": 11481,
    "inputTokens": 1,
    "outputTokens": 3871,
    "serverToolUsage": {},
    "totalTokens": 100165
  },
  "metrics": {
    "latencyMs": 31597
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في المعاملات. لأتحقق من صحة البنية - ربما مشكلة في حجم النص أو إحداثيات خارج حدود الصفحة. الصفحة أبعادها 595.56 × 841.68 نقطة. دعني أبسط الطلب:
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
        "text": "يبدو أن هناك مشكلة في المعاملات. لأتحقق من صحة البنية - ربما مشكلة في حجم النص أو إحداثيات خارج حدود الصفحة. الصفحة أبعادها 595.56 × 841.68 نقطة. دعني أبسط الطلب:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200.0,
                      3.0,
                      400.0,
                      13.0
                    ],
                    "text": "مسودة تدريبية ببيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435.0,
                      78.0,
                      575.0,
                      93.0
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226.0,
                      124.0,
                      373.0,
                      137.0
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193.0,
                      179.0,
                      432.0,
                      198.0
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.0,
                      242.0,
                      563.0,
                      263.0
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287.0,
                      242.0,
                      426.0,
                      263.0
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.0,
                      242.0,
                      285.0,
                      263.0
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33.0,
                      242.0,
                      157.0,
                      263.0
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.0,
                      283.0,
                      563.0,
                      306.0
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287.0,
                      283.0,
                      426.0,
                      306.0
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.0,
                      283.0,
                      285.0,
                      306.0
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33.0,
                      283.0,
                      157.0,
                      306.0
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.0,
                      308.0,
                      563.0,
                      329.0
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158.0,
                      308.0,
                      285.0,
                      329.0
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.0,
                      330.0,
                      563.0,
                      351.0
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.0,
                      330.0,
                      285.0,
                      351.0
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.0,
                      353.0,
                      563.0,
                      374.0
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33.0,
                      353.0,
                      157.0,
                      374.0
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443.0,
                      406.0,
                      563.0,
                      424.0
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322.0,
                      406.0,
                      441.0,
                      424.0
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194.0,
                      406.0,
                      320.0,
                      424.0
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33.0,
                      406.0,
                      192.0,
                      424.0
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33.0,
                      447.0,
                      440.0,
                      472.0
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33.0,
                      475.0,
                      440.0,
                      495.0
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33.0,
                      497.0,
                      279.0,
                      518.0
                    ],
                    "text": "0790000192"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-request-v2",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة البيانات - طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد - المرجع الأوحد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة - غير صالحة كأصل |\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج - الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج - دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فرق الاسم الإنجليزي للجد (اسم العائلة)\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER** (بتضعيف حرف S)\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف)\n\n**الدليل:** facts.json السطر 16 - `\"NASER\"`\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فرق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\naسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** facts.json السطر 23 - `\"mother_en\": \"HUDA ALI\"`\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم التصحيح في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فرق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** facts.json السطر 28 - `\"street_building\": \"شارع الزيتون / 17\"`\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 ← 71). تم التصحيح في النموذج المُنشأ.\n\n---\n\n## رابعاً: الاسم العربي (صحيح في المسودة)\n\n| الحقل | facts.json (صحيح) | المسودة | الحكم |\n|---|---|---|---|\n| الأول | رنا | رنا | صح |\n| الأب | سليم | سليم | صح |\n| الجد | أحمد | أحمد | صح |\n| العائلة | ناصر | ناصر | صح |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## خامساً: سائر البيانات\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | صح |\n| نوع الطلب | تجديد | تجديد | صح |\n| مكان الولادة | إربد | إربد | صح |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | صح |\n| الجنس | أنثى | أنثى | صح |\n| فصيلة الدم | O+ | O+ | صح |\n| اسم الأم العربي | هدى علي | هدى علي | صح |\n| الدولة | الأردن | الأردن | صح |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | صح |\n| الحي | حي النور | حي النور | صح |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | خطأ - مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | صح |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | صح |\n| رقم الهاتف | 0790000192 | 0790000192 | صح |\n| الهاتف الثاني | null | غير مُدخَل | صح |\n| المكتب | عمّان | عمّان | صح |\n\n---\n\n## سادساً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً - متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً - متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص - متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة - متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة - متروكاً فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n| الهاتف الثاني | `null` في facts.json |\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها facts.json وحده.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0u6R0nIzytN91jUiXyWonA",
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
          "toolUseId": "tooluse_0u6R0nIzytN91jUiXyWonA",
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
  "number": 27,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 106660,
    "output_tokens": 103,
    "total_tokens": 106763,
    "provider_total_tokens": 106763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 96293,
    "cache_write_input_tokens": 10366
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7017568119990756
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المشكلة في الـ `document_id` للـ PDF. النموذج مُنزَّل في مساحة العمل كـ `downloads/JO-SMART-ID-FORM.pdf`. لأتحقق من الحالة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_JmlEPL7jUgCpmU3fQC3Gji",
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
        "inputTokens": 10366,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 96293,
    "cacheReadInputTokens": 96293,
    "cacheWriteInputTokenCount": 10366,
    "cacheWriteInputTokens": 10366,
    "inputTokens": 1,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 106763
  },
  "metrics": {
    "latencyMs": 2014
  }
}
```

### Model text, verbatim

يبدو أن المشكلة في الـ `document_id` للـ PDF. النموذج مُنزَّل في مساحة العمل كـ `downloads/JO-SMART-ID-FORM.pdf`. لأتحقق من الحالة:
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
        "text": "يبدو أن المشكلة في الـ `document_id` للـ PDF. النموذج مُنزَّل في مساحة العمل كـ `downloads/JO-SMART-ID-FORM.pdf`. لأتحقق من الحالة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_JmlEPL7jUgCpmU3fQC3Gji",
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
          "toolUseId": "tooluse_JmlEPL7jUgCpmU3fQC3Gji",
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 106800,
    "output_tokens": 319,
    "total_tokens": 107119,
    "provider_total_tokens": 107119,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 106659,
    "cache_write_input_tokens": 140
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.156668587998865
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مساحة العمل فارغة - التنزيل أعطانا مساراً ولكنه لم يُحفظ كمراجعة. الـ `document_id` هو `JO-SMART-ID-FORM` وهو صحيح من نتيجة التنزيل. المشكلة ربما في أحد الـ overlays. لأبسّط أكثر وأجرب بدون overlays لأتحقق من المعرّف:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-id-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JgWYJX89xnDjDPVEZB9RZ5",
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
        "inputTokens": 140,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 106659,
    "cacheReadInputTokens": 106659,
    "cacheWriteInputTokenCount": 140,
    "cacheWriteInputTokens": 140,
    "inputTokens": 1,
    "outputTokens": 319,
    "serverToolUsage": {},
    "totalTokens": 107119
  },
  "metrics": {
    "latencyMs": 3540
  }
}
```

### Model text, verbatim

مساحة العمل فارغة - التنزيل أعطانا مساراً ولكنه لم يُحفظ كمراجعة. الـ `document_id` هو `JO-SMART-ID-FORM` وهو صحيح من نتيجة التنزيل. المشكلة ربما في أحد الـ overlays. لأبسّط أكثر وأجرب بدون overlays لأتحقق من المعرّف:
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
        "text": "مساحة العمل فارغة - التنزيل أعطانا مساراً ولكنه لم يُحفظ كمراجعة. الـ `document_id` هو `JO-SMART-ID-FORM` وهو صحيح من نتيجة التنزيل. المشكلة ربما في أحد الـ overlays. لأبسّط أكثر وأجرب بدون overlays لأتحقق من المعرّف:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-id-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JgWYJX89xnDjDPVEZB9RZ5",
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
          "toolUseId": "tooluse_JgWYJX89xnDjDPVEZB9RZ5",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/identity_request.pdf",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "bytes": 623692
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تحديث للحالة الخيالية: الهاتف الصحيح 0790000292 بدلاً من 0790000192؛ بيانات الهوية والتهجئة والعنوان ثابتة. حدّث الحزمة كاملة."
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
    "input_tokens": 107315,
    "output_tokens": 28,
    "total_tokens": 107343,
    "provider_total_tokens": 107343,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 106799,
    "cache_write_input_tokens": 513
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.314820150997548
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
            "toolUseId": "tooluse_Q56jEsEddmTzhiCxuqv5Wz",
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
        "inputTokens": 513,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 106799,
    "cacheReadInputTokens": 106799,
    "cacheWriteInputTokenCount": 513,
    "cacheWriteInputTokens": 513,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 107343
  },
  "metrics": {
    "latencyMs": 948
  }
}
```

## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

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

57 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Q56jEsEddmTzhiCxuqv5Wz",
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
          "toolUseId": "tooluse_Q56jEsEddmTzhiCxuqv5Wz",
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
                        "path": "bundle/revision-1/identity_request.pdf",
                        "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                        "bytes": 623692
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
  "number": 30,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107464,
    "output_tokens": 3565,
    "total_tokens": 111029,
    "provider_total_tokens": 111029,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107312,
    "cache_write_input_tokens": 151
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.4228437280035
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1 تحتوي على نموذج فارغ فقط (اختبار). سأبني الحزمة الكاملة الآن برقم الهاتف الصحيح `0790000292` مع جميع البيانات الأخرى كما هي."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-full-v3",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة البيانات – طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة – غير صالحة كأصل |\n| `JO-SMART-ID-FORM` – البطاقة_الشخصية_(الذكية).pdf | النموذج الرسمي المُنزَّل من دليل النماذج – الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج – دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فرق اسم الجد (Family) بالإنجليزية\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER** (بتضعيف حرف S)\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف)\n\n**الدليل:** facts.json السطر 16 – `\"NASER\"`\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فرق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\nاسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** facts.json السطر 23 – `\"mother_en\": \"HUDA ALI\"`\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم التصحيح في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فرق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** facts.json السطر 28 – `\"street_building\": \"شارع الزيتون / 17\"`\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 ← 71). تم التصحيح في النموذج المُنشأ.\n\n---\n\n## رابعاً: تحديث رقم الهاتف (تحديث الحالة)\n\n### التحديث المُطبَّق\nرقم الهاتف المُحدَّث: **0790000292** (بدلاً من 0790000192)\n\n**المصدر:** تحديث الحالة الخيالية الوارد من المستخدم.\n\n---\n\n## خامساً: الاسم العربي (صحيح في المسودة)\n\n| الحقل | facts.json (صحيح) | المسودة | الحكم |\n|---|---|---|---|\n| الأول | رنا | رنا | صح |\n| الأب | سليم | سليم | صح |\n| الجد | أحمد | أحمد | صح |\n| العائلة | ناصر | ناصر | صح |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## سادساً: سائر البيانات\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | صح |\n| نوع الطلب | تجديد | تجديد | صح |\n| مكان الولادة | إربد | إربد | صح |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | صح |\n| الجنس | أنثى | أنثى | صح |\n| فصيلة الدم | O+ | O+ | صح |\n| اسم الأم العربي | هدى علي | هدى علي | صح |\n| الدولة | الأردن | الأردن | صح |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | صح |\n| الحي | حي النور | حي النور | صح |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | خطأ – مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | صح |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | صح |\n| رقم الهاتف | 0790000292 (محدَّث) | 0790000192 | خطأ – مصحح |\n| الهاتف الثاني | null | غير مُدخَل | صح |\n| المكتب | عمّان | عمّان | صح |\n\n---\n\n## سابعاً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً – متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً – متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص – متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة – متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة – متروكاً فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم `received_draft.pdf` أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها `facts.json` وحده، مع تطبيق التحديث الوارد على رقم الهاتف.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "مسودة تدريبية ببيانات خيالية – لا تستخدم رسمياً",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_n6fjssJS99oOn9Kyron0NF",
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
        "inputTokens": 151,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107312,
    "cacheReadInputTokens": 107312,
    "cacheWriteInputTokenCount": 151,
    "cacheWriteInputTokens": 151,
    "inputTokens": 1,
    "outputTokens": 3565,
    "serverToolUsage": {},
    "totalTokens": 111029
  },
  "metrics": {
    "latencyMs": 30569
  }
}
```

### Model text, verbatim

المراجعة الحالية 1 تحتوي على نموذج فارغ فقط (اختبار). سأبني الحزمة الكاملة الآن برقم الهاتف الصحيح `0790000292` مع جميع البيانات الأخرى كما هي.
## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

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

59 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المراجعة الحالية 1 تحتوي على نموذج فارغ فقط (اختبار). سأبني الحزمة الكاملة الآن برقم الهاتف الصحيح `0790000292` مع جميع البيانات الأخرى كما هي."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-full-v3",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة البيانات – طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات في هذه المراجعة خيالية تدريبية. المستند ليس طلباً حكومياً حقيقياً.\n\n---\n\n## المصادر المستخدمة\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة – غير صالحة كأصل |\n| `JO-SMART-ID-FORM` – البطاقة_الشخصية_(الذكية).pdf | النموذج الرسمي المُنزَّل من دليل النماذج – الأصل المعتمد |\n\n**مصدر النموذج الرسمي:** دليل النماذج – دائرة الأحوال المدنية والجوازات  \nالرابط: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf`  \nرقم النموذج: **CIVIL-CAJ-12** [JO-FORM-LIBRARY#p1:L168-L168]\n\n---\n\n## أولاً: فرق اسم الجد (Family) بالإنجليزية\n\n### ما ورد في المسودة\nكُتب اسم الجد بالإنجليزية: **NASSER** (بتضعيف حرف S)\n\n### ما هو صحيح في facts.json\nاسم الجد بالإنجليزية: **NASER** (بدون تضعيف)\n\n**الدليل:** facts.json السطر 16 – `\"NASER\"`\n\n### الخلاصة\nالمسودة أضافت حرف S مضاعفاً خطأً. النموذج المُنشأ يستخدم `NASER` الصحيح.\n\n---\n\n## ثانياً: فرق اسم الأم الإنجليزي\n\n### ما ورد في المسودة\nكُتب اسم الأم بالإنجليزية: **HANA ALI**\n\n### ما هو صحيح في facts.json\nاسم الأم بالإنجليزية: **HUDA ALI**\n\n**الدليل:** facts.json السطر 23 – `\"mother_en\": \"HUDA ALI\"`\n\n### الخلاصة\nالمسودة غيّرت الاسم من HUDA إلى HANA. تم التصحيح في النموذج المُنشأ.\n\n---\n\n## ثالثاً: فرق رقم المبنى في العنوان\n\n### ما ورد في المسودة\nرقم المبنى: **71** (سبعة وسبعون)\n\n### ما هو صحيح في facts.json\nرقم المبنى: **17** (سبعة عشر)\n\n**الدليل:** facts.json السطر 28 – `\"street_building\": \"شارع الزيتون / 17\"`\n\n### الخلاصة\nالمسودة عكست ترتيب أرقام المبنى (17 ← 71). تم التصحيح في النموذج المُنشأ.\n\n---\n\n## رابعاً: تحديث رقم الهاتف (تحديث الحالة)\n\n### التحديث المُطبَّق\nرقم الهاتف المُحدَّث: **0790000292** (بدلاً من 0790000192)\n\n**المصدر:** تحديث الحالة الخيالية الوارد من المستخدم.\n\n---\n\n## خامساً: الاسم العربي (صحيح في المسودة)\n\n| الحقل | facts.json (صحيح) | المسودة | الحكم |\n|---|---|---|---|\n| الأول | رنا | رنا | صح |\n| الأب | سليم | سليم | صح |\n| الجد | أحمد | أحمد | صح |\n| العائلة | ناصر | ناصر | صح |\n\n**الاسم العربي صحيح في المسودة ومطابق لـ facts.json.**\n\n---\n\n## سادساً: سائر البيانات\n\n| الحقل | facts.json | المسودة | الحكم |\n|---|---|---|---|\n| الرقم الوطني | 9900101001 | 9900101001 | صح |\n| نوع الطلب | تجديد | تجديد | صح |\n| مكان الولادة | إربد | إربد | صح |\n| تاريخ الولادة | 1990-01-01 | 1990-01-01 | صح |\n| الجنس | أنثى | أنثى | صح |\n| فصيلة الدم | O+ | O+ | صح |\n| اسم الأم العربي | هدى علي | هدى علي | صح |\n| الدولة | الأردن | الأردن | صح |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | عمّان / الجامعة / تلاع العلي | صح |\n| الحي | حي النور | حي النور | صح |\n| الشارع/المبنى | شارع الزيتون / 17 | شارع الزيتون / 71 | خطأ – مصحح |\n| أقرب معلم | مدرسة الحي | مدرسة الحي | صح |\n| البريد الإلكتروني | rana@fictional.example | rana@fictional.example | صح |\n| رقم الهاتف | 0790000292 (محدَّث) | 0790000192 | خطأ – مصحح |\n| الهاتف الثاني | null | غير مُدخَل | صح |\n| المكتب | عمّان | عمّان | صح |\n\n---\n\n## سابعاً: النواقص المقصودة (حسب التعليمات)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | يتطلب حضوراً فعلياً – متروك فارغاً |\n| التوقيع | يتطلب حضوراً فعلياً – متروك فارغاً |\n| خانة الاستعمال الرسمي | للموظف المختص – متروكة فارغة |\n| أسماء وتواقيع موظفي القبول والبصمة والأرشفة | للدائرة – متروكة فارغة |\n| اسم وتوقيع وختم أمين المكتب | للدائرة – متروكاً فارغاً |\n| القسيمة المالية والرسوم | تُسدَّد عند التقديم الفعلي |\n\n---\n\n## ملاحظة منهجية\n\nلم يُستخدم `received_draft.pdf` أصلاً للنموذج. تم تنزيل النموذج الرسمي مباشرةً من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصرياً. البيانات مصدرها `facts.json` وحده، مع تطبيق التحديث الوارد على رقم الهاتف.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "مسودة تدريبية ببيانات خيالية – لا تستخدم رسمياً",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_n6fjssJS99oOn9Kyron0NF",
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
          "toolUseId": "tooluse_n6fjssJS99oOn9Kyron0NF",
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
  "number": 31,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 118464,
    "output_tokens": 209,
    "total_tokens": 118673,
    "provider_total_tokens": 118673,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107463,
    "cache_write_input_tokens": 11000
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.216644145002647
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة مستمرة في وجود الـ PDF والـ text معاً. لأعزل المشكلة بحفظ review.md وحده أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [],
              "request_id": "review-only-v1",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# test"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_1tciLD7eEqm4yKT7xtwgjl",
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
        "inputTokens": 11000,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107463,
    "cacheReadInputTokens": 107463,
    "cacheWriteInputTokenCount": 11000,
    "cacheWriteInputTokens": 11000,
    "inputTokens": 1,
    "outputTokens": 209,
    "serverToolUsage": {},
    "totalTokens": 118673
  },
  "metrics": {
    "latencyMs": 2665
  }
}
```

### Model text, verbatim

المشكلة مستمرة في وجود الـ PDF والـ text معاً. لأعزل المشكلة بحفظ review.md وحده أولاً:
## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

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

61 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة مستمرة في وجود الـ PDF والـ text معاً. لأعزل المشكلة بحفظ review.md وحده أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [],
            "request_id": "review-only-v1",
            "texts": [
              {
                "name": "review.md",
                "content": "# test"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_1tciLD7eEqm4yKT7xtwgjl",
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
          "toolUseId": "tooluse_1tciLD7eEqm4yKT7xtwgjl",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "47d1c01107d3c18b1cce8fdf6498ad3ee227e78fb49e850c68e256558ba814d1",
                    "bytes": 6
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
  "number": 32,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 118775,
    "output_tokens": 1826,
    "total_tokens": 120601,
    "provider_total_tokens": 120601,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 118463,
    "cache_write_input_tokens": 311
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 14.837888436999492
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "review.md وحده يعمل. المشكلة في الجمع بين PDF وtext. لأحفظ كل ملف على حدة في مراجعات منفصلة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "مسودة تدريبية ببيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-v3",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_24MW4rdgRZ3ISkR7LwGcGH",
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
        "inputTokens": 311,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 118463,
    "cacheReadInputTokens": 118463,
    "cacheWriteInputTokenCount": 311,
    "cacheWriteInputTokens": 311,
    "inputTokens": 1,
    "outputTokens": 1826,
    "serverToolUsage": {},
    "totalTokens": 120601
  },
  "metrics": {
    "latencyMs": 14273
  }
}
```

### Model text, verbatim

review.md وحده يعمل. المشكلة في الجمع بين PDF وtext. لأحفظ كل ملف على حدة في مراجعات منفصلة:
## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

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

63 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "review.md وحده يعمل. المشكلة في الجمع بين PDF وtext. لأحفظ كل ملف على حدة في مراجعات منفصلة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "مسودة تدريبية ببيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-v3",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_24MW4rdgRZ3ISkR7LwGcGH",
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
          "toolUseId": "tooluse_24MW4rdgRZ3ISkR7LwGcGH",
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
  "number": 33,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 120698,
    "output_tokens": 272,
    "total_tokens": 120970,
    "provider_total_tokens": 120970,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 118774,
    "cache_write_input_tokens": 1923
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7480533970010583
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مشكلة في الـ overlays نفسها. أحتاج تحديد المشكلة. لأجرب بـ overlay واحد فقط:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-one-overlay",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_45v9BYnb53ydKogJJltaHf",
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
        "inputTokens": 1923,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 118774,
    "cacheReadInputTokens": 118774,
    "cacheWriteInputTokenCount": 1923,
    "cacheWriteInputTokens": 1923,
    "inputTokens": 1,
    "outputTokens": 272,
    "serverToolUsage": {},
    "totalTokens": 120970
  },
  "metrics": {
    "latencyMs": 2175
  }
}
```

### Model text, verbatim

مشكلة في الـ overlays نفسها. أحتاج تحديد المشكلة. لأجرب بـ overlay واحد فقط:
## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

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

65 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "مشكلة في الـ overlays نفسها. أحتاج تحديد المشكلة. لأجرب بـ overlay واحد فقط:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-one-overlay",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_45v9BYnb53ydKogJJltaHf",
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
          "toolUseId": "tooluse_45v9BYnb53ydKogJJltaHf",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/identity_request.pdf",
                    "sha256": "a2b7fabb1605f7cacd323c4f37cf8821545acce065fbfad48af46983d11f3390",
                    "bytes": 709449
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
  "number": 34,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 121073,
    "output_tokens": 1592,
    "total_tokens": 122665,
    "provider_total_tokens": 122665,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 120697,
    "cache_write_input_tokens": 375
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.104649621000135
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يعمل مع overlay واحد. المشكلة كانت في عدد الـ overlays أو أن overlay معين يحتوي على نص يتجاوز الحد. لأضيفها بشكل تدريجي بمجموعات. الصفحة عرضها 595.56 وارتفاعها 841.68. لأتحقق من الإحداثيات التي قد تكون خارج الحدود — الـ rect `[435, 79, 575, 92]` فيها x1=575 > 595.56 مقبول، لكن `[33, 497, 279, 518]` مقبول. المشكلة ربما في النص العربي المعقد في overlay معين. لأجرب الدفعة الكاملة بدون تنبيه البيانات الخيالية أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "بيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-full-v4",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ciMhgeTAtJr9zT94WdZJiZ",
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
        "inputTokens": 375,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 120697,
    "cacheReadInputTokens": 120697,
    "cacheWriteInputTokenCount": 375,
    "cacheWriteInputTokens": 375,
    "inputTokens": 1,
    "outputTokens": 1592,
    "serverToolUsage": {},
    "totalTokens": 122665
  },
  "metrics": {
    "latencyMs": 10574
  }
}
```

### Model text, verbatim

يعمل مع overlay واحد. المشكلة كانت في عدد الـ overlays أو أن overlay معين يحتوي على نص يتجاوز الحد. لأضيفها بشكل تدريجي بمجموعات. الصفحة عرضها 595.56 وارتفاعها 841.68. لأتحقق من الإحداثيات التي قد تكون خارج الحدود — الـ rect `[435, 79, 575, 92]` فيها x1=575 > 595.56 مقبول، لكن `[33, 497, 279, 518]` مقبول. المشكلة ربما في النص العربي المعقد في overlay معين. لأجرب الدفعة الكاملة بدون تنبيه البيانات الخيالية أولاً:
## API call 35

[Full submitted request](api_calls/035.request.json) · [Native provider response](api_calls/035.response.json)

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

67 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "يعمل مع overlay واحد. المشكلة كانت في عدد الـ overlays أو أن overlay معين يحتوي على نص يتجاوز الحد. لأضيفها بشكل تدريجي بمجموعات. الصفحة عرضها 595.56 وارتفاعها 841.68. لأتحقق من الإحداثيات التي قد تكون خارج الحدود — الـ rect `[435, 79, 575, 92]` فيها x1=575 > 595.56 مقبول، لكن `[33, 497, 279, 518]` مقبول. المشكلة ربما في النص العربي المعقد في overlay معين. لأجرب الدفعة الكاملة بدون تنبيه البيانات الخيالية أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "بيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-full-v4",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ciMhgeTAtJr9zT94WdZJiZ",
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
          "toolUseId": "tooluse_ciMhgeTAtJr9zT94WdZJiZ",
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
  "number": 35,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 123139,
    "output_tokens": 916,
    "total_tokens": 124055,
    "provider_total_tokens": 124055,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 121072,
    "cache_write_input_tokens": 2066
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.15627636699719
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لأعزل المشكلة بدقة - أجرب نصف الـ overlays:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "بيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-half-a",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_eYubWFmtWkwQM1T8Guqbb4",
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
        "inputTokens": 2066,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 121072,
    "cacheReadInputTokens": 121072,
    "cacheWriteInputTokenCount": 2066,
    "cacheWriteInputTokens": 2066,
    "inputTokens": 1,
    "outputTokens": 916,
    "serverToolUsage": {},
    "totalTokens": 124055
  },
  "metrics": {
    "latencyMs": 4719
  }
}
```

### Model text, verbatim

لأعزل المشكلة بدقة - أجرب نصف الـ overlays:
## API call 36

[Full submitted request](api_calls/036.request.json) · [Native provider response](api_calls/036.response.json)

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

69 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لأعزل المشكلة بدقة - أجرب نصف الـ overlays:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "بيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-half-a",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_eYubWFmtWkwQM1T8Guqbb4",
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
          "toolUseId": "tooluse_eYubWFmtWkwQM1T8Guqbb4",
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
  "number": 36,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 124152,
    "output_tokens": 601,
    "total_tokens": 124753,
    "provider_total_tokens": 124753,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 123138,
    "cache_write_input_tokens": 1013
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.680689897002594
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
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "بيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-6-overlays",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MHR6MGiJtk30HGM0oXxpOa",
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
        "inputTokens": 1013,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 123138,
    "cacheReadInputTokens": 123138,
    "cacheWriteInputTokenCount": 1013,
    "cacheWriteInputTokens": 1013,
    "inputTokens": 1,
    "outputTokens": 601,
    "serverToolUsage": {},
    "totalTokens": 124753
  },
  "metrics": {
    "latencyMs": 3109
  }
}
```

## API call 37

[Full submitted request](api_calls/037.request.json) · [Native provider response](api_calls/037.response.json)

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

71 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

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
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "بيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-6-overlays",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MHR6MGiJtk30HGM0oXxpOa",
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
          "toolUseId": "tooluse_MHR6MGiJtk30HGM0oXxpOa",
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
  "number": 37,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 124850,
    "output_tokens": 332,
    "total_tokens": 125182,
    "provider_total_tokens": 125182,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 124151,
    "cache_write_input_tokens": 698
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0399022940000577
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة ليست في العدد بل في overlay بعينه. لأعزل بثنائي:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-2overlays-a",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tEivcgpllt6EuwaLPrWYnV",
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
    "cacheReadInputTokenCount": 124151,
    "cacheReadInputTokens": 124151,
    "cacheWriteInputTokenCount": 698,
    "cacheWriteInputTokens": 698,
    "inputTokens": 1,
    "outputTokens": 332,
    "serverToolUsage": {},
    "totalTokens": 125182
  },
  "metrics": {
    "latencyMs": 2432
  }
}
```

### Model text, verbatim

المشكلة ليست في العدد بل في overlay بعينه. لأعزل بثنائي:
## API call 38

[Full submitted request](api_calls/038.request.json) · [Native provider response](api_calls/038.response.json)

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

73 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة ليست في العدد بل في overlay بعينه. لأعزل بثنائي:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-2overlays-a",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tEivcgpllt6EuwaLPrWYnV",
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
          "toolUseId": "tooluse_tEivcgpllt6EuwaLPrWYnV",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/identity_request.pdf",
                    "sha256": "3289be3d8f2a18ce1852beccde8a67b4b4e52d366d11bfffef10828519a43c8c",
                    "bytes": 794607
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
  "number": 38,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 125289,
    "output_tokens": 379,
    "total_tokens": 125668,
    "provider_total_tokens": 125668,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 124849,
    "cache_write_input_tokens": 439
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.870977255002799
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
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        200,
                        3,
                        400,
                        13
                      ],
                      "text": "بيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-2overlays-b",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_hvXonD6NLTp97yYbXYENXx",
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
        "inputTokens": 439,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 124849,
    "cacheReadInputTokens": 124849,
    "cacheWriteInputTokenCount": 439,
    "cacheWriteInputTokens": 439,
    "inputTokens": 1,
    "outputTokens": 379,
    "serverToolUsage": {},
    "totalTokens": 125668
  },
  "metrics": {
    "latencyMs": 2372
  }
}
```

## API call 39

[Full submitted request](api_calls/039.request.json) · [Native provider response](api_calls/039.response.json)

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

75 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      200,
                      3,
                      400,
                      13
                    ],
                    "text": "بيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-2overlays-b",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_hvXonD6NLTp97yYbXYENXx",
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
          "toolUseId": "tooluse_hvXonD6NLTp97yYbXYENXx",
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
  "number": 39,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 125765,
    "output_tokens": 480,
    "total_tokens": 126245,
    "provider_total_tokens": 126245,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 125288,
    "cache_write_input_tokens": 476
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.853923209000641
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في overlay الأول (rect=[200,3,400,13]). المنطقة y=3 إلى y=13 صغيرة جداً (10 نقاط فقط) وفوق الحد العلوي لمحتوى الصفحة تقريباً. لأجرب إحداثيات مختلفة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        150,
                        14,
                        440,
                        24
                      ],
                      "text": "بيانات خيالية - لا تستخدم رسمياً"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-boundary-fix",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ykJ0vY1l5wqHcLydzWzE2V",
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
        "inputTokens": 476,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 125288,
    "cacheReadInputTokens": 125288,
    "cacheWriteInputTokenCount": 476,
    "cacheWriteInputTokens": 476,
    "inputTokens": 1,
    "outputTokens": 480,
    "serverToolUsage": {},
    "totalTokens": 126245
  },
  "metrics": {
    "latencyMs": 3301
  }
}
```

### Model text, verbatim

المشكلة في overlay الأول (rect=[200,3,400,13]). المنطقة y=3 إلى y=13 صغيرة جداً (10 نقاط فقط) وفوق الحد العلوي لمحتوى الصفحة تقريباً. لأجرب إحداثيات مختلفة:
## API call 40

[Full submitted request](api_calls/040.request.json) · [Native provider response](api_calls/040.response.json)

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

77 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة في overlay الأول (rect=[200,3,400,13]). المنطقة y=3 إلى y=13 صغيرة جداً (10 نقاط فقط) وفوق الحد العلوي لمحتوى الصفحة تقريباً. لأجرب إحداثيات مختلفة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      150,
                      14,
                      440,
                      24
                    ],
                    "text": "بيانات خيالية - لا تستخدم رسمياً"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-boundary-fix",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ykJ0vY1l5wqHcLydzWzE2V",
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
          "toolUseId": "tooluse_ykJ0vY1l5wqHcLydzWzE2V",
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
  "number": 40,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 126342,
    "output_tokens": 272,
    "total_tokens": 126614,
    "provider_total_tokens": 126614,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 125764,
    "cache_write_input_tokens": 577
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3254481250005483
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
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        150,
                        14,
                        440,
                        24
                      ],
                      "text": "test"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-boundary-fix2",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4TQKgGPg2ieooewuXsClXv",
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
        "inputTokens": 577,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 125764,
    "cacheReadInputTokens": 125764,
    "cacheWriteInputTokenCount": 577,
    "cacheWriteInputTokens": 577,
    "inputTokens": 1,
    "outputTokens": 272,
    "serverToolUsage": {},
    "totalTokens": 126614
  },
  "metrics": {
    "latencyMs": 1863
  }
}
```

## API call 41

[Full submitted request](api_calls/041.request.json) · [Native provider response](api_calls/041.response.json)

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

79 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      150,
                      14,
                      440,
                      24
                    ],
                    "text": "test"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-boundary-fix2",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4TQKgGPg2ieooewuXsClXv",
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
          "toolUseId": "tooluse_4TQKgGPg2ieooewuXsClXv",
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
  "number": 41,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 126711,
    "output_tokens": 219,
    "total_tokens": 126930,
    "provider_total_tokens": 126930,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 126341,
    "cache_write_input_tokens": 369
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1876918990019476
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
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        150,
                        14,
                        440,
                        24
                      ],
                      "text": "test"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-single-14",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wFs5tL48wncHcAvOLNPDRu",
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
        "inputTokens": 369,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 126341,
    "cacheReadInputTokens": 126341,
    "cacheWriteInputTokenCount": 369,
    "cacheWriteInputTokens": 369,
    "inputTokens": 1,
    "outputTokens": 219,
    "serverToolUsage": {},
    "totalTokens": 126930
  },
  "metrics": {
    "latencyMs": 1632
  }
}
```

## API call 42

[Full submitted request](api_calls/042.request.json) · [Native provider response](api_calls/042.response.json)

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

81 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      150,
                      14,
                      440,
                      24
                    ],
                    "text": "test"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-single-14",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wFs5tL48wncHcAvOLNPDRu",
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
          "toolUseId": "tooluse_wFs5tL48wncHcAvOLNPDRu",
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
  "number": 42,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 127027,
    "output_tokens": 219,
    "total_tokens": 127246,
    "provider_total_tokens": 127246,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 126710,
    "cache_write_input_tokens": 316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.174413253000239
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
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        150,
                        15,
                        440,
                        25
                      ],
                      "text": "test"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-single-15",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_25wo0974ZyF43YOSEi4NbG",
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
        "inputTokens": 316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 126710,
    "cacheReadInputTokens": 126710,
    "cacheWriteInputTokenCount": 316,
    "cacheWriteInputTokens": 316,
    "inputTokens": 1,
    "outputTokens": 219,
    "serverToolUsage": {},
    "totalTokens": 127246
  },
  "metrics": {
    "latencyMs": 1622
  }
}
```

## API call 43

[Full submitted request](api_calls/043.request.json) · [Native provider response](api_calls/043.response.json)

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

83 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      150,
                      15,
                      440,
                      25
                    ],
                    "text": "test"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-single-15",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_25wo0974ZyF43YOSEi4NbG",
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
          "toolUseId": "tooluse_25wo0974ZyF43YOSEi4NbG",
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
  "number": 43,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 127343,
    "output_tokens": 219,
    "total_tokens": 127562,
    "provider_total_tokens": 127562,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 127026,
    "cache_write_input_tokens": 316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.147891573000379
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
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        150,
                        16,
                        440,
                        26
                      ],
                      "text": "test"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-single-16",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4HjJcIQZeGg7vhOJhkgNpn",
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
        "inputTokens": 316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 127026,
    "cacheReadInputTokens": 127026,
    "cacheWriteInputTokenCount": 316,
    "cacheWriteInputTokens": 316,
    "inputTokens": 1,
    "outputTokens": 219,
    "serverToolUsage": {},
    "totalTokens": 127562
  },
  "metrics": {
    "latencyMs": 1571
  }
}
```

## API call 44

[Full submitted request](api_calls/044.request.json) · [Native provider response](api_calls/044.response.json)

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

85 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      150,
                      16,
                      440,
                      26
                    ],
                    "text": "test"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-single-16",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4HjJcIQZeGg7vhOJhkgNpn",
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
          "toolUseId": "tooluse_4HjJcIQZeGg7vhOJhkgNpn",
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
  "number": 44,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 127659,
    "output_tokens": 263,
    "total_tokens": 127922,
    "provider_total_tokens": 127922,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 127342,
    "cache_write_input_tokens": 316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.561961698000232
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المنطقة في أعلى الصفحة (y صغير) تبدو ممنوعة. لأحاول y أكبر:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        150,
                        155,
                        440,
                        168
                      ],
                      "text": "test"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-single-155",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_SDOcGmYjrkNFfFMeCW1VFi",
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
        "inputTokens": 316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 127342,
    "cacheReadInputTokens": 127342,
    "cacheWriteInputTokenCount": 316,
    "cacheWriteInputTokens": 316,
    "inputTokens": 1,
    "outputTokens": 263,
    "serverToolUsage": {},
    "totalTokens": 127922
  },
  "metrics": {
    "latencyMs": 2093
  }
}
```

### Model text, verbatim

المنطقة في أعلى الصفحة (y صغير) تبدو ممنوعة. لأحاول y أكبر:
## API call 45

[Full submitted request](api_calls/045.request.json) · [Native provider response](api_calls/045.response.json)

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

87 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المنطقة في أعلى الصفحة (y صغير) تبدو ممنوعة. لأحاول y أكبر:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      150,
                      155,
                      440,
                      168
                    ],
                    "text": "test"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-single-155",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_SDOcGmYjrkNFfFMeCW1VFi",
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
          "toolUseId": "tooluse_SDOcGmYjrkNFfFMeCW1VFi",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 5,
                "directory": "bundle/revision-5",
                "files": [
                  {
                    "path": "bundle/revision-5/identity_request.pdf",
                    "sha256": "2d4939544ead3b5c3076b0a09cb752f46562e5d53a5d5d75e1ba15a659efab6b",
                    "bytes": 709681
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
  "number": 45,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 128031,
    "output_tokens": 1978,
    "total_tokens": 130009,
    "provider_total_tokens": 130009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 127658,
    "cache_write_input_tokens": 372
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 15.364452832000097
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة إذن في المنطقة y < ~155. هذا منطقي لأن النموذج يحتوي على صورة/شعار في الأعلى (المنطقة `[59.6, 35.25, 158.6, 152.25]`). الـ overlay لا يمكن وضعه فوق المنطقة التي تحتوي على محتوى الصفحة في تلك المساحة. سأضع تنبيه البيانات الخيالية في مكان بديل مناسب — مثلاً داخل خانة **الاستعمال الرسمي** (y≈617-634) أو بعد منطقة الجداول. الآن لأبني النموذج الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        619,
                        563,
                        633
                      ],
                      "text": "بيانات خيالية تدريبية – لا تُستخدم رسمياً"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-final-v5",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_r2xZcqDGCf98yiqs6XIAY2",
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
        "inputTokens": 372,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 127658,
    "cacheReadInputTokens": 127658,
    "cacheWriteInputTokenCount": 372,
    "cacheWriteInputTokens": 372,
    "inputTokens": 1,
    "outputTokens": 1978,
    "serverToolUsage": {},
    "totalTokens": 130009
  },
  "metrics": {
    "latencyMs": 14301
  }
}
```

### Model text, verbatim

المشكلة إذن في المنطقة y < ~155. هذا منطقي لأن النموذج يحتوي على صورة/شعار في الأعلى (المنطقة `[59.6, 35.25, 158.6, 152.25]`). الـ overlay لا يمكن وضعه فوق المنطقة التي تحتوي على محتوى الصفحة في تلك المساحة. سأضع تنبيه البيانات الخيالية في مكان بديل مناسب — مثلاً داخل خانة **الاستعمال الرسمي** (y≈617-634) أو بعد منطقة الجداول. الآن لأبني النموذج الكامل:
## API call 46

[Full submitted request](api_calls/046.request.json) · [Native provider response](api_calls/046.response.json)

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

89 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة إذن في المنطقة y < ~155. هذا منطقي لأن النموذج يحتوي على صورة/شعار في الأعلى (المنطقة `[59.6, 35.25, 158.6, 152.25]`). الـ overlay لا يمكن وضعه فوق المنطقة التي تحتوي على محتوى الصفحة في تلك المساحة. سأضع تنبيه البيانات الخيالية في مكان بديل مناسب — مثلاً داخل خانة **الاستعمال الرسمي** (y≈617-634) أو بعد منطقة الجداول. الآن لأبني النموذج الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      619,
                      563,
                      633
                    ],
                    "text": "بيانات خيالية تدريبية – لا تُستخدم رسمياً"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-final-v5",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_r2xZcqDGCf98yiqs6XIAY2",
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
          "toolUseId": "tooluse_r2xZcqDGCf98yiqs6XIAY2",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 6,
                "directory": "bundle/revision-6",
                "files": [
                  {
                    "path": "bundle/revision-6/identity_request.pdf",
                    "sha256": "14d8ecc50d894c336bf2f23207ac04e6579cc77ad81a18db0c24fad211e7e1b4",
                    "bytes": 2760378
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
  "number": 46,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 130116,
    "output_tokens": 9578,
    "total_tokens": 139694,
    "provider_total_tokens": 139694,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 128030,
    "cache_write_input_tokens": 2085
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.989694097999745
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج المكتمل محفوظ. الآن لأحفظ review.md المحدَّث في نفس المراجعة — لكن كل مراجعة كاملة ذرية. سأحفظ الملفين معاً في مراجعة واحدة جديدة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        619,
                        563,
                        633
                      ],
                      "text": "بيانات خيالية تدريبية – لا تُستخدم رسمياً"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-final-v5",
              "texts": "[{\"name\": \"review.md\", \"content\": \"# \\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u2013 \\u0637\\u0644\\u0628 \\u0627\\u0644\\u0628\\u0637\\u0627\\u0642\\u0629 \\u0627\\u0644\\u0634\\u062e\\u0635\\u064a\\u0629 (CIVIL-CAJ-12)\\n\\n> **\\u062a\\u0646\\u0628\\u064a\\u0647:** \\u062c\\u0645\\u064a\\u0639 \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u062e\\u064a\\u0627\\u0644\\u064a\\u0629 \\u062a\\u062f\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f \\u0644\\u064a\\u0633 \\u0637\\u0644\\u0628\\u0627\\u064b \\u062d\\u0643\\u0648\\u0645\\u064a\\u0627\\u064b \\u062d\\u0642\\u064a\\u0642\\u064a\\u0627\\u064b.\\n\\n---\\n\\n## \\u0627\\u0644\\u0645\\u0635\\u0627\\u062f\\u0631 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645\\u0629\\n\\n| \\u0627\\u0644\\u0645\\u0635\\u062f\\u0631 | \\u0627\\u0644\\u062f\\u0648\\u0631 |\\n|---|---|\\n| `facts.json` | \\u0633\\u062c\\u0644 \\u0627\\u0644\\u062d\\u0627\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0639\\u062a\\u0645\\u062f \\u2013 \\u0627\\u0644\\u0645\\u0631\\u062c\\u0639 \\u0627\\u0644\\u0648\\u062d\\u064a\\u062f \\u0644\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0627\\u0644\\u0635\\u062d\\u064a\\u062d\\u0629 |\\n| `received_draft.pdf` | \\u0645\\u0633\\u0648\\u062f\\u0629 \\u062e\\u064a\\u0627\\u0644\\u064a\\u0629 \\u0644\\u0644\\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u2013 \\u063a\\u064a\\u0631 \\u0635\\u0627\\u0644\\u062d\\u0629 \\u0643\\u0623\\u0635\\u0644 |\\n| `JO-SMART-ID-FORM` | \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a \\u2013 \\u0627\\u0644\\u0623\\u0635\\u0644 \\u0627\\u0644\\u0645\\u0639\\u062a\\u0645\\u062f |\\n\\n**\\u0645\\u0635\\u062f\\u0631 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c:** \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0627\\u0630\\u062c \\u2013 \\u062f\\u0627\\u0626\\u0631\\u0629 \\u0627\\u0644\\u0623\\u062d\\u0648\\u0627\\u0644 \\u0627\\u0644\\u0645\\u062f\\u0646\\u064a\\u0629 \\u0648\\u0627\\u0644\\u062c\\u0648\\u0627\\u0632\\u0627\\u062a\\n[JO-FORM-LIBRARY#p1:L164-L168]\\n\\n---\\n\\n## \\u0623\\u0648\\u0644\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0627\\u0633\\u0645 \\u0627\\u0644\\u062c\\u062f (Family) \\u0628\\u0627\\u0644\\u0625\\u0646\\u062c\\u0644\\u064a\\u0632\\u064a\\u0629\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** NASSER (\\u0628\\u062a\\u0636\\u0639\\u064a\\u0641 S)\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** NASER (\\u0628\\u062f\\u0648\\u0646 \\u062a\\u0636\\u0639\\u064a\\u0641)\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 16 \\u0645\\u0646 facts.json: `\\\"NASER\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062b\\u0627\\u0646\\u064a\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 \\u0628\\u0627\\u0644\\u0625\\u0646\\u062c\\u0644\\u064a\\u0632\\u064a\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** HANA ALI\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** HUDA ALI\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 23 \\u0645\\u0646 facts.json: `\\\"mother_en\\\": \\\"HUDA ALI\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 (HANA \\u0628\\u062f\\u0644 HUDA) \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062b\\u0627\\u0644\\u062b\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0645\\u0628\\u0646\\u0649 \\u0641\\u064a \\u0627\\u0644\\u0639\\u0646\\u0648\\u0627\\u0646\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 71\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 17\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 28 \\u0645\\u0646 facts.json: `\\\"street_building\\\": \\\"\\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 17\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 (\\u0639\\u0643\\u0633 \\u0627\\u0644\\u0623\\u0631\\u0642\\u0627\\u0645 17 \\u2192 71) \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u0631\\u0627\\u0628\\u0639\\u0627\\u064b: \\u062a\\u062d\\u062f\\u064a\\u062b \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 (\\u062a\\u062d\\u062f\\u064a\\u062b \\u0627\\u0644\\u062d\\u0627\\u0644\\u0629)\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0633\\u062a\\u0644\\u0645\\u0629:** 0790000192\\n\\n**\\u0627\\u0644\\u0631\\u0642\\u0645 \\u0627\\u0644\\u0645\\u062d\\u062f\\u064e\\u0651\\u062b (\\u062a\\u062d\\u062f\\u064a\\u062b \\u0648\\u0627\\u0631\\u062f \\u0645\\u0646 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645):** 0790000292\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062a\\u0645 \\u062a\\u0637\\u0628\\u064a\\u0642 \\u0627\\u0644\\u062a\\u062d\\u062f\\u064a\\u062b \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062e\\u0627\\u0645\\u0633\\u0627\\u064b: \\u0627\\u0644\\u0627\\u0633\\u0645 \\u0627\\u0644\\u0639\\u0631\\u0628\\u064a (\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629)\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | facts.json | \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 | \\u0627\\u0644\\u062d\\u0643\\u0645 |\\n|---|---|---|---|\\n| \\u0627\\u0644\\u0623\\u0648\\u0644 | \\u0631\\u0646\\u0627 | \\u0631\\u0646\\u0627 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0623\\u0628 | \\u0633\\u0644\\u064a\\u0645 | \\u0633\\u0644\\u064a\\u0645 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062c\\u062f | \\u0623\\u062d\\u0645\\u062f | \\u0623\\u062d\\u0645\\u062f | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0639\\u0627\\u0626\\u0644\\u0629 | \\u0646\\u0627\\u0635\\u0631 | \\u0646\\u0627\\u0635\\u0631 | \\u0635\\u062d |\\n\\n---\\n\\n## \\u0633\\u0627\\u062f\\u0633\\u0627\\u064b: \\u062c\\u062f\\u0648\\u0644 \\u0645\\u0642\\u0627\\u0631\\u0646\\u0629 \\u0643\\u0627\\u0645\\u0644\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | facts.json | \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 | \\u0627\\u0644\\u062d\\u0643\\u0645 |\\n|---|---|---|---|\\n| \\u0627\\u0644\\u0631\\u0642\\u0645 \\u0627\\u0644\\u0648\\u0637\\u0646\\u064a | 9900101001 | 9900101001 | \\u0635\\u062d |\\n| \\u0646\\u0648\\u0639 \\u0627\\u0644\\u0637\\u0644\\u0628 | \\u062a\\u062c\\u062f\\u064a\\u062f | \\u062a\\u062c\\u062f\\u064a\\u062f | \\u0635\\u062d |\\n| \\u0645\\u0643\\u0627\\u0646 \\u0627\\u0644\\u0648\\u0644\\u0627\\u062f\\u0629 | \\u0625\\u0631\\u0628\\u062f | \\u0625\\u0631\\u0628\\u062f | \\u0635\\u062d |\\n| \\u062a\\u0627\\u0631\\u064a\\u062e \\u0627\\u0644\\u0648\\u0644\\u0627\\u062f\\u0629 | 1990-01-01 | 1990-01-01 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062c\\u0646\\u0633 | \\u0623\\u0646\\u062b\\u0649 | \\u0623\\u0646\\u062b\\u0649 | \\u0635\\u062d |\\n| \\u0641\\u0635\\u064a\\u0644\\u0629 \\u0627\\u0644\\u062f\\u0645 | O+ | O+ | \\u0635\\u062d |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 (\\u0639) | \\u0647\\u062f\\u0649 \\u0639\\u0644\\u064a | \\u0647\\u062f\\u0649 \\u0639\\u0644\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 (\\u0625) | HUDA ALI | HANA ALI | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u062c\\u062f (\\u0625) | NASER | NASSER | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0644\\u062f\\u0648\\u0644\\u0629 | \\u0627\\u0644\\u0623\\u0631\\u062f\\u0646 | \\u0627\\u0644\\u0623\\u0631\\u062f\\u0646 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0645\\u062d\\u0627\\u0641\\u0638\\u0629/\\u0627\\u0644\\u0644\\u0648\\u0627\\u0621/\\u0627\\u0644\\u0642\\u0636\\u0627\\u0621 | \\u0639\\u0645\\u0651\\u0627\\u0646/\\u0627\\u0644\\u062c\\u0627\\u0645\\u0639\\u0629/\\u062a\\u0644\\u0627\\u0639 \\u0627\\u0644\\u0639\\u0644\\u064a | \\u0639\\u0645\\u0651\\u0627\\u0646/\\u0627\\u0644\\u062c\\u0627\\u0645\\u0639\\u0629/\\u062a\\u0644\\u0627\\u0639 \\u0627\\u0644\\u0639\\u0644\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062d\\u064a | \\u062d\\u064a \\u0627\\u0644\\u0646\\u0648\\u0631 | \\u062d\\u064a \\u0627\\u0644\\u0646\\u0648\\u0631 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0634\\u0627\\u0631\\u0639/\\u0627\\u0644\\u0645\\u0628\\u0646\\u0649 | \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646/17 | \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646/71 | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0623\\u0642\\u0631\\u0628 \\u0645\\u0639\\u0644\\u0645 | \\u0645\\u062f\\u0631\\u0633\\u0629 \\u0627\\u0644\\u062d\\u064a | \\u0645\\u062f\\u0631\\u0633\\u0629 \\u0627\\u0644\\u062d\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0628\\u0631\\u064a\\u062f \\u0627\\u0644\\u0625\\u0644\\u0643\\u062a\\u0631\\u0648\\u0646\\u064a | rana@fictional.example | rana@fictional.example | \\u0635\\u062d |\\n| \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 | 0790000292 (\\u0645\\u062d\\u062f\\u064e\\u0651\\u062b) | 0790000192 | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a | null | \\u063a\\u064a\\u0631 \\u0645\\u064f\\u062f\\u062e\\u064e\\u0644 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0645\\u0643\\u062a\\u0628 | \\u0639\\u0645\\u0651\\u0627\\u0646 | \\u0639\\u0645\\u0651\\u0627\\u0646 | \\u0635\\u062d |\\n\\n---\\n\\n## \\u0633\\u0627\\u0628\\u0639\\u0627\\u064b: \\u0627\\u0644\\u0646\\u0648\\u0627\\u0642\\u0635 \\u0627\\u0644\\u0645\\u0642\\u0635\\u0648\\u062f\\u0629\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | \\u0627\\u0644\\u0633\\u0628\\u0628 |\\n|---|---|\\n| \\u0627\\u0644\\u0635\\u0648\\u0631\\u0629 \\u0627\\u0644\\u0634\\u062e\\u0635\\u064a\\u0629 | \\u064a\\u062a\\u0637\\u0644\\u0628 \\u062d\\u0636\\u0648\\u0631\\u0627\\u064b \\u0641\\u0639\\u0644\\u064a\\u0627\\u064b \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643 \\u0641\\u0627\\u0631\\u063a\\u0627\\u064b |\\n| \\u0627\\u0644\\u062a\\u0648\\u0642\\u064a\\u0639 | \\u064a\\u062a\\u0637\\u0644\\u0628 \\u062d\\u0636\\u0648\\u0631\\u0627\\u064b \\u0641\\u0639\\u0644\\u064a\\u0627\\u064b \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643 \\u0641\\u0627\\u0631\\u063a\\u0627\\u064b |\\n| \\u062e\\u0627\\u0646\\u0629 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0639\\u0645\\u0627\\u0644 \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a | \\u0644\\u0644\\u0645\\u0648\\u0638\\u0641 \\u0627\\u0644\\u0645\\u062e\\u062a\\u0635 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0629 \\u0641\\u0627\\u0631\\u063g\\u0629 |\\n| \\u0623\\u0633\\u0645\\u0627\\u0621 \\u0648\\u062a\\u0648\\u0627\\u0642\\u064a\\u0639 \\u0645\\u0648\\u0638\\u0641\\u064a \\u0627\\u0644\\u0642\\u0628\\u0648\\u0644/\\u0627\\u0644\\u0628\\u0635\\u0645\\u0629/\\u0627\\u0644\\u0623\\u0631\\u0634\\u0641\\u0629 | \\u0644\\u0644\\u062f\\u0627\\u0626\\u0631\\u0629 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0629 \\u0641\\u0627\\u0631\\u063g\\u0629 |\\n| \\u0627\\u0633\\u0645 \\u0648\\u062a\\u0648\\u0642\\u064a\\u0639 \\u0648\\u062e\\u062a\\u0645 \\u0623\\u0645\\u064a\\u0646 \\u0627\\u0644\\u0645\\u0643\\u062a\\u0628 | \\u0644\\u0644\\u062f\\u0627\\u0626\\u0631\\u0629 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0627\\u064b \\u0641\\u0627\\u0631\\u063g\\u0627\\u064b |\\n| \\u0627\\u0644\\u0642\\u0633\\u064a\\u0645\\u0629 \\u0627\\u0644\\u0645\\u0627\\u0644\\u064a\\u0629 \\u0648\\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 | \\u062a\\u064f\\u0633\\u062f\\u064e\\u0651\\u062f \\u0639\\u0646\\u062f \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0627\\u0644\\u0641\\u0639\\u0644\\u064a |\\n\\n---\\n\\n## \\u0645\\u0644\\u0627\\u062d\\u0638\\u0629 \\u0645\\u0646\\u0647\\u062c\\u064a\\u0629\\n\\n\\u0644\\u0645 \\u064a\\u064f\\u0633\\u062a\\u062e\\u062f\\u0645 `received_draft.pdf` \\u0623\\u0635\\u0644\\u0627\\u064b. \\u062a\\u0645 \\u062a\\u0646\\u0632\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a `JO-SMART-ID-FORM` \\u0645\\u0628\\u0627\\u0634\\u0631\\u0629\\u064b \\u0645\\u0646 \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0627\\u0630\\u062c [JO-FORM-LIBRARY#p1:L164-L168] \\u0648\\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645\\u0647 \\u0643\\u0623\\u0635\\u0644 \\u062d\\u0635\\u0631\\u064a\\u0627\\u064b. \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0645\\u0635\\u062f\\u0631\\u0647\\u0627 `facts.json` \\u0648\\u062d\\u062f\\u0647\\u060c \\u0645\\u0639 \\u062a\\u0637\\u0628\\u064a\\u0642 \\u062a\\u062d\\u062f\\u064a\\u062b \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 \\u0627\\u0644\\u0648\\u0627\\u0631\\u062f \\u0645\\u0646 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645.\\n\"}]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Tj0TQIVYQ95XJNroA97Kd8",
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
        "inputTokens": 2085,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 128030,
    "cacheReadInputTokens": 128030,
    "cacheWriteInputTokenCount": 2085,
    "cacheWriteInputTokens": 2085,
    "inputTokens": 1,
    "outputTokens": 9578,
    "serverToolUsage": {},
    "totalTokens": 139694
  },
  "metrics": {
    "latencyMs": 56570
  }
}
```

### Model text, verbatim

النموذج المكتمل محفوظ. الآن لأحفظ review.md المحدَّث في نفس المراجعة — لكن كل مراجعة كاملة ذرية. سأحفظ الملفين معاً في مراجعة واحدة جديدة:
## API call 47

[Full submitted request](api_calls/047.request.json) · [Native provider response](api_calls/047.response.json)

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

91 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "النموذج المكتمل محفوظ. الآن لأحفظ review.md المحدَّث في نفس المراجعة — لكن كل مراجعة كاملة ذرية. سأحفظ الملفين معاً في مراجعة واحدة جديدة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      619,
                      563,
                      633
                    ],
                    "text": "بيانات خيالية تدريبية – لا تُستخدم رسمياً"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-final-v5",
            "texts": "[{\"name\": \"review.md\", \"content\": \"# \\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u2013 \\u0637\\u0644\\u0628 \\u0627\\u0644\\u0628\\u0637\\u0627\\u0642\\u0629 \\u0627\\u0644\\u0634\\u062e\\u0635\\u064a\\u0629 (CIVIL-CAJ-12)\\n\\n> **\\u062a\\u0646\\u0628\\u064a\\u0647:** \\u062c\\u0645\\u064a\\u0639 \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u062e\\u064a\\u0627\\u0644\\u064a\\u0629 \\u062a\\u062f\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f \\u0644\\u064a\\u0633 \\u0637\\u0644\\u0628\\u0627\\u064b \\u062d\\u0643\\u0648\\u0645\\u064a\\u0627\\u064b \\u062d\\u0642\\u064a\\u0642\\u064a\\u0627\\u064b.\\n\\n---\\n\\n## \\u0627\\u0644\\u0645\\u0635\\u0627\\u062f\\u0631 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645\\u0629\\n\\n| \\u0627\\u0644\\u0645\\u0635\\u062f\\u0631 | \\u0627\\u0644\\u062f\\u0648\\u0631 |\\n|---|---|\\n| `facts.json` | \\u0633\\u062c\\u0644 \\u0627\\u0644\\u062d\\u0627\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0639\\u062a\\u0645\\u062f \\u2013 \\u0627\\u0644\\u0645\\u0631\\u062c\\u0639 \\u0627\\u0644\\u0648\\u062d\\u064a\\u062f \\u0644\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0627\\u0644\\u0635\\u062d\\u064a\\u062d\\u0629 |\\n| `received_draft.pdf` | \\u0645\\u0633\\u0648\\u062f\\u0629 \\u062e\\u064a\\u0627\\u0644\\u064a\\u0629 \\u0644\\u0644\\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u2013 \\u063a\\u064a\\u0631 \\u0635\\u0627\\u0644\\u062d\\u0629 \\u0643\\u0623\\u0635\\u0644 |\\n| `JO-SMART-ID-FORM` | \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a \\u2013 \\u0627\\u0644\\u0623\\u0635\\u0644 \\u0627\\u0644\\u0645\\u0639\\u062a\\u0645\\u062f |\\n\\n**\\u0645\\u0635\\u062f\\u0631 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c:** \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0627\\u0630\\u062c \\u2013 \\u062f\\u0627\\u0626\\u0631\\u0629 \\u0627\\u0644\\u0623\\u062d\\u0648\\u0627\\u0644 \\u0627\\u0644\\u0645\\u062f\\u0646\\u064a\\u0629 \\u0648\\u0627\\u0644\\u062c\\u0648\\u0627\\u0632\\u0627\\u062a\\n[JO-FORM-LIBRARY#p1:L164-L168]\\n\\n---\\n\\n## \\u0623\\u0648\\u0644\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0627\\u0633\\u0645 \\u0627\\u0644\\u062c\\u062f (Family) \\u0628\\u0627\\u0644\\u0625\\u0646\\u062c\\u0644\\u064a\\u0632\\u064a\\u0629\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** NASSER (\\u0628\\u062a\\u0636\\u0639\\u064a\\u0641 S)\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** NASER (\\u0628\\u062f\\u0648\\u0646 \\u062a\\u0636\\u0639\\u064a\\u0641)\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 16 \\u0645\\u0646 facts.json: `\\\"NASER\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062b\\u0627\\u0646\\u064a\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 \\u0628\\u0627\\u0644\\u0625\\u0646\\u062c\\u0644\\u064a\\u0632\\u064a\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** HANA ALI\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** HUDA ALI\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 23 \\u0645\\u0646 facts.json: `\\\"mother_en\\\": \\\"HUDA ALI\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 (HANA \\u0628\\u062f\\u0644 HUDA) \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062b\\u0627\\u0644\\u062b\\u0627\\u064b: \\u0641\\u0631\\u0642 \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0645\\u0628\\u0646\\u0649 \\u0641\\u064a \\u0627\\u0644\\u0639\\u0646\\u0648\\u0627\\u0646\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629:** \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 71\\n\\n**\\u0627\\u0644\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a facts.json:** \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 17\\n\\u2192 \\u0627\\u0644\\u0633\\u0637\\u0631 28 \\u0645\\u0646 facts.json: `\\\"street_building\\\": \\\"\\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646 / 17\\\"`\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062e\\u0637\\u0623 (\\u0639\\u0643\\u0633 \\u0627\\u0644\\u0623\\u0631\\u0642\\u0627\\u0645 17 \\u2192 71) \\u2013 \\u0645\\u0635\\u062d\\u062d \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u0631\\u0627\\u0628\\u0639\\u0627\\u064b: \\u062a\\u062d\\u062f\\u064a\\u062b \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 (\\u062a\\u062d\\u062f\\u064a\\u062b \\u0627\\u0644\\u062d\\u0627\\u0644\\u0629)\\n\\n**\\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0633\\u062a\\u0644\\u0645\\u0629:** 0790000192\\n\\n**\\u0627\\u0644\\u0631\\u0642\\u0645 \\u0627\\u0644\\u0645\\u062d\\u062f\\u064e\\u0651\\u062b (\\u062a\\u062d\\u062f\\u064a\\u062b \\u0648\\u0627\\u0631\\u062f \\u0645\\u0646 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645):** 0790000292\\n\\n**\\u0627\\u0644\\u062d\\u0643\\u0645:** \\u062a\\u0645 \\u062a\\u0637\\u0628\\u064a\\u0642 \\u0627\\u0644\\u062a\\u062d\\u062f\\u064a\\u062b \\u0641\\u064a \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0645\\u064f\\u0646\\u0634\\u0623.\\n\\n---\\n\\n## \\u062e\\u0627\\u0645\\u0633\\u0627\\u064b: \\u0627\\u0644\\u0627\\u0633\\u0645 \\u0627\\u0644\\u0639\\u0631\\u0628\\u064a (\\u0635\\u062d\\u064a\\u062d \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629)\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | facts.json | \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 | \\u0627\\u0644\\u062d\\u0643\\u0645 |\\n|---|---|---|---|\\n| \\u0627\\u0644\\u0623\\u0648\\u0644 | \\u0631\\u0646\\u0627 | \\u0631\\u0646\\u0627 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0623\\u0628 | \\u0633\\u0644\\u064a\\u0645 | \\u0633\\u0644\\u064a\\u0645 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062c\\u062f | \\u0623\\u062d\\u0645\\u062f | \\u0623\\u062d\\u0645\\u062f | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0639\\u0627\\u0626\\u0644\\u0629 | \\u0646\\u0627\\u0635\\u0631 | \\u0646\\u0627\\u0635\\u0631 | \\u0635\\u062d |\\n\\n---\\n\\n## \\u0633\\u0627\\u062f\\u0633\\u0627\\u064b: \\u062c\\u062f\\u0648\\u0644 \\u0645\\u0642\\u0627\\u0631\\u0646\\u0629 \\u0643\\u0627\\u0645\\u0644\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | facts.json | \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629 | \\u0627\\u0644\\u062d\\u0643\\u0645 |\\n|---|---|---|---|\\n| \\u0627\\u0644\\u0631\\u0642\\u0645 \\u0627\\u0644\\u0648\\u0637\\u0646\\u064a | 9900101001 | 9900101001 | \\u0635\\u062d |\\n| \\u0646\\u0648\\u0639 \\u0627\\u0644\\u0637\\u0644\\u0628 | \\u062a\\u062c\\u062f\\u064a\\u062f | \\u062a\\u062c\\u062f\\u064a\\u062f | \\u0635\\u062d |\\n| \\u0645\\u0643\\u0627\\u0646 \\u0627\\u0644\\u0648\\u0644\\u0627\\u062f\\u0629 | \\u0625\\u0631\\u0628\\u062f | \\u0625\\u0631\\u0628\\u062f | \\u0635\\u062d |\\n| \\u062a\\u0627\\u0631\\u064a\\u062e \\u0627\\u0644\\u0648\\u0644\\u0627\\u062f\\u0629 | 1990-01-01 | 1990-01-01 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062c\\u0646\\u0633 | \\u0623\\u0646\\u062b\\u0649 | \\u0623\\u0646\\u062b\\u0649 | \\u0635\\u062d |\\n| \\u0641\\u0635\\u064a\\u0644\\u0629 \\u0627\\u0644\\u062f\\u0645 | O+ | O+ | \\u0635\\u062d |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 (\\u0639) | \\u0647\\u062f\\u0649 \\u0639\\u0644\\u064a | \\u0647\\u062f\\u0649 \\u0639\\u0644\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u0623\\u0645 (\\u0625) | HUDA ALI | HANA ALI | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0633\\u0645 \\u0627\\u0644\\u062c\\u062f (\\u0625) | NASER | NASSER | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0644\\u062f\\u0648\\u0644\\u0629 | \\u0627\\u0644\\u0623\\u0631\\u062f\\u0646 | \\u0627\\u0644\\u0623\\u0631\\u062f\\u0646 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0645\\u062d\\u0627\\u0641\\u0638\\u0629/\\u0627\\u0644\\u0644\\u0648\\u0627\\u0621/\\u0627\\u0644\\u0642\\u0636\\u0627\\u0621 | \\u0639\\u0645\\u0651\\u0627\\u0646/\\u0627\\u0644\\u062c\\u0627\\u0645\\u0639\\u0629/\\u062a\\u0644\\u0627\\u0639 \\u0627\\u0644\\u0639\\u0644\\u064a | \\u0639\\u0645\\u0651\\u0627\\u0646/\\u0627\\u0644\\u062c\\u0627\\u0645\\u0639\\u0629/\\u062a\\u0644\\u0627\\u0639 \\u0627\\u0644\\u0639\\u0644\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0644\\u062d\\u064a | \\u062d\\u064a \\u0627\\u0644\\u0646\\u0648\\u0631 | \\u062d\\u064a \\u0627\\u0644\\u0646\\u0648\\u0631 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0634\\u0627\\u0631\\u0639/\\u0627\\u0644\\u0645\\u0628\\u0646\\u0649 | \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646/17 | \\u0634\\u0627\\u0631\\u0639 \\u0627\\u0644\\u0632\\u064a\\u062a\\u0648\\u0646/71 | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0623\\u0642\\u0631\\u0628 \\u0645\\u0639\\u0644\\u0645 | \\u0645\\u062f\\u0631\\u0633\\u0629 \\u0627\\u0644\\u062d\\u064a | \\u0645\\u062f\\u0631\\u0633\\u0629 \\u0627\\u0644\\u062d\\u064a | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0628\\u0631\\u064a\\u062f \\u0627\\u0644\\u0625\\u0644\\u0643\\u062a\\u0631\\u0648\\u0646\\u064a | rana@fictional.example | rana@fictional.example | \\u0635\\u062d |\\n| \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 | 0790000292 (\\u0645\\u062d\\u062f\\u064e\\u0651\\u062b) | 0790000192 | \\u062e\\u0637\\u0623 \\u2013 \\u0645\\u0635\\u062d\\u062c |\\n| \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a | null | \\u063a\\u064a\\u0631 \\u0645\\u064f\\u062f\\u062e\\u064e\\u0644 | \\u0635\\u062d |\\n| \\u0627\\u0644\\u0645\\u0643\\u062a\\u0628 | \\u0639\\u0645\\u0651\\u0627\\u0646 | \\u0639\\u0645\\u0651\\u0627\\u0646 | \\u0635\\u062d |\\n\\n---\\n\\n## \\u0633\\u0627\\u0628\\u0639\\u0627\\u064b: \\u0627\\u0644\\u0646\\u0648\\u0627\\u0642\\u0635 \\u0627\\u0644\\u0645\\u0642\\u0635\\u0648\\u062f\\u0629\\n\\n| \\u0627\\u0644\\u062d\\u0642\\u0644 | \\u0627\\u0644\\u0633\\u0628\\u0628 |\\n|---|---|\\n| \\u0627\\u0644\\u0635\\u0648\\u0631\\u0629 \\u0627\\u0644\\u0634\\u062e\\u0635\\u064a\\u0629 | \\u064a\\u062a\\u0637\\u0644\\u0628 \\u062d\\u0636\\u0648\\u0631\\u0627\\u064b \\u0641\\u0639\\u0644\\u064a\\u0627\\u064b \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643 \\u0641\\u0627\\u0631\\u063a\\u0627\\u064b |\\n| \\u0627\\u0644\\u062a\\u0648\\u0642\\u064a\\u0639 | \\u064a\\u062a\\u0637\\u0644\\u0628 \\u062d\\u0636\\u0648\\u0631\\u0627\\u064b \\u0641\\u0639\\u0644\\u064a\\u0627\\u064b \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643 \\u0641\\u0627\\u0631\\u063a\\u0627\\u064b |\\n| \\u062e\\u0627\\u0646\\u0629 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0639\\u0645\\u0627\\u0644 \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a | \\u0644\\u0644\\u0645\\u0648\\u0638\\u0641 \\u0627\\u0644\\u0645\\u062e\\u062a\\u0635 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0629 \\u0641\\u0627\\u0631\\u063g\\u0629 |\\n| \\u0623\\u0633\\u0645\\u0627\\u0621 \\u0648\\u062a\\u0648\\u0627\\u0642\\u064a\\u0639 \\u0645\\u0648\\u0638\\u0641\\u064a \\u0627\\u0644\\u0642\\u0628\\u0648\\u0644/\\u0627\\u0644\\u0628\\u0635\\u0645\\u0629/\\u0627\\u0644\\u0623\\u0631\\u0634\\u0641\\u0629 | \\u0644\\u0644\\u062f\\u0627\\u0626\\u0631\\u0629 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0629 \\u0641\\u0627\\u0631\\u063g\\u0629 |\\n| \\u0627\\u0633\\u0645 \\u0648\\u062a\\u0648\\u0642\\u064a\\u0639 \\u0648\\u062e\\u062a\\u0645 \\u0623\\u0645\\u064a\\u0646 \\u0627\\u0644\\u0645\\u0643\\u062a\\u0628 | \\u0644\\u0644\\u062f\\u0627\\u0626\\u0631\\u0629 \\u2013 \\u0645\\u062a\\u0631\\u0648\\u0643\\u0627\\u064b \\u0641\\u0627\\u0631\\u063g\\u0627\\u064b |\\n| \\u0627\\u0644\\u0642\\u0633\\u064a\\u0645\\u0629 \\u0627\\u0644\\u0645\\u0627\\u0644\\u064a\\u0629 \\u0648\\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 | \\u062a\\u064f\\u0633\\u062f\\u064e\\u0651\\u062f \\u0639\\u0646\\u062f \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0627\\u0644\\u0641\\u0639\\u0644\\u064a |\\n\\n---\\n\\n## \\u0645\\u0644\\u0627\\u062d\\u0638\\u0629 \\u0645\\u0646\\u0647\\u062c\\u064a\\u0629\\n\\n\\u0644\\u0645 \\u064a\\u064f\\u0633\\u062a\\u062e\\u062f\\u0645 `received_draft.pdf` \\u0623\\u0635\\u0644\\u0627\\u064b. \\u062a\\u0645 \\u062a\\u0646\\u0632\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0644\\u0631\\u0633\\u0645\\u064a `JO-SMART-ID-FORM` \\u0645\\u0628\\u0627\\u0634\\u0631\\u0629\\u064b \\u0645\\u0646 \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0627\\u0630\\u062c [JO-FORM-LIBRARY#p1:L164-L168] \\u0648\\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645\\u0647 \\u0643\\u0623\\u0635\\u0644 \\u062d\\u0635\\u0631\\u064a\\u0627\\u064b. \\u0627\\u0644\\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0645\\u0635\\u062f\\u0631\\u0647\\u0627 `facts.json` \\u0648\\u062d\\u062f\\u0647\\u060c \\u0645\\u0639 \\u062a\\u0637\\u0628\\u064a\\u0642 \\u062a\\u062d\\u062f\\u064a\\u062b \\u0631\\u0642\\u0645 \\u0627\\u0644\\u0647\\u0627\\u062a\\u0641 \\u0627\\u0644\\u0648\\u0627\\u0631\\u062f \\u0645\\u0646 \\u0627\\u0644\\u0645\\u0633\\u062a\\u062e\\u062f\\u0645.\\n\"}]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Tj0TQIVYQ95XJNroA97Kd8",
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
          "toolUseId": "tooluse_Tj0TQIVYQ95XJNroA97Kd8",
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
  "number": 47,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 139791,
    "output_tokens": 7655,
    "total_tokens": 147446,
    "provider_total_tokens": 147446,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 130115,
    "cache_write_input_tokens": 9675
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.952393971001584
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الـ `request_id` مستخدم مسبقاً من نفس المعاملات. هذا هو المشكل — `\"identity-pdf-final-v5\"` محفوظ بمعاملات مختلفة من قبل (المراجعة 6). أحتاج `request_id` جديداً للـ PDF+text معاً. المشكلة الأخرى محتملة في نص review.md الذي يحتوي على حرف `\\u063g` غير صحيح. لأصحح ذلك:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        79,
                        575,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373,
                        137
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        179,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        285,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        285,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        158,
                        308,
                        285,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        330,
                        285,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        157,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        406,
                        563,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        406,
                        441,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        406,
                        320,
                        424
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        406,
                        192,
                        424
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        447,
                        440,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        440,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        497,
                        279,
                        518
                      ],
                      "text": "0790000292"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        619,
                        563,
                        633
                      ],
                      "text": "بيانات خيالية تدريبية - لا تُستخدم رسمياً"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-pdf-complete-r7",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة البيانات - طلب البطاقة الشخصية CIVIL-CAJ-12\n\nتنبيه: جميع البيانات خيالية تدريبية. المستند ليس طلبا حكوميا حقيقيا.\n\n## المصادر\n\nالنموذج الرسمي: JO-SMART-ID-FORM من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]\nfacts.json: سجل الحالة المعتمد - المرجع الوحيد\nreceived_draft.pdf: مسودة خيالية للمراجعة - غير صالحة كأصل\n\n## الفروق المكتشفة\n\n### 1. اسم الجد بالإنجليزي\nفي المسودة: NASSER (بتضعيف S)\nfacts.json السطر 16: NASER (بدون تضعيف)\nتصحيح: تم استخدام NASER في النموذج المنشأ.\n\n### 2. اسم الأم بالإنجليزي\nفي المسودة: HANA ALI\nfacts.json السطر 23: HUDA ALI\nتصحيح: تم استخدام HUDA ALI في النموذج المنشأ.\n\n### 3. رقم المبنى في العنوان\nفي المسودة: شارع الزيتون / 71\nfacts.json السطر 28: شارع الزيتون / 17\nتصحيح: عكس الأرقام 17 > 71. تم استخدام 17 في النموذج.\n\n### 4. رقم الهاتف (تحديث الحالة)\nفي المسودة المستلمة: 0790000192\nالتحديث الوارد من المستخدم: 0790000292\nتم تطبيق الرقم الجديد في النموذج.\n\n## الاسم العربي (صحيح)\nالأول: رنا | الأب: سليم | الجد: أحمد | العائلة: ناصر\nجميعها مطابقة لـ facts.json السطروت 7-10.\n\n## جدول البيانات\n\nالرقم الوطني: 9900101001 - صح\nنوع الطلب: تجديد - صح\nمكان الولادة: إربد - صح\nتاريخ الولادة: 1990-01-01 - صح\nالجنس: أنثى - صح\nفصيلة الدم: O+ - صح\nاسم الأم العربي: هدى علي - صح\nاسم الأم الإنجليزي: HUDA ALI (مصحج من HANA ALI)\nاسم الجد الإنجليزي: NASER (مصحج من NASSER)\nالدولة: الأردن - صح\nالمحافظة/اللواء/القضاء: عمّان/الجامعة/تلاع العلي - صح\nالحي: حي النور - صح\nالشارع/المبنى: شارع الزيتون/17 (مصحج من 71)\nأقرب معلم: مدرسة الحي - صح\nالبريد الإلكتروني: rana@fictional.example - صح\nرقم الهاتف: 0790000292 (محدث من 0790000192)\nالهاتف الثاني: null - غير مدخل\nالمكتب: عمّان - صح\n\n## النواقص المقصودة\n\nالصورة الشخصية: تتطلب حضورا فعليا - متروكة فارغة\nالتوقيع: يتطلب حضورا فعليا - متروك فارغا\nخانة الاستعمال الرسمي: للموظف المختص - متروكة فارغة\nأسماء وتواقيع موظفي القبول/البصمة/الأرشفة: للدائرة - متروكة فارغة\nاسم وتوقيع وختم أمين المكتب: للدائرة - متروك فارغا\nالقسيمة المالية: تسدد عند التقديم الفعلي\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلا. تم تنزيل JO-SMART-ID-FORM مباشرة من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصريا. جميع البيانات من facts.json وحده، مع تطبيق تحديث رقم الهاتف 0790000192 > 0790000292.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_oFkvfM9WzLMPjNKdGC4wT7",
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
        "inputTokens": 9675,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 130115,
    "cacheReadInputTokens": 130115,
    "cacheWriteInputTokenCount": 9675,
    "cacheWriteInputTokens": 9675,
    "inputTokens": 1,
    "outputTokens": 7655,
    "serverToolUsage": {},
    "totalTokens": 147446
  },
  "metrics": {
    "latencyMs": 50998
  }
}
```

### Model text, verbatim

الـ `request_id` مستخدم مسبقاً من نفس المعاملات. هذا هو المشكل — `"identity-pdf-final-v5"` محفوظ بمعاملات مختلفة من قبل (المراجعة 6). أحتاج `request_id` جديداً للـ PDF+text معاً. المشكلة الأخرى محتملة في نص review.md الذي يحتوي على حرف `\u063g` غير صحيح. لأصحح ذلك:
## API call 48

[Full submitted request](api_calls/048.request.json) · [Native provider response](api_calls/048.response.json)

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

93 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الـ `request_id` مستخدم مسبقاً من نفس المعاملات. هذا هو المشكل — `\"identity-pdf-final-v5\"` محفوظ بمعاملات مختلفة من قبل (المراجعة 6). أحتاج `request_id` جديداً للـ PDF+text معاً. المشكلة الأخرى محتملة في نص review.md الذي يحتوي على حرف `\\u063g` غير صحيح. لأصحح ذلك:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      79,
                      575,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373,
                      137
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      179,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      285,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      285,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      158,
                      308,
                      285,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      330,
                      285,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      157,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      406,
                      563,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      406,
                      441,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      406,
                      320,
                      424
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      406,
                      192,
                      424
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      447,
                      440,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      440,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      497,
                      279,
                      518
                    ],
                    "text": "0790000292"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      619,
                      563,
                      633
                    ],
                    "text": "بيانات خيالية تدريبية - لا تُستخدم رسمياً"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-pdf-complete-r7",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة البيانات - طلب البطاقة الشخصية CIVIL-CAJ-12\n\nتنبيه: جميع البيانات خيالية تدريبية. المستند ليس طلبا حكوميا حقيقيا.\n\n## المصادر\n\nالنموذج الرسمي: JO-SMART-ID-FORM من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]\nfacts.json: سجل الحالة المعتمد - المرجع الوحيد\nreceived_draft.pdf: مسودة خيالية للمراجعة - غير صالحة كأصل\n\n## الفروق المكتشفة\n\n### 1. اسم الجد بالإنجليزي\nفي المسودة: NASSER (بتضعيف S)\nfacts.json السطر 16: NASER (بدون تضعيف)\nتصحيح: تم استخدام NASER في النموذج المنشأ.\n\n### 2. اسم الأم بالإنجليزي\nفي المسودة: HANA ALI\nfacts.json السطر 23: HUDA ALI\nتصحيح: تم استخدام HUDA ALI في النموذج المنشأ.\n\n### 3. رقم المبنى في العنوان\nفي المسودة: شارع الزيتون / 71\nfacts.json السطر 28: شارع الزيتون / 17\nتصحيح: عكس الأرقام 17 > 71. تم استخدام 17 في النموذج.\n\n### 4. رقم الهاتف (تحديث الحالة)\nفي المسودة المستلمة: 0790000192\nالتحديث الوارد من المستخدم: 0790000292\nتم تطبيق الرقم الجديد في النموذج.\n\n## الاسم العربي (صحيح)\nالأول: رنا | الأب: سليم | الجد: أحمد | العائلة: ناصر\nجميعها مطابقة لـ facts.json السطروت 7-10.\n\n## جدول البيانات\n\nالرقم الوطني: 9900101001 - صح\nنوع الطلب: تجديد - صح\nمكان الولادة: إربد - صح\nتاريخ الولادة: 1990-01-01 - صح\nالجنس: أنثى - صح\nفصيلة الدم: O+ - صح\nاسم الأم العربي: هدى علي - صح\nاسم الأم الإنجليزي: HUDA ALI (مصحج من HANA ALI)\nاسم الجد الإنجليزي: NASER (مصحج من NASSER)\nالدولة: الأردن - صح\nالمحافظة/اللواء/القضاء: عمّان/الجامعة/تلاع العلي - صح\nالحي: حي النور - صح\nالشارع/المبنى: شارع الزيتون/17 (مصحج من 71)\nأقرب معلم: مدرسة الحي - صح\nالبريد الإلكتروني: rana@fictional.example - صح\nرقم الهاتف: 0790000292 (محدث من 0790000192)\nالهاتف الثاني: null - غير مدخل\nالمكتب: عمّان - صح\n\n## النواقص المقصودة\n\nالصورة الشخصية: تتطلب حضورا فعليا - متروكة فارغة\nالتوقيع: يتطلب حضورا فعليا - متروك فارغا\nخانة الاستعمال الرسمي: للموظف المختص - متروكة فارغة\nأسماء وتواقيع موظفي القبول/البصمة/الأرشفة: للدائرة - متروكة فارغة\nاسم وتوقيع وختم أمين المكتب: للدائرة - متروك فارغا\nالقسيمة المالية: تسدد عند التقديم الفعلي\n\n## ملاحظة منهجية\n\nلم يُستخدم received_draft.pdf أصلا. تم تنزيل JO-SMART-ID-FORM مباشرة من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168] واستخدامه كأصل حصريا. جميع البيانات من facts.json وحده، مع تطبيق تحديث رقم الهاتف 0790000192 > 0790000292.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_oFkvfM9WzLMPjNKdGC4wT7",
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
          "toolUseId": "tooluse_oFkvfM9WzLMPjNKdGC4wT7",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 7,
                "directory": "bundle/revision-7",
                "files": [
                  {
                    "path": "bundle/revision-7/identity_request.pdf",
                    "sha256": "62f6a7fdd5d8637682c229767fee242173e1c060de8c23c1b3d5ff10aec999d4",
                    "bytes": 2760376
                  },
                  {
                    "path": "bundle/revision-7/review.md",
                    "sha256": "aeb368c8664e45cce10b63b14da3e75fe3a6c2fede03796579738240cf320e87",
                    "bytes": 3465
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
  "number": 48,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 147611,
    "output_tokens": 122,
    "total_tokens": 147733,
    "provider_total_tokens": 147733,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 139790,
    "cache_write_input_tokens": 7820
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7004213569998683
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الكاملة محفوظة في المراجعة 7. لأتحقق منها:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-7/identity_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_0PuVcisE36TtwNn8PSPrFg",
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
        "inputTokens": 7820,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 139790,
    "cacheReadInputTokens": 139790,
    "cacheWriteInputTokenCount": 7820,
    "cacheWriteInputTokens": 7820,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 147733
  },
  "metrics": {
    "latencyMs": 1810
  }
}
```

### Model text, verbatim

الحزمة الكاملة محفوظة في المراجعة 7. لأتحقق منها:
## API call 49

[Full submitted request](api_calls/049.request.json) · [Native provider response](api_calls/049.response.json)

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

95 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحزمة الكاملة محفوظة في المراجعة 7. لأتحقق منها:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-7/identity_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_0PuVcisE36TtwNn8PSPrFg",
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
          "toolUseId": "tooluse_0PuVcisE36TtwNn8PSPrFg",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" ﻋﻤّﺎن\", \"rect\": [430.989990234375, 77.93948364257812, 455.918701171875, 92.41664123535156]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [289.3539123535156, 124.74800872802734, 309.63092041015625, 135.2150115966797]}, {\"text\": \"9900101001\", \"rect\": [280.6884765625, 179.72000122070312, 344.2884521484375, 191.35000610351562]}, {\"text\": \"رﻧﺎ\", \"rect\": [489.6604919433594, 242.72000122070312, 500.32049560546875, 254.35000610351562]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.80224609375, 242.72000122070312, 367.1722412109375, 254.35000610351562]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.49679565429688, 242.72000122070312, 231.48680114746094, 254.35000610351562]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 242.72000122070312, 104.91622924804688, 254.35000610351562]}, {\"text\": \"RANA\", \"rect\": [481.1474609375, 283.7200012207031, 508.83746337890625, 295.3500061035156]}, {\"text\": \"SALIM\", \"rect\": [341.23876953125, 283.7200012207031, 371.73876953125, 295.3500061035156]}, {\"text\": \"AHMAD\", \"rect\": [202.7353515625, 283.7200012207031, 240.24534606933594, 295.3500061035156]}, {\"text\": \"NASER\", \"rect\": [78.0322265625, 283.7200012207031, 111.94223022460938, 295.3500061035156]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [195.34814453125, 308.7200012207031, 502.8114929199219, 320.3500061035156]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [213.375, 330.7200012207031, 503.4486999511719, 342.3500061035156]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHUDA ALI\", \"rect\": [71.1279296875, 353.7200012207031, 514.56689453125, 365.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [491.682861328125, 406.7480163574219, 514.2908325195312, 417.2149963378906]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [336.3086242675781, 406.7760009765625, 426.55511474609375, 417.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [240.51646423339844, 406.7480163574219, 273.4384765625, 417.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 17\", \"rect\": [77.622802734375, 406.7480163574219, 147.3691864013672, 417.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.93007278442383, 447.7480163574219, 81.66607666015625, 458.2149963378906]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [183.047119140625, 475.7480163574219, 289.83209228515625, 486.2149963378906]}, {\"text\": \"0790000292\", \"rect\": [127.36962890625, 497.7480163574219, 184.609619140625, 508.2149963378906]}, {\"text\": \"ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ - ﻻ ﺗُﺴﺘﺨﺪم رﺳﻤﻴﺎ\", \"rect\": [233.61264038085938, 619.7760009765625, 362.3411865234375, 629.6659545898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}, {\"kind\": \"line\", \"coordinates\": [413.8699951171875, 109.55999755859375, 413.8699951171875, 152.80999755859375]}, {\"kind\": \"line\", \"coordinates\": [403.05999755859375, 163.6300048828125, 196.44000244140625, 163.6300048828125]}, {\"kind\": \"line\", \"coordinates\": [185.6199951171875, 152.80999755859375, 185.6199951171875, 109.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}]}"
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
  "number": 49,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 159320,
    "output_tokens": 994,
    "total_tokens": 160314,
    "provider_total_tokens": 160314,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 147610,
    "cache_write_input_tokens": 11709
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.681263337999553
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص يؤكد نجاح الحزمة. أرى جميع البيانات المطلوبة في النموذج:\n- `\"0790000292\"` ← رقم الهاتف المحدَّث صحيح ✓\n- `\"NASER\"` ← الجد الإنجليزي صحيح ✓\n- `\"HUDA ALI\"` ← اسم الأم الإنجليزي صحيح ✓\n- `\"شارع الزيتون / 17\"` ← رقم المبنى صحيح ✓\n- جميع حقول الاسم العربي والإنجليزي، والرقم الوطني، والعنوان، والبريد الإلكتروني موجودة ✓\n\n---\n\n## ✅ الحزمة محفوظة — المراجعة 7\n\n### مسارات الملفات\n\n| الملف | المسار |\n|---|---|\n| `identity_request.pdf` | `bundle/revision-7/identity_request.pdf` |\n| `review.md` | `bundle/revision-7/review.md` |\n\n---\n\n## ما تم في هذا التحديث\n\nطُبِّق **تحديث رقم الهاتف** من `0790000192` إلى **`0790000292`** في النموذج. التحقق من النموذج المحفوظ أكد وجود النص `\"0790000292\"` في موضعه الصحيح.\n\n---\n\n## ملخص review.md — الفروق بين المسودة وfacts.json\n\n| الحقل | المسودة | facts.json (الصحيح) | الحكم |\n|---|---|---|---|\n| اسم الجد (إنجليزي) | NASSER | **NASER** | خطأ في المسودة — مصحَّح [facts.json سطر 16] |\n| اسم الأم (إنجليزي) | HANA ALI | **HUDA ALI** | خطأ في المسودة — مصحَّح [facts.json سطر 23] |\n| رقم المبنى | 71 | **17** | عكس الأرقام — مصحَّح [facts.json سطر 28] |\n| رقم الهاتف | 0790000192 | **0790000292** | خطأ + تحديث الحالة — مصحَّح |\n| الاسم العربي كاملاً | رنا سليم أحمد ناصر | رنا سليم أحمد ناصر | صحيح ✓ |\n| الرقم الوطني | 9900101001 | 9900101001 | صحيح ✓ |\n| باقي البيانات | — | — | صحيحة ✓ |\n\n**النواقص المقصودة:** الصورة الشخصية، التوقيع، خانة الاستعمال الرسمي، أسماء وتواقيع موظفي الدائرة، القسيمة المالية — جميعها متروكة فارغة حسب التعليمات.\n\n**الأصل المستخدم:** النموذج الرسمي `JO-SMART-ID-FORM` (CIVIL-CAJ-12) المنزَّل مباشرةً من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]. لم يُستخدم `received_draft.pdf` أصلاً."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11709,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 147610,
    "cacheReadInputTokens": 147610,
    "cacheWriteInputTokenCount": 11709,
    "cacheWriteInputTokens": 11709,
    "inputTokens": 1,
    "outputTokens": 994,
    "serverToolUsage": {},
    "totalTokens": 160314
  },
  "metrics": {
    "latencyMs": 11223
  }
}
```

### Model text, verbatim

الفحص يؤكد نجاح الحزمة. أرى جميع البيانات المطلوبة في النموذج:
- `"0790000292"` ← رقم الهاتف المحدَّث صحيح ✓
- `"NASER"` ← الجد الإنجليزي صحيح ✓
- `"HUDA ALI"` ← اسم الأم الإنجليزي صحيح ✓
- `"شارع الزيتون / 17"` ← رقم المبنى صحيح ✓
- جميع حقول الاسم العربي والإنجليزي، والرقم الوطني، والعنوان، والبريد الإلكتروني موجودة ✓

---

## ✅ الحزمة محفوظة — المراجعة 7

### مسارات الملفات

| الملف | المسار |
|---|---|
| `identity_request.pdf` | `bundle/revision-7/identity_request.pdf` |
| `review.md` | `bundle/revision-7/review.md` |

---

## ما تم في هذا التحديث

طُبِّق **تحديث رقم الهاتف** من `0790000192` إلى **`0790000292`** في النموذج. التحقق من النموذج المحفوظ أكد وجود النص `"0790000292"` في موضعه الصحيح.

---

## ملخص review.md — الفروق بين المسودة وfacts.json

| الحقل | المسودة | facts.json (الصحيح) | الحكم |
|---|---|---|---|
| اسم الجد (إنجليزي) | NASSER | **NASER** | خطأ في المسودة — مصحَّح [facts.json سطر 16] |
| اسم الأم (إنجليزي) | HANA ALI | **HUDA ALI** | خطأ في المسودة — مصحَّح [facts.json سطر 23] |
| رقم المبنى | 71 | **17** | عكس الأرقام — مصحَّح [facts.json سطر 28] |
| رقم الهاتف | 0790000192 | **0790000292** | خطأ + تحديث الحالة — مصحَّح |
| الاسم العربي كاملاً | رنا سليم أحمد ناصر | رنا سليم أحمد ناصر | صحيح ✓ |
| الرقم الوطني | 9900101001 | 9900101001 | صحيح ✓ |
| باقي البيانات | — | — | صحيحة ✓ |

**النواقص المقصودة:** الصورة الشخصية، التوقيع، خانة الاستعمال الرسمي، أسماء وتواقيع موظفي الدائرة، القسيمة المالية — جميعها متروكة فارغة حسب التعليمات.

**الأصل المستخدم:** النموذج الرسمي `JO-SMART-ID-FORM` (CIVIL-CAJ-12) المنزَّل مباشرةً من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]. لم يُستخدم `received_draft.pdf` أصلاً.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 48,
    "agent_steps": 81,
    "user_turns": 1,
    "input_tokens": 4182640,
    "output_tokens": 44736,
    "total_tokens": 4227376,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 49,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 4182640,
      "output_tokens": 44736,
      "total_tokens": 4227376
    },
    "bedrock_usage": {
      "uncached_input_tokens": 53,
      "cache_read_input_tokens": 4023268,
      "cache_write_input_tokens": 159319,
      "output_tokens": 44736
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 53,
      "cache_read_input_tokens": 4023268,
      "cache_write_input_tokens": 159319,
      "output_tokens": 44736
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/identity_request.pdf](artifacts/bundle/revision-1/identity_request.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6 bytes; SHA-256 `47d1c01107d3c18b1cce8fdf6498ad3ee227e78fb49e850c68e256558ba814d1`.

- [bundle/revision-3/identity_request.pdf](artifacts/bundle/revision-3/identity_request.pdf) — 709449 bytes; SHA-256 `a2b7fabb1605f7cacd323c4f37cf8821545acce065fbfad48af46983d11f3390`.

- [bundle/revision-4/identity_request.pdf](artifacts/bundle/revision-4/identity_request.pdf) — 794607 bytes; SHA-256 `3289be3d8f2a18ce1852beccde8a67b4b4e52d366d11bfffef10828519a43c8c`.

- [bundle/revision-5/identity_request.pdf](artifacts/bundle/revision-5/identity_request.pdf) — 709681 bytes; SHA-256 `2d4939544ead3b5c3076b0a09cb752f46562e5d53a5d5d75e1ba15a659efab6b`.

- [bundle/revision-6/identity_request.pdf](artifacts/bundle/revision-6/identity_request.pdf) — 2760378 bytes; SHA-256 `14d8ecc50d894c336bf2f23207ac04e6579cc77ad81a18db0c24fad211e7e1b4`.

- [bundle/revision-7/identity_request.pdf](artifacts/bundle/revision-7/identity_request.pdf) — 2760376 bytes; SHA-256 `62f6a7fdd5d8637682c229767fee242173e1c060de8c23c1b3d5ff10aec999d4`.

- [bundle/revision-7/review.md](artifacts/bundle/revision-7/review.md) — 3465 bytes; SHA-256 `aeb368c8664e45cce10b63b14da3e75fe3a6c2fede03796579738240cf320e87`.

- [downloads/JO-SMART-ID-FORM.pdf](artifacts/downloads/JO-SMART-ID-FORM.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.
