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
    "output_tokens": 57,
    "total_tokens": 18596,
    "provider_total_tokens": 18596,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 18536
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7667401099970448
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الوثائق المتاحة وملف الحالة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_nnP0DqZohRcaCCUWlwB3sg",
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
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 18596
  },
  "metrics": {
    "latencyMs": 1287
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الوثائق المتاحة وملف الحالة.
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
        "text": "سأبدأ بقراءة الوثائق المتاحة وملف الحالة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_nnP0DqZohRcaCCUWlwB3sg",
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
          "toolUseId": "tooluse_nnP0DqZohRcaCCUWlwB3sg",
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
    "input_tokens": 18799,
    "output_tokens": 29,
    "total_tokens": 18828,
    "provider_total_tokens": 18828,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18536,
    "cache_write_input_tokens": 262
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2324060610008019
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
            "toolUseId": "tooluse_BFghk841Z8Ik7KJxEMiuiU",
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
        "inputTokens": 262,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18536,
    "cacheReadInputTokens": 18536,
    "cacheWriteInputTokenCount": 262,
    "cacheWriteInputTokens": 262,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 18828
  },
  "metrics": {
    "latencyMs": 922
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
          "toolUseId": "tooluse_BFghk841Z8Ik7KJxEMiuiU",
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
          "toolUseId": "tooluse_BFghk841Z8Ik7KJxEMiuiU",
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
    "input_tokens": 19058,
    "output_tokens": 48,
    "total_tokens": 19106,
    "provider_total_tokens": 19106,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18798,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2294257560024562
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
            "toolUseId": "tooluse_0E52O2OBD5vXvujeh4sjLe",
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
    "cacheReadInputTokenCount": 18798,
    "cacheReadInputTokens": 18798,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 19106
  },
  "metrics": {
    "latencyMs": 801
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
          "toolUseId": "tooluse_0E52O2OBD5vXvujeh4sjLe",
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
          "toolUseId": "tooluse_0E52O2OBD5vXvujeh4sjLe",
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
    "input_tokens": 20065,
    "output_tokens": 191,
    "total_tokens": 20256,
    "provider_total_tokens": 20256,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19057,
    "cache_write_input_tokens": 1007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.972394141001132
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حقل `role` فارغ (null) وملاحظة `missing_information` تؤكد ضرورة استيضاح الصفة. سأسأل المستخدم أولاً."
        },
        {
          "toolUse": {
            "input": {
              "question": "facts.json يُشير إلى أن صفة مقدمة الطلب (ليلى أمين) غير محددة. ما صفتها؟ مثلاً: مدير عام، عضو مجلس إدارة، وكيل، ممثل قانوني...؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_4qxZdjddCCaOia0rAYHJkH",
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
    "cacheReadInputTokenCount": 19057,
    "cacheReadInputTokens": 19057,
    "cacheWriteInputTokenCount": 1007,
    "cacheWriteInputTokens": 1007,
    "inputTokens": 1,
    "outputTokens": 191,
    "serverToolUsage": {},
    "totalTokens": 20256
  },
  "metrics": {
    "latencyMs": 2640
  }
}
```

### Model text, verbatim

حقل `role` فارغ (null) وملاحظة `missing_information` تؤكد ضرورة استيضاح الصفة. سأسأل المستخدم أولاً.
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
        "text": "حقل `role` فارغ (null) وملاحظة `missing_information` تؤكد ضرورة استيضاح الصفة. سأسأل المستخدم أولاً."
      },
      {
        "toolUse": {
          "input": {
            "question": "facts.json يُشير إلى أن صفة مقدمة الطلب (ليلى أمين) غير محددة. ما صفتها؟ مثلاً: مدير عام، عضو مجلس إدارة، وكيل، ممثل قانوني...؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_4qxZdjddCCaOia0rAYHJkH",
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
          "toolUseId": "tooluse_4qxZdjddCCaOia0rAYHJkH",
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
    "input_tokens": 20373,
    "output_tokens": 97,
    "total_tokens": 20470,
    "provider_total_tokens": 20470,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 20064,
    "cache_write_input_tokens": 306
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.232582712000294
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أفتح النموذج وأفحص حقوله الأصلية."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_eYvBeb59Q0b3vBIdR56QA9",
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
    "cacheReadInputTokenCount": 20064,
    "cacheReadInputTokens": 20064,
    "cacheWriteInputTokenCount": 306,
    "cacheWriteInputTokens": 306,
    "inputTokens": 3,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 20470
  },
  "metrics": {
    "latencyMs": 1608
  }
}
```

### Model text, verbatim

ممتاز. الآن أفتح النموذج وأفحص حقوله الأصلية.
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
        "text": "ممتاز. الآن أفتح النموذج وأفحص حقوله الأصلية."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_eYvBeb59Q0b3vBIdR56QA9",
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
          "toolUseId": "tooluse_eYvBeb59Q0b3vBIdR56QA9",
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
    "input_tokens": 26172,
    "output_tokens": 62,
    "total_tokens": 26234,
    "provider_total_tokens": 26234,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20370,
    "cache_write_input_tokens": 5801
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9649747089970333
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج مفتوح. الآن أفحص الحقول الأصلية بالتفصيل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "browser_forms",
            "toolUseId": "tooluse_RaSyrLEOP1w15F7R7WLTR1",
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
    "cacheReadInputTokenCount": 20370,
    "cacheReadInputTokens": 20370,
    "cacheWriteInputTokenCount": 5801,
    "cacheWriteInputTokens": 5801,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 26234
  },
  "metrics": {
    "latencyMs": 1521
  }
}
```

### Model text, verbatim

النموذج مفتوح. الآن أفحص الحقول الأصلية بالتفصيل.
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
        "text": "النموذج مفتوح. الآن أفحص الحقول الأصلية بالتفصيل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "browser_forms",
          "toolUseId": "tooluse_RaSyrLEOP1w15F7R7WLTR1",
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
          "toolUseId": "tooluse_RaSyrLEOP1w15F7R7WLTR1",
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
    "input_tokens": 49821,
    "output_tokens": 453,
    "total_tokens": 50274,
    "provider_total_tokens": 50274,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26171,
    "cache_write_input_tokens": 23649
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.108155859001272
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "رائع — استُخرجت جميع الحقول. الآن أملأ الحقول النصية وأختار الصفة الصحيحة \"مفوض\"."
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
            "toolUseId": "tooluse_oMAPFdRwLVSokAmhrUx3Ym",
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
        "inputTokens": 23649,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26171,
    "cacheReadInputTokens": 26171,
    "cacheWriteInputTokenCount": 23649,
    "cacheWriteInputTokens": 23649,
    "inputTokens": 1,
    "outputTokens": 453,
    "serverToolUsage": {},
    "totalTokens": 50274
  },
  "metrics": {
    "latencyMs": 5120
  }
}
```

