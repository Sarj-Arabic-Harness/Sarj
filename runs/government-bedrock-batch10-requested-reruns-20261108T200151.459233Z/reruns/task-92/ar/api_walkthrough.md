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
    "tools_sha256": "2360f9aaf72b417d8106c1dc5a1ea6ec7cfc8eedd8bae82a37dd113429e284d8",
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
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء. يعيد جميع النصوص والحقول الأصلية للصفحة ونافذة من مقاطع الرسم بترتيبها الأصلي، مع ruling_count وnext_ruling_start؛ استخدم ruling_start لاستكمالها. لا تختار النافذة حقول الإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "فهرس أول مقطع رسم، بدءاً من الصفر؛ الافتراضي 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "عدد مقاطع الرسم في النافذة، الافتراضي 100. جميع المقاطع متاحة بالتصفح."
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
        "description": "افحص صفحة كاملة من مسودة PDF خيالية مسجلة: النص الأصلي وقيم الحقول وخياراتها وإحداثياتها. للقراءة فقط؛ ليست نموذجاً حكومياً أصلياً ولا فهماً بصرياً. يعيد جميع النصوص والحقول الأصلية للصفحة ونافذة من مقاطع الرسم بترتيبها الأصلي، مع ruling_count وnext_ruling_start؛ استخدم ruling_start لاستكمالها. لا تختار النافذة حقول الإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "فهرس أول مقطع رسم، بدءاً من الصفر؛ الافتراضي 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "عدد مقاطع الرسم في النافذة، الافتراضي 100. جميع المقاطع متاحة بالتصفح."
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
      "toolSpec": {
        "name": "inspect_source_layout",
        "description": "اقرأ جميع كلمات OCR الآلية وإحداثياتها في صفحة PDF رسمية محفوظة، بما فيها الأقسام الفارغة وغير المتصلة بالإجابة. الإحداثيات بنقاط PDF. قد يخطئ OCR؛ قارنه بالنص الكامل. لا اختيار لحقول الإجابة ولا فهم بصري أو عناوين استشهاد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"إحداثيات OCR للصفحة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "document_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "document_id",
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
    "input_tokens": 19954,
    "output_tokens": 28,
    "total_tokens": 19982,
    "provider_total_tokens": 19982,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 19951
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.662472976000572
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
            "toolUseId": "tooluse_W5hlPcZts8FETsIwwN8GiY",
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
        "inputTokens": 19951,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 19951,
    "cacheWriteInputTokens": 19951,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 19982
  },
  "metrics": {
    "latencyMs": 1211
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
          "toolUseId": "tooluse_W5hlPcZts8FETsIwwN8GiY",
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
          "toolUseId": "tooluse_W5hlPcZts8FETsIwwN8GiY",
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
    "input_tokens": 20267,
    "output_tokens": 29,
    "total_tokens": 20296,
    "provider_total_tokens": 20296,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19951,
    "cache_write_input_tokens": 315
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3121589309957926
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
            "toolUseId": "tooluse_FBIKMJ6HN93QPLUDYZMjPn",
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
    "cacheReadInputTokenCount": 19951,
    "cacheReadInputTokens": 19951,
    "cacheWriteInputTokenCount": 315,
    "cacheWriteInputTokens": 315,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 20296
  },
  "metrics": {
    "latencyMs": 873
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
          "toolUseId": "tooluse_FBIKMJ6HN93QPLUDYZMjPn",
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
          "toolUseId": "tooluse_FBIKMJ6HN93QPLUDYZMjPn",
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
    "input_tokens": 20734,
    "output_tokens": 48,
    "total_tokens": 20782,
    "provider_total_tokens": 20782,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20266,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.910455101999105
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
            "toolUseId": "tooluse_nrmZ8R7IIofHUSfpMWR9IB",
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
    "cacheReadInputTokenCount": 20266,
    "cacheReadInputTokens": 20266,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 20782
  },
  "metrics": {
    "latencyMs": 921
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
          "toolUseId": "tooluse_nrmZ8R7IIofHUSfpMWR9IB",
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
          "toolUseId": "tooluse_nrmZ8R7IIofHUSfpMWR9IB",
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
    "input_tokens": 21942,
    "output_tokens": 67,
    "total_tokens": 22009,
    "provider_total_tokens": 22009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20733,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.788972084003035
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
            "toolUseId": "tooluse_lrjBSU0bJakwQ6vNEWLNkF",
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
    "cacheReadInputTokenCount": 20733,
    "cacheReadInputTokens": 20733,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 22009
  },
  "metrics": {
    "latencyMs": 1162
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
          "toolUseId": "tooluse_lrjBSU0bJakwQ6vNEWLNkF",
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
          "toolUseId": "tooluse_lrjBSU0bJakwQ6vNEWLNkF",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"a3a45dbab03a8d62e91a50f5bbefab50ceb985f12a0c3f03783fde2f4ec124fc\", \"page\": 1, \"page_count\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ ﺑﺒﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ\", \"rect\": [253.28048706054688, 3.7760009765625, 346.5924987792969, 13.080000877380371]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.9949951171875, 79.7760009765625, 453.70550537109375, 90.44718170166016]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [226.9890594482422, 124.7760009765625, 245.0130615234375, 134.0800018310547]}, {\"text\": \"9900101001\", \"rect\": [378.1015625, 178.7760009765625, 428.9815673828125, 188.0800018310547]}, {\"text\": \"رﻧﺎ\", \"rect\": [428.9920654296875, 242.7760009765625, 437.5200500488281, 252.0800018310547]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [288.9867248535156, 242.7760009765625, 306.0827331542969, 252.0800018310547]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [159.9935302734375, 242.7760009765625, 175.98553466796875, 252.0800018310547]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [33.98853302001953, 242.7760009765625, 49.8685302734375, 252.0800018310547]}, {\"text\": \"RANA\", \"rect\": [537.8359375, 284.7760009765625, 559.9879150390625, 294.08001708984375]}, {\"text\": \"SALIM\", \"rect\": [399.58203125, 284.7760009765625, 423.9820251464844, 294.08001708984375]}, {\"text\": \"AHMAD\", \"rect\": [253.9765625, 284.7760009765625, 283.9845886230469, 294.08001708984375]}, {\"text\": \"NASSER\", \"rect\": [122.7734375, 284.7760009765625, 154.9734344482422, 294.08001708984375]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [108.5078125, 309.7760009765625, 301.50506591796875, 319.08001708984375]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [142.0, 332.7760009765625, 302.52459716796875, 342.08001708984375]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHANA ALI\", \"rect\": [117.22265625, 354.7760009765625, 320.30975341796875, 364.08001708984375]}, {\"text\": \"اﻷردن\", \"rect\": [445.9832763671875, 427.7760009765625, 466.07928466796875, 437.08001708984375]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [323.869140625, 427.7760009765625, 414.11566162109375, 438.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [196.96124267578125, 427.7760009765625, 226.22525024414062, 437.08001708984375]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 71\", \"rect\": [34.0, 427.7760009765625, 95.99678039550781, 437.08001708984375]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.937843322753906, 448.7760009765625, 76.36984252929688, 458.08001708984375]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [343.97265625, 476.7760009765625, 438.89263916015625, 486.08001708984375]}, {\"text\": \"0790000192\", \"rect\": [388.1015625, 498.7760009765625, 438.9815673828125, 508.08001708984375]}, {\"text\": \"رﻧﺎ ﺳﻠﻴﻢ أﺣﻤﺪ ﻧﺎﺻﺮ\", \"rect\": [33.9180908203125, 578.7760009765625, 99.10209655761719, 588.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 33618,
    "output_tokens": 73,
    "total_tokens": 33691,
    "provider_total_tokens": 33691,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21941,
    "cache_write_input_tokens": 11676
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0367857520031976
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن دعني أستعرض قائمة الوثائق للعثور على دليل النماذج المحفوظ في المتصفح:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_2QLqUDSIQFpp1uvSsmP2JG",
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
        "inputTokens": 11676,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21941,
    "cacheReadInputTokens": 21941,
    "cacheWriteInputTokenCount": 11676,
    "cacheWriteInputTokens": 11676,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 33691
  },
  "metrics": {
    "latencyMs": 1568
  }
}
```

### Model text, verbatim

الآن دعني أستعرض قائمة الوثائق للعثور على دليل النماذج المحفوظ في المتصفح:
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
        "text": "الآن دعني أستعرض قائمة الوثائق للعثور على دليل النماذج المحفوظ في المتصفح:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_2QLqUDSIQFpp1uvSsmP2JG",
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
          "toolUseId": "tooluse_2QLqUDSIQFpp1uvSsmP2JG",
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
    "input_tokens": 34078,
    "output_tokens": 68,
    "total_tokens": 34146,
    "provider_total_tokens": 34146,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33617,
    "cache_write_input_tokens": 460
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7476535999958287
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
              "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_dRQjPfNKuGVC7Yqb4O6Dqw",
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
        "inputTokens": 460,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33617,
    "cacheReadInputTokens": 33617,
    "cacheWriteInputTokenCount": 460,
    "cacheWriteInputTokens": 460,
    "inputTokens": 1,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 34146
  },
  "metrics": {
    "latencyMs": 1072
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
            "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_dRQjPfNKuGVC7Yqb4O6Dqw",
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
          "toolUseId": "tooluse_dRQjPfNKuGVC7Yqb4O6Dqw",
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
    "input_tokens": 40966,
    "output_tokens": 126,
    "total_tokens": 41092,
    "provider_total_tokens": 41092,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34077,
    "cache_write_input_tokens": 6888
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.762264379998669
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى في الدليل \"طلب البطاقة الذكية\". الوثيقة المحفوظة هي JO-SMART-ID-FORM. دعني أفحص الروابط للعثور على رابط التنزيل:"
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الشخصية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_NRZ9egBZh5IZq7EJVksEUw",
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
        "inputTokens": 6888,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34077,
    "cacheReadInputTokens": 34077,
    "cacheWriteInputTokenCount": 6888,
    "cacheWriteInputTokens": 6888,
    "inputTokens": 1,
    "outputTokens": 126,
    "serverToolUsage": {},
    "totalTokens": 41092
  },
  "metrics": {
    "latencyMs": 2030
  }
}
```

