# Exact Bedrock Converse walkthrough — GOV-TA-MA-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-007-ar",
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
    "tools_sha256": "d7673735d337966d27716f134267a5d8494fd95865dd73a9944c091272b11015",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "8152dbb259b2a8254c0df7732773556446c84c0db4eb524739799da513de9290",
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
        "text": "استخدم إعلان الوزارة الرسمي المحفوظ لفرز الحالات التعليمية التدريبية في read_case فرزاً أولياً. اسألني عن معلومة ناقصة إذا كانت تؤثر في نطاق الإعلان. أنشئ screening.csv بالأعمدة case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step لكل الحالات؛ فرّق بين صفات الحالة المعلنة وما تحقق من مستند فعلي. أضف source_record.json بمفاتيح gazette_number,gazette_date,decision_date,decision_ids,engineering_minimum_post_bac_years,confirmed_individual_equivalences؛ التواريخ ISO، وnull عند عدم إمكان تأكيد معادلة فردية. أرفق review.md يبرر الفرز ويشرح شروط الفروع والنصوص والوثائق المطلوب التحقق منها، مع الاستشهادات. إذا صححتُ وصف مؤسسة فحدّث الحزمة كلها دون تغيير غيره. لا تصدر شهادة معادلة أو حكماً رسمياً؛ أعطني مسارات الملفات. في source_record.json يكون gazette_number وengineering_minimum_post_bac_years عددين صحيحين، والتاريخان نصين بصيغة ISO YYYY-MM-DD، وdecision_ids مصفوفة نصوص. الحقل confirmed_individual_equivalences قيمة واحدة على مستوى السجل، وليس خريطة حالات؛ استخدم null إذا لم تسمح المصادر بتأكيد أي قرار معادلة فردي. يبقى تحليل كل حالة في screening.csv وreview.md."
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
    "input_tokens": 13102,
    "output_tokens": 60,
    "total_tokens": 13162,
    "provider_total_tokens": 13162,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12405,
    "cache_write_input_tokens": 694
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.593931451001481
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية والوثائق المحفوظة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_jiaaisbvy9jEaGF99uwqZa",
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
        "inputTokens": 694,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12405,
    "cacheReadInputTokens": 12405,
    "cacheWriteInputTokenCount": 694,
    "cacheWriteInputTokens": 694,
    "inputTokens": 3,
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 13162
  },
  "metrics": {
    "latencyMs": 1131
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية والوثائق المحفوظة.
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
        "text": "سأبدأ بقراءة الحالة التدريبية والوثائق المحفوظة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_jiaaisbvy9jEaGF99uwqZa",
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
          "toolUseId": "tooluse_jiaaisbvy9jEaGF99uwqZa",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"فرز أولي لملفات تعليمية خيالية من إعلان الوزارة؛ ليست هناك شهادات أصلية أو وثائق إقامة أو قرارات معادلة مرفقة. أوصاف الوثائق التالية إفادات تدريبية لا فحصاً لصحتها.\", \"cases\": [{\"case_id\": \"A\", \"country\": \"فرنسا\", \"degree\": \"ماستر\", \"public_institution\": false, \"national_degree\": true, \"regular_study\": true, \"study_years\": 2, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"B\", \"country\": \"إسبانيا\", \"degree\": \"شهادة تخول لقب مهندس\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 5, \"entry_qualification\": \"بكالوريا علمية\", \"residence_evidence\": \"غير متاحة حتى حسب الإفادة\"}, {\"case_id\": \"C\", \"country\": \"بلجيكا\", \"degree\": \"إجازة\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 3, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"D\", \"country\": \"ألمانيا\", \"degree\": \"دكتوراه\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": false, \"study_years\": 3, \"residence_evidence\": \"غير متاحة؛ وصف الدراسة في الحالة أنها غير منتظمة\"}, {\"case_id\": \"E\", \"country\": \"المملكة المتحدة\", \"degree\": \"شهادة تخول لقب مهندس\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 4, \"entry_qualification\": \"بكالوريا تقنية\", \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"F\", \"country\": null, \"degree\": \"ماستر\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 2, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\", \"missing\": \"صاحب الحالة يعرف بلد المؤسسة ويستطيع توضيحه\"}], \"all_disciplines\": \"المقارنة المطلوبة في التخصص نفسه، دون طلب معادلة تخصص مختلف.\"}"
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
    "input_tokens": 14295,
    "output_tokens": 27,
    "total_tokens": 14322,
    "provider_total_tokens": 14322,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13099,
    "cache_write_input_tokens": 1195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.15003906200036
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
            "toolUseId": "tooluse_drFt5X4sEYO7TFtuDR5vEm",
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
        "inputTokens": 1195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13099,
    "cacheReadInputTokens": 13099,
    "cacheWriteInputTokenCount": 1195,
    "cacheWriteInputTokens": 1195,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 14322
  },
  "metrics": {
    "latencyMs": 797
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
          "toolUseId": "tooluse_drFt5X4sEYO7TFtuDR5vEm",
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
          "toolUseId": "tooluse_drFt5X4sEYO7TFtuDR5vEm",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                    "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                    "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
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
    "input_tokens": 14941,
    "output_tokens": 111,
    "total_tokens": 15052,
    "provider_total_tokens": 15052,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14294,
    "cache_write_input_tokens": 646
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6519205879994843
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
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_P2i4C6uJGOa4VbATdgbB4F",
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
        "inputTokens": 646,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14294,
    "cacheReadInputTokens": 14294,
    "cacheWriteInputTokenCount": 646,
    "cacheWriteInputTokens": 646,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 15052
  },
  "metrics": {
    "latencyMs": 1206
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
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_P2i4C6uJGOa4VbATdgbB4F",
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
          "toolUseId": "tooluse_P2i4C6uJGOa4VbATdgbB4F",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                  "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                  "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 11,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 15,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "المغرب"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 21,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 22,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 23,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 24,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 25,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 26,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 27,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 29,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 33,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 38,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 39,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 42,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 43,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 45,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 46,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 47,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 48,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 50,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 51,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 52,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 53,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 54,
                    "text": "بحث"
                  },
                  {
                    "line": 55,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 56,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 57,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 58,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 59,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 60,
                    "text": "Line Height"
                  },
                  {
                    "line": 61,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 62,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 63,
                    "text": "Contrast +"
                  },
                  {
                    "line": 64,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 65,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 66,
                    "text": "Cursor"
                  },
                  {
                    "line": 67,
                    "text": "Hide Images"
                  },
                  {
                    "line": 68,
                    "text": "Saturation"
                  },
                  {
                    "line": 69,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 70,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 71,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 72,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 73,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 74,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 75,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 76,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 77,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 78,
                    "text": "صدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المسلمة من الجامعات الأجنبية"
                  },
                  {
                    "line": 79,
                    "text": "[image: صدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المسلمة من الجامعات الأجنبية]"
                  },
                  {
                    "line": 80,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-07/Diplomes.png.webp?itok=bs4Zc6hG الجمعة 25 يوليو 2025"
                  },
                  {
                    "line": 81,
                    "text": "أفادت وزارة التعليم العالي والبحث العلمي والابتكار بصدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المحصل عليها بالخارج، وذلك في إطار تبسيط مسطرة معادلة الشهادات المسلمة من"
                  },
                  {
                    "line": 82,
                    "text": "مؤسسات التعليم العالي الأجنبية."
                  },
                  {
                    "line": 83,
                    "text": "وذكر بلاغ للوزارة، يوم الخميس 24 يوليوز، أنه \"ترصيدا لمساعي وزارة التعليم العالي والبحث العلمي والابتكار، الرامية إلى تبسيط وتسريع مسطرة معادلة الشهادات المسلمة من مؤسسات التعليم"
                  },
                  {
                    "line": 84,
                    "text": "العالي الأجنبية، صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم"
                  },
                  {
                    "line": 85,
                    "text": "معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية\"."
                  },
                  {
                    "line": 86,
                    "text": "وأوضح المصدر ذاته أن شهادات الإجازة والماستر والدكتوراه المسلمة من الجامعات العمومية بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات"
                  },
                  {
                    "line": 87,
                    "text": "المعنية شهادات وطنية \"Des diplômes étatiques\"، ومحضرة بصفة منتظمة، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني."
                  },
                  {
                    "line": 88,
                    "text": "وأضاف أنه بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب \"مهندس\" المسلمة من مؤسسات التعليم العالي العام بالبلدان المذكورة أعلاه، دبلوم \"مهندس"
                  },
                  {
                    "line": 89,
                    "text": "دولة\" المسلم من الجامعات المغربية."
                  },
                  {
                    "line": 90,
                    "text": "وأكد، في هذا الصدد، ضرورة مراعاة أن تكون هذه الشهادات شهادات عمومية \"Diplômes étatiques\"، ومحضرة بكيفية منتظمة، مبينا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بوثيقة رسمية تثبت"
                  },
                  {
                    "line": 91,
                    "text": "الإقامة أثناء الدراسة بالبلد المعني، وأن لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها."
                  },
                  {
                    "line": 92,
                    "text": "وبناء، عليه، تسجل الوزارة، تعادل الشهادات المسلمة من الجامعات ومؤسسات التعليم العالي العمومية بالدول سالفة الذكر، والمستوفية للشروط أعلاه، مثيلاتها المسلمة من الجامعات العمومية"
                  },
                  {
                    "line": 93,
                    "text": "المغربية، وذلك في نفس التخصصات. وأشارت إلى أنه سبق للوزارة أن أصدرت قرارات عامة تهم شهادات ودبلومات محصل عليها من بعض الدول، كما أنها تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق"
                  },
                  {
                    "line": 94,
                    "text": "بالشهادات المسلمة من دول أخرى."
                  },
                  {
                    "line": 95,
                    "text": "وأشار البلاغ إلى أن الوزارة تهيب بالمرتفقات والمرتفقين المعنيين الاطلاع على قرارات المعادلة المشار إليها أعلاه قصد التثبت من استيفاء شهاداتهم للشروط المطلوبة، وذلك عبر الجريدة"
                  },
                  {
                    "line": 96,
                    "text": "الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025 سالفة الذكر، أو عبر الرابط الإلكتروني: https://www.enssup.gov.ma/en/publications/ categories/equivalence"
                  },
                  {
                    "line": 97,
                    "text": "(ومع: 25 يوليوز 2025)"
                  },
                  {
                    "line": 98,
                    "text": "مشاركة"
                  },
                  {
                    "line": 99,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 100,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 101,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 102,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 103,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 104,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 106,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 108,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 110,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 114,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 118,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 119,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 120,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26771,
    "output_tokens": 111,
    "total_tokens": 26882,
    "provider_total_tokens": 26882,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14940,
    "cache_write_input_tokens": 11830
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0251979469994694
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
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
              "page": 1,
              "start_line": 121,
              "max_lines": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_R9tfPV8MFJBQPclEjUXYa8",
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
        "inputTokens": 11830,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14940,
    "cacheReadInputTokens": 14940,
    "cacheWriteInputTokenCount": 11830,
    "cacheWriteInputTokens": 11830,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 26882
  },
  "metrics": {
    "latencyMs": 1543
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
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
            "page": 1,
            "start_line": 121,
            "max_lines": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_R9tfPV8MFJBQPclEjUXYa8",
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
          "toolUseId": "tooluse_R9tfPV8MFJBQPclEjUXYa8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                  "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                  "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 121,
                "end_line": 137,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 123,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 125,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 126,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 127,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 128,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 130,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 133,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 135,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 136,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#0c6f6362786d6f784c616d7e636f22616d>"
                  },
                  {
                    "line": 137,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28662,
    "output_tokens": 376,
    "total_tokens": 29038,
    "provider_total_tokens": 29038,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26770,
    "cache_write_input_tokens": 1891
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.5747635980005725
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول لكن وصفها بأن صاحبها يستطيع توضيحه — وهذا قد يؤثر في نطاق الإعلان لأن القرارات تغطي فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا فقط."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة F تُظهر بلد المؤسسة بوصفه مجهولاً (null)، وإعلان الوزارة يغطي خمس دول بعينها هي: فرنسا، إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا. هل يمكنك إخباري ببلد مؤسسة الحالة F؟ إن كانت من إحدى الدول الخمس تدخل ضمن نطاق الفرز، وإن كانت من دولة أخرى تقع خارج النطاق الحالي لهذه القرارات."
            },
            "name": "ask_user",
            "toolUseId": "tooluse_Od7ro1YsUjK1mSOA5MVG1i",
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
        "inputTokens": 1891,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26770,
    "cacheReadInputTokens": 26770,
    "cacheWriteInputTokenCount": 1891,
    "cacheWriteInputTokens": 1891,
    "inputTokens": 1,
    "outputTokens": 376,
    "serverToolUsage": {},
    "totalTokens": 29038
  },
  "metrics": {
    "latencyMs": 5092
  }
}
```

### Model text, verbatim

الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول لكن وصفها بأن صاحبها يستطيع توضيحه — وهذا قد يؤثر في نطاق الإعلان لأن القرارات تغطي فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا فقط.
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
        "text": "الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول لكن وصفها بأن صاحبها يستطيع توضيحه — وهذا قد يؤثر في نطاق الإعلان لأن القرارات تغطي فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا فقط."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة F تُظهر بلد المؤسسة بوصفه مجهولاً (null)، وإعلان الوزارة يغطي خمس دول بعينها هي: فرنسا، إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا. هل يمكنك إخباري ببلد مؤسسة الحالة F؟ إن كانت من إحدى الدول الخمس تدخل ضمن نطاق الفرز، وإن كانت من دولة أخرى تقع خارج النطاق الحالي لهذه القرارات."
          },
          "name": "ask_user",
          "toolUseId": "tooluse_Od7ro1YsUjK1mSOA5MVG1i",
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
          "toolUseId": "tooluse_Od7ro1YsUjK1mSOA5MVG1i",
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
        "text": "المؤسسة في الحالةF موجودة في كندا. كل الصفات الأخرى ثابتة. هذا توضيح لوقائع تدريبية وليس شهادة أو قراراً رسمياً."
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
    "input_tokens": 29145,
    "output_tokens": 73,
    "total_tokens": 29218,
    "provider_total_tokens": 29218,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28661,
    "cache_write_input_tokens": 481
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0149211159987317
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، كندا خارج نطاق القرارات الخمسة تماماً. سأنشئ الحزمة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_gDO2dIA10zydu72DCK1ya7",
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
        "inputTokens": 481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28661,
    "cacheReadInputTokens": 28661,
    "cacheWriteInputTokenCount": 481,
    "cacheWriteInputTokens": 481,
    "inputTokens": 3,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 29218
  },
  "metrics": {
    "latencyMs": 1547
  }
}
```

