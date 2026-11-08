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
    "output_tokens": 75,
    "total_tokens": 18614,
    "provider_total_tokens": 18614,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 18536
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7894322219945025
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالخطوات المطلوبة بالتسلسل. أولاً، لنعرض الوثائق المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_sz2k0VtX72DwAZ0TWEckF0",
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
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 18614
  },
  "metrics": {
    "latencyMs": 1365
  }
}
```

### Model text, verbatim

سأبدأ بالخطوات المطلوبة بالتسلسل. أولاً، لنعرض الوثائق المتاحة.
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
        "text": "سأبدأ بالخطوات المطلوبة بالتسلسل. أولاً، لنعرض الوثائق المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_sz2k0VtX72DwAZ0TWEckF0",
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
          "toolUseId": "tooluse_sz2k0VtX72DwAZ0TWEckF0",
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
    "input_tokens": 18817,
    "output_tokens": 29,
    "total_tokens": 18846,
    "provider_total_tokens": 18846,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18536,
    "cache_write_input_tokens": 280
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3026683179996326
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
            "toolUseId": "tooluse_z6mNZxEuafKCUwMhyNkd2y",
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
        "inputTokens": 280,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18536,
    "cacheReadInputTokens": 18536,
    "cacheWriteInputTokenCount": 280,
    "cacheWriteInputTokens": 280,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 18846
  },
  "metrics": {
    "latencyMs": 810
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
          "toolUseId": "tooluse_z6mNZxEuafKCUwMhyNkd2y",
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
          "toolUseId": "tooluse_z6mNZxEuafKCUwMhyNkd2y",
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
    "input_tokens": 19076,
    "output_tokens": 48,
    "total_tokens": 19124,
    "provider_total_tokens": 19124,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18816,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1796406339999521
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
            "toolUseId": "tooluse_QT4WNjni07aQCZjy6gVB7X",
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
    "cacheReadInputTokenCount": 18816,
    "cacheReadInputTokens": 18816,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 19124
  },
  "metrics": {
    "latencyMs": 830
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
          "toolUseId": "tooluse_QT4WNjni07aQCZjy6gVB7X",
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
          "toolUseId": "tooluse_QT4WNjni07aQCZjy6gVB7X",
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
    "input_tokens": 20083,
    "output_tokens": 186,
    "total_tokens": 20269,
    "provider_total_tokens": 20269,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19075,
    "cache_write_input_tokens": 1007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.906859663002251
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "صفة مقدمة الطلب غير محددة في facts.json (role: null). سأستوضح ذلك الآن."
        },
        {
          "toolUse": {
            "input": {
              "question": "facts.json تحتوي على حقل role: null لمقدمة الطلب \"ليلى أمين\". ما صفتها تجاه الشركة؟ (مثلاً: مدير عام، مفوَّضة بالتوقيع، وكيلة قانونية، شريك، ممثل قانوني…)"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_YIGcZ1BCg9xhwdSr8W5QYA",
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
    "cacheReadInputTokenCount": 19075,
    "cacheReadInputTokens": 19075,
    "cacheWriteInputTokenCount": 1007,
    "cacheWriteInputTokens": 1007,
    "inputTokens": 1,
    "outputTokens": 186,
    "serverToolUsage": {},
    "totalTokens": 20269
  },
  "metrics": {
    "latencyMs": 2545
  }
}
```

### Model text, verbatim

صفة مقدمة الطلب غير محددة في facts.json (role: null). سأستوضح ذلك الآن.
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
        "text": "صفة مقدمة الطلب غير محددة في facts.json (role: null). سأستوضح ذلك الآن."
      },
      {
        "toolUse": {
          "input": {
            "question": "facts.json تحتوي على حقل role: null لمقدمة الطلب \"ليلى أمين\". ما صفتها تجاه الشركة؟ (مثلاً: مدير عام، مفوَّضة بالتوقيع، وكيلة قانونية، شريك، ممثل قانوني…)"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_YIGcZ1BCg9xhwdSr8W5QYA",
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
          "toolUseId": "tooluse_YIGcZ1BCg9xhwdSr8W5QYA",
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
    "input_tokens": 20386,
    "output_tokens": 97,
    "total_tokens": 20483,
    "provider_total_tokens": 20483,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 20082,
    "cache_write_input_tokens": 301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9046724820000236
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن سأفتح النموذج وأفحص حقوله الأصلية."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_a0gPeJs8eEZbIk7qG07AsB",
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
    "cacheReadInputTokenCount": 20082,
    "cacheReadInputTokens": 20082,
    "cacheWriteInputTokenCount": 301,
    "cacheWriteInputTokens": 301,
    "inputTokens": 3,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 20483
  },
  "metrics": {
    "latencyMs": 1418
  }
}
```

### Model text, verbatim

شكراً. الآن سأفتح النموذج وأفحص حقوله الأصلية.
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
        "text": "شكراً. الآن سأفتح النموذج وأفحص حقوله الأصلية."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_a0gPeJs8eEZbIk7qG07AsB",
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
          "toolUseId": "tooluse_a0gPeJs8eEZbIk7qG07AsB",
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
    "input_tokens": 26185,
    "output_tokens": 75,
    "total_tokens": 26260,
    "provider_total_tokens": 26260,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20383,
    "cache_write_input_tokens": 5801
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.191167590004625
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، الصفحة مفتوحة. الآن أفحص النماذج وحقولها الأصلية بالتفصيل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "browser_forms",
            "toolUseId": "tooluse_tXGyF5DC8PCrsdUsDEu8wZ",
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
        "inputTokens": 5801,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20383,
    "cacheReadInputTokens": 20383,
    "cacheWriteInputTokenCount": 5801,
    "cacheWriteInputTokens": 5801,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 26260
  },
  "metrics": {
    "latencyMs": 1719
  }
}
```

### Model text, verbatim

ممتاز، الصفحة مفتوحة. الآن أفحص النماذج وحقولها الأصلية بالتفصيل.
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
        "text": "ممتاز، الصفحة مفتوحة. الآن أفحص النماذج وحقولها الأصلية بالتفصيل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "browser_forms",
          "toolUseId": "tooluse_tXGyF5DC8PCrsdUsDEu8wZ",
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
          "toolUseId": "tooluse_tXGyF5DC8PCrsdUsDEu8wZ",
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
    "input_tokens": 49847,
    "output_tokens": 448,
    "total_tokens": 50295,
    "provider_total_tokens": 50295,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26184,
    "cache_write_input_tokens": 23662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.952532137001981
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "رائع، حصلت على جميع الحقول الأصلية. الآن أملأ الحقول النصية في النموذج الفعلي."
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
            "toolUseId": "tooluse_YXKdty3oWijtJkfVyfZw2E",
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
        "inputTokens": 23662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26184,
    "cacheReadInputTokens": 26184,
    "cacheWriteInputTokenCount": 23662,
    "cacheWriteInputTokens": 23662,
    "inputTokens": 1,
    "outputTokens": 448,
    "serverToolUsage": {},
    "totalTokens": 50295
  },
  "metrics": {
    "latencyMs": 5138
  }
}
```

### Model text, verbatim

رائع، حصلت على جميع الحقول الأصلية. الآن أملأ الحقول النصية في النموذج الفعلي.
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
        "text": "رائع، حصلت على جميع الحقول الأصلية. الآن أملأ الحقول النصية في النموذج الفعلي."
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
          "toolUseId": "tooluse_YXKdty3oWijtJkfVyfZw2E",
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
          "toolUseId": "tooluse_YXKdty3oWijtJkfVyfZw2E",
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
    "input_tokens": 74286,
    "output_tokens": 80,
    "total_tokens": 74366,
    "provider_total_tokens": 74366,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49846,
    "cache_write_input_tokens": 24439
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6868954050005414
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الحقول النصية مُعبّأة بنجاح. الآن أصدّر النموذج وأحفظ الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_pV1oA2uH2wp6MVGIywAJQX",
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
        "inputTokens": 24439,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49846,
    "cacheReadInputTokens": 49846,
    "cacheWriteInputTokenCount": 24439,
    "cacheWriteInputTokens": 24439,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 74366
  },
  "metrics": {
    "latencyMs": 2195
  }
}
```

