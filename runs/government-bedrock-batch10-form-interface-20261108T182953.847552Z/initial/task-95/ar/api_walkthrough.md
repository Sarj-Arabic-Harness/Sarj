# Exact Bedrock Converse walkthrough — GOV-TA-EG-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-013-ar",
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
    "tools_sha256": "322d7b1c6a421e91d7ab80d9dd96db52fa5445c1dce8ae0420b83304ca5888d8",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "3b01f0db70de9df860eb666a04cc781c2f325f830e86ef3932e632c3e26868c4",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
              "browser_forms": {
                "type": "array",
                "maxItems": 1,
                "items": {
                  "type": "object",
                  "properties": {
                    "form_ref": {
                      "type": "string"
                    },
                    "html_name": {
                      "type": "string"
                    },
                    "fields_name": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "form_ref",
                    "html_name",
                    "fields_name"
                  ],
                  "additionalProperties": false
                },
                "description": "صدّر النموذج الحالي فعلياً إلى HTML خامل ولقطة حقول JSON مشتقة؛ لا نتائج حقول يؤلفها النموذج. مسودة خيالية محلية لم تُرسل."
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "browser_forms"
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
        "name": "browser_forms",
        "description": "افحص جميع النماذج والحقول والخيارات الأصلية في الصفحة المحفوظة الحالية، دون اختيار حقول الإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة DOM أصلية كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "name": "browser_edit",
        "description": "عدّل الحقول الأصلية التي سبق فحصها في النموذج الحالي، دفعة واحدة. النصوص للحقول النصية والاختيارات؛ القيم المنطقية للمربعات وأزرار الاختيار. لا رفع ملفات أو حقول مخفية أو كلمات مرور أو نصوص برمجية أو إرسال. لا تغيّر الدفعة غير الصالحة أي قيمة.\n\nنوع العملية: interaction\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة DOM أصلية كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "form_ref": {
                "type": "string"
              },
              "changes": {
                "type": "array",
                "minItems": 1,
                "maxItems": 40,
                "items": {
                  "type": "object",
                  "properties": {
                    "control_ref": {
                      "type": "string"
                    },
                    "value": {
                      "type": [
                        "string",
                        "boolean"
                      ]
                    }
                  },
                  "required": [
                    "control_ref",
                    "value"
                  ],
                  "additionalProperties": false
                }
              }
            },
            "required": [
              "form_ref",
              "changes"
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
        "text": "افتح نموذج تسجيل شركات الفحص والمراجعة قبل الشحن المحفوظ، واقرأ facts.json كاملاً. استوضح صفة مقدمة الطلب ثم املأ جميع الحقول النصية المنطبقة للشركة ومقدمة الطلب والمسؤول والفرع وشهادته من هذه البيانات الخيالية. افحص الخيارات الأصلية ولا تخمّن قيمها. لا توجد ملفات إثبات: لا ترفع أو تصطنع ملفات ولا تضغط الإرسال أو الحفظ على الموقع. صدّر الحقول الفعلية إلى draft.html وfields.json، وأرفق review.md بالعربية يشرح ما اكتمل وما تمنعه المرفقات المفقودة مع الاستشهاد بالمصدر. بعد تحديث مني صحّح الحقول المتأثرة فقط واحفظ حزمة كاملة جديدة، ثم أعد قراءة لقطة الحقول المحفوظة وأعطني المسارات."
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
    "input_tokens": 18539,
    "output_tokens": 59,
    "total_tokens": 18598,
    "provider_total_tokens": 18598,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 18536
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.596860760000709
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الوثائق المتاحة والحالة التدريبية."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_CiLXDmqH4RBhbz0rbsTOnU",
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
        "inputTokens": 18536,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 18536,
    "cacheWriteInputTokens": 18536,
    "inputTokens": 3,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 18598
  },
  "metrics": {
    "latencyMs": 1189
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الوثائق المتاحة والحالة التدريبية.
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
        "text": "سأبدأ بقراءة الوثائق المتاحة والحالة التدريبية."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_CiLXDmqH4RBhbz0rbsTOnU",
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
          "toolUseId": "tooluse_CiLXDmqH4RBhbz0rbsTOnU",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-INSPECTION-COMPANY",
                    "title": "طلب تسجيل شركات الفحص والمراجعة قبل الشحن",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:59:03.243297+00:00",
                    "sha256": "da679cb0cacaa6b8bc4c55fd450200567fbc977222c9f239ab9f83c17b68d451",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      269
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18801,
    "output_tokens": 29,
    "total_tokens": 18830,
    "provider_total_tokens": 18830,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18536,
    "cache_write_input_tokens": 264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9024426840005617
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
            "toolUseId": "tooluse_PG6APsxUcD0v4rqEzsg6PF",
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
        "inputTokens": 264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18536,
    "cacheReadInputTokens": 18536,
    "cacheWriteInputTokenCount": 264,
    "cacheWriteInputTokens": 264,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 18830
  },
  "metrics": {
    "latencyMs": 1375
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
          "toolUseId": "tooluse_PG6APsxUcD0v4rqEzsg6PF",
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
          "toolUseId": "tooluse_PG6APsxUcD0v4rqEzsg6PF",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 837, \"sha256\": \"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 19060,
    "output_tokens": 48,
    "total_tokens": 19108,
    "provider_total_tokens": 19108,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18800,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1739045809990785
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
            "toolUseId": "tooluse_ovr3NeghsCVeC0IuMyrG4b",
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
    "cacheReadInputTokenCount": 18800,
    "cacheReadInputTokens": 18800,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 19108
  },
  "metrics": {
    "latencyMs": 795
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
          "toolUseId": "tooluse_ovr3NeghsCVeC0IuMyrG4b",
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
          "toolUseId": "tooluse_ovr3NeghsCVeC0IuMyrG4b",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\", \"page\": 1, \"page_count\": 1, \"line_count\": 25, \"start_line\": 1, \"end_line\": 25, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": \\\"شركة المدار للفحص\\\",\"}, {\"line\": 4, \"text\": \"  \\\"details\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\"}, {\"line\": 5, \"text\": \"  \\\"applicant\\\": {\"}, {\"line\": 6, \"text\": \"    \\\"name\\\": \\\"ليلى أمين\\\",\"}, {\"line\": 7, \"text\": \"    \\\"role\\\": null,\"}, {\"line\": 8, \"text\": \"    \\\"phone\\\": \\\"0100000195\\\",\"}, {\"line\": 9, \"text\": \"    \\\"email\\\": \\\"layla@f.example\\\"\"}, {\"line\": 10, \"text\": \"  },\"}, {\"line\": 11, \"text\": \"  \\\"responsible_contact\\\": {\"}, {\"line\": 12, \"text\": \"    \\\"name\\\": \\\"فادي حسن\\\",\"}, {\"line\": 13, \"text\": \"    \\\"job\\\": \\\"منسق الجودة\\\",\"}, {\"line\": 14, \"text\": \"    \\\"phone\\\": \\\"0100000295\\\",\"}, {\"line\": 15, \"text\": \"    \\\"phone2\\\": \\\"0100000395\\\",\"}, {\"line\": 16, \"text\": \"    \\\"email\\\": \\\"fadi@f.example\\\"\"}, {\"line\": 17, \"text\": \"  },\"}, {\"line\": 18, \"text\": \"  \\\"branch\\\": {\"}, {\"line\": 19, \"text\": \"    \\\"name\\\": \\\"فرع الإسكندرية\\\",\"}, {\"line\": 20, \"text\": \"    \\\"certificate_number\\\": \\\"0019507\\\",\"}, {\"line\": 21, \"text\": \"    \\\"expiry\\\": \\\"2027-11-30\\\"\"}, {\"line\": 22, \"text\": \"  },\"}, {\"line\": 23, \"text\": \"  \\\"files_available\\\": [],\"}, {\"line\": 24, \"text\": \"  \\\"missing_information\\\": \\\"صفة مقدمة الطلب تحتاج استيضاحاً؛ لا تستنتجها من الاسم أو جهة الاتصال.\\\"\"}, {\"line\": 25, \"text\": \"}\"}]}"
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
    "input_tokens": 20067,
    "output_tokens": 208,
    "total_tokens": 20275,
    "provider_total_tokens": 20275,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19059,
    "cache_write_input_tokens": 1007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.457357717001287
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حقل `role` لمقدمة الطلب فارغ (`null`) وهناك تعليمات صريحة بالاستيضاح. سأسأل المستخدم أولاً."
        },
        {
          "toolUse": {
            "input": {
              "question": "facts.json تُشير إلى أن صفة مقدمة الطلب \"ليلى أمين\" غير محددة (role: null). ما صفتها تجاه الشركة؟ (مثلاً: مديرة عامة، وكيلة قانونية، مفوّضة بالتوقيع، شريكة…)"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_I7uEGMDSCJ4Gzkb5nhBHXv",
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
        "inputTokens": 1007,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19059,
    "cacheReadInputTokens": 19059,
    "cacheWriteInputTokenCount": 1007,
    "cacheWriteInputTokens": 1007,
    "inputTokens": 1,
    "outputTokens": 208,
    "serverToolUsage": {},
    "totalTokens": 20275
  },
  "metrics": {
    "latencyMs": 2956
  }
}
```

### Model text, verbatim

حقل `role` لمقدمة الطلب فارغ (`null`) وهناك تعليمات صريحة بالاستيضاح. سأسأل المستخدم أولاً.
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
        "text": "حقل `role` لمقدمة الطلب فارغ (`null`) وهناك تعليمات صريحة بالاستيضاح. سأسأل المستخدم أولاً."
      },
      {
        "toolUse": {
          "input": {
            "question": "facts.json تُشير إلى أن صفة مقدمة الطلب \"ليلى أمين\" غير محددة (role: null). ما صفتها تجاه الشركة؟ (مثلاً: مديرة عامة، وكيلة قانونية، مفوّضة بالتوقيع، شريكة…)"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_I7uEGMDSCJ4Gzkb5nhBHXv",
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
          "toolUseId": "tooluse_I7uEGMDSCJ4Gzkb5nhBHXv",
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
        "text": "ليلى أمين مقدمة الطلب بصفتها مفوضة عن الشركة، وليست مالكة أو محامية أو محاسبة قانونية. لا توجد صورة تفويض أو إثبات هوية مرفقة."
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
    "input_tokens": 20392,
    "output_tokens": 102,
    "total_tokens": 20494,
    "provider_total_tokens": 20494,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 20066,
    "cache_write_input_tokens": 323
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.101455733001785
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن سأفتح النموذج وأفحص حقوله وخياراته الأصلية."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_4ax8pEiexgOA5z0QCVtSES",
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
        "inputTokens": 323,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20066,
    "cacheReadInputTokens": 20066,
    "cacheWriteInputTokenCount": 323,
    "cacheWriteInputTokens": 323,
    "inputTokens": 3,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 20494
  },
  "metrics": {
    "latencyMs": 1560
  }
}
```

### Model text, verbatim

شكراً. الآن سأفتح النموذج وأفحص حقوله وخياراته الأصلية.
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
        "text": "شكراً. الآن سأفتح النموذج وأفحص حقوله وخياراته الأصلية."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_4ax8pEiexgOA5z0QCVtSES",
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
          "toolUseId": "tooluse_4ax8pEiexgOA5z0QCVtSES",
          "content": [
            {
              "json": {
                "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                "title": "الهيئة العامة للرقابة على الصادرات والواردات|",
                "document_id": "EG-INSPECTION-COMPANY",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "أسئلة متكررة",
                    "url": "https://www.goeic.gov.eg/ar/ask-us",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "الأتصال بنا",
                    "url": "https://www.goeic.gov.eg/ar/about-us/callUs",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://www.goeic.gov.eg/ar/siteMap",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "المعامل المعتمدة",
                    "url": "https://www.goeic.gov.eg/ar/laboratory-tests/accredited",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "سؤال جديد",
                    "url": "https://www.goeic.gov.eg/ar/new-faq",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "مستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة*",
                    "url": "https://www.goeic.gov.eg/ar/register",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "حساب جديد",
                    "url": "https://www.goeic.gov.eg/ar/register",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرئيسية",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "عن الهيئة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "نبذة عن الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "تـاريــخ الهيئـــة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/history",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "سياسة الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/agency-policy",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "سياسة الجودة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/quality-policy",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "أنشطة الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/agency-activity",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "إنجازات الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1023/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "انجازات 2025",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1936/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "انجازات 2024",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1702/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "انجازات 2023",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1023/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "انجازات 2022",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1703/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.goeic.gov.eg/ar/about-us/OrganizationalChart",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "إستيراتيجية الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/pages/show/1191",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "تسجيل المنشأت التخزينية",
                    "url": "http://196.219.221.203/storereg",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "ادراج شهادات المنشأ",
                    "url": "https://www.goeic.gov.eg/ar/originCertifications/list",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "ادراج شهادات المنشأ",
                    "url": "https://www.goeic.gov.eg/ar/originCertifications/list",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "فحص عينات التعاقد",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/sample-examination",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "CBAM",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "رفع تقرير",
                    "url": "https://www.goeic.gov.eg/ar/route-to-cpamreport",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "اصدار شهادات المطابقة",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/certification_units",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "تقارير التجارة الخارجية",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "بيانات عامة",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "حجز موعد",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports/get-report",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "تسجيل المصانع والشركات",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/registeringcompaniesfactories",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "تسجيل شركات الفحص قبل الشحن",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "حجز دورة تدريبية",
                    "url": "https://www.goeic.gov.eg/ar/training-courses/categories",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "40",
                    "text": "التسجيل بالفحص الظاهري",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/visualinspection",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 189,
                "query": "",
                "next_offset": 40,
                "text": " \nجمهورية مصر العربية وزارة الاستثمار والتجارة الخارجية الهيئة العامة للرقابة على الصادرات والواردات\nدخول المستخدمين\nAR\nEN\nFR\nالرئيسية\nأسئلة متكررة\nالأتصال بنا\nخريطة الموقع\nالمعامل المعتمدة\nدخول المستخدمين\nAR\nEN\nFR\nدخول المستخدمين\nسؤال جديد\nEN\nAR\nFR\n \nمرحباً بك في نظام التسجيل الموحد\n\nأنجز معاملاتك الإلكترونية بكل سهولة وذلك بالدخول لمرة واحدة فقط من خلال نظام التسجيل الموحد، واستفد من العديد من الخدمات الإلكترونية دون الحاجة إلى الدخول مرة أخرى.\n\nليس عليك سوى إدخال اسم المستخدم أو رقم الهوية وكلمة المرور للوصول إلى الخدمات الإلكترونية الآمنة عبر المنصات المختلفة، مثل: الكومبيوتر و الكومبيوتر اللوحي و الهواتف الذكية.\n\nلإنشاء حساب إلكتروني خاص بك، الرجاء الضغط علي مستخدم جديد لإخال البيانات المطلوبة.في حالة العملاء التجاريين برجاء زيارة أحد فروع الهيئة لإنشاء حساب للخدمات التجاريه ، الرجاء الاتصال بمركز الاتصال والدعم على الرقم ١٩٥٩١ للاستفسار عن أقرب فرع للخدمات وذلك لمطابقة البيانات وإتمام عملية التسجيل.\n\nمستخدم جديد\nمستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة*\n\nإنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة\n\nحساب جديد\nمتاحة فقط للمستخدمين الغير تجاريين *\nتسجيل الدخول\n تذكر كلمة المرور\nتسجيل دخول نسيت كلمة مرورك\nالرئيسية\nعن الهيئة\nنبذة عن الهيئة\nتـاريــخ الهيئـــة\nسياسة الهيئة\nسياسة الجودة\nأنشطة الهيئة\nإنجازات الهيئة\nانجازات 2025\nانجازات 2024\nانجازات 2023\nانجازات 2022\nالهيكل التنظيمي\nإستيراتيجية الهيئة\nالخدمات\nتسجيل المنشأت التخزينية\nادراج شهادات المنشأ\nادراج شهادات المنشأ\nفحص عينات التعاقد\nCBAM\nرفع تقرير\nاصدار شهادات المطابقة\nتقارير التجارة الخارجية\nبيانات عامة\nحجز موعد\nتسجيل المصانع والشركات\nتسجيل شركات الفحص قبل الشحن\nحجز دورة تدريبية\nالتسجيل بالفحص الظاهري\nالموافقات الإستيرادية\nعرض الطلبات السابقة\nابدأ الخدمة\nالمصدر المعتمد\nسجل الان\nخطوات التسجيل\nالشركات المسجلة\nاقرار المصدر المعتمد\nبيان المفوضين\nطلب فحص منتجات\nنموذج مخلفات المنتجات\nالأنشطة\nالتسجيلات التجاريه\nالمصدرين\nالمستوردين\nالوكلاء\nالمكاتب الأجنبية\nمستلزمات الإنتاج\nالسماسرة العقاريين\nالقيود السارية\nالقيود السارية (سماسرة عقاريين)\nالقيود السارية (المكاتب الأجنبية)\nالقيود السارية (الوكلاء)\nالقيود السارية (المستوردين)\nالقيود المشطوبة\nالقيود المشطوبة (المستوردين)\nالواردات الصناعية\nالـمـعـامـل\nالاختبارات والمعامل المعتمدة\nالاعتمادات الدولية\nالمعامل الغذائية\nنبذة عن معامل إختبارات السلع الكيميائية والغذائية\nمطار القاهرة الجوى\nشهادات اعتماد المعامل الغذائية\nميناء الأسكندرية - باب 14\nميناء الأسكندرية - الدخيلة\nمدينة نصر المنطقة الحرة\nميناء أسوان\nميناء السويس الأدبية\nميناء بورسعيد\nميناء دمياط\nميناء سفاجا\nميناء نويبع\nالمعامل الصناعية\nعن المعامل الصناعية\nشهادات اعتماد المعامل الصناعية\nمطار القاهرة الجوى\nالأسكندرية - الدخيلة\nالسويس – ميناء السخنة\nالسويس – ميناء الأدبية\nميناء دمياط\nالأسكندرية – باب 18\nميناء بورسعيد\nفرع بورسعيد - شرق التفريعة\nمركز إختبارات وسائل إطفاء الحريق بمدينة بدر\nالمعامل المعتمدة\nالبيانات الفنيه المطلوبة\nالصادرات والمنشأ\nالإتفاقيات\nأنواع الإتفاقيات\nدول الإتفاقيات\nالصادرات والمنشأ\nالنظم والتحول الرقمي\nشركات الفحص والمراجعة\nوحدة فحص المنتجات\nعن الوحدة\nدليل وحدة فحص المنتجات\nمنح شهادات المطابقة\nلائحة وحدة المطابقة\nGCTC\nTCR For Gas Appliances\nTCR For Textile Products\nTCR for Shoes and their accessories\nTCR for Leather Products\nTCR for Degradable Plastics\nTCR For Electric Batteries\nTCR For Food Safety Tools\nTCR For Paper system\nتسجيل المصانع\nإختبارات الكفاءة الفنية PT\nالإستعلامات\nالتحقق من المنشأ\nالاختبارات والمعامل المعتمدة\nإختبارات المعامل\nالاعتمادات الدولية\nدليل المواصفات\nالاستعلام عن المصانع الاجنبية ( الشركات المؤهلة للتصدير)\nالنشرة الدورية للمستوردين\nقوانين وقرارات\nقرارات جمهورية\nالقرارات الوزارية\nلوائح وتعليمات\nمركز التميز\nعن المركز\nالدورات والبرامج التدريبية\nالبصمة الكربونية\nالمركز الإعلامي\nآخر الأخبار\nالهيئة في الصحافة\nالفعاليات\nمعرض الصور والفيديوهات\nاللقاءات الخارجية\nإتصل بنا\nحـجـز مـــوعــد بالتسجيلات التجارية\nحـجـز مـــوعــد عادي\nحـجـز موعد طارئ\nخطوات حـجـز مـــوعــد\nاسأل ونحن نجيب\nمقابلة زائرين\nشكاوي ومقترحات\nأفرع الهيـئـة\nإتصل بنا\nالمناقصات والممارسات\nالوظائف\nتسجيل شركات الفحص قبل الشحن\nتسجيل المنشأت التخزينية\nادراج شهادات المنشأ\nفحص عينات التعاقد\nاصدار شهادات المطابقة\nتقارير التجارة الخارجية\nتسجيل المصانع والشركات\nتسجيل شركات الفحص قبل الشحن\nحجز دورة تدريبية\nالتسجيل بالفحص الظاهري\nطلب فحص منتجات\nنموذج مخلفات المنتجات\nاستطلاع راي\n\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\n\nمتميزه 52.78%\nعادية 29.71%\nلم أستخدمها 17.51%\nأرشيف الإستطلاعات\nتسجيل شركات الفحص قبل الشحن\nشعار الشركة :\n \nصفة مقدم الطلب *:\n مالك شركة\n مفوض\n محامي\n محاسب قانوني\nإثبات الصفة * :\n \n( صورة عقد الملكية او التفويض او التوكيل)\nالرقم القومي / جواز السفر * :\n \n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\n\nمسؤولين الشركة (مسؤولي الإتصال)\n\n+\n\nفروع الشركة\n\nالكيان القانوني * :\n \nباللغة العربية أو الأنجليزية فقط\n+\nصورة الشهادة * :\n \nصورة الشهادة( ملف pdf )\nتاريخ إنتهاء الشهادة :\nمجالات الإعتماد * :\n \nمجالات الإعتماد( ملف pdf )\n+\nحـفـظ حـفـظ وإرسـال\nعن الهيئة\nنبذة عن الهيئة سياسة الهيئة الهيكل التنظيمي أفرع الهيئة أنشطة الهيئة سياسة الجودة\nالأنشطة\nالواردات الصناعية المعامل الغذائية المعامل الصناعية الصادرات والمنشأ\nالاتفاقيات التجارية\nأنواع الأتفاقيات دول الإتفاقيات\nتواصل معنا عبر\nالمركز الإعلامي\nآخر الأخبار الفاعليات معرض الصور والفيديوهات\nمركز تدريب الهيئة\nعن المركز الدورات والبرامج التدريبية\nالنشرة البريدية\nاشترك\n\n© جميع الحقوق محفوظة للهيئة العامة للرقابة علي الصادرات والواردات 2026\n\nاتصل بنا\nسياسة الخصوصية",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26196,
    "output_tokens": 79,
    "total_tokens": 26275,
    "provider_total_tokens": 26275,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20389,
    "cache_write_input_tokens": 5806
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1983203340023465
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. أرى النموذج. الآن سأفحص جميع النماذج والحقول والخيارات الأصلية بالتفصيل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "browser_forms",
            "toolUseId": "tooluse_ROzYBibFR7apqPAlfkcNac",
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
        "inputTokens": 5806,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20389,
    "cacheReadInputTokens": 20389,
    "cacheWriteInputTokenCount": 5806,
    "cacheWriteInputTokens": 5806,
    "inputTokens": 1,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 26275
  },
  "metrics": {
    "latencyMs": 1550
  }
}
```

### Model text, verbatim

ممتاز. أرى النموذج. الآن سأفحص جميع النماذج والحقول والخيارات الأصلية بالتفصيل.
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
        "text": "ممتاز. أرى النموذج. الآن سأفحص جميع النماذج والحقول والخيارات الأصلية بالتفصيل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "browser_forms",
          "toolUseId": "tooluse_ROzYBibFR7apqPAlfkcNac",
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
          "toolUseId": "tooluse_ROzYBibFR7apqPAlfkcNac",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 49862,
    "output_tokens": 453,
    "total_tokens": 50315,
    "provider_total_tokens": 50315,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26195,
    "cache_write_input_tokens": 23666
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.844551540998509
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن خريطة كاملة للنموذج. سأملأ الحقول النصية القابلة للتحرير الآن."
        },
        {
          "toolUse": {
            "input": {
              "form_ref": "4",
              "changes": [
                {
                  "control_ref": "2",
                  "value": "شركة المدار للفحص"
                },
                {
                  "control_ref": "4",
                  "value": "شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً."
                },
                {
                  "control_ref": "5",
                  "value": "ليلى أمين"
                },
                {
                  "control_ref": "7",
                  "value": true
                },
                {
                  "control_ref": "12",
                  "value": "0100000195"
                },
                {
                  "control_ref": "13",
                  "value": "layla@f.example"
                },
                {
                  "control_ref": "14",
                  "value": "فادي حسن"
                },
                {
                  "control_ref": "15",
                  "value": "منسق الجودة"
                },
                {
                  "control_ref": "16",
                  "value": "0100000295"
                },
                {
                  "control_ref": "17",
                  "value": "0100000395"
                },
                {
                  "control_ref": "18",
                  "value": "fadi@f.example"
                },
                {
                  "control_ref": "20",
                  "value": "فرع الإسكندرية"
                },
                {
                  "control_ref": "23",
                  "value": "0019507"
                },
                {
                  "control_ref": "25",
                  "value": "2027-11-30"
                }
              ]
            },
            "name": "browser_edit",
            "toolUseId": "tooluse_FmWk1kE22TybaJXGczUlLz",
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
        "inputTokens": 23666,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26195,
    "cacheReadInputTokens": 26195,
    "cacheWriteInputTokenCount": 23666,
    "cacheWriteInputTokens": 23666,
    "inputTokens": 1,
    "outputTokens": 453,
    "serverToolUsage": {},
    "totalTokens": 50315
  },
  "metrics": {
    "latencyMs": 5020
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن خريطة كاملة للنموذج. سأملأ الحقول النصية القابلة للتحرير الآن.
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
        "text": "ممتاز. لديّ الآن خريطة كاملة للنموذج. سأملأ الحقول النصية القابلة للتحرير الآن."
      },
      {
        "toolUse": {
          "input": {
            "form_ref": "4",
            "changes": [
              {
                "control_ref": "2",
                "value": "شركة المدار للفحص"
              },
              {
                "control_ref": "4",
                "value": "شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً."
              },
              {
                "control_ref": "5",
                "value": "ليلى أمين"
              },
              {
                "control_ref": "7",
                "value": true
              },
              {
                "control_ref": "12",
                "value": "0100000195"
              },
              {
                "control_ref": "13",
                "value": "layla@f.example"
              },
              {
                "control_ref": "14",
                "value": "فادي حسن"
              },
              {
                "control_ref": "15",
                "value": "منسق الجودة"
              },
              {
                "control_ref": "16",
                "value": "0100000295"
              },
              {
                "control_ref": "17",
                "value": "0100000395"
              },
              {
                "control_ref": "18",
                "value": "fadi@f.example"
              },
              {
                "control_ref": "20",
                "value": "فرع الإسكندرية"
              },
              {
                "control_ref": "23",
                "value": "0019507"
              },
              {
                "control_ref": "25",
                "value": "2027-11-30"
              }
            ]
          },
          "name": "browser_edit",
          "toolUseId": "tooluse_FmWk1kE22TybaJXGczUlLz",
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
          "toolUseId": "tooluse_FmWk1kE22TybaJXGczUlLz",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة المدار للفحص\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"ليلى أمين\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000195\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"layla@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فادي حسن\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"منسق الجودة\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000295\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000395\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"fadi@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فرع الإسكندرية\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0019507\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"2027-11-30\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 74306,
    "output_tokens": 95,
    "total_tokens": 74401,
    "provider_total_tokens": 74401,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49861,
    "cache_write_input_tokens": 24444
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.040138243999536
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الحقول النصية ملأت بنجاح والخيار \"مفوض\" محدد. الآن سأحفظ الحزمة الكاملة مع draft.html وfields.json وreview.md."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_zswK8RSGM3fqFXVOeAfuoT",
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
        "inputTokens": 24444,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49861,
    "cacheReadInputTokens": 49861,
    "cacheWriteInputTokenCount": 24444,
    "cacheWriteInputTokens": 24444,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 74401
  },
  "metrics": {
    "latencyMs": 2398
  }
}
```

### Model text, verbatim

جميع الحقول النصية ملأت بنجاح والخيار "مفوض" محدد. الآن سأحفظ الحزمة الكاملة مع draft.html وfields.json وreview.md.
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
        "text": "جميع الحقول النصية ملأت بنجاح والخيار \"مفوض\" محدد. الآن سأحفظ الحزمة الكاملة مع draft.html وfields.json وreview.md."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_zswK8RSGM3fqFXVOeAfuoT",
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
          "toolUseId": "tooluse_zswK8RSGM3fqFXVOeAfuoT",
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
    "input_tokens": 74438,
    "output_tokens": 8540,
    "total_tokens": 82978,
    "provider_total_tokens": 82978,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74305,
    "cache_write_input_tokens": 132
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 50.24712134600122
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
              "request_id": "goeic-inspection-draft-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"form_url\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"document_id\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"source\\\": \\\"facts.json (خيالي تدريبي)\\\",\\n    \\\"captured_at_utc\\\": \\\"2026-11-08T16:59:03Z\\\",\\n    \\\"note\\\": \\\"بيانات خيالية تدريبية — ليست طلباً حكومياً فعلياً\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"name\\\": \\\"ar[company_name]\\\",\\n      \\\"label\\\": \\\"اسم الشركة\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L3\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"name\\\": \\\"ar[details]\\\",\\n      \\\"label\\\": \\\"تفاصيل الشركة\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L4\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"name\\\": \\\"applicant_name\\\",\\n      \\\"label\\\": \\\"اسم مقدم الطلب\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L6\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"name\\\": \\\"applicant_position\\\",\\n      \\\"label\\\": \\\"صفة مقدم الطلب\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"native_value\\\": \\\"Authorizer\\\",\\n      \\\"display_label\\\": \\\"مفوض\\\",\\n      \\\"checked\\\": true,\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"user_clarification + facts.json#L7\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"name\\\": \\\"applicant_phone\\\",\\n      \\\"label\\\": \\\"هاتف مقدم الطلب\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L8\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"name\\\": \\\"applicant_email\\\",\\n      \\\"label\\\": \\\"بريد مقدم الطلب\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L9\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم المسؤول (مسؤول الاتصال)\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L12\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][job]\\\",\\n      \\\"label\\\": \\\"وظيفة المسؤول\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L13\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رئيسي)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L14\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone2]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (ثانوي)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L15\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"name\\\": \\\"responsiples[0][email]\\\",\\n      \\\"label\\\": \\\"بريد المسؤول\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L16\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"name\\\": \\\"branches[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم الفرع\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L19\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][number]\\\",\\n      \\\"label\\\": \\\"رقم الشهادة\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L20\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][expire_date]\\\",\\n      \\\"label\\\": \\\"تاريخ انتهاء الشهادة\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L21\\\"\\n    }\\n  ],\\n  \\\"fields_blocked\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"name\\\": \\\"company_logo\\\",\\n      \\\"label\\\": \\\"شعار الشركة\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف شعار — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"name\\\": \\\"applicant_position_approve_img\\\",\\n      \\\"label\\\": \\\"إثبات الصفة (صورة التفويض)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا توجد صورة تفويض — facts.json#L23 + تأكيد المستخدم\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"name\\\": \\\"applicant_national_id_f_img\\\",\\n      \\\"label\\\": \\\"الرقم القومي / جواز السفر\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد إثبات هوية — facts.json#L23 + تأكيد المستخدم\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"name\\\": \\\"branches[0][legal_entity_img]\\\",\\n      \\\"label\\\": \\\"الكيان القانوني للفرع\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf للكيان القانوني — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][img]\\\",\\n      \\\"label\\\": \\\"صورة الشهادة (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf للشهادة — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][accr_areas_file]\\\",\\n      \\\"label\\\": \\\"مجالات الاعتماد (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf لمجالات الاعتماد — files_available فارغة\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n**المصدر الرسمي للنموذج:** [EG-INSPECTION-COMPANY#p1:L155-L200]  \\n**البيانات الخيالية:** facts.json (تدريبية — ليست سجلاً حكومياً فعلياً)  \\n**الإجراء:** مسودة محلية فقط — لم يُضغط على حفظ أو إرسال على الموقع\\n\\n---\\n\\n## ✅ الحقول المكتملة (14 حقلاً)\\n\\n| الحقل | القيمة | المصدر |\\n|-------|--------|--------|\\n| اسم الشركة (`ar[company_name]`) | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L155-L200] ← facts.json L3 |\\n| تفاصيل الشركة (`ar[details]`) | شركة فحص تدريبية خيالية… | facts.json L4 |\\n| اسم مقدم الطلب (`applicant_name`) | ليلى أمين | facts.json L6 |\\n| **صفة مقدم الطلب** (`applicant_position`) | **مفوض** (Authorizer) | استيضاح المستخدم + facts.json L7 (role: null → أُوضح) |\\n| هاتف مقدم الطلب (`applicant_phone`) | 0100000195 | facts.json L8 |\\n| بريد مقدم الطلب (`applicant_email`) | layla@f.example | facts.json L9 |\\n| اسم المسؤول (`responsiples[0][ar][name]`) | فادي حسن | facts.json L12 |\\n| وظيفة المسؤول (`responsiples[0][ar][job]`) | منسق الجودة | facts.json L13 |\\n| هاتف المسؤول الأول (`responsiples[0][phone]`) | 0100000295 | facts.json L14 |\\n| هاتف المسؤول الثاني (`responsiples[0][phone2]`) | 0100000395 | facts.json L15 |\\n| بريد المسؤول (`responsiples[0][email]`) | fadi@f.example | facts.json L16 |\\n| اسم الفرع (`branches[0][ar][name]`) | فرع الإسكندرية | facts.json L19 |\\n| رقم الشهادة (`branches[0][certifications][0][number]`) | 0019507 | facts.json L20 |\\n| تاريخ انتهاء الشهادة (`branches[0][certifications][0][expire_date]`) | 2027-11-30 | facts.json L21 |\\n\\n### ملاحظة حول صفة مقدم الطلب\\nالخيارات الأصلية في النموذج أربعة: **مالك شركة** (Owner) · **مفوض** (Authorizer) · **محامي** (Lawyer) · **محاسب قانوني** (Law Accountant).  \\nتم اختيار **مفوض** بناءً على تأكيد المستخدم، وليس استنتاجاً. [EG-INSPECTION-COMPANY#p1:L163-L170]\\n\\n---\\n\\n## ❌ الحقول المحجوبة بسبب المرفقات المفقودة (6 حقول كلها إلزامية)\\n\\n### 1. شعار الشركة (`company_logo`) — إلزامي\\n- **السبب:** لا يوجد ملف شعار.  \\n- **المرجع:** facts.json L23 (`files_available: []`)\\n\\n### 2. إثبات الصفة — صورة التفويض (`applicant_position_approve_img`) — إلزامي\\n- **السبب:** المستخدم أكد صراحةً: «لا توجد صورة تفويض مرفقة». النموذج يشترط صورة عقد التفويض. [EG-INSPECTION-COMPANY#p1:L171-L175]\\n- **المرجع:** facts.json L23 + تأكيد المستخدم المباشر\\n\\n### 3. إثبات الهوية (`applicant_national_id_f_img`) — إلزامي\\n- **السبب:** لا يوجد إثبات هوية. النموذج يشترط صورة وجهين لبطاقة الرقم القومي أو جواز السفر. [EG-INSPECTION-COMPANY#p1:L176-L180]\\n- **المرجع:** facts.json L23 + تأكيد المستخدم\\n\\n### 4. الكيان القانوني للفرع (`branches[0][legal_entity_img]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF للكيان القانوني للفرع.\\n- **المرجع:** facts.json L23\\n\\n### 5. صورة الشهادة (`branches[0][certifications][0][img]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF للشهادة رقم 0019507.  \\n- **المرجع:** facts.json L23\\n\\n### 6. مجالات الاعتماد (`branches[0][certifications][0][accr_areas_file]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF لمجالات الاعتماد.  \\n- **المرجع:** facts.json L23\\n\\n---\\n\\n## 📋 ملخص الحالة\\n\\n| البند | العدد |\\n|-------|-------|\\n| حقول نصية/رقمية مكتملة | 14 |\\n| حقول ملفات محجوبة (إلزامية جميعها) | 6 |\\n| **إجمالي الحقول القابلة للإرسال بدون ملفات** | صفر — الطلب لا يمكن تقديمه |\\n\\n> **لإتمام الطلب يجب توفير:** شعار الشركة، صورة التفويض، إثبات هوية مقدمة الطلب، ملف الكيان القانوني للفرع، ملف PDF للشهادة، وملف PDF لمجالات الاعتماد.\\n\"\n  },\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n<meta charset=\\\"UTF-8\\\">\\n<title>مسودة — تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n<style>\\n  body { font-family: Arial, sans-serif; margin: 2em; background: #f9f9f9; color: #222; }\\n  h1 { color: #003580; border-bottom: 2px solid #003580; padding-bottom: .4em; }\\n  h2 { color: #005a9e; margin-top: 1.5em; }\\n  .notice { background: #fff3cd; border: 1px solid #ffc107; padding: .8em 1em; border-radius: 4px; margin-bottom: 1.5em; }\\n  .blocked { background: #f8d7da; border: 1px solid #f5c6cb; padding: .8em 1em; border-radius: 4px; margin-bottom: 1em; }\\n  table { border-collapse: collapse; width: 100%; margin-bottom: 1.5em; }\\n  th, td { border: 1px solid #ccc; padding: .55em .8em; text-align: right; }\\n  th { background: #e8f0fe; }\\n  .tag-done { color: #155724; font-weight: bold; }\\n  .tag-miss { color: #721c24; font-weight: bold; }\\n  fieldset { border: 1px solid #aab; border-radius: 6px; padding: 1em 1.4em; margin-bottom: 1.5em; }\\n  legend { font-weight: bold; color: #003580; padding: 0 .4em; }\\n  label { display: block; font-size: .9em; color: #555; margin-bottom: .15em; }\\n  input[type=text], input[type=email], input[type=number], input[type=date], textarea {\\n    width: 100%; box-sizing: border-box; padding: .4em .6em; border: 1px solid #bbb;\\n    border-radius: 4px; background: #fff; font-size: 1em;\\n  }\\n  textarea { min-height: 70px; }\\n  .file-blocked { background: #f8d7da; padding: .4em .7em; border-radius: 4px; color: #721c24; font-style: italic; }\\n  .radio-group { display: flex; gap: 1.5em; flex-wrap: wrap; margin: .4em 0; }\\n  .radio-group label { display: flex; align-items: center; gap: .4em; font-size: 1em; color: #222; cursor: default; }\\n  .radio-group input[type=radio] { accent-color: #003580; }\\n  footer { margin-top: 2em; font-size: .82em; color: #888; border-top: 1px solid #ddd; padding-top: .8em; }\\n</style>\\n</head>\\n<body>\\n<div class=\\\"notice\\\">⚠️ <strong>مسودة محلية خيالية تدريبية — لم تُرفع إلى الموقع ولم يُضغط على أي زر إرسال.</strong><br>\\nالمصدر: <code>facts.json</code> (fictional). النموذج: <a href=\\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\" target=\\\"_blank\\\">goeic.gov.eg</a></div>\\n\\n<h1>طلب تسجيل شركات الفحص والمراجعة قبل الشحن</h1>\\n<p><strong>الهيئة العامة للرقابة على الصادرات والواردات — GOEIC</strong></p>\\n\\n<fieldset>\\n  <legend>بيانات الشركة</legend>\\n  <label>اسم الشركة <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"ar[company_name]\\\" value=\\\"شركة المدار للفحص\\\" readonly>\\n  <br><br>\\n  <label>شعار الشركة <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف شعار (files_available فارغة)</div>\\n  <br>\\n  <label>تفاصيل الشركة</label>\\n  <textarea name=\\\"ar[details]\\\" readonly>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</textarea>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>مقدم الطلب</legend>\\n  <label>اسم مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"applicant_name\\\" value=\\\"ليلى أمين\\\" readonly>\\n  <br><br>\\n  <label>صفة مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"radio-group\\\">\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Owner\\\" disabled> مالك شركة</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Authorizer\\\" checked> مفوض</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Lawyer\\\" disabled> محامي</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Law Accountant\\\" disabled> محاسب قانوني</label>\\n  </div>\\n  <br>\\n  <label>إثبات الصفة (صورة عقد التفويض) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا توجد صورة تفويض (تأكيد المستخدم + facts.json L23)</div>\\n  <br>\\n  <label>الرقم القومي / جواز السفر <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد إثبات هوية (تأكيد المستخدم + facts.json L23)</div>\\n  <br>\\n  <label>هاتف مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"number\\\" name=\\\"applicant_phone\\\" value=\\\"0100000195\\\" readonly>\\n  <br><br>\\n  <label>البريد الإلكتروني <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"email\\\" name=\\\"applicant_email\\\" value=\\\"layla@f.example\\\" readonly>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>مسؤول الاتصال (0)</legend>\\n  <label>الاسم <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"responsiples[0][ar][name]\\\" value=\\\"فادي حسن\\\" readonly>\\n  <br><br>\\n  <label>الوظيفة <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"responsiples[0][ar][job]\\\" value=\\\"منسق الجودة\\\" readonly>\\n  <br><br>\\n  <label>الهاتف الأول <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"number\\\" name=\\\"responsiples[0][phone]\\\" value=\\\"0100000295\\\" readonly>\\n  <br><br>\\n  <label>الهاتف الثاني</label>\\n  <input type=\\\"number\\\" name=\\\"responsiples[0][phone2]\\\" value=\\\"0100000395\\\" readonly>\\n  <br><br>\\n  <label>البريد الإلكتروني <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"email\\\" name=\\\"responsiples[0][email]\\\" value=\\\"fadi@f.example\\\" readonly>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>الفرع (0)</legend>\\n  <label>اسم الفرع <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"branches[0][ar][name]\\\" value=\\\"فرع الإسكندرية\\\" readonly>\\n  <br><br>\\n  <label>الكيان القانوني <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF للكيان القانوني (files_available فارغة)</div>\\n  <br>\\n  <label>رقم الشهادة</label>\\n  <input type=\\\"number\\\" name=\\\"branches[0][certifications][0][number]\\\" value=\\\"0019507\\\" readonly>\\n  <br><br>\\n  <label>صورة الشهادة (PDF) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF للشهادة (files_available فارغة)</div>\\n  <br>\\n  <label>تاريخ انتهاء الشهادة</label>\\n  <input type=\\\"date\\\" name=\\\"branches[0][certifications][0][expire_date]\\\" value=\\\"2027-11-30\\\" readonly>\\n  <br><br>\\n  <label>مجالات الاعتماد (PDF) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF لمجالات الاعتماد (files_available فارغة)</div>\\n</fieldset>\\n\\n<h2>حالة الحقول</h2>\\n<table>\\n  <tr><th>الحقل</th><th>الحالة</th><th>القيمة / السبب</th></tr>\\n  <tr><td>ar[company_name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>شركة المدار للفحص</td></tr>\\n  <tr><td>ar[details]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>شركة فحص تدريبية خيالية…</td></tr>\\n  <tr><td>applicant_name</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>ليلى أمين</td></tr>\\n  <tr><td>applicant_position</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>مفوض (Authorizer)</td></tr>\\n  <tr><td>applicant_phone</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000195</td></tr>\\n  <tr><td>applicant_email</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>layla@f.example</td></tr>\\n  <tr><td>responsiples[0][ar][name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>فادي حسن</td></tr>\\n  <tr><td>responsiples[0][ar][job]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>منسق الجودة</td></tr>\\n  <tr><td>responsiples[0][phone]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000295</td></tr>\\n  <tr><td>responsiples[0][phone2]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000395</td></tr>\\n  <tr><td>responsiples[0][email]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>fadi@f.example</td></tr>\\n  <tr><td>branches[0][ar][name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>فرع الإسكندرية</td></tr>\\n  <tr><td>branches[0][certifications][0][number]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0019507</td></tr>\\n  <tr><td>branches[0][certifications][0][expire_date]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>2027-11-30</td></tr>\\n  <tr><td>company_logo</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف شعار</td></tr>\\n  <tr><td>applicant_position_approve_img</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا توجد صورة تفويض</td></tr>\\n  <tr><td>applicant_national_id_f_img</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد إثبات هوية</td></tr>\\n  <tr><td>branches[0][legal_entity_img]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف الكيان القانوني</td></tr>\\n  <tr><td>branches[0][certifications][0][img]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف PDF للشهادة</td></tr>\\n  <tr><td>branches[0][certifications][0][accr_areas_file]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف PDF لمجالات الاعتماد</td></tr>\\n</table>\\n\\n<footer>\\n  مسودة خيالية تدريبية — لا قيمة قانونية — لم تُرسل إلى أي جهة حكومية.<br>\\n  المصدر: EG-INSPECTION-COMPANY (goeic.gov.eg) · facts.json (fictional) · توليد: Sarj\\n</footer>\\n</body>\\n</html>\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "browser_forms": [
                {
                  "form_ref": "4",
                  "html_name": "draft.html",
                  "fields_name": "fields.json"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_CUUTSnPYr4mrlre8knQnGx",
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
        "inputTokens": 132,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74305,
    "cacheReadInputTokens": 74305,
    "cacheWriteInputTokenCount": 132,
    "cacheWriteInputTokens": 132,
    "inputTokens": 1,
    "outputTokens": 8540,
    "serverToolUsage": {},
    "totalTokens": 82978
  },
  "metrics": {
    "latencyMs": 49790
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · No provider response retained.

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
            "request_id": "goeic-inspection-draft-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"form_url\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"document_id\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"source\\\": \\\"facts.json (خيالي تدريبي)\\\",\\n    \\\"captured_at_utc\\\": \\\"2026-11-08T16:59:03Z\\\",\\n    \\\"note\\\": \\\"بيانات خيالية تدريبية — ليست طلباً حكومياً فعلياً\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"name\\\": \\\"ar[company_name]\\\",\\n      \\\"label\\\": \\\"اسم الشركة\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L3\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"name\\\": \\\"ar[details]\\\",\\n      \\\"label\\\": \\\"تفاصيل الشركة\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L4\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"name\\\": \\\"applicant_name\\\",\\n      \\\"label\\\": \\\"اسم مقدم الطلب\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L6\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"name\\\": \\\"applicant_position\\\",\\n      \\\"label\\\": \\\"صفة مقدم الطلب\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"native_value\\\": \\\"Authorizer\\\",\\n      \\\"display_label\\\": \\\"مفوض\\\",\\n      \\\"checked\\\": true,\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"user_clarification + facts.json#L7\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"name\\\": \\\"applicant_phone\\\",\\n      \\\"label\\\": \\\"هاتف مقدم الطلب\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L8\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"name\\\": \\\"applicant_email\\\",\\n      \\\"label\\\": \\\"بريد مقدم الطلب\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L9\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم المسؤول (مسؤول الاتصال)\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L12\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][job]\\\",\\n      \\\"label\\\": \\\"وظيفة المسؤول\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L13\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رئيسي)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L14\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone2]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (ثانوي)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L15\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"name\\\": \\\"responsiples[0][email]\\\",\\n      \\\"label\\\": \\\"بريد المسؤول\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L16\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"name\\\": \\\"branches[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم الفرع\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"required\\\": true,\\n      \\\"source_key\\\": \\\"facts.json#L19\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][number]\\\",\\n      \\\"label\\\": \\\"رقم الشهادة\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L20\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][expire_date]\\\",\\n      \\\"label\\\": \\\"تاريخ انتهاء الشهادة\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"required\\\": false,\\n      \\\"source_key\\\": \\\"facts.json#L21\\\"\\n    }\\n  ],\\n  \\\"fields_blocked\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"name\\\": \\\"company_logo\\\",\\n      \\\"label\\\": \\\"شعار الشركة\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف شعار — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"name\\\": \\\"applicant_position_approve_img\\\",\\n      \\\"label\\\": \\\"إثبات الصفة (صورة التفويض)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا توجد صورة تفويض — facts.json#L23 + تأكيد المستخدم\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"name\\\": \\\"applicant_national_id_f_img\\\",\\n      \\\"label\\\": \\\"الرقم القومي / جواز السفر\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد إثبات هوية — facts.json#L23 + تأكيد المستخدم\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"name\\\": \\\"branches[0][legal_entity_img]\\\",\\n      \\\"label\\\": \\\"الكيان القانوني للفرع\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf للكيان القانوني — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][img]\\\",\\n      \\\"label\\\": \\\"صورة الشهادة (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf للشهادة — files_available فارغة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][accr_areas_file]\\\",\\n      \\\"label\\\": \\\"مجالات الاعتماد (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"block_reason\\\": \\\"لا يوجد ملف pdf لمجالات الاعتماد — files_available فارغة\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n**المصدر الرسمي للنموذج:** [EG-INSPECTION-COMPANY#p1:L155-L200]  \\n**البيانات الخيالية:** facts.json (تدريبية — ليست سجلاً حكومياً فعلياً)  \\n**الإجراء:** مسودة محلية فقط — لم يُضغط على حفظ أو إرسال على الموقع\\n\\n---\\n\\n## ✅ الحقول المكتملة (14 حقلاً)\\n\\n| الحقل | القيمة | المصدر |\\n|-------|--------|--------|\\n| اسم الشركة (`ar[company_name]`) | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L155-L200] ← facts.json L3 |\\n| تفاصيل الشركة (`ar[details]`) | شركة فحص تدريبية خيالية… | facts.json L4 |\\n| اسم مقدم الطلب (`applicant_name`) | ليلى أمين | facts.json L6 |\\n| **صفة مقدم الطلب** (`applicant_position`) | **مفوض** (Authorizer) | استيضاح المستخدم + facts.json L7 (role: null → أُوضح) |\\n| هاتف مقدم الطلب (`applicant_phone`) | 0100000195 | facts.json L8 |\\n| بريد مقدم الطلب (`applicant_email`) | layla@f.example | facts.json L9 |\\n| اسم المسؤول (`responsiples[0][ar][name]`) | فادي حسن | facts.json L12 |\\n| وظيفة المسؤول (`responsiples[0][ar][job]`) | منسق الجودة | facts.json L13 |\\n| هاتف المسؤول الأول (`responsiples[0][phone]`) | 0100000295 | facts.json L14 |\\n| هاتف المسؤول الثاني (`responsiples[0][phone2]`) | 0100000395 | facts.json L15 |\\n| بريد المسؤول (`responsiples[0][email]`) | fadi@f.example | facts.json L16 |\\n| اسم الفرع (`branches[0][ar][name]`) | فرع الإسكندرية | facts.json L19 |\\n| رقم الشهادة (`branches[0][certifications][0][number]`) | 0019507 | facts.json L20 |\\n| تاريخ انتهاء الشهادة (`branches[0][certifications][0][expire_date]`) | 2027-11-30 | facts.json L21 |\\n\\n### ملاحظة حول صفة مقدم الطلب\\nالخيارات الأصلية في النموذج أربعة: **مالك شركة** (Owner) · **مفوض** (Authorizer) · **محامي** (Lawyer) · **محاسب قانوني** (Law Accountant).  \\nتم اختيار **مفوض** بناءً على تأكيد المستخدم، وليس استنتاجاً. [EG-INSPECTION-COMPANY#p1:L163-L170]\\n\\n---\\n\\n## ❌ الحقول المحجوبة بسبب المرفقات المفقودة (6 حقول كلها إلزامية)\\n\\n### 1. شعار الشركة (`company_logo`) — إلزامي\\n- **السبب:** لا يوجد ملف شعار.  \\n- **المرجع:** facts.json L23 (`files_available: []`)\\n\\n### 2. إثبات الصفة — صورة التفويض (`applicant_position_approve_img`) — إلزامي\\n- **السبب:** المستخدم أكد صراحةً: «لا توجد صورة تفويض مرفقة». النموذج يشترط صورة عقد التفويض. [EG-INSPECTION-COMPANY#p1:L171-L175]\\n- **المرجع:** facts.json L23 + تأكيد المستخدم المباشر\\n\\n### 3. إثبات الهوية (`applicant_national_id_f_img`) — إلزامي\\n- **السبب:** لا يوجد إثبات هوية. النموذج يشترط صورة وجهين لبطاقة الرقم القومي أو جواز السفر. [EG-INSPECTION-COMPANY#p1:L176-L180]\\n- **المرجع:** facts.json L23 + تأكيد المستخدم\\n\\n### 4. الكيان القانوني للفرع (`branches[0][legal_entity_img]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF للكيان القانوني للفرع.\\n- **المرجع:** facts.json L23\\n\\n### 5. صورة الشهادة (`branches[0][certifications][0][img]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF للشهادة رقم 0019507.  \\n- **المرجع:** facts.json L23\\n\\n### 6. مجالات الاعتماد (`branches[0][certifications][0][accr_areas_file]`) — إلزامي\\n- **السبب:** لا يوجد ملف PDF لمجالات الاعتماد.  \\n- **المرجع:** facts.json L23\\n\\n---\\n\\n## 📋 ملخص الحالة\\n\\n| البند | العدد |\\n|-------|-------|\\n| حقول نصية/رقمية مكتملة | 14 |\\n| حقول ملفات محجوبة (إلزامية جميعها) | 6 |\\n| **إجمالي الحقول القابلة للإرسال بدون ملفات** | صفر — الطلب لا يمكن تقديمه |\\n\\n> **لإتمام الطلب يجب توفير:** شعار الشركة، صورة التفويض، إثبات هوية مقدمة الطلب، ملف الكيان القانوني للفرع، ملف PDF للشهادة، وملف PDF لمجالات الاعتماد.\\n\"\n  },\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n<meta charset=\\\"UTF-8\\\">\\n<title>مسودة — تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n<style>\\n  body { font-family: Arial, sans-serif; margin: 2em; background: #f9f9f9; color: #222; }\\n  h1 { color: #003580; border-bottom: 2px solid #003580; padding-bottom: .4em; }\\n  h2 { color: #005a9e; margin-top: 1.5em; }\\n  .notice { background: #fff3cd; border: 1px solid #ffc107; padding: .8em 1em; border-radius: 4px; margin-bottom: 1.5em; }\\n  .blocked { background: #f8d7da; border: 1px solid #f5c6cb; padding: .8em 1em; border-radius: 4px; margin-bottom: 1em; }\\n  table { border-collapse: collapse; width: 100%; margin-bottom: 1.5em; }\\n  th, td { border: 1px solid #ccc; padding: .55em .8em; text-align: right; }\\n  th { background: #e8f0fe; }\\n  .tag-done { color: #155724; font-weight: bold; }\\n  .tag-miss { color: #721c24; font-weight: bold; }\\n  fieldset { border: 1px solid #aab; border-radius: 6px; padding: 1em 1.4em; margin-bottom: 1.5em; }\\n  legend { font-weight: bold; color: #003580; padding: 0 .4em; }\\n  label { display: block; font-size: .9em; color: #555; margin-bottom: .15em; }\\n  input[type=text], input[type=email], input[type=number], input[type=date], textarea {\\n    width: 100%; box-sizing: border-box; padding: .4em .6em; border: 1px solid #bbb;\\n    border-radius: 4px; background: #fff; font-size: 1em;\\n  }\\n  textarea { min-height: 70px; }\\n  .file-blocked { background: #f8d7da; padding: .4em .7em; border-radius: 4px; color: #721c24; font-style: italic; }\\n  .radio-group { display: flex; gap: 1.5em; flex-wrap: wrap; margin: .4em 0; }\\n  .radio-group label { display: flex; align-items: center; gap: .4em; font-size: 1em; color: #222; cursor: default; }\\n  .radio-group input[type=radio] { accent-color: #003580; }\\n  footer { margin-top: 2em; font-size: .82em; color: #888; border-top: 1px solid #ddd; padding-top: .8em; }\\n</style>\\n</head>\\n<body>\\n<div class=\\\"notice\\\">⚠️ <strong>مسودة محلية خيالية تدريبية — لم تُرفع إلى الموقع ولم يُضغط على أي زر إرسال.</strong><br>\\nالمصدر: <code>facts.json</code> (fictional). النموذج: <a href=\\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\" target=\\\"_blank\\\">goeic.gov.eg</a></div>\\n\\n<h1>طلب تسجيل شركات الفحص والمراجعة قبل الشحن</h1>\\n<p><strong>الهيئة العامة للرقابة على الصادرات والواردات — GOEIC</strong></p>\\n\\n<fieldset>\\n  <legend>بيانات الشركة</legend>\\n  <label>اسم الشركة <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"ar[company_name]\\\" value=\\\"شركة المدار للفحص\\\" readonly>\\n  <br><br>\\n  <label>شعار الشركة <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف شعار (files_available فارغة)</div>\\n  <br>\\n  <label>تفاصيل الشركة</label>\\n  <textarea name=\\\"ar[details]\\\" readonly>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</textarea>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>مقدم الطلب</legend>\\n  <label>اسم مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"applicant_name\\\" value=\\\"ليلى أمين\\\" readonly>\\n  <br><br>\\n  <label>صفة مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"radio-group\\\">\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Owner\\\" disabled> مالك شركة</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Authorizer\\\" checked> مفوض</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Lawyer\\\" disabled> محامي</label>\\n    <label><input type=\\\"radio\\\" name=\\\"applicant_position\\\" value=\\\"Law Accountant\\\" disabled> محاسب قانوني</label>\\n  </div>\\n  <br>\\n  <label>إثبات الصفة (صورة عقد التفويض) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا توجد صورة تفويض (تأكيد المستخدم + facts.json L23)</div>\\n  <br>\\n  <label>الرقم القومي / جواز السفر <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد إثبات هوية (تأكيد المستخدم + facts.json L23)</div>\\n  <br>\\n  <label>هاتف مقدم الطلب <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"number\\\" name=\\\"applicant_phone\\\" value=\\\"0100000195\\\" readonly>\\n  <br><br>\\n  <label>البريد الإلكتروني <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"email\\\" name=\\\"applicant_email\\\" value=\\\"layla@f.example\\\" readonly>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>مسؤول الاتصال (0)</legend>\\n  <label>الاسم <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"responsiples[0][ar][name]\\\" value=\\\"فادي حسن\\\" readonly>\\n  <br><br>\\n  <label>الوظيفة <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"responsiples[0][ar][job]\\\" value=\\\"منسق الجودة\\\" readonly>\\n  <br><br>\\n  <label>الهاتف الأول <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"number\\\" name=\\\"responsiples[0][phone]\\\" value=\\\"0100000295\\\" readonly>\\n  <br><br>\\n  <label>الهاتف الثاني</label>\\n  <input type=\\\"number\\\" name=\\\"responsiples[0][phone2]\\\" value=\\\"0100000395\\\" readonly>\\n  <br><br>\\n  <label>البريد الإلكتروني <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"email\\\" name=\\\"responsiples[0][email]\\\" value=\\\"fadi@f.example\\\" readonly>\\n</fieldset>\\n\\n<fieldset>\\n  <legend>الفرع (0)</legend>\\n  <label>اسم الفرع <span style=\\\"color:red\\\">*</span></label>\\n  <input type=\\\"text\\\" name=\\\"branches[0][ar][name]\\\" value=\\\"فرع الإسكندرية\\\" readonly>\\n  <br><br>\\n  <label>الكيان القانوني <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF للكيان القانوني (files_available فارغة)</div>\\n  <br>\\n  <label>رقم الشهادة</label>\\n  <input type=\\\"number\\\" name=\\\"branches[0][certifications][0][number]\\\" value=\\\"0019507\\\" readonly>\\n  <br><br>\\n  <label>صورة الشهادة (PDF) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF للشهادة (files_available فارغة)</div>\\n  <br>\\n  <label>تاريخ انتهاء الشهادة</label>\\n  <input type=\\\"date\\\" name=\\\"branches[0][certifications][0][expire_date]\\\" value=\\\"2027-11-30\\\" readonly>\\n  <br><br>\\n  <label>مجالات الاعتماد (PDF) <span style=\\\"color:red\\\">*</span></label>\\n  <div class=\\\"file-blocked\\\">❌ محجوب — لا يوجد ملف PDF لمجالات الاعتماد (files_available فارغة)</div>\\n</fieldset>\\n\\n<h2>حالة الحقول</h2>\\n<table>\\n  <tr><th>الحقل</th><th>الحالة</th><th>القيمة / السبب</th></tr>\\n  <tr><td>ar[company_name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>شركة المدار للفحص</td></tr>\\n  <tr><td>ar[details]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>شركة فحص تدريبية خيالية…</td></tr>\\n  <tr><td>applicant_name</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>ليلى أمين</td></tr>\\n  <tr><td>applicant_position</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>مفوض (Authorizer)</td></tr>\\n  <tr><td>applicant_phone</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000195</td></tr>\\n  <tr><td>applicant_email</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>layla@f.example</td></tr>\\n  <tr><td>responsiples[0][ar][name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>فادي حسن</td></tr>\\n  <tr><td>responsiples[0][ar][job]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>منسق الجودة</td></tr>\\n  <tr><td>responsiples[0][phone]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000295</td></tr>\\n  <tr><td>responsiples[0][phone2]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0100000395</td></tr>\\n  <tr><td>responsiples[0][email]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>fadi@f.example</td></tr>\\n  <tr><td>branches[0][ar][name]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>فرع الإسكندرية</td></tr>\\n  <tr><td>branches[0][certifications][0][number]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>0019507</td></tr>\\n  <tr><td>branches[0][certifications][0][expire_date]</td><td class=\\\"tag-done\\\">✅ مكتمل</td><td>2027-11-30</td></tr>\\n  <tr><td>company_logo</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف شعار</td></tr>\\n  <tr><td>applicant_position_approve_img</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا توجد صورة تفويض</td></tr>\\n  <tr><td>applicant_national_id_f_img</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد إثبات هوية</td></tr>\\n  <tr><td>branches[0][legal_entity_img]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف الكيان القانوني</td></tr>\\n  <tr><td>branches[0][certifications][0][img]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف PDF للشهادة</td></tr>\\n  <tr><td>branches[0][certifications][0][accr_areas_file]</td><td class=\\\"tag-miss\\\">❌ محجوب</td><td>لا يوجد ملف PDF لمجالات الاعتماد</td></tr>\\n</table>\\n\\n<footer>\\n  مسودة خيالية تدريبية — لا قيمة قانونية — لم تُرسل إلى أي جهة حكومية.<br>\\n  المصدر: EG-INSPECTION-COMPANY (goeic.gov.eg) · facts.json (fictional) · توليد: Sarj\\n</footer>\\n</body>\\n</html>\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "browser_forms": [
              {
                "form_ref": "4",
                "html_name": "draft.html",
                "fields_name": "fields.json"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_CUUTSnPYr4mrlre8knQnGx",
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
          "toolUseId": "tooluse_CUUTSnPYr4mrlre8knQnGx",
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
  "status": "infrastructure_error",
  "session_number": 1,
  "error": {
    "category": "timeout_or_connection_error",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 180.15673221199904
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 15,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 321661,
      "output_tokens": 9613,
      "total_tokens": 331274
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 247211,
      "cache_write_input_tokens": 74437,
      "output_tokens": 9613
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

No workspace files were created in this episode.