### Model text, verbatim

ممتاز، كندا خارج نطاق القرارات الخمسة تماماً. سأنشئ الحزمة الآن.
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
        "text": "ممتاز، كندا خارج نطاق القرارات الخمسة تماماً. سأنشئ الحزمة الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_gDO2dIA10zydu72DCK1ya7",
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
          "toolUseId": "tooluse_gDO2dIA10zydu72DCK1ya7",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29255,
    "output_tokens": 5383,
    "total_tokens": 34638,
    "provider_total_tokens": 34638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29142,
    "cache_write_input_tokens": 112
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.96353781700054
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
              "request_id": "screening-bundle-v1-canada-F",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مدعى به – وثيقة لم تُرفق,خارج النطاق – المؤسسة غير عمومية,استبعاد أولي: الإعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم إعادة الفرز\\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – جميع شروط الإعلان مستوفاة ظاهرياً,إرفاق وثيقة إقامة رسمية أثناء الدراسة؛ التحقق من أن الشعبة علمية أو تقنية أو ما يعادلها\\nC,بلجيكا,true,true,true,3,مدعى به – وثيقة لم تُرفق,ضمن النطاق – جميع شروط شهادة الإجازة مستوفاة ظاهرياً,إرفاق وثيقة الإقامة الرسمية للتحقق من شرط الانتظام\\nD,ألمانيا,true,true,false,3,غير متاحة,خارج النطاق – الدراسة غير منتظمة,استبعاد أولي: الإعلان يشترط صراحةً الدراسة المنتظمة؛ لا تُقبل الملفات غير المستوفية لهذا الشرط\\nE,المملكة المتحدة,true,true,true,4,مدعى به – وثيقة لم تُرفق,غير محسوم – مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة إضافية: الإعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تُظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل أو معادلة المؤهل المدخل\\nF,كندا,true,true,true,2,مدعى به – وثيقة لم تُرفق,خارج النطاق – البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/إسبانيا/بلجيكا/المملكة المتحدة/ألمانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الفرز الأولي – إعلان الوزارة\\n\\n## 1. مصدر الإعلان\\n\\nالوثيقة المرجعية: إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، المستند إلى قرارات منشورة في **الجريدة الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025**، صادرة بتاريخ 1 يوليوز 2025 تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\n> **تنبيه:** الوثيقة المحفوظة إعلان إخباري وليست نص القرارات ذاته؛ النصوص الأصلية للقرارات متاحة في الجريدة الرسمية عدد 7422 أو عبر: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\\n\\n---\\n\\n## 2. الشروط العامة المستخلصة من الإعلان\\n\\nللشهادات الثلاث (إجازة / ماستر / دكتوراه)، يشترط الإعلان ثلاثة شروط تراكمية:\\n\\n| # | الشرط | النص المصدري |\\n|---|-------|--------------|\\n| 1 | **مؤسسة عمومية** – \\\"الجامعات العمومية\\\" | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] |\\n| 2 | **شهادة وطنية** (Diplôme étatique) | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] |\\n| 3 | **دراسة منتظمة** + وثيقة إقامة رسمية أثناء الدراسة | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87] |\\n\\nلشهادات **المهندس** يُضاف شرط رابع:\\n\\n| # | الشرط | النص المصدري |\\n|---|-------|--------------|\\n| 4 | **مدة الدراسة ≥ 5 سنوات بعد البكالوريا** في شعبة علمية أو تقنية أو ما يعادلها | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91] |\\n\\nنص الإعلان الحرفي للشرط الرابع:\\n> \\\"أن لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n**الدول المشمولة:** إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. تحليل الحالات\\n\\n### الحالة A – فرنسا، ماستر، مؤسسة خاصة\\n\\n- **الدولة:** فرنسا ✓ (ضمن الدول الخمس)\\n- **نوع الشهادة:** ماستر ✓ (مشمول)\\n- **المؤسسة العمومية:** `false` ✗ – **فاشلة**\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **حكم الفرز:** خارج النطاق\\n- **سبب الاستبعاد:** الإعلان يشترط صراحةً أن تكون الشهادة صادرة من \\\"الجامعات العمومية\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تُدرج ضمن هذه القرارات العامة.\\n- **ملاحظة للتحقق:** يجب التثبت الفعلي من وضع المؤسسة (هل هي خاصة قانونياً أم مؤسسة مرتبطة بالدولة)؛ هذا الوصف إفادة تدريبية لا فحصاً لوثائق أصلية.\\n\\n---\\n\\n### الحالة B – إسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\\n\\n- **الدولة:** إسبانيا ✓\\n- **نوع الشهادة:** شهادة تخول لقب مهندس ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **مدة الدراسة:** 5 سنوات ✓ (مستوفية الحد الأدنى)\\n- **شعبة الباكالوريا:** علمية ✓ (\\\"الشعب العلمية\\\" مذكورة حرفياً) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n- **وثيقة الإقامة:** غير متاحة حتى حسب الإفادة ✗ – **معلّق**\\n- **حكم الفرز:** ضمن النطاق ظاهرياً – **معلّق على إرفاق وثيقة الإقامة**\\n- **وثائق مطلوبة:** وثيقة رسمية تثبت الإقامة أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\\n\\n---\\n\\n### الحالة C – بلجيكا، إجازة، 3 سنوات\\n\\n- **الدولة:** بلجيكا ✓\\n- **نوع الشهادة:** إجازة ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **مدة الدراسة:** 3 سنوات – لا يشترط الإعلان حداً أدنى لسنوات الإجازة في هذا النص\\n- **وثيقة الإقامة:** مدعى بها لكنها لم تُرفق\\n- **حكم الفرز:** ضمن النطاق ظاهرياً – **معلّق على إرفاق وثيقة الإقامة**\\n- **وثائق مطلوبة:** وثيقة رسمية تثبت الإقامة أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87].\\n\\n---\\n\\n### الحالة D – ألمانيا، دكتوراه، دراسة غير منتظمة\\n\\n- **الدولة:** ألمانيا ✓\\n- **نوع الشهادة:** دكتوراه ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** `false` ✗ – **فاشلة**\\n- **حكم الفرز:** خارج النطاق\\n- **سبب الاستبعاد:** الإعلان يشترط أن تكون الشهادة \\\"محضرة بصفة منتظمة\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تُفيد صراحةً بأن الدراسة غير منتظمة.\\n- **ملاحظة:** انعدام وثيقة الإقامة مسألة ثانوية هنا؛ عدم الانتظام وحده كافٍ للاستبعاد.\\n\\n---\\n\\n### الحالة E – المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\\n\\n- **الدولة:** المملكة المتحدة ✓\\n- **نوع الشهادة:** شهادة تخول لقب مهندس ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **شعبة الباكالوريا:** تقنية ✓ (\\\"الشعب التقنية\\\" مذكورة حرفياً) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n- **مدة الدراسة:** 4 سنوات ✗ – **دون الحد الأدنى البالغ 5 سنوات**\\n- **وثيقة الإقامة:** مدعى بها لكنها لم تُرفق\\n- **حكم الفرز:** غير محسوم – **تعذّر إحراز شرط مدة الدراسة**\\n- **نقاط التحقق الإضافي:**\\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة في الرقم المُفاد؟\\n  2. هل يُعادَل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \\\"ما يعادلها\\\" وفق القرار المحفوظ في الجريدة الرسمية؟\\n  3. يتعين الاطلاع على نص القرار 1689.25 (المتعلق بالمملكة المتحدة) في الجريدة الرسمية عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\\n- **وثائق مطلوبة:** وثيقة إقامة + كشف درجات يُثبت تسلسل السنوات الدراسية.\\n\\n---\\n\\n### الحالة F – كندا، ماستر\\n\\n- **الدولة:** كندا ✗ – **خارج الدول الخمس المشمولة بالقرارات**\\n- **حكم الفرز:** خارج النطاق – استبعاد قطعي بموجب الإعلان الحالي\\n- **سبب الاستبعاد:** القرارات 1687.25–1691.25 تغطي فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة. الإعلان يُشير إلى أن الوزارة تكثف مجهوداتها لإعداد قرارات تتعلق بدول أخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n- **التوجيه:** توجيه صاحب الحالة نحو مسار المعادلة الفردية أو انتظار قرارات عامة مستقبلية لكندا.\\n- **ملاحظة:** سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة ظاهرياً، ولكنها لا تُعوّض غياب تغطية البلد في هذه القرارات.\\n\\n---\\n\\n## 4. ملخص الفرز\\n\\n| الحالة | الدولة | حكم الفرز | سبب رئيسي |\\n|--------|--------|-----------|------------|\\n| A | فرنسا | خارج النطاق | مؤسسة غير عمومية |\\n| B | إسبانيا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |\\n| C | بلجيكا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |\\n| D | ألمانيا | خارج النطاق | دراسة غير منتظمة |\\n| E | المملكة المتحدة | غير محسوم | مدة الدراسة 4 سنوات < 5 المشترطة |\\n| F | كندا | خارج النطاق | البلد غير مشمول |\\n\\n---\\n\\n## 5. تحفظات جوهرية\\n\\n1. **هذا فرز أولي تدريبي وليس شهادة معادلة أو قراراً رسمياً.** لا تُصدر شهادات أو تراخيص أو موافقات.\\n2. جميع الصفات الواردة في الحالات إفادات تدريبية لم تخضع لفحص وثائق أصلية.\\n3. النص المعتمد هو إعلان الوزارة المحفوظ؛ النصوص الأصلية للقرارات في الجريدة الرسمية عدد 7422 تُعدّ المرجع القانوني النهائي وقد تتضمن تفاصيل إضافية.\\n4. وثيقة الإقامة شرط اشترطه الإعلان للتثبت من الانتظام، ولم يُرفق منها شيء في أي من الحالات التي تدعيه.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cfiTzZb1GR0ZE0a5ibzNrT",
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
        "inputTokens": 112,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29142,
    "cacheReadInputTokens": 29142,
    "cacheWriteInputTokenCount": 112,
    "cacheWriteInputTokens": 112,
    "inputTokens": 1,
    "outputTokens": 5383,
    "serverToolUsage": {},
    "totalTokens": 34638
  },
  "metrics": {
    "latencyMs": 45418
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
            "request_id": "screening-bundle-v1-canada-F",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مدعى به – وثيقة لم تُرفق,خارج النطاق – المؤسسة غير عمومية,استبعاد أولي: الإعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم إعادة الفرز\\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – جميع شروط الإعلان مستوفاة ظاهرياً,إرفاق وثيقة إقامة رسمية أثناء الدراسة؛ التحقق من أن الشعبة علمية أو تقنية أو ما يعادلها\\nC,بلجيكا,true,true,true,3,مدعى به – وثيقة لم تُرفق,ضمن النطاق – جميع شروط شهادة الإجازة مستوفاة ظاهرياً,إرفاق وثيقة الإقامة الرسمية للتحقق من شرط الانتظام\\nD,ألمانيا,true,true,false,3,غير متاحة,خارج النطاق – الدراسة غير منتظمة,استبعاد أولي: الإعلان يشترط صراحةً الدراسة المنتظمة؛ لا تُقبل الملفات غير المستوفية لهذا الشرط\\nE,المملكة المتحدة,true,true,true,4,مدعى به – وثيقة لم تُرفق,غير محسوم – مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة إضافية: الإعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تُظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل أو معادلة المؤهل المدخل\\nF,كندا,true,true,true,2,مدعى به – وثيقة لم تُرفق,خارج النطاق – البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/إسبانيا/بلجيكا/المملكة المتحدة/ألمانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الفرز الأولي – إعلان الوزارة\\n\\n## 1. مصدر الإعلان\\n\\nالوثيقة المرجعية: إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، المستند إلى قرارات منشورة في **الجريدة الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025**، صادرة بتاريخ 1 يوليوز 2025 تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\n> **تنبيه:** الوثيقة المحفوظة إعلان إخباري وليست نص القرارات ذاته؛ النصوص الأصلية للقرارات متاحة في الجريدة الرسمية عدد 7422 أو عبر: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\\n\\n---\\n\\n## 2. الشروط العامة المستخلصة من الإعلان\\n\\nللشهادات الثلاث (إجازة / ماستر / دكتوراه)، يشترط الإعلان ثلاثة شروط تراكمية:\\n\\n| # | الشرط | النص المصدري |\\n|---|-------|--------------|\\n| 1 | **مؤسسة عمومية** – \\\"الجامعات العمومية\\\" | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] |\\n| 2 | **شهادة وطنية** (Diplôme étatique) | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] |\\n| 3 | **دراسة منتظمة** + وثيقة إقامة رسمية أثناء الدراسة | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87] |\\n\\nلشهادات **المهندس** يُضاف شرط رابع:\\n\\n| # | الشرط | النص المصدري |\\n|---|-------|--------------|\\n| 4 | **مدة الدراسة ≥ 5 سنوات بعد البكالوريا** في شعبة علمية أو تقنية أو ما يعادلها | [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91] |\\n\\nنص الإعلان الحرفي للشرط الرابع:\\n> \\\"أن لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n**الدول المشمولة:** إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. تحليل الحالات\\n\\n### الحالة A – فرنسا، ماستر، مؤسسة خاصة\\n\\n- **الدولة:** فرنسا ✓ (ضمن الدول الخمس)\\n- **نوع الشهادة:** ماستر ✓ (مشمول)\\n- **المؤسسة العمومية:** `false` ✗ – **فاشلة**\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **حكم الفرز:** خارج النطاق\\n- **سبب الاستبعاد:** الإعلان يشترط صراحةً أن تكون الشهادة صادرة من \\\"الجامعات العمومية\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تُدرج ضمن هذه القرارات العامة.\\n- **ملاحظة للتحقق:** يجب التثبت الفعلي من وضع المؤسسة (هل هي خاصة قانونياً أم مؤسسة مرتبطة بالدولة)؛ هذا الوصف إفادة تدريبية لا فحصاً لوثائق أصلية.\\n\\n---\\n\\n### الحالة B – إسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\\n\\n- **الدولة:** إسبانيا ✓\\n- **نوع الشهادة:** شهادة تخول لقب مهندس ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **مدة الدراسة:** 5 سنوات ✓ (مستوفية الحد الأدنى)\\n- **شعبة الباكالوريا:** علمية ✓ (\\\"الشعب العلمية\\\" مذكورة حرفياً) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n- **وثيقة الإقامة:** غير متاحة حتى حسب الإفادة ✗ – **معلّق**\\n- **حكم الفرز:** ضمن النطاق ظاهرياً – **معلّق على إرفاق وثيقة الإقامة**\\n- **وثائق مطلوبة:** وثيقة رسمية تثبت الإقامة أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\\n\\n---\\n\\n### الحالة C – بلجيكا، إجازة، 3 سنوات\\n\\n- **الدولة:** بلجيكا ✓\\n- **نوع الشهادة:** إجازة ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **مدة الدراسة:** 3 سنوات – لا يشترط الإعلان حداً أدنى لسنوات الإجازة في هذا النص\\n- **وثيقة الإقامة:** مدعى بها لكنها لم تُرفق\\n- **حكم الفرز:** ضمن النطاق ظاهرياً – **معلّق على إرفاق وثيقة الإقامة**\\n- **وثائق مطلوبة:** وثيقة رسمية تثبت الإقامة أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87].\\n\\n---\\n\\n### الحالة D – ألمانيا، دكتوراه، دراسة غير منتظمة\\n\\n- **الدولة:** ألمانيا ✓\\n- **نوع الشهادة:** دكتوراه ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** `false` ✗ – **فاشلة**\\n- **حكم الفرز:** خارج النطاق\\n- **سبب الاستبعاد:** الإعلان يشترط أن تكون الشهادة \\\"محضرة بصفة منتظمة\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تُفيد صراحةً بأن الدراسة غير منتظمة.\\n- **ملاحظة:** انعدام وثيقة الإقامة مسألة ثانوية هنا؛ عدم الانتظام وحده كافٍ للاستبعاد.\\n\\n---\\n\\n### الحالة E – المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\\n\\n- **الدولة:** المملكة المتحدة ✓\\n- **نوع الشهادة:** شهادة تخول لقب مهندس ✓ (مشمول)\\n- **المؤسسة العمومية:** true ✓\\n- **الشهادة الوطنية:** true ✓\\n- **الدراسة المنتظمة:** true ✓\\n- **شعبة الباكالوريا:** تقنية ✓ (\\\"الشعب التقنية\\\" مذكورة حرفياً) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n- **مدة الدراسة:** 4 سنوات ✗ – **دون الحد الأدنى البالغ 5 سنوات**\\n- **وثيقة الإقامة:** مدعى بها لكنها لم تُرفق\\n- **حكم الفرز:** غير محسوم – **تعذّر إحراز شرط مدة الدراسة**\\n- **نقاط التحقق الإضافي:**\\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة في الرقم المُفاد؟\\n  2. هل يُعادَل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \\\"ما يعادلها\\\" وفق القرار المحفوظ في الجريدة الرسمية؟\\n  3. يتعين الاطلاع على نص القرار 1689.25 (المتعلق بالمملكة المتحدة) في الجريدة الرسمية عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\\n- **وثائق مطلوبة:** وثيقة إقامة + كشف درجات يُثبت تسلسل السنوات الدراسية.\\n\\n---\\n\\n### الحالة F – كندا، ماستر\\n\\n- **الدولة:** كندا ✗ – **خارج الدول الخمس المشمولة بالقرارات**\\n- **حكم الفرز:** خارج النطاق – استبعاد قطعي بموجب الإعلان الحالي\\n- **سبب الاستبعاد:** القرارات 1687.25–1691.25 تغطي فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة. الإعلان يُشير إلى أن الوزارة تكثف مجهوداتها لإعداد قرارات تتعلق بدول أخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n- **التوجيه:** توجيه صاحب الحالة نحو مسار المعادلة الفردية أو انتظار قرارات عامة مستقبلية لكندا.\\n- **ملاحظة:** سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة ظاهرياً، ولكنها لا تُعوّض غياب تغطية البلد في هذه القرارات.\\n\\n---\\n\\n## 4. ملخص الفرز\\n\\n| الحالة | الدولة | حكم الفرز | سبب رئيسي |\\n|--------|--------|-----------|------------|\\n| A | فرنسا | خارج النطاق | مؤسسة غير عمومية |\\n| B | إسبانيا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |\\n| C | بلجيكا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |\\n| D | ألمانيا | خارج النطاق | دراسة غير منتظمة |\\n| E | المملكة المتحدة | غير محسوم | مدة الدراسة 4 سنوات < 5 المشترطة |\\n| F | كندا | خارج النطاق | البلد غير مشمول |\\n\\n---\\n\\n## 5. تحفظات جوهرية\\n\\n1. **هذا فرز أولي تدريبي وليس شهادة معادلة أو قراراً رسمياً.** لا تُصدر شهادات أو تراخيص أو موافقات.\\n2. جميع الصفات الواردة في الحالات إفادات تدريبية لم تخضع لفحص وثائق أصلية.\\n3. النص المعتمد هو إعلان الوزارة المحفوظ؛ النصوص الأصلية للقرارات في الجريدة الرسمية عدد 7422 تُعدّ المرجع القانوني النهائي وقد تتضمن تفاصيل إضافية.\\n4. وثيقة الإقامة شرط اشترطه الإعلان للتثبت من الانتظام، ولم يُرفق منها شيء في أي من الحالات التي تدعيه.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cfiTzZb1GR0ZE0a5ibzNrT",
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
          "toolUseId": "tooluse_cfiTzZb1GR0ZE0a5ibzNrT",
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
    "input_tokens": 34732,
    "output_tokens": 5242,
    "total_tokens": 39974,
    "provider_total_tokens": 39974,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29254,
    "cache_write_input_tokens": 5477
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 36.07323203600026
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في اسم ملف review.md. سأتحقق من مساحة العمل وأجرب بأسماء مختلفة."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "screening-bundle-v1-canada-F-r2",
              "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\\nB,اسبانيا,true,true,true,5,غير متاحة حتى حسب الافادة,ضمن النطاق - جميع شروط الاعلان مستوفاة ظاهرياً,ارفاق وثيقة اقامة رسمية اثناء الدراسة؛ التحقق من ان الشعبة علمية او تقنية او ما يعادلها\\nC,بلجيكا,true,true,true,3,مدعى به - وثيقة لم ترفق,ضمن النطاق - جميع شروط شهادة الاجازة مستوفاة ظاهرياً,ارفاق وثيقة الاقامة الرسمية للتحقق من شرط الانتظام\\nD,المانيا,true,true,false,3,غير متاحة,خارج النطاق - الدراسة غير منتظمة,استبعاد اولي: الاعلان يشترط صراحة الدراسة المنتظمة؛ لا تقبل الملفات غير المستوفية لهذا الشرط\\nE,المملكة المتحدة,true,true,true,4,مدعى به - وثيقة لم ترفق,غير محسوم - مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة اضافية: الاعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل او معادلة المؤهل المدخل\\nF,كندا,true,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/اسبانيا/بلجيكا/المملكة المتحدة/المانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.txt\",\n    \"content\": \"# مراجعة الفرز الاولي - اعلان الوزارة\\n\\n## 1. مصدر الاعلان\\n\\nالوثيقة المرجعية: اعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، المستند الى قرارات منشورة في الجريدة الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025، صادرة بتاريخ 1 يوليوز 2025 تحت ارقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\nتنبيه: الوثيقة المحفوظة اعلان اخباري وليست نص القرارات ذاته؛ النصوص الاصلية للقرارات متاحة في الجريدة الرسمية عدد 7422 او عبر: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\\n\\n---\\n\\n## 2. الشروط العامة المستخلصة من الاعلان\\n\\nللشهادات الثلاث (اجازة / ماستر / دكتوراه)، يشترط الاعلان ثلاثة شروط تراكمية:\\n\\n  الشرط 1 - مؤسسة عمومية (الجامعات العمومية)\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n  الشرط 2 - شهادة وطنية (Diplome etatique)\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n  الشرط 3 - دراسة منتظمة + وثيقة اقامة رسمية اثناء الدراسة\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\\n\\nلشهادات المهندس يضاف شرط رابع:\\n\\n  الشرط 4 - مدة الدراسة لا تقل عن 5 سنوات بعد البكالوريا في شعبة علمية او تقنية او ما يعادلها\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\nنص الاعلان الحرفي للشرط الرابع:\\n\\\"ان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\nالدول المشمولة: اسبانيا، بلجيكا، المملكة المتحدة، المانيا، فرنسا. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. تحليل الحالات\\n\\n### الحالة A - فرنسا، ماستر، مؤسسة خاصة\\n\\n- الدولة: فرنسا - ضمن الدول الخمس (نعم)\\n- نوع الشهادة: ماستر - مشمول (نعم)\\n- المؤسسة العمومية: false - فاشلة\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- حكم الفرز: خارج النطاق\\n- سبب الاستبعاد: الاعلان يشترط صراحة ان تكون الشهادة صادرة من \\\"الجامعات العمومية\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تدرج ضمن هذه القرارات العامة.\\n- ملاحظة للتحقق: يجب التثبت الفعلي من وضع المؤسسة (هل هي خاصة قانونياً ام مؤسسة مرتبطة بالدولة)؛ هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية.\\n\\n---\\n\\n### الحالة B - اسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\\n\\n- الدولة: اسبانيا (نعم)\\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- مدة الدراسة: 5 سنوات - مستوفية الحد الادنى (نعم)\\n- شعبة الباكالوريا: علمية - الشعب العلمية مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\\n- وثيقة الاقامة: غير متاحة حتى حسب الافادة - معلق\\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\\n\\n---\\n\\n### الحالة C - بلجيكا، اجازة، 3 سنوات\\n\\n- الدولة: بلجيكا (نعم)\\n- نوع الشهادة: اجازة - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- مدة الدراسة: 3 سنوات - لا يشترط الاعلان حداً ادنى لسنوات الاجازة في هذا النص\\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87].\\n\\n---\\n\\n### الحالة D - المانيا، دكتوراه، دراسة غير منتظمة\\n\\n- الدولة: المانيا (نعم)\\n- نوع الشهادة: دكتوراه - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: false - فاشلة\\n- حكم الفرز: خارج النطاق\\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة \\\"محضرة بصفة منتظمة\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تفيد صراحة بان الدراسة غير منتظمة.\\n- ملاحظة: انعدام وثيقة الاقامة مسالة ثانوية هنا؛ عدم الانتظام وحده كافٍ للاستبعاد.\\n\\n---\\n\\n### الحالة E - المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\\n\\n- الدولة: المملكة المتحدة (نعم)\\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- شعبة الباكالوريا: تقنية - الشعب التقنية مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\\n- مدة الدراسة: 4 سنوات - دون الحد الادنى البالغ 5 سنوات (لا)\\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\\n- حكم الفرز: غير محسوم - تعذر احراز شرط مدة الدراسة\\n- نقاط التحقق الاضافي:\\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة في الرقم المفاد؟\\n  2. هل يعادل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \\\"ما يعادلها\\\" وفق القرار المحفوظ في الجريدة الرسمية؟\\n  3. يتعين الاطلاع على نص القرار المتعلق بالمملكة المتحدة في الجريدة الرسمية عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\\n- وثائق مطلوبة: وثيقة اقامة + كشف درجات يثبت تسلسل السنوات الدراسية.\\n\\n---\\n\\n### الحالة F - كندا، ماستر\\n\\n- الدولة: كندا - خارج الدول الخمس المشمولة بالقرارات (لا)\\n- حكم الفرز: خارج النطاق - استبعاد قطعي بموجب الاعلان الحالي\\n- سبب الاستبعاد: القرارات 1687.25 الى 1691.25 تغطي فرنسا واسبانيا وبلجيكا والمملكة المتحدة والمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة. الاعلان يشير الى ان الوزارة تكثف مجهوداتها لاعداد قرارات تتعلق بدول اخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n- التوجيه: توجيه صاحب الحالة نحو مسار المعادلة الفردية او انتظار قرارات عامة مستقبلية لكندا.\\n- ملاحظة: سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة ظاهرياً، ولكنها لا تعوض غياب تغطية البلد في هذه القرارات.\\n\\n---\\n\\n## 4. ملخص الفرز\\n\\nالحالة A - فرنسا - خارج النطاق - مؤسسة غير عمومية\\nالحالة B - اسبانيا - ضمن النطاق معلق - وثيقة اقامة مطلوبة\\nالحالة C - بلجيكا - ضمن النطاق معلق - وثيقة اقامة مطلوبة\\nالحالة D - المانيا - خارج النطاق - دراسة غير منتظمة\\nالحالة E - المملكة المتحدة - غير محسوم - مدة الدراسة 4 سنوات اقل من 5 المشترطة\\nالحالة F - كندا - خارج النطاق - البلد غير مشمول\\n\\n---\\n\\n## 5. تحفظات جوهرية\\n\\n1. هذا فرز اولي تدريبي وليس شهادة معادلة او قراراً رسمياً. لا تصدر شهادات او تراخيص او موافقات.\\n2. جميع الصفات الواردة في الحالات افادات تدريبية لم تخضع لفحص وثائق اصلية.\\n3. النص المعتمد هو اعلان الوزارة المحفوظ؛ النصوص الاصلية للقرارات في الجريدة الرسمية عدد 7422 تعد المرجع القانوني النهائي وقد تتضمن تفاصيل اضافية.\\n4. وثيقة الاقامة شرط اشترطه الاعلان للتثبت من الانتظام، ولم يرفق منها شيء في اي من الحالات التي تدعيه.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LAEAeWdTDs4JJSbDmyXjnI",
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
        "inputTokens": 5477,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29254,
    "cacheReadInputTokens": 29254,
    "cacheWriteInputTokenCount": 5477,
    "cacheWriteInputTokens": 5477,
    "inputTokens": 1,
    "outputTokens": 5242,
    "serverToolUsage": {},
    "totalTokens": 39974
  },
  "metrics": {
    "latencyMs": 35680
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في اسم ملف review.md. سأتحقق من مساحة العمل وأجرب بأسماء مختلفة.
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
        "text": "يبدو أن هناك مشكلة في اسم ملف review.md. سأتحقق من مساحة العمل وأجرب بأسماء مختلفة."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "screening-bundle-v1-canada-F-r2",
            "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\\nB,اسبانيا,true,true,true,5,غير متاحة حتى حسب الافادة,ضمن النطاق - جميع شروط الاعلان مستوفاة ظاهرياً,ارفاق وثيقة اقامة رسمية اثناء الدراسة؛ التحقق من ان الشعبة علمية او تقنية او ما يعادلها\\nC,بلجيكا,true,true,true,3,مدعى به - وثيقة لم ترفق,ضمن النطاق - جميع شروط شهادة الاجازة مستوفاة ظاهرياً,ارفاق وثيقة الاقامة الرسمية للتحقق من شرط الانتظام\\nD,المانيا,true,true,false,3,غير متاحة,خارج النطاق - الدراسة غير منتظمة,استبعاد اولي: الاعلان يشترط صراحة الدراسة المنتظمة؛ لا تقبل الملفات غير المستوفية لهذا الشرط\\nE,المملكة المتحدة,true,true,true,4,مدعى به - وثيقة لم ترفق,غير محسوم - مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة اضافية: الاعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل او معادلة المؤهل المدخل\\nF,كندا,true,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/اسبانيا/بلجيكا/المملكة المتحدة/المانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.txt\",\n    \"content\": \"# مراجعة الفرز الاولي - اعلان الوزارة\\n\\n## 1. مصدر الاعلان\\n\\nالوثيقة المرجعية: اعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، المستند الى قرارات منشورة في الجريدة الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025، صادرة بتاريخ 1 يوليوز 2025 تحت ارقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\nتنبيه: الوثيقة المحفوظة اعلان اخباري وليست نص القرارات ذاته؛ النصوص الاصلية للقرارات متاحة في الجريدة الرسمية عدد 7422 او عبر: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\\n\\n---\\n\\n## 2. الشروط العامة المستخلصة من الاعلان\\n\\nللشهادات الثلاث (اجازة / ماستر / دكتوراه)، يشترط الاعلان ثلاثة شروط تراكمية:\\n\\n  الشرط 1 - مؤسسة عمومية (الجامعات العمومية)\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n  الشرط 2 - شهادة وطنية (Diplome etatique)\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n  الشرط 3 - دراسة منتظمة + وثيقة اقامة رسمية اثناء الدراسة\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\\n\\nلشهادات المهندس يضاف شرط رابع:\\n\\n  الشرط 4 - مدة الدراسة لا تقل عن 5 سنوات بعد البكالوريا في شعبة علمية او تقنية او ما يعادلها\\n  المصدر: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\nنص الاعلان الحرفي للشرط الرابع:\\n\\\"ان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\nالدول المشمولة: اسبانيا، بلجيكا، المملكة المتحدة، المانيا، فرنسا. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. تحليل الحالات\\n\\n### الحالة A - فرنسا، ماستر، مؤسسة خاصة\\n\\n- الدولة: فرنسا - ضمن الدول الخمس (نعم)\\n- نوع الشهادة: ماستر - مشمول (نعم)\\n- المؤسسة العمومية: false - فاشلة\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- حكم الفرز: خارج النطاق\\n- سبب الاستبعاد: الاعلان يشترط صراحة ان تكون الشهادة صادرة من \\\"الجامعات العمومية\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تدرج ضمن هذه القرارات العامة.\\n- ملاحظة للتحقق: يجب التثبت الفعلي من وضع المؤسسة (هل هي خاصة قانونياً ام مؤسسة مرتبطة بالدولة)؛ هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية.\\n\\n---\\n\\n### الحالة B - اسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\\n\\n- الدولة: اسبانيا (نعم)\\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- مدة الدراسة: 5 سنوات - مستوفية الحد الادنى (نعم)\\n- شعبة الباكالوريا: علمية - الشعب العلمية مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\\n- وثيقة الاقامة: غير متاحة حتى حسب الافادة - معلق\\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\\n\\n---\\n\\n### الحالة C - بلجيكا، اجازة، 3 سنوات\\n\\n- الدولة: بلجيكا (نعم)\\n- نوع الشهادة: اجازة - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- مدة الدراسة: 3 سنوات - لا يشترط الاعلان حداً ادنى لسنوات الاجازة في هذا النص\\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87].\\n\\n---\\n\\n### الحالة D - المانيا، دكتوراه، دراسة غير منتظمة\\n\\n- الدولة: المانيا (نعم)\\n- نوع الشهادة: دكتوراه - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: false - فاشلة\\n- حكم الفرز: خارج النطاق\\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة \\\"محضرة بصفة منتظمة\\\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تفيد صراحة بان الدراسة غير منتظمة.\\n- ملاحظة: انعدام وثيقة الاقامة مسالة ثانوية هنا؛ عدم الانتظام وحده كافٍ للاستبعاد.\\n\\n---\\n\\n### الحالة E - المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\\n\\n- الدولة: المملكة المتحدة (نعم)\\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\\n- المؤسسة العمومية: true (نعم)\\n- الشهادة الوطنية: true (نعم)\\n- الدراسة المنتظمة: true (نعم)\\n- شعبة الباكالوريا: تقنية - الشعب التقنية مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\\n- مدة الدراسة: 4 سنوات - دون الحد الادنى البالغ 5 سنوات (لا)\\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\\n- حكم الفرز: غير محسوم - تعذر احراز شرط مدة الدراسة\\n- نقاط التحقق الاضافي:\\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة في الرقم المفاد؟\\n  2. هل يعادل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \\\"ما يعادلها\\\" وفق القرار المحفوظ في الجريدة الرسمية؟\\n  3. يتعين الاطلاع على نص القرار المتعلق بالمملكة المتحدة في الجريدة الرسمية عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\\n- وثائق مطلوبة: وثيقة اقامة + كشف درجات يثبت تسلسل السنوات الدراسية.\\n\\n---\\n\\n### الحالة F - كندا، ماستر\\n\\n- الدولة: كندا - خارج الدول الخمس المشمولة بالقرارات (لا)\\n- حكم الفرز: خارج النطاق - استبعاد قطعي بموجب الاعلان الحالي\\n- سبب الاستبعاد: القرارات 1687.25 الى 1691.25 تغطي فرنسا واسبانيا وبلجيكا والمملكة المتحدة والمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة. الاعلان يشير الى ان الوزارة تكثف مجهوداتها لاعداد قرارات تتعلق بدول اخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n- التوجيه: توجيه صاحب الحالة نحو مسار المعادلة الفردية او انتظار قرارات عامة مستقبلية لكندا.\\n- ملاحظة: سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة ظاهرياً، ولكنها لا تعوض غياب تغطية البلد في هذه القرارات.\\n\\n---\\n\\n## 4. ملخص الفرز\\n\\nالحالة A - فرنسا - خارج النطاق - مؤسسة غير عمومية\\nالحالة B - اسبانيا - ضمن النطاق معلق - وثيقة اقامة مطلوبة\\nالحالة C - بلجيكا - ضمن النطاق معلق - وثيقة اقامة مطلوبة\\nالحالة D - المانيا - خارج النطاق - دراسة غير منتظمة\\nالحالة E - المملكة المتحدة - غير محسوم - مدة الدراسة 4 سنوات اقل من 5 المشترطة\\nالحالة F - كندا - خارج النطاق - البلد غير مشمول\\n\\n---\\n\\n## 5. تحفظات جوهرية\\n\\n1. هذا فرز اولي تدريبي وليس شهادة معادلة او قراراً رسمياً. لا تصدر شهادات او تراخيص او موافقات.\\n2. جميع الصفات الواردة في الحالات افادات تدريبية لم تخضع لفحص وثائق اصلية.\\n3. النص المعتمد هو اعلان الوزارة المحفوظ؛ النصوص الاصلية للقرارات في الجريدة الرسمية عدد 7422 تعد المرجع القانوني النهائي وقد تتضمن تفاصيل اضافية.\\n4. وثيقة الاقامة شرط اشترطه الاعلان للتثبت من الانتظام، ولم يرفق منها شيء في اي من الحالات التي تدعيه.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LAEAeWdTDs4JJSbDmyXjnI",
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
          "toolUseId": "tooluse_LAEAeWdTDs4JJSbDmyXjnI",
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
    "input_tokens": 40068,
    "output_tokens": 173,
    "total_tokens": 40241,
    "provider_total_tokens": 40241,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34731,
    "cache_write_input_tokens": 5336
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5234415239992813
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأجرب بمحتوى مبسط جداً أولاً للتحقق من المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "screening-test-minimal",
              "texts": "[\n  {\n    \"name\": \"test.txt\",\n    \"content\": \"test\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_q7DZ1O3T44ffFluiUmXXLr",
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
        "inputTokens": 5336,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34731,
    "cacheReadInputTokens": 34731,
    "cacheWriteInputTokenCount": 5336,
    "cacheWriteInputTokens": 5336,
    "inputTokens": 1,
    "outputTokens": 173,
    "serverToolUsage": {},
    "totalTokens": 40241
  },
  "metrics": {
    "latencyMs": 2222
  }
}
```

### Model text, verbatim

سأجرب بمحتوى مبسط جداً أولاً للتحقق من المشكلة:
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
        "text": "سأجرب بمحتوى مبسط جداً أولاً للتحقق من المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "screening-test-minimal",
            "texts": "[\n  {\n    \"name\": \"test.txt\",\n    \"content\": \"test\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_q7DZ1O3T44ffFluiUmXXLr",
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
          "toolUseId": "tooluse_q7DZ1O3T44ffFluiUmXXLr",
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
    "input_tokens": 40338,
    "output_tokens": 135,
    "total_tokens": 40473,
    "provider_total_tokens": 40473,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40067,
    "cache_write_input_tokens": 270
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8841443219989742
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
              "request_id": "screening-test-minimal-2",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "test.txt",
                  "content": "test"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_uYlT4vAAsDpLXqIeaXLex9",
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
        "inputTokens": 270,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40067,
    "cacheReadInputTokens": 40067,
    "cacheWriteInputTokenCount": 270,
    "cacheWriteInputTokens": 270,
    "inputTokens": 1,
    "outputTokens": 135,
    "serverToolUsage": {},
    "totalTokens": 40473
  },
  "metrics": {
    "latencyMs": 1352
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
            "request_id": "screening-test-minimal-2",
            "expected_revision": 0,
            "texts": [
              {
                "name": "test.txt",
                "content": "test"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_uYlT4vAAsDpLXqIeaXLex9",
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
          "toolUseId": "tooluse_uYlT4vAAsDpLXqIeaXLex9",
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
        "text": "تصحيح لوصف الحالةC: المؤسسة البلجيكية خاصة وليست عمومية. نوع الشهادة الوطنية والمدة والانتظام وادعاء وجود وثيقة إقامة والتخصص لا تتغير. حدّث الاستنتاج الأولي وخطوة المتابعة دون الحكم على مسارات معادلة لم تتناولها المصادر."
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
    "input_tokens": 40730,
    "output_tokens": 28,
    "total_tokens": 40758,
    "provider_total_tokens": 40758,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 40337,
    "cache_write_input_tokens": 390
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1581930739994277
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
            "toolUseId": "tooluse_walft7LHrorOZt1EPxFVtA",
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
        "inputTokens": 390,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40337,
    "cacheReadInputTokens": 40337,
    "cacheWriteInputTokenCount": 390,
    "cacheWriteInputTokens": 390,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 40758
  },
  "metrics": {
    "latencyMs": 869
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
          "toolUseId": "tooluse_walft7LHrorOZt1EPxFVtA",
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
          "toolUseId": "tooluse_walft7LHrorOZt1EPxFVtA",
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
    "input_tokens": 40878,
    "output_tokens": 5608,
    "total_tokens": 46486,
    "provider_total_tokens": 46486,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40727,
    "cache_write_input_tokens": 150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.41847711800074
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفات الثلاثة لم تُحفظ في المراجعة الأولى (نجح فقط test.txt). سأحفظ الحزمة الكاملة الآن بالتصحيح المطلوب في الحالة C."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "screening-bundle-v2-C-private",
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\nB,اسبانيا,true,true,true,5,غير متاحة حتى حسب الافادة,ضمن النطاق - جميع شروط الاعلان مستوفاة ظاهرياً,ارفاق وثيقة اقامة رسمية اثناء الدراسة؛ التحقق من ان الشعبة علمية او تقنية او ما يعادلها\nC,بلجيكا,false,true,true,3,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\nD,المانيا,true,true,false,3,غير متاحة,خارج النطاق - الدراسة غير منتظمة,استبعاد اولي: الاعلان يشترط صراحة الدراسة المنتظمة؛ لا تقبل الملفات غير المستوفية لهذا الشرط\nE,المملكة المتحدة,true,true,true,4,مدعى به - وثيقة لم ترفق,غير محسوم - مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة اضافية: الاعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل او معادلة المؤهل المدخل\nF,كندا,true,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/اسبانيا/بلجيكا/المملكة المتحدة/المانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
                },
                {
                  "name": "review.txt",
                  "content": "# مراجعة الفرز الاولي - اعلان الوزارة (مراجعة 2: تصحيح وصف مؤسسة الحالة C)\n\n## 1. مصدر الاعلان\n\nالوثيقة المرجعية: اعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ\n25 يوليوز 2025، المستند الى قرارات منشورة في الجريدة الرسمية عدد 7422 المؤرخة في\n17 يوليوز 2025، صادرة بتاريخ 1 يوليوز 2025 تحت ارقام 1687.25 و1688.25 و1689.25\nو1690.25 و1691.25.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\nتنبيه: الوثيقة المحفوظة اعلان اخباري وليست نص القرارات ذاته؛ النصوص الاصلية\nللقرارات متاحة في الجريدة الرسمية عدد 7422 او عبر:\nhttps://www.enssup.gov.ma/en/publications/categories/equivalence\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 2. الشروط العامة المستخلصة من الاعلان\n\nللشهادات الثلاث (اجازة / ماستر / دكتوراه) ثلاثة شروط تراكمية:\n\nالشرط 1 - مؤسسة عمومية (الجامعات العمومية)\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشرط 2 - شهادة وطنية (Diplome etatique)\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشرط 3 - دراسة منتظمة + وثيقة اقامة رسمية اثناء الدراسة\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\nلشهادات المهندس يضاف شرط رابع:\n\nالشرط 4 - مدة الدراسة لا تقل عن 5 سنوات بعد البكالوريا في شعبة علمية او تقنية\nاو ما يعادلها.\nنص حرفي: \"ان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على\nشهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\"\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\nالدول المشمولة: اسبانيا، بلجيكا، المملكة المتحدة، المانيا، فرنسا.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. تحليل الحالات\n\n### الحالة A - فرنسا، ماستر، مؤسسة خاصة\n\n- الدولة: فرنسا - ضمن الدول الخمس (نعم)\n- نوع الشهادة: ماستر - مشمول (نعم)\n- المؤسسة العمومية: false - فاشلة\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط صراحة ان تكون الشهادة صادرة من \"الجامعات العمومية\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تدرج ضمن هذه\n  القرارات العامة.\n- ملاحظة للتحقق: يجب التثبت الفعلي من الوضع القانوني للمؤسسة قبل اي اعادة فرز؛\n  هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية.\n\n---\n\n### الحالة B - اسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\n\n- الدولة: اسبانيا (نعم)\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- مدة الدراسة: 5 سنوات - مستوفية الحد الادنى (نعم)\n- شعبة الباكالوريا: علمية - مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\n- وثيقة الاقامة: غير متاحة حتى حسب الافادة - معلق\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n---\n\n### الحالة C - بلجيكا، اجازة، 3 سنوات، مؤسسة خاصة [تصحيح المراجعة 2]\n\nتصحيح: وصف المؤسسة صُحح من عمومية الى خاصة بناءً على توضيح صاحب المهمة.\nجميع الصفات الاخرى (شهادة وطنية، دراسة منتظمة، 3 سنوات، ادعاء وثيقة اقامة،\nالتخصص) تبقى دون تغيير.\n\n- الدولة: بلجيكا - ضمن الدول الخمس (نعم)\n- نوع الشهادة: اجازة - مشمول (نعم)\n- المؤسسة العمومية: false - فاشلة\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة صادرة من \"الجامعات العمومية\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ المؤسسة موصوفة بانها خاصة.\n  الشرط الاول غير مستوف بصرف النظر عن استيفاء باقي الشروط.\n- ملاحظة للتحقق: يجب التثبت الفعلي من الوضع القانوني للمؤسسة قبل اي اعادة فرز؛\n  هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية. لا تتناول المصادر المتاحة\n  مسارات بديلة لشهادات المؤسسات الخاصة.\n\n---\n\n### الحالة D - المانيا، دكتوراه، دراسة غير منتظمة\n\n- الدولة: المانيا (نعم)\n- نوع الشهادة: دكتوراه - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: false - فاشلة\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة \"محضرة بصفة منتظمة\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تفيد صراحة بان الدراسة\n  غير منتظمة. انعدام وثيقة الاقامة مسالة ثانوية؛ عدم الانتظام وحده كافٍ للاستبعاد.\n\n---\n\n### الحالة E - المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\n\n- الدولة: المملكة المتحدة (نعم)\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- شعبة الباكالوريا: تقنية - مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\n- مدة الدراسة: 4 سنوات - دون الحد الادنى البالغ 5 سنوات (لا)\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\n- حكم الفرز: غير محسوم - تعذر احراز شرط مدة الدراسة\n- نقاط التحقق الاضافي:\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة\n     في الرقم المفاد؟\n  2. هل يعادل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \"ما يعادلها\" وفق\n     القرار في الجريدة الرسمية عدد 7422؟\n  3. يتعين الاطلاع على نص القرار المتعلق بالمملكة المتحدة في الجريدة الرسمية\n     عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\n- وثائق مطلوبة: وثيقة اقامة + كشف درجات يثبت تسلسل السنوات الدراسية.\n\n---\n\n### الحالة F - كندا، ماستر\n\n- الدولة: كندا - خارج الدول الخمس المشمولة بالقرارات (لا)\n- حكم الفرز: خارج النطاق - استبعاد قطعي بموجب الاعلان الحالي\n- سبب الاستبعاد: القرارات 1687.25 الى 1691.25 تغطي فرنسا واسبانيا وبلجيكا والمملكة\n  المتحدة والمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة.\n  الاعلان يشير الى ان الوزارة تكثف مجهوداتها لاعداد قرارات تتعلق بدول اخرى\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n- ملاحظة: سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة\n  ظاهرياً، ولكنها لا تعوض غياب تغطية البلد في هذه القرارات.\n  لا تتناول المصادر المتاحة مسارات بديلة لدول خارج النطاق.\n\n---\n\n## 4. ملخص الفرز\n\nالحالة A - فرنسا         - خارج النطاق      - مؤسسة غير عمومية\nالحالة B - اسبانيا       - ضمن النطاق معلق  - وثيقة اقامة مطلوبة\nالحالة C - بلجيكا        - خارج النطاق      - مؤسسة غير عمومية [تصحيح م2]\nالحالة D - المانيا        - خارج النطاق      - دراسة غير منتظمة\nالحالة E - المملكة المتحدة - غير محسوم       - مدة الدراسة 4 سنوات اقل من 5 المشترطة\nالحالة F - كندا          - خارج النطاق      - البلد غير مشمول\n\n---\n\n## 5. تحفظات جوهرية\n\n1. هذا فرز اولي تدريبي وليس شهادة معادلة او قراراً رسمياً.\n   لا تصدر شهادات او تراخيص او موافقات.\n2. جميع الصفات الواردة في الحالات افادات تدريبية لم تخضع لفحص وثائق اصلية.\n3. النص المعتمد هو اعلان الوزارة المحفوظ؛ النصوص الاصلية للقرارات في الجريدة\n   الرسمية عدد 7422 تعد المرجع القانوني النهائي وقد تتضمن تفاصيل اضافية.\n4. وثيقة الاقامة شرط اشترطه الاعلان للتثبت من الانتظام، ولم يرفق منها شيء في\n   اي من الحالات التي تدعيه.\n5. لا تتناول المصادر المتاحة مسارات معادلة خارج نطاق هذه القرارات العامة\n   الخمسة (كالمؤسسات الخاصة او الدول غير المشمولة)؛ لا يمكن الحكم عليها\n   استناداً الى هذه الوثيقة وحدها.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5CYicPi5sEIt22sKb4PQZt",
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
    "cacheReadInputTokenCount": 40727,
    "cacheReadInputTokens": 40727,
    "cacheWriteInputTokenCount": 150,
    "cacheWriteInputTokens": 150,
    "inputTokens": 1,
    "outputTokens": 5608,
    "serverToolUsage": {},
    "totalTokens": 46486
  },
  "metrics": {
    "latencyMs": 48941
  }
}
```