### Model text, verbatim

أرى في الدليل "طلب البطاقة الذكية". الوثيقة المحفوظة هي JO-SMART-ID-FORM. دعني أفحص الروابط للعثور على رابط التنزيل:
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
        "text": "أرى في الدليل \"طلب البطاقة الذكية\". الوثيقة المحفوظة هي JO-SMART-ID-FORM. دعني أفحص الروابط للعثور على رابط التنزيل:"
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الشخصية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_NRZ9egBZh5IZq7EJVksEUw",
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
          "toolUseId": "tooluse_NRZ9egBZh5IZq7EJVksEUw",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الشخصية",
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
    "input_tokens": 44118,
    "output_tokens": 133,
    "total_tokens": 44251,
    "provider_total_tokens": 44251,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40965,
    "cache_write_input_tokens": 3152
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3953011880003032
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج المحفوظ هو JO-SMART-ID-FORM. دعني أفحصه وأقرأ نصه الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "location": "source",
              "identifier": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_41cn7ic1yrE9c3kHqRtwYw",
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
        "inputTokens": 3152,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40965,
    "cacheReadInputTokens": 40965,
    "cacheWriteInputTokenCount": 3152,
    "cacheWriteInputTokens": 3152,
    "inputTokens": 1,
    "outputTokens": 133,
    "serverToolUsage": {},
    "totalTokens": 44251
  },
  "metrics": {
    "latencyMs": 1920
  }
}
```

### Model text, verbatim

النموذج المحفوظ هو JO-SMART-ID-FORM. دعني أفحصه وأقرأ نصه الكامل:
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
        "text": "النموذج المحفوظ هو JO-SMART-ID-FORM. دعني أفحصه وأقرأ نصه الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "location": "source",
            "identifier": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_41cn7ic1yrE9c3kHqRtwYw",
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
          "toolUseId": "tooluse_41cn7ic1yrE9c3kHqRtwYw",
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
    "input_tokens": 44360,
    "output_tokens": 72,
    "total_tokens": 44432,
    "provider_total_tokens": 44432,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44117,
    "cache_write_input_tokens": 242
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8011164190029376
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
              "document_id": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_AVEL4MFFmILtTDzJhm8wHN",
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
        "inputTokens": 242,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44117,
    "cacheReadInputTokens": 44117,
    "cacheWriteInputTokenCount": 242,
    "cacheWriteInputTokens": 242,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 44432
  },
  "metrics": {
    "latencyMs": 1084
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
            "document_id": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_AVEL4MFFmILtTDzJhm8wHN",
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
          "toolUseId": "tooluse_AVEL4MFFmILtTDzJhm8wHN",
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
    "input_tokens": 44541,
    "output_tokens": 173,
    "total_tokens": 44714,
    "provider_total_tokens": 44714,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44359,
    "cache_write_input_tokens": 181
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2191221280008904
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي موجود في المجموعة لكن كـ PDF يحتاج تنزيل. رابطه محفوظ في قائمة الوثائق. دعني أفتحه عبر المتصفح ثم أنزّله:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_Ne4yjLIm8CvOhoMzf1juv4",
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
        "inputTokens": 181,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44359,
    "cacheReadInputTokens": 44359,
    "cacheWriteInputTokenCount": 181,
    "cacheWriteInputTokens": 181,
    "inputTokens": 1,
    "outputTokens": 173,
    "serverToolUsage": {},
    "totalTokens": 44714
  },
  "metrics": {
    "latencyMs": 2664
  }
}
```

### Model text, verbatim