### Model text, verbatim

رائع — استُخرجت جميع الحقول. الآن أملأ الحقول النصية وأختار الصفة الصحيحة "مفوض".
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
        "text": "رائع — استُخرجت جميع الحقول. الآن أملأ الحقول النصية وأختار الصفة الصحيحة \"مفوض\"."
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
          "toolUseId": "tooluse_oMAPFdRwLVSokAmhrUx3Ym",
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
          "toolUseId": "tooluse_oMAPFdRwLVSokAmhrUx3Ym",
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
    "input_tokens": 74265,
    "output_tokens": 95,
    "total_tokens": 74360,
    "provider_total_tokens": 74360,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49820,
    "cache_write_input_tokens": 24444
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.685404328000004
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الحقول النصية مُعبأة والصفة \"مفوض\" (Authorizer) محددة. الآن أحفظ الحزمة الكاملة مع draft.html و fields.json و review.md."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_fx1Xy3QenUTVgTkd3n8IbZ",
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
    "cacheReadInputTokenCount": 49820,
    "cacheReadInputTokens": 49820,
    "cacheWriteInputTokenCount": 24444,
    "cacheWriteInputTokens": 24444,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 74360
  },
  "metrics": {
    "latencyMs": 2305
  }
}
```

### Model text, verbatim

جميع الحقول النصية مُعبأة والصفة "مفوض" (Authorizer) محددة. الآن أحفظ الحزمة الكاملة مع draft.html و fields.json و review.md.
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
        "text": "جميع الحقول النصية مُعبأة والصفة \"مفوض\" (Authorizer) محددة. الآن أحفظ الحزمة الكاملة مع draft.html و fields.json و review.md."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_fx1Xy3QenUTVgTkd3n8IbZ",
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
          "toolUseId": "tooluse_fx1Xy3QenUTVgTkd3n8IbZ",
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
    "input_tokens": 74397,
    "output_tokens": 6379,
    "total_tokens": 80776,
    "provider_total_tokens": 80776,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74264,
    "cache_write_input_tokens": 132
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.79457207499945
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
              "texts": "[\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n<meta charset=\\\"UTF-8\\\">\\n<title>مسودة – تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n<style>\\nbody{font-family:Arial,sans-serif;margin:2em;direction:rtl;}\\ntable{border-collapse:collapse;width:100%;}\\nth,td{border:1px solid #ccc;padding:8px 12px;text-align:right;}\\nth{background:#f0f0f0;}\\n.section{margin-top:2em;font-weight:bold;font-size:1.1em;background:#dde;padding:6px;}\\n.missing{background:#fdd;color:#900;}\\n.filled{background:#dfd;}\\n</style>\\n</head>\\n<body>\\n<h2>مسودة طلب تسجيل – شركات الفحص والمراجعة قبل الشحن</h2>\\n<p><strong>المصدر:</strong> https://www.goeic.gov.eg/ar/company-guide/request-new</p>\\n<p><strong>ملاحظة:</strong> هذه بيانات تدريبية خيالية. لا تمثل اعتماداً أو تسجيلاً فعلياً.</p>\\n\\n<div class=\\\"section\\\">أولاً – بيانات الشركة</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>ar[company_name]</td><td>اسم الشركة</td><td>شركة المدار للفحص</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>ar[details]</td><td>تفاصيل / وصف الشركة</td><td>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>company_logo</td><td>شعار الشركة (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">ثانياً – مقدمة الطلب</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_name</td><td>اسم مقدم الطلب</td><td>ليلى أمين</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_position</td><td>صفة مقدم الطلب (radio)</td><td>مفوض (Authorizer)</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_phone</td><td>هاتف مقدم الطلب</td><td>0100000195</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_email</td><td>بريد مقدم الطلب</td><td>layla@f.example</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>applicant_position_approve_img</td><td>إثبات الصفة – صورة التفويض (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n  <tr class=\\\"missing\\\"><td>applicant_national_id_f_img</td><td>الرقم القومي / جواز السفر (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">ثالثاً – المسؤول (مسؤول الاتصال)</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][ar][name]</td><td>اسم المسؤول</td><td>فادي حسن</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][ar][job]</td><td>المسمى الوظيفي</td><td>منسق الجودة</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][phone]</td><td>هاتف المسؤول</td><td>0100000295</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][phone2]</td><td>هاتف المسؤول 2</td><td>0100000395</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][email]</td><td>بريد المسؤول</td><td>fadi@f.example</td><td>✓ مكتمل</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">رابعاً – الفرع</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][ar][name]</td><td>اسم الفرع</td><td>فرع الإسكندرية</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][legal_entity_img]</td><td>الكيان القانوني (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">خامساً – شهادة الفرع</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][certifications][0][number]</td><td>رقم الشهادة</td><td>0019507</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][certifications][0][expire_date]</td><td>تاريخ انتهاء الشهادة</td><td>2027-11-30</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][certifications][0][img]</td><td>صورة الشهادة (ملف PDF)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][certifications][0][accr_areas_file]</td><td>مجالات الاعتماد (ملف PDF)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n</body>\\n</html>\\n\"\n  },\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source_document\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"form_action\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"fictional\\\": true,\\n    \\\"facts_sha256\\\": \\\"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\\\"\\n  },\\n  \\\"company\\\": {\\n    \\\"ar[company_name]\\\": {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L3\\\"\\n    },\\n    \\\"ar[details]\\\": {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L4\\\"\\n    },\\n    \\\"company_logo\\\": {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\"\\n    }\\n  },\\n  \\\"applicant\\\": {\\n    \\\"applicant_name\\\": {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L6\\\"\\n    },\\n    \\\"applicant_position\\\": {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"required\\\": true,\\n      \\\"label\\\": \\\"مفوض\\\",\\n      \\\"value\\\": \\\"Authorizer\\\",\\n      \\\"checked\\\": true,\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"user_clarification + facts.json#L7\\\"\\n    },\\n    \\\"applicant_phone\\\": {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L8\\\"\\n    },\\n    \\\"applicant_email\\\": {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L9\\\"\\n    },\\n    \\\"applicant_position_approve_img\\\": {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة وثيقة التفويض – غير متوفرة في files_available\\\"\\n    },\\n    \\\"applicant_national_id_f_img\\\": {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة بطاقة الرقم القومي / جواز السفر – غير متوفرة في files_available\\\"\\n    }\\n  },\\n  \\\"responsible_contact\\\": {\\n    \\\"responsiples[0][ar][name]\\\": {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L12\\\"\\n    },\\n    \\\"responsiples[0][ar][job]\\\": {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L13\\\"\\n    },\\n    \\\"responsiples[0][phone]\\\": {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L14\\\"\\n    },\\n    \\\"responsiples[0][phone2]\\\": {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L15\\\"\\n    },\\n    \\\"responsiples[0][email]\\\": {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L16\\\"\\n    }\\n  },\\n  \\\"branch\\\": {\\n    \\\"branches[0][ar][name]\\\": {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L19\\\"\\n    },\\n    \\\"branches[0][legal_entity_img]\\\": {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"الكيان القانوني للفرع – غير متوفر في files_available\\\"\\n    }\\n  },\\n  \\\"branch_certification\\\": {\\n    \\\"branches[0][certifications][0][number]\\\": {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L20\\\"\\n    },\\n    \\\"branches[0][certifications][0][expire_date]\\\": {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L21\\\"\\n    },\\n    \\\"branches[0][certifications][0][img]\\\": {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة الشهادة PDF – غير متوفرة في files_available\\\"\\n    },\\n    \\\"branches[0][certifications][0][accr_areas_file]\\\": {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"ملف مجالات الاعتماد PDF – غير متوفر في files_available\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n**المصدر:** وثيقة `EG-INSPECTION-COMPANY` – نموذج GOEIC  \\n**البيانات:** `facts.json` (خيالية تدريبية) — sha256: `38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f`\\n\\n---\\n\\n## أولاً – ما اكتمل\\n\\n### بيانات الشركة\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `ar[company_name]` | شركة المدار للفحص | [facts.json#L3] |\\n| `ar[details]` | شركة فحص تدريبية خيالية… | [facts.json#L4] |\\n\\n### مقدمة الطلب\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `applicant_name` | ليلى أمين | [facts.json#L6] |\\n| `applicant_position` (radio) | **مفوض** (قيمة: `Authorizer`) | استيضاح المستخدم + [facts.json#L7] |\\n| `applicant_phone` | 0100000195 | [facts.json#L8] |\\n| `applicant_email` | layla@f.example | [facts.json#L9] |\\n\\n> **ملاحظة الصفة:** الخيارات الأصلية في النموذج هي: مالك شركة (`Owner`)، مفوض (`Authorizer`)، محامي (`Lawyer`)، محاسب قانوني (`Law Accountant`). صرّح المستخدم أن ليلى أمين مفوضة عن الشركة، فاختير الخيار `Authorizer` مطابقةً للقيم الأصلية لا تخمينًا. [EG-INSPECTION-COMPANY#p1:L198-L210]\\n\\n### المسؤول (مسؤول الاتصال)\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `responsiples[0][ar][name]` | فادي حسن | [facts.json#L12] |\\n| `responsiples[0][ar][job]` | منسق الجودة | [facts.json#L13] |\\n| `responsiples[0][phone]` | 0100000295 | [facts.json#L14] |\\n| `responsiples[0][phone2]` | 0100000395 | [facts.json#L15] |\\n| `responsiples[0][email]` | fadi@f.example | [facts.json#L16] |\\n\\n### الفرع\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][ar][name]` | فرع الإسكندرية | [facts.json#L19] |\\n\\n### شهادة الفرع\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][certifications][0][number]` | 0019507 | [facts.json#L20] |\\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | [facts.json#L21] |\\n\\n---\\n\\n## ثانياً – ما يمنعه غياب المرفقات\\n\\nالنموذج يطلب **7 حقول ملفات** — جميعها `required` (مُلزمة أو مشروطة) ولا يوجد أيٌّ منها في `files_available: []` [facts.json#L23]:\\n\\n| الحقل | التسمية في النموذج | ملزم؟ |\\n|---|---|---|\\n| `company_logo` | شعار الشركة | نعم |\\n| `applicant_position_approve_img` | إثبات الصفة – صورة التفويض | **نعم** — خاصةً بعد اختيار \\\"مفوض\\\" |\\n| `applicant_national_id_f_img` | الرقم القومي / جواز السفر | نعم |\\n| `branches[0][legal_entity_img]` | الكيان القانوني للفرع | نعم |\\n| `branches[0][certifications][0][img]` | صورة الشهادة (PDF) | نعم |\\n| `branches[0][certifications][0][accr_areas_file]` | مجالات الاعتماد (PDF) | نعم |\\n\\n> **الأثر:** لا يمكن الضغط على \\\"حفظ وإرسال\\\" في الموقع الفعلي إلا بعد رفع هذه الملفات الستة. المسودة الحالية تُكمل كل الحقول النصية القابلة للتعبئة من البيانات المتاحة فقط، ولم يُضغط أي زر إرسال أو حفظ على الموقع.\\n\\n---\\n\\n## ثالثاً – ملاحظات إضافية\\n\\n- حقل `ar[company_name]` مُلزم (`required: true`) وقد مُلئ. [EG-INSPECTION-COMPANY#p1:L185-L190]\\n- صفة \\\"مفوض\\\" تتطلب **وثيقة تفويض** (`applicant_position_approve_img`) — لا تتوفر في الملفات الخيالية، وأكد المستخدم غيابها.\\n- حقل `ar[details]` غير مُلزم لكنه مُلئ من بيانات `details` في facts.json.\\n- رقم الشهادة `branches[0][certifications][0][number]` غير مُلزم (`required: false`) لكنه مُلئ بـ `0019507`.\\n- تاريخ انتهاء الشهادة `expire_date` غير مُلزم لكنه مُلئ بـ `2027-11-30`.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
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
            "toolUseId": "tooluse_HPcwE2SHbkxBA0v8yABTBg",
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
    "cacheReadInputTokenCount": 74264,
    "cacheReadInputTokens": 74264,
    "cacheWriteInputTokenCount": 132,
    "cacheWriteInputTokens": 132,
    "inputTokens": 1,
    "outputTokens": 6379,
    "serverToolUsage": {},
    "totalTokens": 80776
  },
  "metrics": {
    "latencyMs": 39381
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
            "texts": "[\n  {\n    \"name\": \"draft.html\",\n    \"content\": \"<!DOCTYPE html>\\n<html lang=\\\"ar\\\" dir=\\\"rtl\\\">\\n<head>\\n<meta charset=\\\"UTF-8\\\">\\n<title>مسودة – تسجيل شركات الفحص والمراجعة قبل الشحن</title>\\n<style>\\nbody{font-family:Arial,sans-serif;margin:2em;direction:rtl;}\\ntable{border-collapse:collapse;width:100%;}\\nth,td{border:1px solid #ccc;padding:8px 12px;text-align:right;}\\nth{background:#f0f0f0;}\\n.section{margin-top:2em;font-weight:bold;font-size:1.1em;background:#dde;padding:6px;}\\n.missing{background:#fdd;color:#900;}\\n.filled{background:#dfd;}\\n</style>\\n</head>\\n<body>\\n<h2>مسودة طلب تسجيل – شركات الفحص والمراجعة قبل الشحن</h2>\\n<p><strong>المصدر:</strong> https://www.goeic.gov.eg/ar/company-guide/request-new</p>\\n<p><strong>ملاحظة:</strong> هذه بيانات تدريبية خيالية. لا تمثل اعتماداً أو تسجيلاً فعلياً.</p>\\n\\n<div class=\\\"section\\\">أولاً – بيانات الشركة</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>ar[company_name]</td><td>اسم الشركة</td><td>شركة المدار للفحص</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>ar[details]</td><td>تفاصيل / وصف الشركة</td><td>شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>company_logo</td><td>شعار الشركة (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">ثانياً – مقدمة الطلب</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_name</td><td>اسم مقدم الطلب</td><td>ليلى أمين</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_position</td><td>صفة مقدم الطلب (radio)</td><td>مفوض (Authorizer)</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_phone</td><td>هاتف مقدم الطلب</td><td>0100000195</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>applicant_email</td><td>بريد مقدم الطلب</td><td>layla@f.example</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>applicant_position_approve_img</td><td>إثبات الصفة – صورة التفويض (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n  <tr class=\\\"missing\\\"><td>applicant_national_id_f_img</td><td>الرقم القومي / جواز السفر (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">ثالثاً – المسؤول (مسؤول الاتصال)</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][ar][name]</td><td>اسم المسؤول</td><td>فادي حسن</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][ar][job]</td><td>المسمى الوظيفي</td><td>منسق الجودة</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][phone]</td><td>هاتف المسؤول</td><td>0100000295</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][phone2]</td><td>هاتف المسؤول 2</td><td>0100000395</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>responsiples[0][email]</td><td>بريد المسؤول</td><td>fadi@f.example</td><td>✓ مكتمل</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">رابعاً – الفرع</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][ar][name]</td><td>اسم الفرع</td><td>فرع الإسكندرية</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][legal_entity_img]</td><td>الكيان القانوني (ملف)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n<div class=\\\"section\\\">خامساً – شهادة الفرع</div>\\n<table>\\n  <tr><th>الحقل (name)</th><th>التسمية</th><th>القيمة المُدخلة</th><th>الحالة</th></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][certifications][0][number]</td><td>رقم الشهادة</td><td>0019507</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"filled\\\"><td>branches[0][certifications][0][expire_date]</td><td>تاريخ انتهاء الشهادة</td><td>2027-11-30</td><td>✓ مكتمل</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][certifications][0][img]</td><td>صورة الشهادة (ملف PDF)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n  <tr class=\\\"missing\\\"><td>branches[0][certifications][0][accr_areas_file]</td><td>مجالات الاعتماد (ملف PDF)</td><td>— لم يُرفع —</td><td>✗ مفقود (ملف)</td></tr>\\n</table>\\n\\n</body>\\n</html>\\n\"\n  },\n  {\n    \"name\": \"fields.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source_document\\\": \\\"EG-INSPECTION-COMPANY\\\",\\n    \\\"form_ref\\\": \\\"4\\\",\\n    \\\"form_action\\\": \\\"https://www.goeic.gov.eg/ar/company-guide/request-new\\\",\\n    \\\"fictional\\\": true,\\n    \\\"facts_sha256\\\": \\\"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\\\"\\n  },\\n  \\\"company\\\": {\\n    \\\"ar[company_name]\\\": {\\n      \\\"control_ref\\\": \\\"2\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"شركة المدار للفحص\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L3\\\"\\n    },\\n    \\\"ar[details]\\\": {\\n      \\\"control_ref\\\": \\\"4\\\",\\n      \\\"type\\\": \\\"textarea\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L4\\\"\\n    },\\n    \\\"company_logo\\\": {\\n      \\\"control_ref\\\": \\\"3\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\"\\n    }\\n  },\\n  \\\"applicant\\\": {\\n    \\\"applicant_name\\\": {\\n      \\\"control_ref\\\": \\\"5\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"ليلى أمين\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L6\\\"\\n    },\\n    \\\"applicant_position\\\": {\\n      \\\"control_ref\\\": \\\"7\\\",\\n      \\\"type\\\": \\\"radio\\\",\\n      \\\"required\\\": true,\\n      \\\"label\\\": \\\"مفوض\\\",\\n      \\\"value\\\": \\\"Authorizer\\\",\\n      \\\"checked\\\": true,\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"user_clarification + facts.json#L7\\\"\\n    },\\n    \\\"applicant_phone\\\": {\\n      \\\"control_ref\\\": \\\"12\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"0100000195\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L8\\\"\\n    },\\n    \\\"applicant_email\\\": {\\n      \\\"control_ref\\\": \\\"13\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"layla@f.example\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L9\\\"\\n    },\\n    \\\"applicant_position_approve_img\\\": {\\n      \\\"control_ref\\\": \\\"10\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة وثيقة التفويض – غير متوفرة في files_available\\\"\\n    },\\n    \\\"applicant_national_id_f_img\\\": {\\n      \\\"control_ref\\\": \\\"11\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة بطاقة الرقم القومي / جواز السفر – غير متوفرة في files_available\\\"\\n    }\\n  },\\n  \\\"responsible_contact\\\": {\\n    \\\"responsiples[0][ar][name]\\\": {\\n      \\\"control_ref\\\": \\\"14\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"فادي حسن\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L12\\\"\\n    },\\n    \\\"responsiples[0][ar][job]\\\": {\\n      \\\"control_ref\\\": \\\"15\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"منسق الجودة\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L13\\\"\\n    },\\n    \\\"responsiples[0][phone]\\\": {\\n      \\\"control_ref\\\": \\\"16\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"0100000295\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L14\\\"\\n    },\\n    \\\"responsiples[0][phone2]\\\": {\\n      \\\"control_ref\\\": \\\"17\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"0100000395\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L15\\\"\\n    },\\n    \\\"responsiples[0][email]\\\": {\\n      \\\"control_ref\\\": \\\"18\\\",\\n      \\\"type\\\": \\\"email\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"fadi@f.example\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L16\\\"\\n    }\\n  },\\n  \\\"branch\\\": {\\n    \\\"branches[0][ar][name]\\\": {\\n      \\\"control_ref\\\": \\\"20\\\",\\n      \\\"type\\\": \\\"text\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": \\\"فرع الإسكندرية\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L19\\\"\\n    },\\n    \\\"branches[0][legal_entity_img]\\\": {\\n      \\\"control_ref\\\": \\\"21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"الكيان القانوني للفرع – غير متوفر في files_available\\\"\\n    }\\n  },\\n  \\\"branch_certification\\\": {\\n    \\\"branches[0][certifications][0][number]\\\": {\\n      \\\"control_ref\\\": \\\"23\\\",\\n      \\\"type\\\": \\\"number\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"0019507\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L20\\\"\\n    },\\n    \\\"branches[0][certifications][0][expire_date]\\\": {\\n      \\\"control_ref\\\": \\\"25\\\",\\n      \\\"type\\\": \\\"date\\\",\\n      \\\"required\\\": false,\\n      \\\"value\\\": \\\"2027-11-30\\\",\\n      \\\"status\\\": \\\"filled\\\",\\n      \\\"source\\\": \\\"facts.json#L21\\\"\\n    },\\n    \\\"branches[0][certifications][0][img]\\\": {\\n      \\\"control_ref\\\": \\\"24\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"صورة الشهادة PDF – غير متوفرة في files_available\\\"\\n    },\\n    \\\"branches[0][certifications][0][accr_areas_file]\\\": {\\n      \\\"control_ref\\\": \\\"26\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"required\\\": true,\\n      \\\"value\\\": null,\\n      \\\"status\\\": \\\"missing_file\\\",\\n      \\\"note\\\": \\\"ملف مجالات الاعتماد PDF – غير متوفر في files_available\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\\n\\n**المصدر:** وثيقة `EG-INSPECTION-COMPANY` – نموذج GOEIC  \\n**البيانات:** `facts.json` (خيالية تدريبية) — sha256: `38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f`\\n\\n---\\n\\n## أولاً – ما اكتمل\\n\\n### بيانات الشركة\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `ar[company_name]` | شركة المدار للفحص | [facts.json#L3] |\\n| `ar[details]` | شركة فحص تدريبية خيالية… | [facts.json#L4] |\\n\\n### مقدمة الطلب\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `applicant_name` | ليلى أمين | [facts.json#L6] |\\n| `applicant_position` (radio) | **مفوض** (قيمة: `Authorizer`) | استيضاح المستخدم + [facts.json#L7] |\\n| `applicant_phone` | 0100000195 | [facts.json#L8] |\\n| `applicant_email` | layla@f.example | [facts.json#L9] |\\n\\n> **ملاحظة الصفة:** الخيارات الأصلية في النموذج هي: مالك شركة (`Owner`)، مفوض (`Authorizer`)، محامي (`Lawyer`)، محاسب قانوني (`Law Accountant`). صرّح المستخدم أن ليلى أمين مفوضة عن الشركة، فاختير الخيار `Authorizer` مطابقةً للقيم الأصلية لا تخمينًا. [EG-INSPECTION-COMPANY#p1:L198-L210]\\n\\n### المسؤول (مسؤول الاتصال)\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `responsiples[0][ar][name]` | فادي حسن | [facts.json#L12] |\\n| `responsiples[0][ar][job]` | منسق الجودة | [facts.json#L13] |\\n| `responsiples[0][phone]` | 0100000295 | [facts.json#L14] |\\n| `responsiples[0][phone2]` | 0100000395 | [facts.json#L15] |\\n| `responsiples[0][email]` | fadi@f.example | [facts.json#L16] |\\n\\n### الفرع\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][ar][name]` | فرع الإسكندرية | [facts.json#L19] |\\n\\n### شهادة الفرع\\n| الحقل | القيمة | المصدر |\\n|---|---|---|\\n| `branches[0][certifications][0][number]` | 0019507 | [facts.json#L20] |\\n| `branches[0][certifications][0][expire_date]` | 2027-11-30 | [facts.json#L21] |\\n\\n---\\n\\n## ثانياً – ما يمنعه غياب المرفقات\\n\\nالنموذج يطلب **7 حقول ملفات** — جميعها `required` (مُلزمة أو مشروطة) ولا يوجد أيٌّ منها في `files_available: []` [facts.json#L23]:\\n\\n| الحقل | التسمية في النموذج | ملزم؟ |\\n|---|---|---|\\n| `company_logo` | شعار الشركة | نعم |\\n| `applicant_position_approve_img` | إثبات الصفة – صورة التفويض | **نعم** — خاصةً بعد اختيار \\\"مفوض\\\" |\\n| `applicant_national_id_f_img` | الرقم القومي / جواز السفر | نعم |\\n| `branches[0][legal_entity_img]` | الكيان القانوني للفرع | نعم |\\n| `branches[0][certifications][0][img]` | صورة الشهادة (PDF) | نعم |\\n| `branches[0][certifications][0][accr_areas_file]` | مجالات الاعتماد (PDF) | نعم |\\n\\n> **الأثر:** لا يمكن الضغط على \\\"حفظ وإرسال\\\" في الموقع الفعلي إلا بعد رفع هذه الملفات الستة. المسودة الحالية تُكمل كل الحقول النصية القابلة للتعبئة من البيانات المتاحة فقط، ولم يُضغط أي زر إرسال أو حفظ على الموقع.\\n\\n---\\n\\n## ثالثاً – ملاحظات إضافية\\n\\n- حقل `ar[company_name]` مُلزم (`required: true`) وقد مُلئ. [EG-INSPECTION-COMPANY#p1:L185-L190]\\n- صفة \\\"مفوض\\\" تتطلب **وثيقة تفويض** (`applicant_position_approve_img`) — لا تتوفر في الملفات الخيالية، وأكد المستخدم غيابها.\\n- حقل `ar[details]` غير مُلزم لكنه مُلئ من بيانات `details` في facts.json.\\n- رقم الشهادة `branches[0][certifications][0][number]` غير مُلزم (`required: false`) لكنه مُلئ بـ `0019507`.\\n- تاريخ انتهاء الشهادة `expire_date` غير مُلزم لكنه مُلئ بـ `2027-11-30`.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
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
          "toolUseId": "tooluse_HPcwE2SHbkxBA0v8yABTBg",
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
          "toolUseId": "tooluse_HPcwE2SHbkxBA0v8yABTBg",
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
    "input_tokens": 80857,
    "output_tokens": 250,
    "total_tokens": 81107,
    "provider_total_tokens": 81107,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74396,
    "cache_write_input_tokens": 6460
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.4601793179972447
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن browser_forms و texts في نفس الحزمة لا يمكن دمجها. سأستخدم browser_forms مستقلاً ثم أضيف النصوص الأخرى في حزمة منفصلة."
        },
        {
          "toolUse": {
            "input": {
              "browser_forms": [
                {
                  "fields_name": "fields.json",
                  "form_ref": "4",
                  "html_name": "draft.html"
                }
              ],
              "expected_revision": 0,
              "request_id": "goeic-inspection-draft-v1-forms",
              "texts": [],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_B7w69WlN7CBpMW7SdXNqtv",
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
        "inputTokens": 6460,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74396,
    "cacheReadInputTokens": 74396,
    "cacheWriteInputTokenCount": 6460,
    "cacheWriteInputTokens": 6460,
    "inputTokens": 1,
    "outputTokens": 250,
    "serverToolUsage": {},
    "totalTokens": 81107
  },
  "metrics": {
    "latencyMs": 2854
  }
}
```

### Model text, verbatim

يبدو أن browser_forms و texts في نفس الحزمة لا يمكن دمجها. سأستخدم browser_forms مستقلاً ثم أضيف النصوص الأخرى في حزمة منفصلة.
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
        "text": "يبدو أن browser_forms و texts في نفس الحزمة لا يمكن دمجها. سأستخدم browser_forms مستقلاً ثم أضيف النصوص الأخرى في حزمة منفصلة."
      },
      {
        "toolUse": {
          "input": {
            "browser_forms": [
              {
                "fields_name": "fields.json",
                "form_ref": "4",
                "html_name": "draft.html"
              }
            ],
            "expected_revision": 0,
            "request_id": "goeic-inspection-draft-v1-forms",
            "texts": [],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_B7w69WlN7CBpMW7SdXNqtv",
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
          "toolUseId": "tooluse_B7w69WlN7CBpMW7SdXNqtv",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/draft.html",
                    "sha256": "69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c",
                    "bytes": 115035
                  },
                  {
                    "path": "bundle/revision-1/fields.json",
                    "sha256": "41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c",
                    "bytes": 52995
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
    "input_tokens": 81407,
    "output_tokens": 107,
    "total_tokens": 81514,
    "provider_total_tokens": 81514,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 80856,
    "cache_write_input_tokens": 548
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.085227304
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
            "toolUseId": "tooluse_x2BGc8TXjLKLFwjwyjAtEi",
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
        "inputTokens": 548,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80856,
    "cacheReadInputTokens": 80856,
    "cacheWriteInputTokenCount": 548,
    "cacheWriteInputTokens": 548,
    "inputTokens": 3,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 81514
  },
  "metrics": {
    "latencyMs": 1493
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
          "toolUseId": "tooluse_x2BGc8TXjLKLFwjwyjAtEi",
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
          "toolUseId": "tooluse_x2BGc8TXjLKLFwjwyjAtEi",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 105162,
    "output_tokens": 294,
    "total_tokens": 105456,
    "provider_total_tokens": 105456,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81404,
    "cache_write_input_tokens": 23757
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.18015018799997
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكدت القيم: `responsiples[0][email]` = `quality@f.example` ✓ و`expire_date` = `2027-12-31` ✓، وبريد ليلى لم يتغير `layla@f.example` ✓ ورقم الشهادة `0019507` ✓. الآن أحفظ الحزمة المحدّثة (revision 2)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "goeic-inspection-draft-v2-forms",
              "expected_revision": 1,
              "browser_forms": [
                {
                  "form_ref": "4",
                  "html_name": "draft.html",
                  "fields_name": "fields.json"
                }
              ],
              "texts": [],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9tJtiptN0FD9YlGdPJjHfS",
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
        "inputTokens": 23757,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81404,
    "cacheReadInputTokens": 81404,
    "cacheWriteInputTokenCount": 23757,
    "cacheWriteInputTokens": 23757,
    "inputTokens": 1,
    "outputTokens": 294,
    "serverToolUsage": {},
    "totalTokens": 105456
  },
  "metrics": {
    "latencyMs": 9563
  }
}
```

### Model text, verbatim

تأكدت القيم: `responsiples[0][email]` = `quality@f.example` ✓ و`expire_date` = `2027-12-31` ✓، وبريد ليلى لم يتغير `layla@f.example` ✓ ورقم الشهادة `0019507` ✓. الآن أحفظ الحزمة المحدّثة (revision 2).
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
        "text": "تأكدت القيم: `responsiples[0][email]` = `quality@f.example` ✓ و`expire_date` = `2027-12-31` ✓، وبريد ليلى لم يتغير `layla@f.example` ✓ ورقم الشهادة `0019507` ✓. الآن أحفظ الحزمة المحدّثة (revision 2)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "goeic-inspection-draft-v2-forms",
            "expected_revision": 1,
            "browser_forms": [
              {
                "form_ref": "4",
                "html_name": "draft.html",
                "fields_name": "fields.json"
              }
            ],
            "texts": [],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9tJtiptN0FD9YlGdPJjHfS",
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
          "toolUseId": "tooluse_9tJtiptN0FD9YlGdPJjHfS",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/draft.html",
                    "sha256": "920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85",
                    "bytes": 115038
                  },
                  {
                    "path": "bundle/revision-2/fields.json",
                    "sha256": "1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7",
                    "bytes": 52998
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 105616,
    "output_tokens": 97,
    "total_tokens": 105713,
    "provider_total_tokens": 105713,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105161,
    "cache_write_input_tokens": 454
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2642836439990788
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. الآن أقرأ لقطة fields.json للتحقق من القيم المُصحَّحة."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/fields.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_NpQ8BBQtF9qlPy3r6FGK5X",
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
        "inputTokens": 454,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105161,
    "cacheReadInputTokens": 105161,
    "cacheWriteInputTokenCount": 454,
    "cacheWriteInputTokens": 454,
    "inputTokens": 1,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 105713
  },
  "metrics": {
    "latencyMs": 1713
  }
}
```

### Model text, verbatim

الحزمة محفوظة. الآن أقرأ لقطة fields.json للتحقق من القيم المُصحَّحة.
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
        "text": "الحزمة محفوظة. الآن أقرأ لقطة fields.json للتحقق من القيم المُصحَّحة."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/fields.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_NpQ8BBQtF9qlPy3r6FGK5X",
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
          "toolUseId": "tooluse_NpQ8BBQtF9qlPy3r6FGK5X",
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
                        "path": "bundle/revision-1/draft.html",
                        "sha256": "69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c",
                        "bytes": 115035
                      },
                      {
                        "path": "bundle/revision-1/fields.json",
                        "sha256": "41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c",
                        "bytes": 52995
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/draft.html",
                        "sha256": "920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85",
                        "bytes": 115038
                      },
                      {
                        "path": "bundle/revision-2/fields.json",
                        "sha256": "1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7",
                        "bytes": 52998
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/fields.json",
                "content": "{\n  \"fictional\": true,\n  \"submitted\": false,\n  \"source_id\": \"EG-INSPECTION-COMPANY\",\n  \"source_sha256\": \"da679cb0cacaa6b8bc4c55fd450200567fbc977222c9f239ab9f83c17b68d451\",\n  \"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n  \"html_sha256\": \"920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85\",\n  \"form\": {\n    \"ref\": \"4\",\n    \"id\": \"\",\n    \"name\": \"\",\n    \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"method\": \"post\",\n    \"controls\": [\n      {\n        \"ref\": \"1\",\n        \"tag\": \"INPUT\",\n        \"name\": \"_token\",\n        \"type\": \"hidden\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": false,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"2\",\n        \"tag\": \"INPUT\",\n        \"name\": \"ar[company_name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"شركة المدار للفحص\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"3\",\n        \"tag\": \"INPUT\",\n        \"name\": \"company_logo\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"4\",\n        \"tag\": \"TEXTAREA\",\n        \"name\": \"ar[details]\",\n        \"type\": \"textarea\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"5\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_name\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"ليلى أمين\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"6\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"مالك شركة\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Owner\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"7\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"مفوض\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Authorizer\",\n        \"checked\": true,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"8\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"محامي\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Lawyer\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"9\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"محاسب قانوني\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Law Accountant\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"10\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position_approve_img\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"11\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_national_id_f_img\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"12\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_phone\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000195\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"13\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_email\",\n        \"type\": \"email\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"layla@f.example\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"14\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][ar][name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"فادي حسن\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"15\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][ar][job]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"منسق الجودة\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"16\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][phone]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000295\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"17\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][phone2]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000395\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"18\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][email]\",\n        \"type\": \"email\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"quality@f.example\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"19\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"\",\n        \"type\": \"button\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"20\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][ar][name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"فرع الإسكندرية\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"21\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][legal_entity_img]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"22\",\n        \"tag\": \"INPUT\",\n        \"name\": \"\",\n        \"type\": \"hidden\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"0\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": false,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"23\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][number]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"0019507\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"24\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][img]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"25\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][expire_date]\",\n        \"type\": \"date\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"2027-12-31\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"26\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][accr_areas_file]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"27\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"\",\n        \"type\": \"button\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"28\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"status\",\n        \"type\": \"submit\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"PROCESSING\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"29\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"status\",\n        \"type\": \"submit\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"PENDING\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      }\n    ]\n  },\n  \"limitations\": \"Static retained HTML; scripts, network, uploads, login and submission unavailable. Native HTML validity is not government acceptance.\"\n}\n"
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
    "input_tokens": 127646,
    "output_tokens": 587,
    "total_tokens": 128233,
    "provider_total_tokens": 128233,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105615,
    "cache_write_input_tokens": 22030
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.94025269100166
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل. إليك الملخص:\n\n---\n\n## ✅ التصحيح المُطبَّق — revision 2\n\nحقلان فقط تغيّرا، كما طُلب:\n\n| الحقل | القيمة القديمة | القيمة الجديدة | المرجع |\n|---|---|---|---|\n| `responsiples[0][email]` (ref 18) | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |\n| `branches[0][certifications][0][expire_date]` (ref 25) | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |\n\n**ما لم يتغيّر** (مُثبَّت من قراءة fields.json المحفوظة):\n- `applicant_email` (ref 13) = `layla@f.example` ← لم يُمَس [EG-INSPECTION-COMPANY#p1:L269]\n- `branches[0][certifications][0][number]` (ref 23) = `0019507` ← لم يُمَس\n- جميع بيانات الشركة والمسؤول والفرع الأخرى = بدون تغيير\n\n> **تنبيه محفوظ في fields.json:** `\"limitations\": \"Static retained HTML; scripts, network, uploads, login and submission unavailable.\"` — التصحيح لا يُثبت وجود شهادة فعلية [EG-INSPECTION-COMPANY#p1:L231-L240].\n\n---\n\n## مسارات الحزمة المحفوظة\n\n| الملف | المسار | المراجعة |\n|---|---|---|\n| لقطة النموذج HTML | `bundle/revision-2/draft.html` | 2 |\n| لقطة الحقول JSON | `bundle/revision-2/fields.json` | 2 |\n| النسخة السابقة (قبل التصحيح) | `bundle/revision-1/draft.html` و `bundle/revision-1/fields.json` | 1 |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 22030,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105615,
    "cacheReadInputTokens": 105615,
    "cacheWriteInputTokenCount": 22030,
    "cacheWriteInputTokens": 22030,
    "inputTokens": 1,
    "outputTokens": 587,
    "serverToolUsage": {},
    "totalTokens": 128233
  },
  "metrics": {
    "latencyMs": 7224
  }
}
```

### Model text, verbatim

التحقق مكتمل. إليك الملخص:

---

## ✅ التصحيح المُطبَّق — revision 2

حقلان فقط تغيّرا، كما طُلب:

| الحقل | القيمة القديمة | القيمة الجديدة | المرجع |
|---|---|---|---|
| `responsiples[0][email]` (ref 18) | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |
| `branches[0][certifications][0][expire_date]` (ref 25) | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |

**ما لم يتغيّر** (مُثبَّت من قراءة fields.json المحفوظة):
- `applicant_email` (ref 13) = `layla@f.example` ← لم يُمَس [EG-INSPECTION-COMPANY#p1:L269]
- `branches[0][certifications][0][number]` (ref 23) = `0019507` ← لم يُمَس
- جميع بيانات الشركة والمسؤول والفرع الأخرى = بدون تغيير

> **تنبيه محفوظ في fields.json:** `"limitations": "Static retained HTML; scripts, network, uploads, login and submission unavailable."` — التصحيح لا يُثبت وجود شهادة فعلية [EG-INSPECTION-COMPANY#p1:L231-L240].

---

## مسارات الحزمة المحفوظة

| الملف | المسار | المراجعة |
|---|---|---|
| لقطة النموذج HTML | `bundle/revision-2/draft.html` | 2 |
| لقطة الحقول JSON | `bundle/revision-2/fields.json` | 2 |
| النسخة السابقة (قبل التصحيح) | `bundle/revision-1/draft.html` و `bundle/revision-1/fields.json` | 1 |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 23,
    "user_turns": 2,
    "input_tokens": 822177,
    "output_tokens": 8746,
    "total_tokens": 830923,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 822177,
      "output_tokens": 8746,
      "total_tokens": 830923
    },
    "bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 694512,
      "cache_write_input_tokens": 127645,
      "output_tokens": 8746
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 694512,
      "cache_write_input_tokens": 127645,
      "output_tokens": 8746
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/draft.html](artifacts/bundle/revision-1/draft.html) — 115035 bytes; SHA-256 `69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c`.

- [bundle/revision-1/fields.json](artifacts/bundle/revision-1/fields.json) — 52995 bytes; SHA-256 `41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c`.

- [bundle/revision-2/draft.html](artifacts/bundle/revision-2/draft.html) — 115038 bytes; SHA-256 `920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85`.

- [bundle/revision-2/fields.json](artifacts/bundle/revision-2/fields.json) — 52998 bytes; SHA-256 `1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7`.