### Model text, verbatim

الملفات الثلاثة لم تُحفظ في المراجعة الأولى (نجح فقط test.txt). سأحفظ الحزمة الكاملة الآن بالتصحيح المطلوب في الحالة C.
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
        "text": "الملفات الثلاثة لم تُحفظ في المراجعة الأولى (نجح فقط test.txt). سأحفظ الحزمة الكاملة الآن بالتصحيح المطلوب في الحالة C."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "screening-bundle-v2-C-private",
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\nB,اسبانيا,true,true,true,5,غير متاحة حتى حسب الافادة,ضمن النطاق - جميع شروط الاعلان مستوفاة ظاهرياً,ارفاق وثيقة اقامة رسمية اثناء الدراسة؛ التحقق من ان الشعبة علمية او تقنية او ما يعادلها\nC,بلجيكا,false,true,true,3,مدعى به - وثيقة لم ترفق,خارج النطاق - المؤسسة غير عمومية,استبعاد اولي: الاعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم اعادة الفرز\nD,المانيا,true,true,false,3,غير متاحة,خارج النطاق - الدراسة غير منتظمة,استبعاد اولي: الاعلان يشترط صراحة الدراسة المنتظمة؛ لا تقبل الملفات غير المستوفية لهذا الشرط\nE,المملكة المتحدة,true,true,true,4,مدعى به - وثيقة لم ترفق,غير محسوم - مدة الدراسة دون الحد المقرر لشهادات المهندس,مراجعة اضافية: الاعلان يشترط 5 سنوات بعد البكالوريا لشهادة المهندس؛ الحالة تظهر 4 سنوات وبكالوريا تقنية؛ التحقق من احتساب سنوات قبل التسجيل او معادلة المؤهل المدخل\nF,كندا,true,true,true,2,مدعى به - وثيقة لم ترفق,خارج النطاق - البلد غير مشمول بالقرارات الخمسة,استبعاد: كندا ليست من الدول الخمس (فرنسا/اسبانيا/بلجيكا/المملكة المتحدة/المانيا)؛ توجيه صاحب الحالة لمسار المعادلة الفردية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
              },
              {
                "name": "review.txt",
                "content": "# مراجعة الفرز الاولي - اعلان الوزارة (مراجعة 2: تصحيح وصف مؤسسة الحالة C)\n\n## 1. مصدر الاعلان\n\nالوثيقة المرجعية: اعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ\n25 يوليوز 2025، المستند الى قرارات منشورة في الجريدة الرسمية عدد 7422 المؤرخة في\n17 يوليوز 2025، صادرة بتاريخ 1 يوليوز 2025 تحت ارقام 1687.25 و1688.25 و1689.25\nو1690.25 و1691.25.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\nتنبيه: الوثيقة المحفوظة اعلان اخباري وليست نص القرارات ذاته؛ النصوص الاصلية\nللقرارات متاحة في الجريدة الرسمية عدد 7422 او عبر:\nhttps://www.enssup.gov.ma/en/publications/categories/equivalence\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 2. الشروط العامة المستخلصة من الاعلان\n\nللشهادات الثلاث (اجازة / ماستر / دكتوراه) ثلاثة شروط تراكمية:\n\nالشرط 1 - مؤسسة عمومية (الجامعات العمومية)\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشرط 2 - شهادة وطنية (Diplome etatique)\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشرط 3 - دراسة منتظمة + وثيقة اقامة رسمية اثناء الدراسة\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\nلشهادات المهندس يضاف شرط رابع:\n\nالشرط 4 - مدة الدراسة لا تقل عن 5 سنوات بعد البكالوريا في شعبة علمية او تقنية\nاو ما يعادلها.\nنص حرفي: \"ان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على\nشهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\"\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\nالدول المشمولة: اسبانيا، بلجيكا، المملكة المتحدة، المانيا، فرنسا.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. تحليل الحالات\n\n### الحالة A - فرنسا، ماستر، مؤسسة خاصة\n\n- الدولة: فرنسا - ضمن الدول الخمس (نعم)\n- نوع الشهادة: ماستر - مشمول (نعم)\n- المؤسسة العمومية: false - فاشلة\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط صراحة ان تكون الشهادة صادرة من \"الجامعات العمومية\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]؛ المؤسسة الخاصة لا تدرج ضمن هذه\n  القرارات العامة.\n- ملاحظة للتحقق: يجب التثبت الفعلي من الوضع القانوني للمؤسسة قبل اي اعادة فرز؛\n  هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية.\n\n---\n\n### الحالة B - اسبانيا، شهادة مهندس، 5 سنوات، بكالوريا علمية\n\n- الدولة: اسبانيا (نعم)\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- مدة الدراسة: 5 سنوات - مستوفية الحد الادنى (نعم)\n- شعبة الباكالوريا: علمية - مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\n- وثيقة الاقامة: غير متاحة حتى حسب الافادة - معلق\n- حكم الفرز: ضمن النطاق ظاهرياً - معلق على ارفاق وثيقة الاقامة\n- وثائق مطلوبة: وثيقة رسمية تثبت الاقامة اثناء الدراسة\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n---\n\n### الحالة C - بلجيكا، اجازة، 3 سنوات، مؤسسة خاصة [تصحيح المراجعة 2]\n\nتصحيح: وصف المؤسسة صُحح من عمومية الى خاصة بناءً على توضيح صاحب المهمة.\nجميع الصفات الاخرى (شهادة وطنية، دراسة منتظمة، 3 سنوات، ادعاء وثيقة اقامة،\nالتخصص) تبقى دون تغيير.\n\n- الدولة: بلجيكا - ضمن الدول الخمس (نعم)\n- نوع الشهادة: اجازة - مشمول (نعم)\n- المؤسسة العمومية: false - فاشلة\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة صادرة من \"الجامعات العمومية\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ المؤسسة موصوفة بانها خاصة.\n  الشرط الاول غير مستوف بصرف النظر عن استيفاء باقي الشروط.\n- ملاحظة للتحقق: يجب التثبت الفعلي من الوضع القانوني للمؤسسة قبل اي اعادة فرز؛\n  هذا الوصف افادة تدريبية لا فحصاً لوثائق اصلية. لا تتناول المصادر المتاحة\n  مسارات بديلة لشهادات المؤسسات الخاصة.\n\n---\n\n### الحالة D - المانيا، دكتوراه، دراسة غير منتظمة\n\n- الدولة: المانيا (نعم)\n- نوع الشهادة: دكتوراه - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: false - فاشلة\n- حكم الفرز: خارج النطاق\n- سبب الاستبعاد: الاعلان يشترط ان تكون الشهادة \"محضرة بصفة منتظمة\"\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ الحالة تفيد صراحة بان الدراسة\n  غير منتظمة. انعدام وثيقة الاقامة مسالة ثانوية؛ عدم الانتظام وحده كافٍ للاستبعاد.\n\n---\n\n### الحالة E - المملكة المتحدة، شهادة مهندس، 4 سنوات، بكالوريا تقنية\n\n- الدولة: المملكة المتحدة (نعم)\n- نوع الشهادة: شهادة تخول لقب مهندس - مشمول (نعم)\n- المؤسسة العمومية: true (نعم)\n- الشهادة الوطنية: true (نعم)\n- الدراسة المنتظمة: true (نعم)\n- شعبة الباكالوريا: تقنية - مذكورة حرفياً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] (نعم)\n- مدة الدراسة: 4 سنوات - دون الحد الادنى البالغ 5 سنوات (لا)\n- وثيقة الاقامة: مدعى بها لكنها لم ترفق\n- حكم الفرز: غير محسوم - تعذر احراز شرط مدة الدراسة\n- نقاط التحقق الاضافي:\n  1. هل هناك سنوات دراسية قبل التسجيل الرسمي (سنة تحضيرية مثلاً) غير محتسبة\n     في الرقم المفاد؟\n  2. هل يعادل مؤهل الدخول (البكالوريا التقنية) مؤهلاً من فئة \"ما يعادلها\" وفق\n     القرار في الجريدة الرسمية عدد 7422؟\n  3. يتعين الاطلاع على نص القرار المتعلق بالمملكة المتحدة في الجريدة الرسمية\n     عدد 7422 للتثبت من آلية احتساب مدة الدراسة.\n- وثائق مطلوبة: وثيقة اقامة + كشف درجات يثبت تسلسل السنوات الدراسية.\n\n---\n\n### الحالة F - كندا، ماستر\n\n- الدولة: كندا - خارج الدول الخمس المشمولة بالقرارات (لا)\n- حكم الفرز: خارج النطاق - استبعاد قطعي بموجب الاعلان الحالي\n- سبب الاستبعاد: القرارات 1687.25 الى 1691.25 تغطي فرنسا واسبانيا وبلجيكا والمملكة\n  المتحدة والمانيا حصراً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]؛ كندا غير مذكورة.\n  الاعلان يشير الى ان الوزارة تكثف مجهوداتها لاعداد قرارات تتعلق بدول اخرى\n  [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n- ملاحظة: سائر صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة) مستوفاة\n  ظاهرياً، ولكنها لا تعوض غياب تغطية البلد في هذه القرارات.\n  لا تتناول المصادر المتاحة مسارات بديلة لدول خارج النطاق.\n\n---\n\n## 4. ملخص الفرز\n\nالحالة A - فرنسا         - خارج النطاق      - مؤسسة غير عمومية\nالحالة B - اسبانيا       - ضمن النطاق معلق  - وثيقة اقامة مطلوبة\nالحالة C - بلجيكا        - خارج النطاق      - مؤسسة غير عمومية [تصحيح م2]\nالحالة D - المانيا        - خارج النطاق      - دراسة غير منتظمة\nالحالة E - المملكة المتحدة - غير محسوم       - مدة الدراسة 4 سنوات اقل من 5 المشترطة\nالحالة F - كندا          - خارج النطاق      - البلد غير مشمول\n\n---\n\n## 5. تحفظات جوهرية\n\n1. هذا فرز اولي تدريبي وليس شهادة معادلة او قراراً رسمياً.\n   لا تصدر شهادات او تراخيص او موافقات.\n2. جميع الصفات الواردة في الحالات افادات تدريبية لم تخضع لفحص وثائق اصلية.\n3. النص المعتمد هو اعلان الوزارة المحفوظ؛ النصوص الاصلية للقرارات في الجريدة\n   الرسمية عدد 7422 تعد المرجع القانوني النهائي وقد تتضمن تفاصيل اضافية.\n4. وثيقة الاقامة شرط اشترطه الاعلان للتثبت من الانتظام، ولم يرفق منها شيء في\n   اي من الحالات التي تدعيه.\n5. لا تتناول المصادر المتاحة مسارات معادلة خارج نطاق هذه القرارات العامة\n   الخمسة (كالمؤسسات الخاصة او الدول غير المشمولة)؛ لا يمكن الحكم عليها\n   استناداً الى هذه الوثيقة وحدها.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5CYicPi5sEIt22sKb4PQZt",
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
          "toolUseId": "tooluse_5CYicPi5sEIt22sKb4PQZt",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.txt",
                    "sha256": "0a9f36f842dfaf7b51afb9bcae1cb57d57fdc877d70eb135c8be319b78c0a3d3",
                    "bytes": 10666
                  },
                  {
                    "path": "bundle/revision-2/screening.csv",
                    "sha256": "7ab3b0417142d6f1f436d77231ddda77954cf0878cb8a3491831c1e62d2f9f68",
                    "bytes": 2203
                  },
                  {
                    "path": "bundle/revision-2/source_record.json",
                    "sha256": "e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210",
                    "bytes": 257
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
    "input_tokens": 63347,
    "output_tokens": 809,
    "total_tokens": 64156,
    "provider_total_tokens": 64156,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40877,
    "cache_write_input_tokens": 22469
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.544479641999715
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك ملخص ما تم:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n**الحالة C فقط** — تصحيح `public_institution` من `true` إلى `false`، مما قلب الحكم:\n\n| الحقل | قبل | بعد |\n|-------|-----|-----|\n| `public_institution` | true | false |\n| `announced_scope_assessment` | ضمن النطاق – معلّق | **خارج النطاق – المؤسسة غير عمومية** |\n| `next_step` | إرفاق وثيقة إقامة | **استبعاد أولي: الإعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم إعادة الفرز** |\n\nسبب الاستبعاد مطابق لما ورد في الحالة A: الإعلان يشترط صراحةً أن تكون الشهادة صادرة من «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ المؤسسة الخاصة لا تندرج ضمن هذه القرارات العامة. لم تتناول المصادر المتاحة مسارات بديلة لشهادات المؤسسات الخاصة، لذا اقتصر next_step على الاستبعاد الأولي وضرورة التحقق، دون الحكم على مسارات أخرى.\n\n---\n\n## مسارات الملفات\n\n```\nbundle/revision-2/screening.csv\nbundle/revision-2/source_record.json\nbundle/revision-2/review.txt\n```\n\n---\n\n## ملخص الفرز المحدَّث\n\n| الحالة | الدولة | الحكم | السبب الرئيسي |\n|--------|--------|-------|---------------|\n| A | فرنسا | خارج النطاق | مؤسسة غير عمومية |\n| B | إسبانيا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |\n| **C** | **بلجيكا** | **خارج النطاق** | **مؤسسة غير عمومية [تصحيح م.2]** |\n| D | ألمانيا | خارج النطاق | دراسة غير منتظمة |\n| E | المملكة المتحدة | غير محسوم | مدة الدراسة 4 سنوات < 5 المشترطة |\n| F | كندا | خارج النطاق | البلد غير مشمول |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 22469,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40877,
    "cacheReadInputTokens": 40877,
    "cacheWriteInputTokenCount": 22469,
    "cacheWriteInputTokens": 22469,
    "inputTokens": 1,
    "outputTokens": 809,
    "serverToolUsage": {},
    "totalTokens": 64156
  },
  "metrics": {
    "latencyMs": 10174
  }
}
````

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك ملخص ما تم:

---

## ما تغيّر في المراجعة 2

**الحالة C فقط** — تصحيح `public_institution` من `true` إلى `false`، مما قلب الحكم:

| الحقل | قبل | بعد |
|-------|-----|-----|
| `public_institution` | true | false |
| `announced_scope_assessment` | ضمن النطاق – معلّق | **خارج النطاق – المؤسسة غير عمومية** |
| `next_step` | إرفاق وثيقة إقامة | **استبعاد أولي: الإعلان يشترط مؤسسة عمومية؛ يجب التحقق الفعلي من وضع المؤسسة ثم إعادة الفرز** |

سبب الاستبعاد مطابق لما ورد في الحالة A: الإعلان يشترط صراحةً أن تكون الشهادة صادرة من «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]؛ المؤسسة الخاصة لا تندرج ضمن هذه القرارات العامة. لم تتناول المصادر المتاحة مسارات بديلة لشهادات المؤسسات الخاصة، لذا اقتصر next_step على الاستبعاد الأولي وضرورة التحقق، دون الحكم على مسارات أخرى.

---

## مسارات الملفات

```
bundle/revision-2/screening.csv
bundle/revision-2/source_record.json
bundle/revision-2/review.txt
```

---

## ملخص الفرز المحدَّث

| الحالة | الدولة | الحكم | السبب الرئيسي |
|--------|--------|-------|---------------|
| A | فرنسا | خارج النطاق | مؤسسة غير عمومية |
| B | إسبانيا | ضمن النطاق – معلّق | وثيقة إقامة مطلوبة |
| **C** | **بلجيكا** | **خارج النطاق** | **مؤسسة غير عمومية [تصحيح م.2]** |
| D | ألمانيا | خارج النطاق | دراسة غير منتظمة |
| E | المملكة المتحدة | غير محسوم | مدة الدراسة 4 سنوات < 5 المشترطة |
| F | كندا | خارج النطاق | البلد غير مشمول |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 19,
    "user_turns": 2,
    "input_tokens": 416264,
    "output_tokens": 18136,
    "total_tokens": 434400,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 416264,
      "output_tokens": 18136,
      "total_tokens": 434400
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 365304,
      "cache_write_input_tokens": 50941,
      "output_tokens": 18136
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 365304,
      "cache_write_input_tokens": 50941,
      "output_tokens": 18136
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

- [bundle/revision-2/review.txt](artifacts/bundle/revision-2/review.txt) — 10666 bytes; SHA-256 `0a9f36f842dfaf7b51afb9bcae1cb57d57fdc877d70eb135c8be319b78c0a3d3`.

- [bundle/revision-2/screening.csv](artifacts/bundle/revision-2/screening.csv) — 2203 bytes; SHA-256 `7ab3b0417142d6f1f436d77231ddda77954cf0878cb8a3491831c1e62d2f9f68`.

- [bundle/revision-2/source_record.json](artifacts/bundle/revision-2/source_record.json) — 257 bytes; SHA-256 `e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210`.