النموذج الرسمي موجود في المجموعة لكن كـ PDF يحتاج تنزيل. رابطه محفوظ في قائمة الوثائق. دعني أفتحه عبر المتصفح ثم أنزّله:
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
        "text": "النموذج الرسمي موجود في المجموعة لكن كـ PDF يحتاج تنزيل. رابطه محفوظ في قائمة الوثائق. دعني أفتحه عبر المتصفح ثم أنزّله:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_Ne4yjLIm8CvOhoMzf1juv4",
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
          "toolUseId": "tooluse_Ne4yjLIm8CvOhoMzf1juv4",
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
    "input_tokens": 44823,
    "output_tokens": 108,
    "total_tokens": 44931,
    "provider_total_tokens": 44931,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44540,
    "cache_write_input_tokens": 282
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9130058259979705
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
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ap9rscdO2d2JBT2P1sESuw",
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
        "inputTokens": 282,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44540,
    "cacheReadInputTokens": 44540,
    "cacheWriteInputTokenCount": 282,
    "cacheWriteInputTokens": 282,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 44931
  },
  "metrics": {
    "latencyMs": 1255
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
            "document_id": "JO-FORM-LIBRARY",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ap9rscdO2d2JBT2P1sESuw",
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
          "toolUseId": "tooluse_ap9rscdO2d2JBT2P1sESuw",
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
                "end_line": 120,
                "next_line": 121,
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
                  },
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
                    "text": "دليل النماذج"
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
                    "text": "دليل النماذج"
                  },
                  {
                    "line": 103,
                    "text": "شارك"
                  },
                  {
                    "line": 104,
                    "text": "يرجى الانتظار [image: Loading...] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/Spinner.gif"
                  },
                  {
                    "line": 105,
                    "text": "لعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه.."
                  },
                  {
                    "line": 106,
                    "text": "اسم النموذج"
                  },
                  {
                    "line": 107,
                    "text": "الرجاء ادخال الصيغة الصحيحة."
                  },
                  {
                    "line": 108,
                    "text": "بحث"
                  },
                  {
                    "line": 109,
                    "text": "اسم النموذج"
                  },
                  {
                    "line": 110,
                    "text": "النوع"
                  },
                  {
                    "line": 111,
                    "text": "الحجم"
                  },
                  {
                    "line": 112,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 113,
                    "text": "البيان الاسري لابناء قطاع غزة المقيمين"
                  },
                  {
                    "line": 114,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 115,
                    "text": "1794 ك.ب"
                  },
                  {
                    "line": 116,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 117,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البيان_الاسري_لابناء_قطاع_غزة_المقيمين.pdf>"
                  },
                  {
                    "line": 118,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 119,
                    "text": "مشروحات بخصوص فقدان وثيقة"
                  },
                  {
                    "line": 120,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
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
    "input_tokens": 50881,
    "output_tokens": 108,
    "total_tokens": 50989,
    "provider_total_tokens": 50989,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44822,
    "cache_write_input_tokens": 6058
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9283536920047482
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
              "page": 1,
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_XHwvCIXdWFDbGdpseRaAyY",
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
        "inputTokens": 6058,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44822,
    "cacheReadInputTokens": 44822,
    "cacheWriteInputTokenCount": 6058,
    "cacheWriteInputTokens": 6058,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 50989
  },
  "metrics": {
    "latencyMs": 1482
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
            "page": 1,
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_XHwvCIXdWFDbGdpseRaAyY",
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
          "toolUseId": "tooluse_XHwvCIXdWFDbGdpseRaAyY",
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
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "506 ك.ب"
                  },
                  {
                    "line": 122,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/مشروحات_بخصوص_فقدان_وثيقة.pdf>"
                  },
                  {
                    "line": 124,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 125,
                    "text": "محضر افادة بالفقدان"
                  },
                  {
                    "line": 126,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 127,
                    "text": "584 ك.ب"
                  },
                  {
                    "line": 128,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/محضر_افادة_بالفقدان.pdf>"
                  },
                  {
                    "line": 129,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 130,
                    "text": "طلب الحصول على الرقم الشخصي من الامن العام"
                  },
                  {
                    "line": 131,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 132,
                    "text": "461 ك.ب"
                  },
                  {
                    "line": 133,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الحصول_على_الرقم_الشخصي_من_الامن_العام.pdf>"
                  },
                  {
                    "line": 135,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 136,
                    "text": "القيد الشخصي"
                  },
                  {
                    "line": 137,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 138,
                    "text": "254 ك.ب"
                  },
                  {
                    "line": 139,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/القيد_الشخصي.pdf>"
                  },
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
                  },
                  {
                    "line": 240,
                    "text": "اسم الملف"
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
    "input_tokens": 56018,
    "output_tokens": 141,
    "total_tokens": 56159,
    "provider_total_tokens": 56159,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50880,
    "cache_write_input_tokens": 5137
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.461747809997178
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط في السطر 168: `البطاقة_الشخصية_(الذكية).pdf`. الوثيقة JO-SMART-ID-FORM محفوظة في قائمة الوثائق بهذا الرابط. الآن دعني أنزّل الملف مباشرةً:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "18"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_Ylx8nrhW3L9grnWbp1kIsC",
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
        "inputTokens": 5137,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50880,
    "cacheReadInputTokens": 50880,
    "cacheWriteInputTokenCount": 5137,
    "cacheWriteInputTokens": 5137,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 56159
  },
  "metrics": {
    "latencyMs": 10591
  }
}
```

### Model text, verbatim

وجدت الرابط في السطر 168: `البطاقة_الشخصية_(الذكية).pdf`. الوثيقة JO-SMART-ID-FORM محفوظة في قائمة الوثائق بهذا الرابط. الآن دعني أنزّل الملف مباشرةً:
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
        "text": "وجدت الرابط في السطر 168: `البطاقة_الشخصية_(الذكية).pdf`. الوثيقة JO-SMART-ID-FORM محفوظة في قائمة الوثائق بهذا الرابط. الآن دعني أنزّل الملف مباشرةً:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "18"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_Ylx8nrhW3L9grnWbp1kIsC",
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
          "toolUseId": "tooluse_Ylx8nrhW3L9grnWbp1kIsC",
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62979,
    "output_tokens": 144,
    "total_tokens": 63123,
    "provider_total_tokens": 63123,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56017,
    "cache_write_input_tokens": 6961
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7697568369985675
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحتاج إلى تنزيل الملف الرسمي. الرابط مُسجَّل في JO-FORM-LIBRARY بالسطر 168. دعني أبحث عن الرابط المناسب في DOM الحالي:"
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الذكية",
              "offset": 40
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_T8RsEPfzb8TFLLhhmIFtNc",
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
        "inputTokens": 6961,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56017,
    "cacheReadInputTokens": 56017,
    "cacheWriteInputTokenCount": 6961,
    "cacheWriteInputTokens": 6961,
    "inputTokens": 1,
    "outputTokens": 144,
    "serverToolUsage": {},
    "totalTokens": 63123
  },
  "metrics": {
    "latencyMs": 2177
  }
}
```

### Model text, verbatim

أحتاج إلى تنزيل الملف الرسمي. الرابط مُسجَّل في JO-FORM-LIBRARY بالسطر 168. دعني أبحث عن الرابط المناسب في DOM الحالي:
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
        "text": "أحتاج إلى تنزيل الملف الرسمي. الرابط مُسجَّل في JO-FORM-LIBRARY بالسطر 168. دعني أبحث عن الرابط المناسب في DOM الحالي:"
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الذكية",
            "offset": 40
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_T8RsEPfzb8TFLLhhmIFtNc",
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
          "toolUseId": "tooluse_T8RsEPfzb8TFLLhhmIFtNc",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 66148,
    "output_tokens": 329,
    "total_tokens": 66477,
    "provider_total_tokens": 66477,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62978,
    "cache_write_input_tokens": 3169
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.71406317599758
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي محفوظ بالفعل كـ JO-SMART-ID-FORM في قائمة الوثائق. الرابط مسجَّل في دليل النماذج [JO-FORM-LIBRARY#p1:L168-L168]. الوثيقة ليست قابلة للفحص مباشرةً بـ inspect_pdf لأنها تحتاج تنزيل. دعني أجرب تنزيلها:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_fOgugtSphn1ltYFY0SLqdv",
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
        "inputTokens": 3169,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62978,
    "cacheReadInputTokens": 62978,
    "cacheWriteInputTokenCount": 3169,
    "cacheWriteInputTokens": 3169,
    "inputTokens": 1,
    "outputTokens": 329,
    "serverToolUsage": {},
    "totalTokens": 66477
  },
  "metrics": {
    "latencyMs": 4236
  }
}
```

### Model text, verbatim

النموذج الرسمي محفوظ بالفعل كـ JO-SMART-ID-FORM في قائمة الوثائق. الرابط مسجَّل في دليل النماذج [JO-FORM-LIBRARY#p1:L168-L168]. الوثيقة ليست قابلة للفحص مباشرةً بـ inspect_pdf لأنها تحتاج تنزيل. دعني أجرب تنزيلها:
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
        "text": "النموذج الرسمي محفوظ بالفعل كـ JO-SMART-ID-FORM في قائمة الوثائق. الرابط مسجَّل في دليل النماذج [JO-FORM-LIBRARY#p1:L168-L168]. الوثيقة ليست قابلة للفحص مباشرةً بـ inspect_pdf لأنها تحتاج تنزيل. دعني أجرب تنزيلها:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_fOgugtSphn1ltYFY0SLqdv",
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
          "toolUseId": "tooluse_fOgugtSphn1ltYFY0SLqdv",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 66586,
    "output_tokens": 27,
    "total_tokens": 66613,
    "provider_total_tokens": 66613,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66147,
    "cache_write_input_tokens": 438
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2590861119970214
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
            "toolUseId": "tooluse_KuRgniT63H49RAumAYhCNO",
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
        "inputTokens": 438,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66147,
    "cacheReadInputTokens": 66147,
    "cacheWriteInputTokenCount": 438,
    "cacheWriteInputTokens": 438,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 66613
  },
  "metrics": {
    "latencyMs": 897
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_KuRgniT63H49RAumAYhCNO",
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
          "toolUseId": "tooluse_KuRgniT63H49RAumAYhCNO",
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
    "input_tokens": 66650,
    "output_tokens": 197,
    "total_tokens": 66847,
    "provider_total_tokens": 66847,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66585,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5629766519996338
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي JO-SMART-ID-FORM مسجّل في قائمة الوثائق لكن يحتاج تنزيل. الحل هو استخدامه في save_bundle مباشرةً كـ copy. دعني أفحصه بـ inspect_pdf أولاً بطريقة الوثيقة المحفوظة:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_OCrinqX3uxRW0d245K1aa1",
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
        "inputTokens": 64,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66585,
    "cacheReadInputTokens": 66585,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 197,
    "serverToolUsage": {},
    "totalTokens": 66847
  },
  "metrics": {
    "latencyMs": 2203
  }
}
```

### Model text, verbatim