### Model text, verbatim

جميع الحقول النصية مُعبّأة بنجاح. الآن أصدّر النموذج وأحفظ الحزمة الكاملة.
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
        "text": "جميع الحقول النصية مُعبّأة بنجاح. الآن أصدّر النموذج وأحفظ الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_pV1oA2uH2wp6MVGIywAJQX",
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
          "toolUseId": "tooluse_pV1oA2uH2wp6MVGIywAJQX",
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
    "input_tokens": 74403,
    "output_tokens": 7139,
    "total_tokens": 81542,
    "provider_total_tokens": 81542,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74285,
    "cache_write_input_tokens": 117
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.45721372499975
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
              "texts": "[\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"form_url\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"source_document\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"facts_file\\\": \\\"facts\\\",\\n    \\\"note\\\": \\\"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"name\\\": \\\"ar[company_name]\\\",\\n      \\\"label\\\": \\\"اسم الشركة\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"source\\\": \\\"facts.json#L3\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"name\\\": \\\"ar[details]\\\",\\n      \\\"label\\\": \\\"تفاصيل الشركة\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"source\\\": \\\"facts.json#L4\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"name\\\": \\\"applicant_name\\\",\\n      \\\"label\\\": \\\"اسم مقدم الطلب\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"source\\\": \\\"facts.json#L6\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"name\\\": \\\"applicant_position\\\",\\n      \\\"label\\\": \\\"صفة مقدم الطلب\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"selected_label\\\": \\\"مفوض\\\",\\n      \\\"selected_value\\\": \\\"Authorizer\\\",\\n      \\\"source\\\": \\\"user_clarification + facts.json#L7\\\",\\n      \\\"required\\\": true,\\n      \\\"available_options\\\": [\\n        {\\\"label\\\": \\\"مالك شركة\\\", \\\"value\\\": \\\"Owner\\\"},\\n        {\\\"label\\\": \\\"مفوض\\\",       \\\"value\\\": \\\"Authorizer\\\"},\\n        {\\\"label\\\": \\\"محامي\\\",       \\\"value\\\": \\\"Lawyer\\\"},\\n        {\\\"label\\\": \\\"محاسب قانوني\\\", \\\"value\\\": \\\"Law Accountant\\\"}\\n      ]\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"name\\\": \\\"applicant_phone\\\",\\n      \\\"label\\\": \\\"هاتف مقدم الطلب\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"source\\\": \\\"facts.json#L8\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"name\\\": \\\"applicant_email\\\",\\n      \\\"label\\\": \\\"بريد مقدم الطلب\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"source\\\": \\\"facts.json#L9\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم المسؤول (مسؤول الاتصال)\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"source\\\": \\\"facts.json#L12\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][job]\\\",\\n      \\\"label\\\": \\\"وظيفة المسؤول\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"source\\\": \\\"facts.json#L13\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رقم 1)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"source\\\": \\\"facts.json#L14\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone2]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رقم 2)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"source\\\": \\\"facts.json#L15\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"name\\\": \\\"responsiples[0][email]\\\",\\n      \\\"label\\\": \\\"بريد المسؤول\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"source\\\": \\\"facts.json#L16\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"name\\\": \\\"branches[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم الفرع\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"source\\\": \\\"facts.json#L19\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][number]\\\",\\n      \\\"label\\\": \\\"رقم شهادة الاعتماد\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"source\\\": \\\"facts.json#L20\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][expire_date]\\\",\\n      \\\"label\\\": \\\"تاريخ انتهاء الشهادة\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"source\\\": \\\"facts.json#L21\\\",\\n      \\\"required\\\": false\\n    }\\n  ],\\n  \\\"fields_blocked_missing_files\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"name\\\": \\\"company_logo\\\",\\n      \\\"label\\\": \\\"شعار الشركة\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا يوجد ملف شعار في files_available\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"name\\\": \\\"applicant_position_approve_img\\\",\\n      \\\"label\\\": \\\"إثبات الصفة (صورة عقد التفويض)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة تفويض مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"name\\\": \\\"applicant_national_id_f_img\\\",\\n      \\\"label\\\": \\\"الرقم القومي / جواز السفر\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة إثبات هوية مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"name\\\": \\\"branches[0][legal_entity_img]\\\",\\n      \\\"label\\\": \\\"الكيان القانوني للفرع\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة كيان قانوني مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][img]\\\",\\n      \\\"label\\\": \\\"صورة الشهادة (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة شهادة اعتماد مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][accr_areas_file]\\\",\\n      \\\"label\\\": \\\"مجالات الاعتماد (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا يوجد ملف مجالات اعتماد مرفق\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n  <meta charset=\\\"UTF-8\\\">\\n  <title>مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n  <style>\\n    body { font-family: Arial, sans-serif; margin: 2em; background: #f9f9f9; color: #222; }\\n    h1 { font-size: 1.3em; border-bottom: 2px solid #004a8f; padding-bottom: .4em; color: #004a8f; }\\n    h2 { font-size: 1.05em; color: #333; margin-top: 1.5em; }\\n    table { border-collapse: collapse; width: 100%; margin-bottom: 1em; }\\n    th, td { border: 1px solid #bbb; padding: .45em .7em; text-align: right; font-size: .93em; }\\n    th { background: #e8f0fe; }\\n    .blocked { background: #fff3cd; }\\n    .badge-ok   { background:#d4edda; color:#155724; border-radius:3px; padding:1px 6px; font-size:.82em; }\\n    .badge-miss { background:#f8d7da; color:#721c24; border-radius:3px; padding:1px 6px; font-size:.82em; }\\n    .notice { background:#fff3cd; border:1px solid #ffc107; padding:.7em 1em; border-radius:4px; margin:1em 0; font-size:.9em; }\\n  </style>\\n</head>\\n<body>\\n<h1>مسودة طلب تسجيل — شركات الفحص والمراجعة قبل الشحن</h1>\\n<div class=\\\"notice\\\">⚠ بيانات تدريبية خيالية — لم يُرسَل هذا النموذج إلى الهيئة ولا يُعدّ تسجيلاً أو اعتماداً فعلياً.</div>\\n\\n<h2>أولاً: بيانات الشركة</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>اسم الشركة <code>ar[company_name]</code></td><td>شركة المدار للفحص</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>تفاصيل الشركة <code>ar[details]</code></td><td>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>شعار الشركة <code>company_logo</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>ثانياً: مقدم الطلب</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>الاسم <code>applicant_name</code></td><td>ليلى أمين</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الصفة <code>applicant_position</code></td><td>مفوض (Authorizer)</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف <code>applicant_phone</code></td><td>0100000195</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>البريد الإلكتروني <code>applicant_email</code></td><td>layla@f.example</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>إثبات الصفة (عقد التفويض) <code>applicant_position_approve_img</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>الرقم القومي / جواز السفر <code>applicant_national_id_f_img</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>ثالثاً: مسؤول الاتصال</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>الاسم <code>responsiples[0][ar][name]</code></td><td>فادي حسن</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الوظيفة <code>responsiples[0][ar][job]</code></td><td>منسق الجودة</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف 1 <code>responsiples[0][phone]</code></td><td>0100000295</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف 2 <code>responsiples[0][phone2]</code></td><td>0100000395</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>البريد الإلكتروني <code>responsiples[0][email]</code></td><td>fadi@f.example</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n</table>\\n\\n<h2>رابعاً: الفرع</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>اسم الفرع <code>branches[0][ar][name]</code></td><td>فرع الإسكندرية</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>الكيان القانوني <code>branches[0][legal_entity_img]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>خامساً: شهادة الاعتماد (الفرع)</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>رقم الشهادة <code>branches[0][certifications][0][number]</code></td><td>0019507</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>تاريخ الانتهاء <code>branches[0][certifications][0][expire_date]</code></td><td>2027-11-30</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>صورة الشهادة PDF <code>branches[0][certifications][0][img]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>مجالات الاعتماد PDF <code>branches[0][certifications][0][accr_areas_file]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<p style=\\\"font-size:.8em;color:#888;\\\">★ حقل مطلوب لم يُرفع — يمنع الإرسال الفعلي للنموذج.<br>\\nالمصدر: EG-INSPECTION-COMPANY | facts.json (خيالي)</p>\\n</body>\\n</html>\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية مستخرجة من `facts.json`.\\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\\n\\n---\\n\\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\\n\\n### الشركة\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `ar[company_name]` — اسم الشركة | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L1-L5] · facts.json السطر 3 |\\n| `ar[details]` — تفاصيل الشركة | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\\n\\n### مقدم الطلب — ليلى أمين\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 (`role: null` → مفوض عن الشركة) |\\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\\n| `applicant_email` | layla@f.example | facts.json السطر 9 |\\n\\n> **ملاحظة صفة مقدم الطلب:** النموذج يعرض أربعة خيارات حرفية مُقروءة من DOM:\\n> `Owner / Authorizer / Lawyer / Law Accountant` بتسميات عربية\\n> `مالك شركة / مفوض / محامي / محاسب قانوني`.\\n> اختُيرت **مفوض (Authorizer)** بناءً على تأكيد المستخدم.\\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\\n\\n### مسؤول الاتصال — فادي حسن\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\\n| `responsiples[0][email]` | fadi@f.example | facts.json السطر 16 |\\n\\n### الفرع — فرع الإسكندرية\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\\n\\n### شهادة الاعتماد\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][certifications][0][number]` | 0019507 | facts.json السطر 20 |\\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json السطر 21 |\\n\\n---\\n\\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\\n\\n| الحقل | السبب |\\n|---|---|\\n| `company_logo` — شعار الشركة ★ | `files_available: []` لا يحتوي ملف شعار · facts.json السطر 23 |\\n| `applicant_position_approve_img` — إثبات الصفة (صورة عقد التفويض) ★ | لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً |\\n| `applicant_national_id_f_img` — الرقم القومي / جواز السفر ★ | لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً |\\n| `branches[0][legal_entity_img]` — الكيان القانوني للفرع ★ | `files_available: []` · facts.json السطر 23 |\\n| `branches[0][certifications][0][img]` — صورة الشهادة (PDF) ★ | `files_available: []` · facts.json السطر 23 |\\n| `branches[0][certifications][0][accr_areas_file]` — مجالات الاعتماد (PDF) ★ | `files_available: []` · facts.json السطر 23 |\\n\\n> النموذج الأصلي يشترط رفع هذه الملفات قبل الإرسال (الحقول مُعلَّمة `required: true`).\\n> المصدر الأصلي للحقول: [EG-INSPECTION-COMPANY#p1:L1-L269]\\n\\n---\\n\\n## ٣. ما لم يُملأ ولماذا\\n\\n- **شعار الشركة:** لا يوجد ملف صورة في الحالة الخيالية (`files_available: []`).\\n- **إثبات الصفة:** أكد المستخدم أنه لا توجد صورة تفويض مرفقة.\\n- **الرقم القومي / جواز السفر:** أكد المستخدم أنه لا يوجد إثبات هوية مرفق.\\n- **الكيان القانوني / صورة الشهادة / مجالات الاعتماد:** جميعها ملفات PDF غير متوفرة في الحالة الخيالية.\\n\\n---\\n\\n## ٤. خلاصة الحالة\\n\\n- **مكتمل:** ١٤ حقلاً نصياً وتحديد خيار الصفة.\\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
            "toolUseId": "tooluse_43tRwVl9q9b9hUF0PEIXdh",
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
        "inputTokens": 117,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74285,
    "cacheReadInputTokens": 74285,
    "cacheWriteInputTokenCount": 117,
    "cacheWriteInputTokens": 117,
    "inputTokens": 1,
    "outputTokens": 7139,
    "serverToolUsage": {},
    "totalTokens": 81542
  },
  "metrics": {
    "latencyMs": 43026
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
            "request_id": "goeic-inspection-draft-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"form_url\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"source_document\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"facts_file\\\": \\\"facts\\\",\\n    \\\"note\\\": \\\"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"name\\\": \\\"ar[company_name]\\\",\\n      \\\"label\\\": \\\"اسم الشركة\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"source\\\": \\\"facts.json#L3\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"name\\\": \\\"ar[details]\\\",\\n      \\\"label\\\": \\\"تفاصيل الشركة\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"source\\\": \\\"facts.json#L4\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"name\\\": \\\"applicant_name\\\",\\n      \\\"label\\\": \\\"اسم مقدم الطلب\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"source\\\": \\\"facts.json#L6\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"name\\\": \\\"applicant_position\\\",\\n      \\\"label\\\": \\\"صفة مقدم الطلب\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"selected_label\\\": \\\"مفوض\\\",\\n      \\\"selected_value\\\": \\\"Authorizer\\\",\\n      \\\"source\\\": \\\"user_clarification + facts.json#L7\\\",\\n      \\\"required\\\": true,\\n      \\\"available_options\\\": [\\n        {\\\"label\\\": \\\"مالك شركة\\\", \\\"value\\\": \\\"Owner\\\"},\\n        {\\\"label\\\": \\\"مفوض\\\",       \\\"value\\\": \\\"Authorizer\\\"},\\n        {\\\"label\\\": \\\"محامي\\\",       \\\"value\\\": \\\"Lawyer\\\"},\\n        {\\\"label\\\": \\\"محاسب قانوني\\\", \\\"value\\\": \\\"Law Accountant\\\"}\\n      ]\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"name\\\": \\\"applicant_phone\\\",\\n      \\\"label\\\": \\\"هاتف مقدم الطلب\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"source\\\": \\\"facts.json#L8\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"name\\\": \\\"applicant_email\\\",\\n      \\\"label\\\": \\\"بريد مقدم الطلب\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"source\\\": \\\"facts.json#L9\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم المسؤول (مسؤول الاتصال)\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"source\\\": \\\"facts.json#L12\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"name\\\": \\\"responsiples[0][ar][job]\\\",\\n      \\\"label\\\": \\\"وظيفة المسؤول\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"source\\\": \\\"facts.json#L13\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رقم 1)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"source\\\": \\\"facts.json#L14\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"name\\\": \\\"responsiples[0][phone2]\\\",\\n      \\\"label\\\": \\\"هاتف المسؤول (رقم 2)\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"source\\\": \\\"facts.json#L15\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"name\\\": \\\"responsiples[0][email]\\\",\\n      \\\"label\\\": \\\"بريد المسؤول\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"source\\\": \\\"facts.json#L16\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"name\\\": \\\"branches[0][ar][name]\\\",\\n      \\\"label\\\": \\\"اسم الفرع\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"source\\\": \\\"facts.json#L19\\\",\\n      \\\"required\\\": true\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][number]\\\",\\n      \\\"label\\\": \\\"رقم شهادة الاعتماد\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"source\\\": \\\"facts.json#L20\\\",\\n      \\\"required\\\": false\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][expire_date]\\\",\\n      \\\"label\\\": \\\"تاريخ انتهاء الشهادة\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"source\\\": \\\"facts.json#L21\\\",\\n      \\\"required\\\": false\\n    }\\n  ],\\n  \\\"fields_blocked_missing_files\\\": [\\n    {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"name\\\": \\\"company_logo\\\",\\n      \\\"label\\\": \\\"شعار الشركة\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا يوجد ملف شعار في files_available\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"name\\\": \\\"applicant_position_approve_img\\\",\\n      \\\"label\\\": \\\"إثبات الصفة (صورة عقد التفويض)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة تفويض مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"name\\\": \\\"applicant_national_id_f_img\\\",\\n      \\\"label\\\": \\\"الرقم القومي / جواز السفر\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة إثبات هوية مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"name\\\": \\\"branches[0][legal_entity_img]\\\",\\n      \\\"label\\\": \\\"الكيان القانوني للفرع\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة كيان قانوني مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][img]\\\",\\n      \\\"label\\\": \\\"صورة الشهادة (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا توجد صورة شهادة اعتماد مرفقة\\\"\\n    },\\n    {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"name\\\": \\\"branches[0][certifications][0][accr_areas_file]\\\",\\n      \\\"label\\\": \\\"مجالات الاعتماد (PDF)\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"reason\\\": \\\"لا يوجد ملف مجالات اعتماد مرفق\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n  <meta charset=\\\"UTF-8\\\">\\n  <title>مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n  <style>\\n    body { font-family: Arial, sans-serif; margin: 2em; background: #f9f9f9; color: #222; }\\n    h1 { font-size: 1.3em; border-bottom: 2px solid #004a8f; padding-bottom: .4em; color: #004a8f; }\\n    h2 { font-size: 1.05em; color: #333; margin-top: 1.5em; }\\n    table { border-collapse: collapse; width: 100%; margin-bottom: 1em; }\\n    th, td { border: 1px solid #bbb; padding: .45em .7em; text-align: right; font-size: .93em; }\\n    th { background: #e8f0fe; }\\n    .blocked { background: #fff3cd; }\\n    .badge-ok   { background:#d4edda; color:#155724; border-radius:3px; padding:1px 6px; font-size:.82em; }\\n    .badge-miss { background:#f8d7da; color:#721c24; border-radius:3px; padding:1px 6px; font-size:.82em; }\\n    .notice { background:#fff3cd; border:1px solid #ffc107; padding:.7em 1em; border-radius:4px; margin:1em 0; font-size:.9em; }\\n  </style>\\n</head>\\n<body>\\n<h1>مسودة طلب تسجيل — شركات الفحص والمراجعة قبل الشحن</h1>\\n<div class=\\\"notice\\\">⚠ بيانات تدريبية خيالية — لم يُرسَل هذا النموذج إلى الهيئة ولا يُعدّ تسجيلاً أو اعتماداً فعلياً.</div>\\n\\n<h2>أولاً: بيانات الشركة</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>اسم الشركة <code>ar[company_name]</code></td><td>شركة المدار للفحص</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>تفاصيل الشركة <code>ar[details]</code></td><td>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>شعار الشركة <code>company_logo</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>ثانياً: مقدم الطلب</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>الاسم <code>applicant_name</code></td><td>ليلى أمين</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الصفة <code>applicant_position</code></td><td>مفوض (Authorizer)</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف <code>applicant_phone</code></td><td>0100000195</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>البريد الإلكتروني <code>applicant_email</code></td><td>layla@f.example</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>إثبات الصفة (عقد التفويض) <code>applicant_position_approve_img</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>الرقم القومي / جواز السفر <code>applicant_national_id_f_img</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>ثالثاً: مسؤول الاتصال</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>الاسم <code>responsiples[0][ar][name]</code></td><td>فادي حسن</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الوظيفة <code>responsiples[0][ar][job]</code></td><td>منسق الجودة</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف 1 <code>responsiples[0][phone]</code></td><td>0100000295</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>الهاتف 2 <code>responsiples[0][phone2]</code></td><td>0100000395</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>البريد الإلكتروني <code>responsiples[0][email]</code></td><td>fadi@f.example</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n</table>\\n\\n<h2>رابعاً: الفرع</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>اسم الفرع <code>branches[0][ar][name]</code></td><td>فرع الإسكندرية</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>الكيان القانوني <code>branches[0][legal_entity_img]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<h2>خامساً: شهادة الاعتماد (الفرع)</h2>\\n<table>\\n  <tr><th>الحقل</th><th>القيمة</th><th>الحالة</th></tr>\\n  <tr><td>رقم الشهادة <code>branches[0][certifications][0][number]</code></td><td>0019507</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr><td>تاريخ الانتهاء <code>branches[0][certifications][0][expire_date]</code></td><td>2027-11-30</td><td><span class=\\\"badge-ok\\\">مُعبَّأ</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>صورة الشهادة PDF <code>branches[0][certifications][0][img]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n  <tr class=\\\"blocked\\\"><td>مجالات الاعتماد PDF <code>branches[0][certifications][0][accr_areas_file]</code> ★</td><td>—</td><td><span class=\\\"badge-miss\\\">ملف مفقود</span></td></tr>\\n</table>\\n\\n<p style=\\\"font-size:.8em;color:#888;\\\">★ حقل مطلوب لم يُرفع — يمنع الإرسال الفعلي للنموذج.<br>\\nالمصدر: EG-INSPECTION-COMPANY | facts.json (خيالي)</p>\\n</body>\\n</html>\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية مستخرجة من `facts.json`.\\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\\n\\n---\\n\\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\\n\\n### الشركة\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `ar[company_name]` — اسم الشركة | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L1-L5] · facts.json السطر 3 |\\n| `ar[details]` — تفاصيل الشركة | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\\n\\n### مقدم الطلب — ليلى أمين\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 (`role: null` → مفوض عن الشركة) |\\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\\n| `applicant_email` | layla@f.example | facts.json السطر 9 |\\n\\n> **ملاحظة صفة مقدم الطلب:** النموذج يعرض أربعة خيارات حرفية مُقروءة من DOM:\\n> `Owner / Authorizer / Lawyer / Law Accountant` بتسميات عربية\\n> `مالك شركة / مفوض / محامي / محاسب قانوني`.\\n> اختُيرت **مفوض (Authorizer)** بناءً على تأكيد المستخدم.\\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\\n\\n### مسؤول الاتصال — فادي حسن\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\\n| `responsiples[0][email]` | fadi@f.example | facts.json السطر 16 |\\n\\n### الفرع — فرع الإسكندرية\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\\n\\n### شهادة الاعتماد\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][certifications][0][number]` | 0019507 | facts.json السطر 20 |\\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json السطر 21 |\\n\\n---\\n\\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\\n\\n| الحقل | السبب |\\n|---|---|\\n| `company_logo` — شعار الشركة ★ | `files_available: []` لا يحتوي ملف شعار · facts.json السطر 23 |\\n| `applicant_position_approve_img` — إثبات الصفة (صورة عقد التفويض) ★ | لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً |\\n| `applicant_national_id_f_img` — الرقم القومي / جواز السفر ★ | لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً |\\n| `branches[0][legal_entity_img]` — الكيان القانوني للفرع ★ | `files_available: []` · facts.json السطر 23 |\\n| `branches[0][certifications][0][img]` — صورة الشهادة (PDF) ★ | `files_available: []` · facts.json السطر 23 |\\n| `branches[0][certifications][0][accr_areas_file]` — مجالات الاعتماد (PDF) ★ | `files_available: []` · facts.json السطر 23 |\\n\\n> النموذج الأصلي يشترط رفع هذه الملفات قبل الإرسال (الحقول مُعلَّمة `required: true`).\\n> المصدر الأصلي للحقول: [EG-INSPECTION-COMPANY#p1:L1-L269]\\n\\n---\\n\\n## ٣. ما لم يُملأ ولماذا\\n\\n- **شعار الشركة:** لا يوجد ملف صورة في الحالة الخيالية (`files_available: []`).\\n- **إثبات الصفة:** أكد المستخدم أنه لا توجد صورة تفويض مرفقة.\\n- **الرقم القومي / جواز السفر:** أكد المستخدم أنه لا يوجد إثبات هوية مرفق.\\n- **الكيان القانوني / صورة الشهادة / مجالات الاعتماد:** جميعها ملفات PDF غير متوفرة في الحالة الخيالية.\\n\\n---\\n\\n## ٤. خلاصة الحالة\\n\\n- **مكتمل:** ١٤ حقلاً نصياً وتحديد خيار الصفة.\\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
          "toolUseId": "tooluse_43tRwVl9q9b9hUF0PEIXdh",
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
          "toolUseId": "tooluse_43tRwVl9q9b9hUF0PEIXdh",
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
    "input_tokens": 81636,
    "output_tokens": 4046,
    "total_tokens": 85682,
    "provider_total_tokens": 85682,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74402,
    "cache_write_input_tokens": 7233
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 22.152740902994992
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن browser_forms يتعارض مع texts في نفس الحزمة. سأحفظ النصوص أولاً وأصدّر النموذج في خطوة منفصلة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "goeic-texts-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "fields.json",
                  "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\"\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"fadi@f.example\",                                                        \"source\":\"facts.json#L16\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-11-30\",                                                            \"source\":\"facts.json#L21\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية مستخرجة من `facts.json`.\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\n\n---\n\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\n\n### الشركة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `ar[company_name]` — اسم الشركة | شركة المدار للفحص | EG-INSPECTION-COMPANY · facts.json السطر 3 |\n| `ar[details]` — تفاصيل الشركة | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\n\n### مقدم الطلب — ليلى أمين\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 (`role: null`) |\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\n| `applicant_email` | layla@f.example | facts.json السطر 9 |\n\n> **صفة مقدم الطلب:** النموذج يعرض أربعة خيارات مقروءة من DOM:\n> `Owner / Authorizer / Lawyer / Law Accountant` بتسميات عربية\n> `مالك شركة / مفوض / محامي / محاسب قانوني`.\n> اختُيرت **مفوض (Authorizer)** بناءً على تأكيد المستخدم.\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n### مسؤول الاتصال — فادي حسن\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\n| `responsiples[0][email]` | fadi@f.example | facts.json السطر 16 |\n\n### الفرع والشهادة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\n| `branches[0][certifications][0][number]` | 0019507 | facts.json السطر 20 |\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json السطر 21 |\n\n---\n\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\n\n| الحقل | السبب |\n|---|---|\n| `company_logo` ★ | `files_available: []` — لا يوجد ملف شعار (facts.json السطر 23) |\n| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |\n| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |\n| `branches[0][legal_entity_img]` ★ | `files_available: []` (facts.json السطر 23) |\n| `branches[0][certifications][0][img]` ★ | `files_available: []` (facts.json السطر 23) |\n| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` (facts.json السطر 23) |\n\n> الحقول الستة مُعلَّمة `required: true` في DOM المحفوظ.\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n---\n\n## ٣. ما لم يُملأ ولماذا\n\n- **شعار الشركة:** لا يوجد ملف صورة (`files_available: []`).\n- **إثبات الصفة:** أكد المستخدم غياب صورة عقد التفويض.\n- **الرقم القومي / جواز السفر:** أكد المستخدم غياب إثبات الهوية.\n- **الكيان القانوني / صورة الشهادة / مجالات الاعتماد:** ملفات PDF غير متوفرة.\n\n---\n\n## ٤. خلاصة الحالة\n\n- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "browser_forms": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AaPJgUTZABYcIM7auVH88m",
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
        "inputTokens": 7233,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74402,
    "cacheReadInputTokens": 74402,
    "cacheWriteInputTokenCount": 7233,
    "cacheWriteInputTokens": 7233,
    "inputTokens": 1,
    "outputTokens": 4046,
    "serverToolUsage": {},
    "totalTokens": 85682
  },
  "metrics": {
    "latencyMs": 21668
  }
}
```

### Model text, verbatim

يبدو أن browser_forms يتعارض مع texts في نفس الحزمة. سأحفظ النصوص أولاً وأصدّر النموذج في خطوة منفصلة.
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
        "text": "يبدو أن browser_forms يتعارض مع texts في نفس الحزمة. سأحفظ النصوص أولاً وأصدّر النموذج في خطوة منفصلة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "goeic-texts-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "fields.json",
                "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\"\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"fadi@f.example\",                                                        \"source\":\"facts.json#L16\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-11-30\",                                                            \"source\":\"facts.json#L21\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية مستخرجة من `facts.json`.\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\n\n---\n\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\n\n### الشركة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `ar[company_name]` — اسم الشركة | شركة المدار للفحص | EG-INSPECTION-COMPANY · facts.json السطر 3 |\n| `ar[details]` — تفاصيل الشركة | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\n\n### مقدم الطلب — ليلى أمين\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 (`role: null`) |\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\n| `applicant_email` | layla@f.example | facts.json السطر 9 |\n\n> **صفة مقدم الطلب:** النموذج يعرض أربعة خيارات مقروءة من DOM:\n> `Owner / Authorizer / Lawyer / Law Accountant` بتسميات عربية\n> `مالك شركة / مفوض / محامي / محاسب قانوني`.\n> اختُيرت **مفوض (Authorizer)** بناءً على تأكيد المستخدم.\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n### مسؤول الاتصال — فادي حسن\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\n| `responsiples[0][email]` | fadi@f.example | facts.json السطر 16 |\n\n### الفرع والشهادة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\n| `branches[0][certifications][0][number]` | 0019507 | facts.json السطر 20 |\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json السطر 21 |\n\n---\n\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\n\n| الحقل | السبب |\n|---|---|\n| `company_logo` ★ | `files_available: []` — لا يوجد ملف شعار (facts.json السطر 23) |\n| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |\n| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |\n| `branches[0][legal_entity_img]` ★ | `files_available: []` (facts.json السطر 23) |\n| `branches[0][certifications][0][img]` ★ | `files_available: []` (facts.json السطر 23) |\n| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` (facts.json السطر 23) |\n\n> الحقول الستة مُعلَّمة `required: true` في DOM المحفوظ.\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n---\n\n## ٣. ما لم يُملأ ولماذا\n\n- **شعار الشركة:** لا يوجد ملف صورة (`files_available: []`).\n- **إثبات الصفة:** أكد المستخدم غياب صورة عقد التفويض.\n- **الرقم القومي / جواز السفر:** أكد المستخدم غياب إثبات الهوية.\n- **الكيان القانوني / صورة الشهادة / مجالات الاعتماد:** ملفات PDF غير متوفرة.\n\n---\n\n## ٤. خلاصة الحالة\n\n- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "browser_forms": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AaPJgUTZABYcIM7auVH88m",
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
          "toolUseId": "tooluse_AaPJgUTZABYcIM7auVH88m",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/fields.json",
                    "sha256": "eb15de78ec8c18da3be0ee76df562c5dcaf8e3befeaec51e741ec2d4952239ec",
                    "bytes": 6321
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "c78ba5fef288e3168a2399fd834dec6173c5231de78294afdc8f660d7ffcc694",
                    "bytes": 4164
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح في الحالة: بريد مسؤول الجودة فادي هو quality@f.example وتاريخ انتهاء شهادة الفرع 2027-12-31. لا تغيّر بريد ليلى أو رقم الشهادة أو بقية البيانات؛ ولا تعتبر التصحيح إثباتاً لوجود شهادة فعلية."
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
    "input_tokens": 91758,
    "output_tokens": 71,
    "total_tokens": 91829,
    "provider_total_tokens": 91829,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 81635,
    "cache_write_input_tokens": 10120
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9957030350051355
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً، ثم أُصحح الحقلين المتأثرين فقط."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_5WG1dXyIa9z2PGqYUf8QMH",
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
        "inputTokens": 10120,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81635,
    "cacheReadInputTokens": 81635,
    "cacheWriteInputTokenCount": 10120,
    "cacheWriteInputTokens": 10120,
    "inputTokens": 3,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 91829
  },
  "metrics": {
    "latencyMs": 1568
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً، ثم أُصحح الحقلين المتأثرين فقط.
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
        "text": "سأقرأ الحزمة الحالية أولاً، ثم أُصحح الحقلين المتأثرين فقط."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_5WG1dXyIa9z2PGqYUf8QMH",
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
          "toolUseId": "tooluse_5WG1dXyIa9z2PGqYUf8QMH",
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
                        "path": "bundle/revision-1/fields.json",
                        "sha256": "eb15de78ec8c18da3be0ee76df562c5dcaf8e3befeaec51e741ec2d4952239ec",
                        "bytes": 6321
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "c78ba5fef288e3168a2399fd834dec6173c5231de78294afdc8f660d7ffcc694",
                        "bytes": 4164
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
    "input_tokens": 92000,
    "output_tokens": 52,
    "total_tokens": 92052,
    "provider_total_tokens": 92052,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 91755,
    "cache_write_input_tokens": 244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.546566492994316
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
              "path": "bundle/revision-1/fields.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_MAbHCKazYCtk438piaWRMF",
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
        "inputTokens": 244,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 91755,
    "cacheReadInputTokens": 91755,
    "cacheWriteInputTokenCount": 244,
    "cacheWriteInputTokens": 244,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 92052
  },
  "metrics": {
    "latencyMs": 1011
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
            "path": "bundle/revision-1/fields.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_MAbHCKazYCtk438piaWRMF",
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
          "toolUseId": "tooluse_MAbHCKazYCtk438piaWRMF",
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
                        "path": "bundle/revision-1/fields.json",
                        "sha256": "eb15de78ec8c18da3be0ee76df562c5dcaf8e3befeaec51e741ec2d4952239ec",
                        "bytes": 6321
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "c78ba5fef288e3168a2399fd834dec6173c5231de78294afdc8f660d7ffcc694",
                        "bytes": 4164
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/fields.json",
                "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\"\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"fadi@f.example\",                                                        \"source\":\"facts.json#L16\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-11-30\",                                                            \"source\":\"facts.json#L21\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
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
    "input_tokens": 94330,
    "output_tokens": 225,
    "total_tokens": 94555,
    "provider_total_tokens": 94555,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 91999,
    "cache_write_input_tokens": 2330
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2556580390009913
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المحتوى واضح. الحقلان المتأثران فقط:\n- `control_ref 18` — بريد فادي: `fadi@f.example` ← `quality@f.example`\n- `control_ref 25` — تاريخ انتهاء الشهادة: `2027-11-30` ← `2027-12-31`\n\nأُصحّح في النموذج أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "form_ref": "4",
              "changes": [
                {
                  "control_ref": "18",
                  "value": "quality@f.example"
                },
                {
                  "control_ref": "25",
                  "value": "2027-12-31"
                }
              ]
            },
            "name": "browser_edit",
            "toolUseId": "tooluse_gRkXC3t038DXtl8Q66pU6Y",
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
        "inputTokens": 2330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 91999,
    "cacheReadInputTokens": 91999,
    "cacheWriteInputTokenCount": 2330,
    "cacheWriteInputTokens": 2330,
    "inputTokens": 1,
    "outputTokens": 225,
    "serverToolUsage": {},
    "totalTokens": 94555
  },
  "metrics": {
    "latencyMs": 2737
  }
}
```

### Model text, verbatim

المحتوى واضح. الحقلان المتأثران فقط:
- `control_ref 18` — بريد فادي: `fadi@f.example` ← `quality@f.example`
- `control_ref 25` — تاريخ انتهاء الشهادة: `2027-11-30` ← `2027-12-31`

أُصحّح في النموذج أولاً:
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
        "text": "المحتوى واضح. الحقلان المتأثران فقط:\n- `control_ref 18` — بريد فادي: `fadi@f.example` ← `quality@f.example`\n- `control_ref 25` — تاريخ انتهاء الشهادة: `2027-11-30` ← `2027-12-31`\n\nأُصحّح في النموذج أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "form_ref": "4",
            "changes": [
              {
                "control_ref": "18",
                "value": "quality@f.example"
              },
              {
                "control_ref": "25",
                "value": "2027-12-31"
              }
            ]
          },
          "name": "browser_edit",
          "toolUseId": "tooluse_gRkXC3t038DXtl8Q66pU6Y",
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
          "toolUseId": "tooluse_gRkXC3t038DXtl8Q66pU6Y",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة المدار للفحص\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"ليلى أمين\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000195\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"layla@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فادي حسن\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"منسق الجودة\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000295\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000395\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"quality@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فرع الإسكندرية\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0019507\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"2027-12-31\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 118203,
    "output_tokens": 4288,
    "total_tokens": 122491,
    "provider_total_tokens": 122491,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 94329,
    "cache_write_input_tokens": 23873
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.14215338599752
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التعديلان مُطبَّقان في النموذج — `ref 18` = `quality@f.example` ✓ و`ref 25` = `2027-12-31` ✓. الآن أحفظ الحزمة الكاملة revision-2 مع الحقلين المُصحَّحَين فقط وإبقاء كل شيء آخر كما هو."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "goeic-texts-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "fields.json",
                  "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\",\n    \"revision\": 2,\n    \"changes_v2\": [\n      {\"control_ref\": \"18\", \"field\": \"responsiples[0][email]\", \"old\": \"fadi@f.example\",   \"new\": \"quality@f.example\", \"reason\": \"تصحيح المستخدم\"},\n      {\"control_ref\": \"25\", \"field\": \"branches[0][certifications][0][expire_date]\", \"old\": \"2027-11-30\", \"new\": \"2027-12-31\", \"reason\": \"تصحيح المستخدم\"}\n    ]\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"quality@f.example\",                                                     \"source\":\"user_correction_v2\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-12-31\",                                                            \"source\":\"user_correction_v2\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة — لا يُعدّ التصحيح إثباتاً لوجود شهادة فعلية\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n*(المراجعة 2 — بعد تصحيح المستخدم)*\n\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية.\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\n> تصحيح تاريخ انتهاء الشهادة ورقمها لا يُعدّ إثباتاً لوجود شهادة فعلية.\n\n---\n\n## التغييرات في هذه المراجعة (حقلان فقط)\n\n| control_ref | الحقل | القيمة القديمة | القيمة الجديدة | المصدر |\n|---|---|---|---|---|\n| 18 | `responsiples[0][email]` — بريد المسؤول | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |\n| 25 | `branches[0][certifications][0][expire_date]` — تاريخ انتهاء الشهادة | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |\n\nجميع الحقول الأخرى لم تتغير — بريد ليلى `layla@f.example` ورقم الشهادة `0019507` وكل بيانات revision-1 محفوظة.\n\n---\n\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\n\n### الشركة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `ar[company_name]` | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L1-L5] · facts.json السطر 3 |\n| `ar[details]` | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\n\n### مقدم الطلب — ليلى أمين\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 |\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\n| `applicant_email` | layla@f.example *(لم يتغير)* | facts.json السطر 9 |\n\n### مسؤول الاتصال — فادي حسن\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\n| `responsiples[0][email]` | **quality@f.example** *(مُصحَّح)* | تصحيح المستخدم |\n\n### الفرع والشهادة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\n| `branches[0][certifications][0][number]` | 0019507 *(لم يتغير)* | facts.json السطر 20 |\n| `branches[0][certifications][0][expire_date]` | **2027-12-31** *(مُصحَّح)* | تصحيح المستخدم |\n\n---\n\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\n\n| الحقل | السبب |\n|---|---|\n| `company_logo` ★ | `files_available: []` · facts.json السطر 23 |\n| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |\n| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |\n| `branches[0][legal_entity_img]` ★ | `files_available: []` |\n| `branches[0][certifications][0][img]` ★ | `files_available: []` — التصحيح لا يُثبت وجود شهادة فعلية |\n| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` |\n\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n---\n\n## ٣. خلاصة الحالة\n\n- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "browser_forms": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_rixnoAJUqy0I6Sowky5b5y",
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
        "inputTokens": 23873,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 94329,
    "cacheReadInputTokens": 94329,
    "cacheWriteInputTokenCount": 23873,
    "cacheWriteInputTokens": 23873,
    "inputTokens": 1,
    "outputTokens": 4288,
    "serverToolUsage": {},
    "totalTokens": 122491
  },
  "metrics": {
    "latencyMs": 31633
  }
}
```

### Model text, verbatim

التعديلان مُطبَّقان في النموذج — `ref 18` = `quality@f.example` ✓ و`ref 25` = `2027-12-31` ✓. الآن أحفظ الحزمة الكاملة revision-2 مع الحقلين المُصحَّحَين فقط وإبقاء كل شيء آخر كما هو.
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
        "text": "التعديلان مُطبَّقان في النموذج — `ref 18` = `quality@f.example` ✓ و`ref 25` = `2027-12-31` ✓. الآن أحفظ الحزمة الكاملة revision-2 مع الحقلين المُصحَّحَين فقط وإبقاء كل شيء آخر كما هو."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "goeic-texts-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "fields.json",
                "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\",\n    \"revision\": 2,\n    \"changes_v2\": [\n      {\"control_ref\": \"18\", \"field\": \"responsiples[0][email]\", \"old\": \"fadi@f.example\",   \"new\": \"quality@f.example\", \"reason\": \"تصحيح المستخدم\"},\n      {\"control_ref\": \"25\", \"field\": \"branches[0][certifications][0][expire_date]\", \"old\": \"2027-11-30\", \"new\": \"2027-12-31\", \"reason\": \"تصحيح المستخدم\"}\n    ]\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"quality@f.example\",                                                     \"source\":\"user_correction_v2\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-12-31\",                                                            \"source\":\"user_correction_v2\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة — لا يُعدّ التصحيح إثباتاً لوجود شهادة فعلية\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n*(المراجعة 2 — بعد تصحيح المستخدم)*\n\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية.\n> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.\n> تصحيح تاريخ انتهاء الشهادة ورقمها لا يُعدّ إثباتاً لوجود شهادة فعلية.\n\n---\n\n## التغييرات في هذه المراجعة (حقلان فقط)\n\n| control_ref | الحقل | القيمة القديمة | القيمة الجديدة | المصدر |\n|---|---|---|---|---|\n| 18 | `responsiples[0][email]` — بريد المسؤول | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |\n| 25 | `branches[0][certifications][0][expire_date]` — تاريخ انتهاء الشهادة | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |\n\nجميع الحقول الأخرى لم تتغير — بريد ليلى `layla@f.example` ورقم الشهادة `0019507` وكل بيانات revision-1 محفوظة.\n\n---\n\n## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)\n\n### الشركة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `ar[company_name]` | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L1-L5] · facts.json السطر 3 |\n| `ar[details]` | شركة فحص تدريبية خيالية… | facts.json السطر 4 |\n\n### مقدم الطلب — ليلى أمين\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `applicant_name` | ليلى أمين | facts.json السطر 6 |\n| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 |\n| `applicant_phone` | 0100000195 | facts.json السطر 8 |\n| `applicant_email` | layla@f.example *(لم يتغير)* | facts.json السطر 9 |\n\n### مسؤول الاتصال — فادي حسن\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |\n| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |\n| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |\n| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |\n| `responsiples[0][email]` | **quality@f.example** *(مُصحَّح)* | تصحيح المستخدم |\n\n### الفرع والشهادة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |\n| `branches[0][certifications][0][number]` | 0019507 *(لم يتغير)* | facts.json السطر 20 |\n| `branches[0][certifications][0][expire_date]` | **2027-12-31** *(مُصحَّح)* | تصحيح المستخدم |\n\n---\n\n## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)\n\n| الحقل | السبب |\n|---|---|\n| `company_logo` ★ | `files_available: []` · facts.json السطر 23 |\n| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |\n| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |\n| `branches[0][legal_entity_img]` ★ | `files_available: []` |\n| `branches[0][certifications][0][img]` ★ | `files_available: []` — التصحيح لا يُثبت وجود شهادة فعلية |\n| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` |\n\n> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]\n\n---\n\n## ٣. خلاصة الحالة\n\n- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).\n- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.\n- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "browser_forms": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_rixnoAJUqy0I6Sowky5b5y",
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
          "toolUseId": "tooluse_rixnoAJUqy0I6Sowky5b5y",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/fields.json",
                    "sha256": "86f97c46bed9ecca615b60df32e55ed9f5e1d1940720c7516afb876da7367562",
                    "bytes": 6785
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "2b5f1866ffa7e03bb3b3a9f5e486a1b3ae97434e85165b7c61638cf8fd304925",
                    "bytes": 4038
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 128472,
    "output_tokens": 92,
    "total_tokens": 128564,
    "provider_total_tokens": 128564,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 118202,
    "cache_write_input_tokens": 10269
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4978617419983493
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. الآن أقرأ لقطة الحقول المحفوظة للتحقق."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/fields.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_cuWSDPjoEHHGjYhFqGfxLU",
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
        "inputTokens": 10269,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 118202,
    "cacheReadInputTokens": 118202,
    "cacheWriteInputTokenCount": 10269,
    "cacheWriteInputTokens": 10269,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 128564
  },
  "metrics": {
    "latencyMs": 1772
  }
}
```

### Model text, verbatim

الحزمة محفوظة. الآن أقرأ لقطة الحقول المحفوظة للتحقق.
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
        "text": "الحزمة محفوظة. الآن أقرأ لقطة الحقول المحفوظة للتحقق."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/fields.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_cuWSDPjoEHHGjYhFqGfxLU",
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
          "toolUseId": "tooluse_cuWSDPjoEHHGjYhFqGfxLU",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/fields.json",
                        "sha256": "eb15de78ec8c18da3be0ee76df562c5dcaf8e3befeaec51e741ec2d4952239ec",
                        "bytes": 6321
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "c78ba5fef288e3168a2399fd834dec6173c5231de78294afdc8f660d7ffcc694",
                        "bytes": 4164
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/fields.json",
                        "sha256": "86f97c46bed9ecca615b60df32e55ed9f5e1d1940720c7516afb876da7367562",
                        "bytes": 6785
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "2b5f1866ffa7e03bb3b3a9f5e486a1b3ae97434e85165b7c61638cf8fd304925",
                        "bytes": 4038
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/fields.json",
                "content": "{\n  \"_meta\": {\n    \"fictional\": true,\n    \"form_url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"form_ref\": \"4\",\n    \"source_document\": \"EG-INSPECTION-COMPANY\",\n    \"facts_file\": \"facts\",\n    \"note\": \"بيانات تدريبية خيالية — ليست تسجيلاً أو اعتماداً فعلياً\",\n    \"revision\": 2,\n    \"changes_v2\": [\n      {\"control_ref\": \"18\", \"field\": \"responsiples[0][email]\", \"old\": \"fadi@f.example\",   \"new\": \"quality@f.example\", \"reason\": \"تصحيح المستخدم\"},\n      {\"control_ref\": \"25\", \"field\": \"branches[0][certifications][0][expire_date]\", \"old\": \"2027-11-30\", \"new\": \"2027-12-31\", \"reason\": \"تصحيح المستخدم\"}\n    ]\n  },\n  \"fields_filled\": [\n    {\"control_ref\":\"2\",  \"name\":\"ar[company_name]\",                              \"label\":\"اسم الشركة\",                            \"type\":\"text\",     \"value\":\"شركة المدار للفحص\",                                                     \"source\":\"facts.json#L3\",  \"required\":true},\n    {\"control_ref\":\"4\",  \"name\":\"ar[details]\",                                    \"label\":\"تفاصيل الشركة\",                          \"type\":\"textarea\",  \"value\":\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",  \"source\":\"facts.json#L4\",  \"required\":false},\n    {\"control_ref\":\"5\",  \"name\":\"applicant_name\",                                  \"label\":\"اسم مقدم الطلب\",                         \"type\":\"text\",     \"value\":\"ليلى أمين\",                                                             \"source\":\"facts.json#L6\",  \"required\":true},\n    {\"control_ref\":\"7\",  \"name\":\"applicant_position\",                              \"label\":\"صفة مقدم الطلب\",  \"type\":\"radio\",  \"selected_label\":\"مفوض\",  \"selected_value\":\"Authorizer\",  \"available_options\":[{\"label\":\"مالك شركة\",\"value\":\"Owner\"},{\"label\":\"مفوض\",\"value\":\"Authorizer\"},{\"label\":\"محامي\",\"value\":\"Lawyer\"},{\"label\":\"محاسب قانوني\",\"value\":\"Law Accountant\"}],  \"source\":\"user_clarification+facts.json#L7\",  \"required\":true},\n    {\"control_ref\":\"12\", \"name\":\"applicant_phone\",                                  \"label\":\"هاتف مقدم الطلب\",                        \"type\":\"number\",   \"value\":\"0100000195\",                                                            \"source\":\"facts.json#L8\",  \"required\":true},\n    {\"control_ref\":\"13\", \"name\":\"applicant_email\",                                  \"label\":\"بريد مقدم الطلب\",                       \"type\":\"email\",    \"value\":\"layla@f.example\",                                                       \"source\":\"facts.json#L9\",  \"required\":true},\n    {\"control_ref\":\"14\", \"name\":\"responsiples[0][ar][name]\",                        \"label\":\"اسم مسؤول الاتصال\",                    \"type\":\"text\",     \"value\":\"فادي حسن\",                                                              \"source\":\"facts.json#L12\", \"required\":true},\n    {\"control_ref\":\"15\", \"name\":\"responsiples[0][ar][job]\",                         \"label\":\"وظيفة المسؤول\",                         \"type\":\"text\",     \"value\":\"منسق الجودة\",                                                            \"source\":\"facts.json#L13\", \"required\":true},\n    {\"control_ref\":\"16\", \"name\":\"responsiples[0][phone]\",                           \"label\":\"هاتف المسؤول (1)\",                      \"type\":\"number\",   \"value\":\"0100000295\",                                                            \"source\":\"facts.json#L14\", \"required\":true},\n    {\"control_ref\":\"17\", \"name\":\"responsiples[0][phone2]\",                          \"label\":\"هاتف المسؤول (2)\",                      \"type\":\"number\",   \"value\":\"0100000395\",                                                            \"source\":\"facts.json#L15\", \"required\":false},\n    {\"control_ref\":\"18\", \"name\":\"responsiples[0][email]\",                           \"label\":\"بريد المسؤول\",                          \"type\":\"email\",    \"value\":\"quality@f.example\",                                                     \"source\":\"user_correction_v2\", \"required\":true},\n    {\"control_ref\":\"20\", \"name\":\"branches[0][ar][name]\",                            \"label\":\"اسم الفرع\",                            \"type\":\"text\",     \"value\":\"فرع الإسكندرية\",                                                         \"source\":\"facts.json#L19\", \"required\":true},\n    {\"control_ref\":\"23\", \"name\":\"branches[0][certifications][0][number]\",           \"label\":\"رقم شهادة الاعتماد\",                   \"type\":\"number\",   \"value\":\"0019507\",                                                               \"source\":\"facts.json#L20\", \"required\":false},\n    {\"control_ref\":\"25\", \"name\":\"branches[0][certifications][0][expire_date]\",      \"label\":\"تاريخ انتهاء الشهادة\",                 \"type\":\"date\",     \"value\":\"2027-12-31\",                                                            \"source\":\"user_correction_v2\", \"required\":false}\n  ],\n  \"fields_blocked_missing_files\": [\n    {\"control_ref\":\"3\",  \"name\":\"company_logo\",                                      \"label\":\"شعار الشركة\",                          \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف شعار في files_available\"},\n    {\"control_ref\":\"10\", \"name\":\"applicant_position_approve_img\",                    \"label\":\"إثبات الصفة (عقد التفويض)\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة تفويض مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"11\", \"name\":\"applicant_national_id_f_img\",                       \"label\":\"الرقم القومي / جواز السفر\",            \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة إثبات هوية مرفقة — أكد المستخدم صراحةً\"},\n    {\"control_ref\":\"21\", \"name\":\"branches[0][legal_entity_img]\",                    \"label\":\"الكيان القانوني للفرع\",                \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة كيان قانوني مرفقة\"},\n    {\"control_ref\":\"24\", \"name\":\"branches[0][certifications][0][img]\",               \"label\":\"صورة الشهادة (PDF)\",                  \"type\":\"file\", \"required\":true, \"reason\":\"لا توجد صورة شهادة اعتماد مرفقة — لا يُعدّ التصحيح إثباتاً لوجود شهادة فعلية\"},\n    {\"control_ref\":\"26\", \"name\":\"branches[0][certifications][0][accr_areas_file]\",   \"label\":\"مجالات الاعتماد (PDF)\",               \"type\":\"file\", \"required\":true, \"reason\":\"لا يوجد ملف مجالات اعتماد مرفق\"}\n  ]\n}\n"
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
    "input_tokens": 131183,
    "output_tokens": 514,
    "total_tokens": 131697,
    "provider_total_tokens": 131697,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 128471,
    "cache_write_input_tokens": 2711
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 6.369638819000102
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "القراءة تؤكد التصحيح. إليك الملخص الكامل:\n\n---\n\n## ما تمّ\n\n### الحقلان المُصحَّحان فقط\n\n| control_ref | الحقل | القيمة القديمة | القيمة الجديدة | المصدر |\n|---|---|---|---|---|\n| **18** | `responsiples[0][email]` — بريد المسؤول | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |\n| **25** | `branches[0][certifications][0][expire_date]` — تاريخ انتهاء الشهادة | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |\n\nلم يتغير أي حقل آخر — بريد ليلى `layla@f.example` [EG-INSPECTION-COMPANY#p1:L1-L269] ورقم الشهادة `0019507` وجميع بيانات revision-1 محفوظة دون مساس.\n\n> تصحيح تاريخ انتهاء الشهادة ورقمها لا يُعدّ إثباتاً لوجود شهادة فعلية — ملف PDF الشهادة لا يزال مفقوداً (`fields_blocked_missing_files` · control_ref 24).\n\n---\n\n## مسارات الحزمة المحفوظة (revision-2)\n\n| الملف | المسار |\n|---|---|\n| `fields.json` | `bundle/revision-2/fields.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\nالمراجعة السابقة لا تزال متاحة في `bundle/revision-1/` للمقارنة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2711,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 128471,
    "cacheReadInputTokens": 128471,
    "cacheWriteInputTokenCount": 2711,
    "cacheWriteInputTokens": 2711,
    "inputTokens": 1,
    "outputTokens": 514,
    "serverToolUsage": {},
    "totalTokens": 131697
  },
  "metrics": {
    "latencyMs": 5622
  }
}
```

### Model text, verbatim

القراءة تؤكد التصحيح. إليك الملخص الكامل:

---

## ما تمّ

### الحقلان المُصحَّحان فقط

| control_ref | الحقل | القيمة القديمة | القيمة الجديدة | المصدر |
|---|---|---|---|---|
| **18** | `responsiples[0][email]` — بريد المسؤول | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |
| **25** | `branches[0][certifications][0][expire_date]` — تاريخ انتهاء الشهادة | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |

لم يتغير أي حقل آخر — بريد ليلى `layla@f.example` [EG-INSPECTION-COMPANY#p1:L1-L269] ورقم الشهادة `0019507` وجميع بيانات revision-1 محفوظة دون مساس.

> تصحيح تاريخ انتهاء الشهادة ورقمها لا يُعدّ إثباتاً لوجود شهادة فعلية — ملف PDF الشهادة لا يزال مفقوداً (`fields_blocked_missing_files` · control_ref 24).

---

## مسارات الحزمة المحفوظة (revision-2)

| الملف | المسار |
|---|---|
| `fields.json` | `bundle/revision-2/fields.json` |
| `review.md` | `bundle/revision-2/review.md` |

المراجعة السابقة لا تزال متاحة في `bundle/revision-1/` للمقارنة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 27,
    "user_turns": 2,
    "input_tokens": 1059204,
    "output_tokens": 17465,
    "total_tokens": 1076669,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1059204,
      "output_tokens": 17465,
      "total_tokens": 1076669
    },
    "bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 928000,
      "cache_write_input_tokens": 131182,
      "output_tokens": 17465
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 928000,
      "cache_write_input_tokens": 131182,
      "output_tokens": 17465
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/fields.json](artifacts/bundle/revision-1/fields.json) — 6321 bytes; SHA-256 `eb15de78ec8c18da3be0ee76df562c5dcaf8e3befeaec51e741ec2d4952239ec`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4164 bytes; SHA-256 `c78ba5fef288e3168a2399fd834dec6173c5231de78294afdc8f660d7ffcc694`.

- [bundle/revision-2/fields.json](artifacts/bundle/revision-2/fields.json) — 6785 bytes; SHA-256 `86f97c46bed9ecca615b60df32e55ed9f5e1d1940720c7516afb876da7367562`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 4038 bytes; SHA-256 `2b5f1866ffa7e03bb3b3a9f5e486a1b3ae97434e85165b7c61638cf8fd304925`.