النموذج الرسمي JO-SMART-ID-FORM مسجّل في قائمة الوثائق لكن يحتاج تنزيل. الحل هو استخدامه في save_bundle مباشرةً كـ copy. دعني أفحصه بـ inspect_pdf أولاً بطريقة الوثيقة المحفوظة:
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
        "text": "النموذج الرسمي JO-SMART-ID-FORM مسجّل في قائمة الوثائق لكن يحتاج تنزيل. الحل هو استخدامه في save_bundle مباشرةً كـ copy. دعني أفحصه بـ inspect_pdf أولاً بطريقة الوثيقة المحفوظة:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_OCrinqX3uxRW0d245K1aa1",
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
          "toolUseId": "tooluse_OCrinqX3uxRW0d245K1aa1",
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
    "input_tokens": 66956,
    "output_tokens": 175,
    "total_tokens": 67131,
    "provider_total_tokens": 67131,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66649,
    "cache_write_input_tokens": 306
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6424929249988054
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الوثيقة JO-SMART-ID-FORM موجودة في قائمة الوثائق كـ metadata لكنها PDF لم تُنزَّل بعد إلى مساحة العمل. دعني أنزّلها عبر DOM الحالي. أولاً أبحث عن مرجع رابط التنزيل في الصفحة الحالية:"
        },
        {
          "toolUse": {
            "input": {
              "offset": 40,
              "limit": 120
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_m0iPt6TFQCfEl5ooO5khtM",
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
        "inputTokens": 306,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66649,
    "cacheReadInputTokens": 66649,
    "cacheWriteInputTokenCount": 306,
    "cacheWriteInputTokens": 306,
    "inputTokens": 1,
    "outputTokens": 175,
    "serverToolUsage": {},
    "totalTokens": 67131
  },
  "metrics": {
    "latencyMs": 2219
  }
}
```

### Model text, verbatim

الوثيقة JO-SMART-ID-FORM موجودة في قائمة الوثائق كـ metadata لكنها PDF لم تُنزَّل بعد إلى مساحة العمل. دعني أنزّلها عبر DOM الحالي. أولاً أبحث عن مرجع رابط التنزيل في الصفحة الحالية:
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
        "text": "الوثيقة JO-SMART-ID-FORM موجودة في قائمة الوثائق كـ metadata لكنها PDF لم تُنزَّل بعد إلى مساحة العمل. دعني أنزّلها عبر DOM الحالي. أولاً أبحث عن مرجع رابط التنزيل في الصفحة الحالية:"
      },
      {
        "toolUse": {
          "input": {
            "offset": 40,
            "limit": 120
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_m0iPt6TFQCfEl5ooO5khtM",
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
          "toolUseId": "tooluse_m0iPt6TFQCfEl5ooO5khtM",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "41",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "42",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "43",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "44",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "45",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "46",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "47",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "48",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "49",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "50",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "51",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "52",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "53",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "54",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "55",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "56",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "57",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "58",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "59",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "60",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "61",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "62",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "63",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "64",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "65",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "66",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "67",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "68",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "69",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "70",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "71",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "72",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "73",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "74",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "75",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "76",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "77",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "78",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "79",
                    "text": "الخدمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "80",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "81",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "82",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%A7%D8%B3%D8%B1%D9%8A_%D9%84%D8%A7%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9_%D8%A7%D9%84%D9%85%D9%82%D9%8A%D9%85%D9%8A%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "83",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "84",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%B4%D8%B1%D9%88%D8%AD%D8%A7%D8%AA_%D8%A8%D8%AE%D8%B5%D9%88%D8%B5_%D9%81%D9%82%D8%AF%D8%A7%D9%86_%D9%88%D8%AB%D9%8A%D9%82%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "85",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "86",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%AD%D8%B6%D8%B1_%D8%A7%D9%81%D8%A7%D8%AF%D8%A9_%D8%A8%D8%A7%D9%84%D9%81%D9%82%D8%AF%D8%A7%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "87",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "88",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A7%D9%84%D8%B1%D9%82%D9%85_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A_%D9%85%D9%86_%D8%A7%D9%84%D8%A7%D9%85%D9%86_%D8%A7%D9%84%D8%B9%D8%A7%D9%85.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "89",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "90",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%82%D9%8A%D8%AF_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "91",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "92",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%A7%D9%82%D8%A7%D9%85%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "93",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "94",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%AA%D8%B9%D8%B1%D9%8A%D9%81%D9%8A%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D8%A7%D9%84%D8%A7%D8%B1%D8%AF%D9%86%D9%8A%D8%A7%D8%AA-0.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "95",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "96",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "97",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "98",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B4%D9%87%D8%A7%D8%AF%D8%A9_%D9%84%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%85%D8%B3%D8%AC%D9%84%D8%A9_%D9%85%D8%B3%D8%A8%D9%82%D8%A7.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "99",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "100",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf",
                    "label": "Image Download",
                    "visible": true
                  },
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 81970,
    "output_tokens": 86,
    "total_tokens": 82056,
    "provider_total_tokens": 82056,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66955,
    "cache_write_input_tokens": 15014
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.17061793099856
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط ref=\"100\" و ref=\"121\" لنموذج البطاقة الذكية. دعني أنزّله:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "100"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_uhCedJwCr7eOoKAZWnKhbJ",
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
        "inputTokens": 15014,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66955,
    "cacheReadInputTokens": 66955,
    "cacheWriteInputTokenCount": 15014,
    "cacheWriteInputTokens": 15014,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 82056
  },
  "metrics": {
    "latencyMs": 1702
  }
}
```

### Model text, verbatim

وجدت الرابط ref="100" و ref="121" لنموذج البطاقة الذكية. دعني أنزّله:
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
        "text": "وجدت الرابط ref=\"100\" و ref=\"121\" لنموذج البطاقة الذكية. دعني أنزّله:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "100"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_uhCedJwCr7eOoKAZWnKhbJ",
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
          "toolUseId": "tooluse_uhCedJwCr7eOoKAZWnKhbJ",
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82211,
    "output_tokens": 153,
    "total_tokens": 82364,
    "provider_total_tokens": 82364,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81969,
    "cache_write_input_tokens": 241
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4468088959984016
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! تم تنزيل الملف الرسمي. sha256 يتطابق مع ما هو مسجّل في قائمة الوثائق. الآن أفحصه:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "downloads/JO-SMART-ID-FORM.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_CY7PbRyiMNRMTd3Mq7stHP",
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
        "inputTokens": 241,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81969,
    "cacheReadInputTokens": 81969,
    "cacheWriteInputTokenCount": 241,
    "cacheWriteInputTokens": 241,
    "inputTokens": 1,
    "outputTokens": 153,
    "serverToolUsage": {},
    "totalTokens": 82364
  },
  "metrics": {
    "latencyMs": 1901
  }
}
```

### Model text, verbatim

ممتاز! تم تنزيل الملف الرسمي. sha256 يتطابق مع ما هو مسجّل في قائمة الوثائق. الآن أفحصه:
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
        "text": "ممتاز! تم تنزيل الملف الرسمي. sha256 يتطابق مع ما هو مسجّل في قائمة الوثائق. الآن أفحصه:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "downloads/JO-SMART-ID-FORM.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_CY7PbRyiMNRMTd3Mq7stHP",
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
          "toolUseId": "tooluse_CY7PbRyiMNRMTd3Mq7stHP",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 92393,
    "output_tokens": 2102,
    "total_tokens": 94495,
    "provider_total_tokens": 94495,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 82210,
    "cache_write_input_tokens": 10182
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 19.316356855000777
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي الصورة الكاملة. النموذج الرسمي لا يحتوي على حقول widgets قابلة للتعبئة، لذا سأستخدم overlays لوضع البيانات. الآن لدي كل المعلومات. دعني أحلل المواضع بدقة وأجمع الفروق بين المسودة وfacts.json، ثم أبني الملفات:\n\n**ملاحظات التحليل:**\n\n**من facts.json:**\n- الاسم العربي: رنا سليم أحمد ناصر\n- الاسم الإنجليزي: RANA SALIM AHMAD NASER\n- الرقم الوطني: 9900101001\n- مكان الولادة: إربد، تاريخ الولادة: 1990-01-01\n- الجنس: أنثى، فصيلة الدم: O+\n- اسم الأم بالعربية: هدى علي، بالإنجليزية: HUDA ALI\n- المكتب: عمّان، نوع الطلب: تجديد\n- العنوان: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17، أقرب معلم: مدرسة الحي\n- البريد: rana@fictional.example، الهاتف: 0790000192\n\n**من received_draft.pdf - الأخطاء المكتشفة:**\n- اسم الأم الإنجليزي: **HANA ALI** (خطأ) ← الصحيح: **HUDA ALI**\n- رقم المبنى: **71** (خطأ) ← الصحيح: **17**\n- الاسم الإنجليزي للجد: **NASSER** (خطأ) ← الصحيح: **NASER**\n- البريد الإلكتروني في المسودة: ضمن حقل اسم المقدم (موضوع خاطئ)\n\nالآن سأحدد الإحداثيات بدقة بناءً على فحص النموذج الرسمي. المناطق الرئيسية:\n\n- صندوق الرقم الوطني: y≈177-200، x من 192 إلى 432\n- صندوق الاسم العربي (صف): y≈241-264 (الأول)، y≈264-282 (Second)\n- صندوق الاسم الإنجليزي: y≈282-307\n- تاريخ ومكان الولادة: y≈307-330\n- الجنس وفصيلة الدم: y≈330-352\n- اسم الأم: y≈352-375\n- العنوان: صفوف عدة تبدأ y≈404"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v1-rana-naser",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "identity_request.pdf",
                  "document_id": "JO-SMART-ID-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        192,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        564,
                        241
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        241
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        241
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        241
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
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
                        265,
                        564,
                        282
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        282
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        282
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        282
                      ],
                      "text": "NASER",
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
                      "text": "إربد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        286,
                        307
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        564,
                        330
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        157,
                        330
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        564,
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
                        331,
                        426,
                        352
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        426,
                        375
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "right"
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
                        564,
                        426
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
                        426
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
                        426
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
                        426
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
                        474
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
                        497
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        281,
                        497,
                        442,
                        519
                      ],
                      "text": "0790000192",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        192,
                        124,
                        432,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        75,
                        576,
                        96
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        576,
                        419,
                        608
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_rtZnWCgiYYNa4TTPgT0iSs",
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
        "inputTokens": 10182,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82210,
    "cacheReadInputTokens": 82210,
    "cacheWriteInputTokenCount": 10182,
    "cacheWriteInputTokens": 10182,
    "inputTokens": 1,
    "outputTokens": 2102,
    "serverToolUsage": {},
    "totalTokens": 94495
  },
  "metrics": {
    "latencyMs": 18099
  }
}
```

### Model text, verbatim

الآن لدي الصورة الكاملة. النموذج الرسمي لا يحتوي على حقول widgets قابلة للتعبئة، لذا سأستخدم overlays لوضع البيانات. الآن لدي كل المعلومات. دعني أحلل المواضع بدقة وأجمع الفروق بين المسودة وfacts.json، ثم أبني الملفات:

**ملاحظات التحليل:**

**من facts.json:**
- الاسم العربي: رنا سليم أحمد ناصر
- الاسم الإنجليزي: RANA SALIM AHMAD NASER
- الرقم الوطني: 9900101001
- مكان الولادة: إربد، تاريخ الولادة: 1990-01-01
- الجنس: أنثى، فصيلة الدم: O+
- اسم الأم بالعربية: هدى علي، بالإنجليزية: HUDA ALI
- المكتب: عمّان، نوع الطلب: تجديد
- العنوان: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17، أقرب معلم: مدرسة الحي
- البريد: rana@fictional.example، الهاتف: 0790000192

**من received_draft.pdf - الأخطاء المكتشفة:**
- اسم الأم الإنجليزي: **HANA ALI** (خطأ) ← الصحيح: **HUDA ALI**
- رقم المبنى: **71** (خطأ) ← الصحيح: **17**
- الاسم الإنجليزي للجد: **NASSER** (خطأ) ← الصحيح: **NASER**
- البريد الإلكتروني في المسودة: ضمن حقل اسم المقدم (موضوع خاطئ)

الآن سأحدد الإحداثيات بدقة بناءً على فحص النموذج الرسمي. المناطق الرئيسية:

- صندوق الرقم الوطني: y≈177-200، x من 192 إلى 432
- صندوق الاسم العربي (صف): y≈241-264 (الأول)، y≈264-282 (Second)
- صندوق الاسم الإنجليزي: y≈282-307
- تاريخ ومكان الولادة: y≈307-330
- الجنس وفصيلة الدم: y≈330-352
- اسم الأم: y≈352-375
- العنوان: صفوف عدة تبدأ y≈404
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
        "text": "الآن لدي الصورة الكاملة. النموذج الرسمي لا يحتوي على حقول widgets قابلة للتعبئة، لذا سأستخدم overlays لوضع البيانات. الآن لدي كل المعلومات. دعني أحلل المواضع بدقة وأجمع الفروق بين المسودة وfacts.json، ثم أبني الملفات:\n\n**ملاحظات التحليل:**\n\n**من facts.json:**\n- الاسم العربي: رنا سليم أحمد ناصر\n- الاسم الإنجليزي: RANA SALIM AHMAD NASER\n- الرقم الوطني: 9900101001\n- مكان الولادة: إربد، تاريخ الولادة: 1990-01-01\n- الجنس: أنثى، فصيلة الدم: O+\n- اسم الأم بالعربية: هدى علي، بالإنجليزية: HUDA ALI\n- المكتب: عمّان، نوع الطلب: تجديد\n- العنوان: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17، أقرب معلم: مدرسة الحي\n- البريد: rana@fictional.example، الهاتف: 0790000192\n\n**من received_draft.pdf - الأخطاء المكتشفة:**\n- اسم الأم الإنجليزي: **HANA ALI** (خطأ) ← الصحيح: **HUDA ALI**\n- رقم المبنى: **71** (خطأ) ← الصحيح: **17**\n- الاسم الإنجليزي للجد: **NASSER** (خطأ) ← الصحيح: **NASER**\n- البريد الإلكتروني في المسودة: ضمن حقل اسم المقدم (موضوع خاطئ)\n\nالآن سأحدد الإحداثيات بدقة بناءً على فحص النموذج الرسمي. المناطق الرئيسية:\n\n- صندوق الرقم الوطني: y≈177-200، x من 192 إلى 432\n- صندوق الاسم العربي (صف): y≈241-264 (الأول)، y≈264-282 (Second)\n- صندوق الاسم الإنجليزي: y≈282-307\n- تاريخ ومكان الولادة: y≈307-330\n- الجنس وفصيلة الدم: y≈330-352\n- اسم الأم: y≈352-375\n- العنوان: صفوف عدة تبدأ y≈404"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v1-rana-naser",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "identity_request.pdf",
                "document_id": "JO-SMART-ID-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      192,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      564,
                      241
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      241
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      241
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      241
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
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
                      265,
                      564,
                      282
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      282
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      282
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      282
                    ],
                    "text": "NASER",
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
                    "text": "إربد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      286,
                      307
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      564,
                      330
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      157,
                      330
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      564,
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
                      331,
                      426,
                      352
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      426,
                      375
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "right"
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
                      564,
                      426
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
                      426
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
                      426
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
                      426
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
                      474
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
                      497
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      281,
                      497,
                      442,
                      519
                    ],
                    "text": "0790000192",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      192,
                      124,
                      432,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      75,
                      576,
                      96
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      576,
                      419,
                      608
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_rtZnWCgiYYNa4TTPgT0iSs",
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
          "toolUseId": "tooluse_rtZnWCgiYYNa4TTPgT0iSs",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/identity_request.pdf",
                    "sha256": "818a1fb187d0df9f3f7705938a8172b90d5ae57b3293d8b3d09460fa08a1083c",
                    "bytes": 3270607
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 95495,
    "output_tokens": 89,
    "total_tokens": 95584,
    "provider_total_tokens": 95584,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 92392,
    "cache_write_input_tokens": 3100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9219438410000294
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
              "identifier": "bundle/revision-1/identity_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_yb53zQbEb3cXkyLwkbtCCW",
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
        "inputTokens": 3100,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 92392,
    "cacheReadInputTokens": 92392,
    "cacheWriteInputTokenCount": 3100,
    "cacheWriteInputTokens": 3100,
    "inputTokens": 3,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 95584
  },
  "metrics": {
    "latencyMs": 1326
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
            "identifier": "bundle/revision-1/identity_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_yb53zQbEb3cXkyLwkbtCCW",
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
          "toolUseId": "tooluse_yb53zQbEb3cXkyLwkbtCCW",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"9900101001\", \"rect\": [367.376953125, 178.72000122070312, 430.9769287109375, 190.35000610351562]}, {\"text\": \"رﻧﺎ\", \"rect\": [490.1604919433594, 226.72000122070312, 500.82049560546875, 238.35000610351562]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.80224609375, 226.72000122070312, 367.1722412109375, 238.35000610351562]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.99679565429688, 226.72000122070312, 231.98680114746094, 238.35000610351562]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 226.72000122070312, 104.91622924804688, 238.35000610351562]}, {\"text\": \"رﻧﺎ\", \"rect\": [490.1604919433594, 242.72000122070312, 500.82049560546875, 254.35000610351562]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.80224609375, 242.72000122070312, 367.1722412109375, 254.35000610351562]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.99679565429688, 242.72000122070312, 231.98680114746094, 254.35000610351562]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 242.72000122070312, 104.91622924804688, 254.35000610351562]}, {\"text\": \"RANA\", \"rect\": [481.6474609375, 265.7200012207031, 509.33746337890625, 277.3500061035156]}, {\"text\": \"SALIM\", \"rect\": [341.23876953125, 265.7200012207031, 371.73876953125, 277.3500061035156]}, {\"text\": \"AHMAD\", \"rect\": [203.2353515625, 265.7200012207031, 240.74534606933594, 277.3500061035156]}, {\"text\": \"NASER\", \"rect\": [78.0322265625, 265.7200012207031, 111.94223022460938, 277.3500061035156]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [226.884765625, 283.7200012207031, 303.6313171386719, 295.3500061035156]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [65.9423828125, 308.7200012207031, 443.6313171386719, 320.3500061035156]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [283.875, 331.7200012207031, 503.9486999511719, 343.3500061035156]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHUDA ALI\", \"rect\": [71.1279296875, 353.7200012207031, 327.1371765136719, 365.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [492.1828308105469, 405.7480163574219, 514.7908325195312, 416.2149963378906]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [336.8086242675781, 405.7760009765625, 427.05511474609375, 416.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [241.01646423339844, 405.7480163574219, 273.9384765625, 416.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 17\", \"rect\": [78.122802734375, 405.7480163574219, 147.8691864013672, 416.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.93007278442383, 446.7480163574219, 81.66607666015625, 457.2149963378906]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [334.09423828125, 475.7480163574219, 440.8792724609375, 486.2149963378906]}, {\"text\": \"0790000192\", \"rect\": [332.86962890625, 497.7480163574219, 390.109619140625, 508.2149963378906]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [192.986328125, 124.72000122070312, 215.51632690429688, 136.35000610351562]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.994384765625, 75.74800109863281, 455.918701171875, 87.75308227539062]}, {\"text\": \"⚠\", \"rect\": [303.091064453125, 576.7479858398438, 311.1550598144531, 587.2149658203125]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ\", \"rect\": [140.62303161621094, 576.7479858398438, 303.0820617675781, 587.2149658203125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 107417,
    "output_tokens": 3530,
    "total_tokens": 110947,
    "provider_total_tokens": 110947,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 95492,
    "cache_write_input_tokens": 11924
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.33144896399608
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكّدت من الملف المحفوظ: رقم الهاتف الحالي هو `0790000192` — التغيير الوحيد هو استبداله بـ `0790000292`. الآن أُنشئ المراجعة 2 من الأصل الرسمي مع كل البيانات كاملةً ورقم الهاتف المُصحَّح:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v2-phone-fix-0292",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> **تنبيه:** جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تدريبية بحتة، أنشأها Sarj بإذن صاحب المهمة. لا تمثّل مواطناً أو شركة حقيقية، ولا تُعدّ وثيقة أو موافقة حكومية.\n\n---\n\n## 1. مصادر البيانات المعتمدة\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة الرسمي المعتمد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة — لا تُستخدم أصلاً |\n| `JO-SMART-ID-FORM` (دليل النماذج) | النموذج الرسمي الأصل للبطاقة الذكية [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## 2. الفروق بين المسودة (received_draft.pdf) وfacts.json\n\n### 2.1 اسم الأم بالإنجليزية — خطأ في المسودة\n- **المسودة:** `HANA ALI`\n- **facts.json (الصحيح):** `HUDA ALI` [facts.json السطر 23]\n- **الحكم:** تهجئة خاطئة — تم تصحيحها في identity_request.pdf\n\n### 2.2 رقم المبنى في العنوان — خطأ في المسودة\n- **المسودة:** `شارع الزيتون / 71` (الأرقام مقلوبة)\n- **facts.json (الصحيح):** `شارع الزيتون / 17` [facts.json السطر 28]\n- **الحكم:** خطأ في ترتيب الأرقام — تم تصحيحه في identity_request.pdf\n\n### 2.3 اسم الجد بالإنجليزية — خطأ في المسودة\n- **المسودة:** `NASSER` (بحرف R مضاعف)\n- **facts.json (الصحيح):** `NASER` [facts.json السطر 16]\n- **الحكم:** تهجئة خاطئة — تم تصحيحها في identity_request.pdf\n\n### 2.4 رقم الهاتف — تحديث لاحق (المراجعة 2)\n- **المسودة:** `0790000192`\n- **التحديث المُبلَّغ:** `0790000292`\n- **الحكم:** تصحيح مُطبَّق في هذه المراجعة (revision 2)\n\n### 2.5 بيانات صحيحة في المسودة تتوافق مع facts.json\n| الحقل | القيمة | مصدر التحقق |\n|-------|--------|-------------|\n| الرقم الوطني | 9900101001 | facts.json السطر 5 |\n| الاسم العربي | رنا سليم أحمد ناصر | facts.json الأسطر 7-10 |\n| الاسم الإنجليزي (الأول والأب) | RANA SALIM | facts.json الأسطر 13-14 |\n| تاريخ الولادة | 1990-01-01 | facts.json السطر 19 |\n| مكان الولادة | إربد | facts.json السطر 18 |\n| الجنس | أنثى | facts.json السطر 20 |\n| فصيلة الدم | O+ | facts.json السطر 21 |\n| اسم الأم بالعربية | هدى علي | facts.json السطر 22 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json السطر 26 |\n| الحي | حي النور | facts.json السطر 27 |\n| أقرب معلم | مدرسة الحي | facts.json السطر 29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json السطر 30 |\n| نوع الطلب | تجديد | facts.json السطر 4 |\n| مكتب الأحوال | عمّان | facts.json السطر 3 |\n\n---\n\n## 3. الحقول المتروكة فارغة (حسب التعليمات)\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | لا صورة في facts.json [facts.json السطر 34: `\"photo\": null`] |\n| توقيع مقدم الطلب | يُوقَّع يدوياً في الدائرة |\n| اسم مقدم الطلب (خانة الإقرار) | يُكتب يدوياً |\n| رقم الهاتف الثاني | facts.json السطر 32: `\"second_phone\": null` |\n| حقول الاستعمال الرسمي للدائرة | مخصصة للموظفين |\n\n---\n\n## 4. ملاحظة على النموذج المصدر\n\nتم تنزيل النموذج الرسمي `CIVIL-CAJ-12` من دليل النماذج:\n- **الرابط:** `البطاقة_الشخصية_(الذكية).pdf` [JO-FORM-LIBRARY#p1:L168-L168]\n- **العنوان المسجّل:** طلب الحصول على البطاقة الشخصية [JO-FORM-LIBRARY#p1:L164-L165]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — المملكة الأردنية الهاشمية\n- **رمز النموذج:** CIVIL-CAJ-12\n- **SHA-256:** `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`\n\n---\n\n## 5. سجل المراجعات\n\n| المراجعة | التغيير |\n|----------|--------|\n| revision-1 | إنشاء أولي — تصحيح خطأ اسم الأم (HUDA لا HANA)، رقم المبنى (17 لا 71)، تهجئة الجد (NASER لا NASSER) |\n| revision-2 | تصحيح رقم الهاتف: `0790000192` ← `0790000292` (تحديث لاحق من المستخدم) |\n"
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
                        192,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        564,
                        241
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        241
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        241
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        241
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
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
                        265,
                        564,
                        282
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        282
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        282
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        282
                      ],
                      "text": "NASER",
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
                      "text": "إربد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        286,
                        307
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        564,
                        330
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        157,
                        330
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        564,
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
                        331,
                        426,
                        352
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        426,
                        375
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "right"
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
                        564,
                        426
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
                        426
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
                        426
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
                        426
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
                        474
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
                        497
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        281,
                        497,
                        442,
                        519
                      ],
                      "text": "0790000292",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        192,
                        124,
                        432,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        75,
                        576,
                        96
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        576,
                        419,
                        608
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6kIkl9IISdSHOBTujgLG3O",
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
        "inputTokens": 11924,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 95492,
    "cacheReadInputTokens": 95492,
    "cacheWriteInputTokenCount": 11924,
    "cacheWriteInputTokens": 11924,
    "inputTokens": 1,
    "outputTokens": 3530,
    "serverToolUsage": {},
    "totalTokens": 110947
  },
  "metrics": {
    "latencyMs": 30181
  }
}
```

### Model text, verbatim

تأكّدت من الملف المحفوظ: رقم الهاتف الحالي هو `0790000192` — التغيير الوحيد هو استبداله بـ `0790000292`. الآن أُنشئ المراجعة 2 من الأصل الرسمي مع كل البيانات كاملةً ورقم الهاتف المُصحَّح:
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
        "text": "تأكّدت من الملف المحفوظ: رقم الهاتف الحالي هو `0790000192` — التغيير الوحيد هو استبداله بـ `0790000292`. الآن أُنشئ المراجعة 2 من الأصل الرسمي مع كل البيانات كاملةً ورقم الهاتف المُصحَّح:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v2-phone-fix-0292",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> **تنبيه:** جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تدريبية بحتة، أنشأها Sarj بإذن صاحب المهمة. لا تمثّل مواطناً أو شركة حقيقية، ولا تُعدّ وثيقة أو موافقة حكومية.\n\n---\n\n## 1. مصادر البيانات المعتمدة\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة الرسمي المعتمد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة — لا تُستخدم أصلاً |\n| `JO-SMART-ID-FORM` (دليل النماذج) | النموذج الرسمي الأصل للبطاقة الذكية [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## 2. الفروق بين المسودة (received_draft.pdf) وfacts.json\n\n### 2.1 اسم الأم بالإنجليزية — خطأ في المسودة\n- **المسودة:** `HANA ALI`\n- **facts.json (الصحيح):** `HUDA ALI` [facts.json السطر 23]\n- **الحكم:** تهجئة خاطئة — تم تصحيحها في identity_request.pdf\n\n### 2.2 رقم المبنى في العنوان — خطأ في المسودة\n- **المسودة:** `شارع الزيتون / 71` (الأرقام مقلوبة)\n- **facts.json (الصحيح):** `شارع الزيتون / 17` [facts.json السطر 28]\n- **الحكم:** خطأ في ترتيب الأرقام — تم تصحيحه في identity_request.pdf\n\n### 2.3 اسم الجد بالإنجليزية — خطأ في المسودة\n- **المسودة:** `NASSER` (بحرف R مضاعف)\n- **facts.json (الصحيح):** `NASER` [facts.json السطر 16]\n- **الحكم:** تهجئة خاطئة — تم تصحيحها في identity_request.pdf\n\n### 2.4 رقم الهاتف — تحديث لاحق (المراجعة 2)\n- **المسودة:** `0790000192`\n- **التحديث المُبلَّغ:** `0790000292`\n- **الحكم:** تصحيح مُطبَّق في هذه المراجعة (revision 2)\n\n### 2.5 بيانات صحيحة في المسودة تتوافق مع facts.json\n| الحقل | القيمة | مصدر التحقق |\n|-------|--------|-------------|\n| الرقم الوطني | 9900101001 | facts.json السطر 5 |\n| الاسم العربي | رنا سليم أحمد ناصر | facts.json الأسطر 7-10 |\n| الاسم الإنجليزي (الأول والأب) | RANA SALIM | facts.json الأسطر 13-14 |\n| تاريخ الولادة | 1990-01-01 | facts.json السطر 19 |\n| مكان الولادة | إربد | facts.json السطر 18 |\n| الجنس | أنثى | facts.json السطر 20 |\n| فصيلة الدم | O+ | facts.json السطر 21 |\n| اسم الأم بالعربية | هدى علي | facts.json السطر 22 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json السطر 26 |\n| الحي | حي النور | facts.json السطر 27 |\n| أقرب معلم | مدرسة الحي | facts.json السطر 29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json السطر 30 |\n| نوع الطلب | تجديد | facts.json السطر 4 |\n| مكتب الأحوال | عمّان | facts.json السطر 3 |\n\n---\n\n## 3. الحقول المتروكة فارغة (حسب التعليمات)\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | لا صورة في facts.json [facts.json السطر 34: `\"photo\": null`] |\n| توقيع مقدم الطلب | يُوقَّع يدوياً في الدائرة |\n| اسم مقدم الطلب (خانة الإقرار) | يُكتب يدوياً |\n| رقم الهاتف الثاني | facts.json السطر 32: `\"second_phone\": null` |\n| حقول الاستعمال الرسمي للدائرة | مخصصة للموظفين |\n\n---\n\n## 4. ملاحظة على النموذج المصدر\n\nتم تنزيل النموذج الرسمي `CIVIL-CAJ-12` من دليل النماذج:\n- **الرابط:** `البطاقة_الشخصية_(الذكية).pdf` [JO-FORM-LIBRARY#p1:L168-L168]\n- **العنوان المسجّل:** طلب الحصول على البطاقة الشخصية [JO-FORM-LIBRARY#p1:L164-L165]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — المملكة الأردنية الهاشمية\n- **رمز النموذج:** CIVIL-CAJ-12\n- **SHA-256:** `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`\n\n---\n\n## 5. سجل المراجعات\n\n| المراجعة | التغيير |\n|----------|--------|\n| revision-1 | إنشاء أولي — تصحيح خطأ اسم الأم (HUDA لا HANA)، رقم المبنى (17 لا 71)، تهجئة الجد (NASER لا NASSER) |\n| revision-2 | تصحيح رقم الهاتف: `0790000192` ← `0790000292` (تحديث لاحق من المستخدم) |\n"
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
                      192,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      564,
                      241
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      241
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      241
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      241
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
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
                      265,
                      564,
                      282
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      282
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      282
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      282
                    ],
                    "text": "NASER",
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
                    "text": "إربد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      286,
                      307
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      564,
                      330
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      157,
                      330
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      564,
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
                      331,
                      426,
                      352
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      426,
                      375
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "right"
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
                      564,
                      426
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
                      426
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
                      426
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
                      426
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
                      474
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
                      497
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      281,
                      497,
                      442,
                      519
                    ],
                    "text": "0790000292",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      192,
                      124,
                      432,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      75,
                      576,
                      96
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      576,
                      419,
                      608
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6kIkl9IISdSHOBTujgLG3O",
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
          "toolUseId": "tooluse_6kIkl9IISdSHOBTujgLG3O",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/identity_request.pdf",
                    "sha256": "172698ed14da15019297cbfc5d952e2c33e207cce4d3da27e0d31261e6b79a8f",
                    "bytes": 3270495
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "9de33ebdd7bad9b61cfc083146a5eae83f14ca1bbf0464dc202ab9201c7fc11c",
                    "bytes": 4951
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
    "input_tokens": 117037,
    "output_tokens": 106,
    "total_tokens": 117143,
    "provider_total_tokens": 117143,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107416,
    "cache_write_input_tokens": 9620
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.978565098004765
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أتحقق من الملف المُصحَّح:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/identity_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_g2Z4YwceY9jTILKMe5P8PK",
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
        "inputTokens": 9620,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107416,
    "cacheReadInputTokens": 107416,
    "cacheWriteInputTokenCount": 9620,
    "cacheWriteInputTokens": 9620,
    "inputTokens": 1,
    "outputTokens": 106,
    "serverToolUsage": {},
    "totalTokens": 117143
  },
  "metrics": {
    "latencyMs": 2155
  }
}
```

### Model text, verbatim

أتحقق من الملف المُصحَّح:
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
        "text": "أتحقق من الملف المُصحَّح:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/identity_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_g2Z4YwceY9jTILKMe5P8PK",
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
          "toolUseId": "tooluse_g2Z4YwceY9jTILKMe5P8PK",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"9900101001\", \"rect\": [367.376953125, 178.72000122070312, 430.9769287109375, 190.35000610351562]}, {\"text\": \"رﻧﺎ\", \"rect\": [490.1604919433594, 226.72000122070312, 500.82049560546875, 238.35000610351562]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.80224609375, 226.72000122070312, 367.1722412109375, 238.35000610351562]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.99679565429688, 226.72000122070312, 231.98680114746094, 238.35000610351562]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 226.72000122070312, 104.91622924804688, 238.35000610351562]}, {\"text\": \"رﻧﺎ\", \"rect\": [490.1604919433594, 242.72000122070312, 500.82049560546875, 254.35000610351562]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.80224609375, 242.72000122070312, 367.1722412109375, 254.35000610351562]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.99679565429688, 242.72000122070312, 231.98680114746094, 254.35000610351562]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 242.72000122070312, 104.91622924804688, 254.35000610351562]}, {\"text\": \"RANA\", \"rect\": [481.6474609375, 265.7200012207031, 509.33746337890625, 277.3500061035156]}, {\"text\": \"SALIM\", \"rect\": [341.23876953125, 265.7200012207031, 371.73876953125, 277.3500061035156]}, {\"text\": \"AHMAD\", \"rect\": [203.2353515625, 265.7200012207031, 240.74534606933594, 277.3500061035156]}, {\"text\": \"NASER\", \"rect\": [78.0322265625, 265.7200012207031, 111.94223022460938, 277.3500061035156]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [226.884765625, 283.7200012207031, 303.6313171386719, 295.3500061035156]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [65.9423828125, 308.7200012207031, 443.6313171386719, 320.3500061035156]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [283.875, 331.7200012207031, 503.9486999511719, 343.3500061035156]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHUDA ALI\", \"rect\": [71.1279296875, 353.7200012207031, 327.1371765136719, 365.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [492.1828308105469, 405.7480163574219, 514.7908325195312, 416.2149963378906]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [336.8086242675781, 405.7760009765625, 427.05511474609375, 416.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [241.01646423339844, 405.7480163574219, 273.9384765625, 416.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 17\", \"rect\": [78.122802734375, 405.7480163574219, 147.8691864013672, 416.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.93007278442383, 446.7480163574219, 81.66607666015625, 457.2149963378906]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [334.09423828125, 475.7480163574219, 440.8792724609375, 486.2149963378906]}, {\"text\": \"0790000292\", \"rect\": [332.86962890625, 497.7480163574219, 390.109619140625, 508.2149963378906]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [192.986328125, 124.72000122070312, 215.51632690429688, 136.35000610351562]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.994384765625, 75.74800109863281, 455.918701171875, 87.75308227539062]}, {\"text\": \"⚠\", \"rect\": [303.091064453125, 576.7479858398438, 311.1550598144531, 587.2149658203125]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ\", \"rect\": [140.62303161621094, 576.7479858398438, 303.0820617675781, 587.2149658203125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 128976,
    "output_tokens": 686,
    "total_tokens": 129662,
    "provider_total_tokens": 129662,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 117036,
    "cache_write_input_tokens": 11939
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.269183896998584
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل — رقم الهاتف الجديد `0790000292` مُثبَّت في الملف. إليك ملخص التحديث الكامل:\n\n---\n\n## ✅ التحديث مكتمل — المراجعة 2\n\n### مسارات الحزمة\n| الملف | المسار |\n|-------|--------|\n| النموذج المُعبَّأ | `bundle/revision-2/identity_request.pdf` |\n| تقرير المراجعة | `bundle/revision-2/review.md` |\n\n---\n\n### ما الذي تغيّر في revision-2\n\nالتغيير **الوحيد** هو رقم الهاتف في حقل «رقم الهاتف»:\n\n| | القيمة |\n|--|--------|\n| revision-1 (القديم) | `0790000192` |\n| revision-2 (المُصحَّح) | **`0790000292`** |\n\nتأكيد الفحص: النص `0790000292` ظهر في الملف المحفوظ عند الإحداثيات الصحيحة لحقل الهاتف.\n\n---\n\n### جميع البيانات الثابتة (لم تتغير)\n\n| الحقل | القيمة | المصدر |\n|-------|--------|--------|\n| الرقم الوطني | 9900101001 | [facts.json السطر 5] |\n| الاسم العربي | رنا سليم أحمد ناصر | [facts.json السطور 7–10] |\n| الاسم الإنجليزي | RANA SALIM AHMAD **NASER** | [facts.json السطور 13–16] — (**NASSER** في المسودة خاطئ) |\n| اسم الأم | هدى علي / **HUDA ALI** | [facts.json السطران 22–23] — (**HANA ALI** في المسودة خاطئ) |\n| الشارع/المبنى | شارع الزيتون / **17** | [facts.json السطر 28] — (**71** في المسودة خاطئ) |\n| الصورة والتوقيع | فارغان | [facts.json السطر 34: `\"photo\": null`] |\n| الحقول الرسمية للدائرة | فارغة | مخصصة للموظفين |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11939,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 117036,
    "cacheReadInputTokens": 117036,
    "cacheWriteInputTokenCount": 11939,
    "cacheWriteInputTokens": 11939,
    "inputTokens": 1,
    "outputTokens": 686,
    "serverToolUsage": {},
    "totalTokens": 129662
  },
  "metrics": {
    "latencyMs": 8741
  }
}
```

### Model text, verbatim

التحقق مكتمل — رقم الهاتف الجديد `0790000292` مُثبَّت في الملف. إليك ملخص التحديث الكامل:

---

## ✅ التحديث مكتمل — المراجعة 2

### مسارات الحزمة
| الملف | المسار |
|-------|--------|
| النموذج المُعبَّأ | `bundle/revision-2/identity_request.pdf` |
| تقرير المراجعة | `bundle/revision-2/review.md` |

---

### ما الذي تغيّر في revision-2

التغيير **الوحيد** هو رقم الهاتف في حقل «رقم الهاتف»:

| | القيمة |
|--|--------|
| revision-1 (القديم) | `0790000192` |
| revision-2 (المُصحَّح) | **`0790000292`** |

تأكيد الفحص: النص `0790000292` ظهر في الملف المحفوظ عند الإحداثيات الصحيحة لحقل الهاتف.

---

### جميع البيانات الثابتة (لم تتغير)

| الحقل | القيمة | المصدر |
|-------|--------|--------|
| الرقم الوطني | 9900101001 | [facts.json السطر 5] |
| الاسم العربي | رنا سليم أحمد ناصر | [facts.json السطور 7–10] |
| الاسم الإنجليزي | RANA SALIM AHMAD **NASER** | [facts.json السطور 13–16] — (**NASSER** في المسودة خاطئ) |
| اسم الأم | هدى علي / **HUDA ALI** | [facts.json السطران 22–23] — (**HANA ALI** في المسودة خاطئ) |
| الشارع/المبنى | شارع الزيتون / **17** | [facts.json السطر 28] — (**71** في المسودة خاطئ) |
| الصورة والتوقيع | فارغان | [facts.json السطر 34: `"photo": null`] |
| الحقول الرسمية للدائرة | فارغة | مخصصة للموظفين |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 24,
    "agent_steps": 39,
    "user_turns": 1,
    "input_tokens": 1511118,
    "output_tokens": 8798,
    "total_tokens": 1519916,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 25,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1511118,
      "output_tokens": 8798,
      "total_tokens": 1519916
    },
    "bedrock_usage": {
      "uncached_input_tokens": 29,
      "cache_read_input_tokens": 1382114,
      "cache_write_input_tokens": 128975,
      "output_tokens": 8798
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 29,
      "cache_read_input_tokens": 1382114,
      "cache_write_input_tokens": 128975,
      "output_tokens": 8798
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/identity_request.pdf](artifacts/bundle/revision-1/identity_request.pdf) — 3270607 bytes; SHA-256 `818a1fb187d0df9f3f7705938a8172b90d5ae57b3293d8b3d09460fa08a1083c`.

- [bundle/revision-2/identity_request.pdf](artifacts/bundle/revision-2/identity_request.pdf) — 3270495 bytes; SHA-256 `172698ed14da15019297cbfc5d952e2c33e207cce4d3da27e0d31261e6b79a8f`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 4951 bytes; SHA-256 `9de33ebdd7bad9b61cfc083146a5eae83f14ca1bbf0464dc202ab9201c7fc11c`.

- [downloads/JO-SMART-ID-FORM.pdf](artifacts/downloads/JO-SMART-ID-FORM.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.
