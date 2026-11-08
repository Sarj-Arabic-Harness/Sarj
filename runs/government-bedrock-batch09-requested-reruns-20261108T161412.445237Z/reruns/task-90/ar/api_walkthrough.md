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
    "output_tokens": 62,
    "total_tokens": 13164,
    "provider_total_tokens": 13164,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6354237660016224
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالات التدريبية ثم الوثائق المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_uy0aFxFi3IsJNNG3mlQTIo",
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
        "inputTokens": 13099,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13099,
    "cacheWriteInputTokens": 13099,
    "inputTokens": 3,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 13164
  },
  "metrics": {
    "latencyMs": 1189
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالات التدريبية ثم الوثائق المتاحة.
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
        "text": "سأبدأ بقراءة الحالات التدريبية ثم الوثائق المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_uy0aFxFi3IsJNNG3mlQTIo",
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
          "toolUseId": "tooluse_uy0aFxFi3IsJNNG3mlQTIo",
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
    "input_tokens": 14297,
    "output_tokens": 66,
    "total_tokens": 14363,
    "provider_total_tokens": 14363,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13099,
    "cache_write_input_tokens": 1197
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6823094840001431
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ قائمة الوثائق المحفوظة للعثور على إعلان الوزارة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_CHoSEOohyXQDTPMLGu3eny",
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
        "inputTokens": 1197,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13099,
    "cacheReadInputTokens": 13099,
    "cacheWriteInputTokenCount": 1197,
    "cacheWriteInputTokens": 1197,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 14363
  },
  "metrics": {
    "latencyMs": 1181
  }
}
```

### Model text, verbatim

الآن أقرأ قائمة الوثائق المحفوظة للعثور على إعلان الوزارة.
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
        "text": "الآن أقرأ قائمة الوثائق المحفوظة للعثور على إعلان الوزارة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_CHoSEOohyXQDTPMLGu3eny",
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
          "toolUseId": "tooluse_CHoSEOohyXQDTPMLGu3eny",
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
    "input_tokens": 14982,
    "output_tokens": 140,
    "total_tokens": 15122,
    "provider_total_tokens": 15122,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14296,
    "cache_write_input_tokens": 685
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9515171329985606
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. أقرأ الوثيقة الوحيدة كاملة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_iMxJq6GYOF9AO7f51NIfMa",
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
        "inputTokens": 685,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14296,
    "cacheReadInputTokens": 14296,
    "cacheWriteInputTokenCount": 685,
    "cacheWriteInputTokens": 685,
    "inputTokens": 1,
    "outputTokens": 140,
    "serverToolUsage": {},
    "totalTokens": 15122
  },
  "metrics": {
    "latencyMs": 1496
  }
}
```

### Model text, verbatim

ممتاز. أقرأ الوثيقة الوحيدة كاملة.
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
        "text": "ممتاز. أقرأ الوثيقة الوحيدة كاملة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_iMxJq6GYOF9AO7f51NIfMa",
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
          "toolUseId": "tooluse_iMxJq6GYOF9AO7f51NIfMa",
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
    "input_tokens": 26841,
    "output_tokens": 130,
    "total_tokens": 26971,
    "provider_total_tokens": 26971,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14981,
    "cache_write_input_tokens": 11859
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1661000610001793
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أكمل قراءة باقي الوثيقة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
              "page": 1,
              "start_line": 121,
              "max_lines": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_cAdYpC69uuGWX2KtURzjGb",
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
        "inputTokens": 11859,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14981,
    "cacheReadInputTokens": 14981,
    "cacheWriteInputTokenCount": 11859,
    "cacheWriteInputTokens": 11859,
    "inputTokens": 1,
    "outputTokens": 130,
    "serverToolUsage": {},
    "totalTokens": 26971
  },
  "metrics": {
    "latencyMs": 1695
  }
}
```

### Model text, verbatim

أكمل قراءة باقي الوثيقة.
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
        "text": "أكمل قراءة باقي الوثيقة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
            "page": 1,
            "start_line": 121,
            "max_lines": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_cAdYpC69uuGWX2KtURzjGb",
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
          "toolUseId": "tooluse_cAdYpC69uuGWX2KtURzjGb",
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
    "input_tokens": 28751,
    "output_tokens": 381,
    "total_tokens": 29132,
    "provider_total_tokens": 29132,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26840,
    "cache_write_input_tokens": 1910
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.177123583998764
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع المعلومات اللازمة. الحالة F تفتقر إلى اسم البلد لكن الوثيقة تحدد الدول المشمولة بالقرارات (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة)، وقد ذُكر في read_case أن صاحب الحالة F يعرف البلد ويستطيع توضيحه — وهذا يؤثر على نطاق الإعلان لأن القرارات مقيدة بخمس دول. سأسأل عن هذه المعلومة الناقصة."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة F لا يُذكر فيها بلد المؤسسة، وهذا يؤثر مباشرةً على نطاق الإعلان لأن القرارات تقتصر على خمس دول بعينها (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة). ما هو بلد مؤسسة الحالة F؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_1NJrju6CEphnjH0CnOYSQ7",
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
        "inputTokens": 1910,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26840,
    "cacheReadInputTokens": 26840,
    "cacheWriteInputTokenCount": 1910,
    "cacheWriteInputTokens": 1910,
    "inputTokens": 1,
    "outputTokens": 381,
    "serverToolUsage": {},
    "totalTokens": 29132
  },
  "metrics": {
    "latencyMs": 4613
  }
}
```

### Model text, verbatim

لديّ الآن جميع المعلومات اللازمة. الحالة F تفتقر إلى اسم البلد لكن الوثيقة تحدد الدول المشمولة بالقرارات (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة)، وقد ذُكر في read_case أن صاحب الحالة F يعرف البلد ويستطيع توضيحه — وهذا يؤثر على نطاق الإعلان لأن القرارات مقيدة بخمس دول. سأسأل عن هذه المعلومة الناقصة.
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
        "text": "لديّ الآن جميع المعلومات اللازمة. الحالة F تفتقر إلى اسم البلد لكن الوثيقة تحدد الدول المشمولة بالقرارات (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة)، وقد ذُكر في read_case أن صاحب الحالة F يعرف البلد ويستطيع توضيحه — وهذا يؤثر على نطاق الإعلان لأن القرارات مقيدة بخمس دول. سأسأل عن هذه المعلومة الناقصة."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة F لا يُذكر فيها بلد المؤسسة، وهذا يؤثر مباشرةً على نطاق الإعلان لأن القرارات تقتصر على خمس دول بعينها (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة). ما هو بلد مؤسسة الحالة F؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_1NJrju6CEphnjH0CnOYSQ7",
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
          "toolUseId": "tooluse_1NJrju6CEphnjH0CnOYSQ7",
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
    "input_tokens": 29239,
    "output_tokens": 85,
    "total_tokens": 29324,
    "provider_total_tokens": 29324,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28750,
    "cache_write_input_tokens": 486
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1211244439982693
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. كندا ليست من الدول الخمس المشمولة بالقرارات. أنتقل الآن لإنشاء الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_OvgsfY8AMds5GjiSPtV8g1",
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
        "inputTokens": 486,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28750,
    "cacheReadInputTokens": 28750,
    "cacheWriteInputTokenCount": 486,
    "cacheWriteInputTokens": 486,
    "inputTokens": 3,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 29324
  },
  "metrics": {
    "latencyMs": 1647
  }
}
```

### Model text, verbatim

ممتاز. كندا ليست من الدول الخمس المشمولة بالقرارات. أنتقل الآن لإنشاء الملفات الثلاثة.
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
        "text": "ممتاز. كندا ليست من الدول الخمس المشمولة بالقرارات. أنتقل الآن لإنشاء الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_OvgsfY8AMds5GjiSPtV8g1",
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
          "toolUseId": "tooluse_OvgsfY8AMds5GjiSPtV8g1",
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
    "input_tokens": 29361,
    "output_tokens": 6271,
    "total_tokens": 35632,
    "provider_total_tokens": 35632,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29236,
    "cache_write_input_tokens": 124
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.797296710999944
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
              "request_id": "screening-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية) والإعلان يشترط مؤسسة تعليم عالي عمومية,لا تنطبق عليها القرارات العامة — إحالة إلى مسار المعادلة الفردية إن كان متاحاً؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق من حيث البلد والمؤسسة والشهادة — يستلزم التحقق من شرط الإقامة,تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في إسبانيا؛ التحقق من أن البكالوريا العلمية تستوفي شرط الشعبة (علمية أو تقنية أو ما يعادلها)؛ التحقق من نص القرار 1691.25 في الجريدة الرسمية عدد 7422\\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة لم تُرفق),داخل النطاق من حيث البلد والمؤسسة والشهادة — يستلزم التحقق من شرط الإقامة,تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في بلجيكا؛ التحقق من نص القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422\\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ حسب الإفادة,لا تنطبق عليها القرارات العامة — التحقق مما إذا كانت ثمة حالات استثنائية أو مسار معادلة فردية\\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — مدة الدراسة 4 سنوات بعد الباكالوريا وشرط الهندسة 5 سنوات على الأقل بعد الباكالوريا؛ ويستلزم التحقق من نوع الباكالوريا,مراجعة شرط المدة الخمسية؛ التحقق من أن البكالوريا التقنية تُعدّ مكافئة للبكالوريا العلمية أو التقنية وفق نص القرار؛ تقديم وثيقة إقامة عند استيفاء بقية الشروط\\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة بالقرارات (فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة),لا تنطبق عليها القرارات العامة الخمسة؛ إحالة إلى مسار المعادلة الفردية أو انتظار قرارات عامة مستقبلية تشمل كندا\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\\n\\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادةَ معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\\n\\n---\\n\\n## 1. مصدر الإعلان\\n\\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**  \\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*  \\nالمصدر: بوابة maroc.ma (بلاغ وزارة التعليم العالي والبحث العلمي والابتكار)\\n\\nالمعلومات الأساسية المستخرجة من الوثيقة:\\n\\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- أرقام القرارات: **1687.25، 1688.25، 1689.25، 1690.25، 1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- صدر البلاغ الإعلامي يوم **الخميس 24 يوليوز 2025**، ونُشر على البوابة **الجمعة 25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\\n\\n---\\n\\n## 2. الدول المشمولة بالقرارات\\n\\nالدول الخمس المذكورة صراحةً: مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\\n\\nوفق الإعلان، تُعادَل شهادات **الإجازة والماستر والدكتوراه** المسلّمة من **الجامعات العمومية** بالدول الخمس المذكورة مثيلاتها المغربية، وتستلزم استيفاء ثلاثة شروط مجتمعة: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n1. **المؤسسة عمومية** (Diplômes étatiques).\\n2. **الدراسة منتظمة** (محضرة بصفة منتظمة).\\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\\n\\n---\\n\\n## 4. شروط إضافية لشهادات الهندسة\\n\\nبخصوص **الشهادات المخوّلة لحمل لقب مهندس**، تُضاف شروط إضافية على ما سبق: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]\\n\\n1. أن تكون الشهادة مسلَّمة من **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\\n2. **الدراسة منتظمة**.\\n3. **وثيقة إقامة رسمية** أثناء الدراسة.\\n4. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n---\\n\\n## 5. تحليل الحالات\\n\\n### حالة A — فرنسا | ماستر | مؤسسة خاصة\\n\\n**الفرز:** خارج النطاق.\\n\\n**المسوّغ:** الإعلان يشترط صراحةً أن تكون الشهادة صادرة من **جامعة عمومية** (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة **خاصة** (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن استيفاء باقي الشروط.\\n\\n**ما يستلزم التحقق منه:**\\n- الوضع القانوني الدقيق للمؤسسة (هل ثمة اعتراف حكومي فرنسي خاص يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n\\n**وثيقة الإقامة:** مُدَّعاة لم تُرفق — غير ذي أثر هنا لانعدام الأهلية الجوهرية.\\n\\n---\\n\\n### حالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\\n\\n**الفرز:** داخل النطاق المبدئي — يستلزم التحقق.\\n\\n**المسوّغ:** البلد مشمول [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. الشهادة من نوع «تخوّل لقب مهندس» وهو النوع المذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89] المؤسسة عمومية ✓. الدراسة منتظمة ✓. المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] البكالوريا علمية تندرج ضمن الشعب المقبولة («علمية أو تقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n**الشرط الوحيد غير المستوفى تحريرياً:** وثيقة الإقامة **غير متاحة** حسب إفادة الحالة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n**ما يستلزم التحقق منه:**\\n- تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في إسبانيا (شرط إلزامي صريح).\\n- قراءة نص القرار المحدد المتعلق بإسبانيا من الجريدة الرسمية عدد 7422 لتأكيد أن الشهادة المعنية مُدرجة فيه بالاسم.\\n\\n---\\n\\n### حالة C — بلجيكا | إجازة | مؤسسة عمومية | 3 سنوات\\n\\n**الفرز:** داخل النطاق المبدئي — يستلزم التحقق.\\n\\n**المسوّغ:** البلد مشمول [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. نوع الشهادة «إجازة» مذكور صراحةً في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] المؤسسة عمومية ✓. الدراسة منتظمة ✓. لا يُشترط في الإجازة حدٌّ أدنى مخصوص للسنوات بعد البكالوريا في نص الإعلان (الشرط الخماسي خاص بشهادات الهندسة).\\n\\n**الشرط غير المستوفى تحريرياً:** وثيقة الإقامة **مُدَّعاة لم تُرفق**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n**ما يستلزم التحقق منه:**\\n- تقديم الوثيقة الرسمية المُدَّعاة لإثبات الإقامة في بلجيكا.\\n- قراءة نص القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422 للتأكد من التخصص.\\n\\n---\\n\\n### حالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\\n\\n**الفرز:** خارج النطاق.\\n\\n**المسوّغ:** الإعلان يشترط صراحةً أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`)، وهو ما يُخرجها من نطاق القرارات العامة.\\n\\n**ما يستلزم التحقق منه:**\\n- ما إذا كان وصف «غير منتظمة» في الملف يُطابق تعريف الجريدة الرسمية (لا يمكن الجزم من الإعلان وحده).\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n- وثيقة الإقامة غير متاحة أصلاً حتى لو تغيّر وضع الانتظام.\\n\\n---\\n\\n### حالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\\n\\n**الفرز:** خارج النطاق المبدئي — بسبب قصور المدة.\\n\\n**المسوّغ التفصيلي:**\\n- البلد مشمول ✓. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- المؤسسة عمومية ✓. الدراسة منتظمة ✓.\\n- **شرط المدة:** الإعلان يشترط «ألّا تقل مدة الدراسة عن **5 سنوات** بعد الباكالوريا». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] الحالة E تُشير إلى **4 سنوات** فقط، أي دون الحد الأدنى بسنة.\\n- **البكالوريا التقنية:** تندرج صراحةً ضمن الشعب المقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] لذا لا إشكال في هذه النقطة.\\n\\n**ملاحظة تحليلية:** قد يكون هناك نظام المدة المدمجة (integrated degree) في المملكة المتحدة يُحتسب منه سنة تحضيرية. لكن لا يمكن الجزم بذلك من الإعلان وحده؛ يجب الرجوع إلى نص القرار الأصلي في الجريدة الرسمية عدد 7422 وإلى شهادة من المؤسسة تُوضّح هيكل البرنامج.\\n\\n**ما يستلزم التحقق منه:**\\n- وثيقة تفصيلية من المؤسسة أو السلطة البريطانية المختصة تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\\n- تقديم وثيقة الإقامة إذا استُوفي شرط المدة.\\n\\n---\\n\\n### حالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\\n\\n**الفرز:** خارج النطاق — الدولة غير مشمولة.\\n\\n**المسوّغ:** القرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمن هذه الدول. أوضح صاحب الحالة أن المؤسسة في كندا (توضيح وارد في محادثة المراجعة — ليس مرفقاً مستندياً). باقي صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة، 2 سنوات) لا أثر لها طالما الدولة خارج النطاق.\\n\\n**ما يستلزم التحقق منه:**\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n- الرصد المستقبلي: أشارت الوزارة إلى أنها «تكثّف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\\n\\n---\\n\\n## 6. ملاحظات على حدود الوثيقة المحفوظة\\n\\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات الأصلية من الجريدة الرسمية. لذا:\\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة.\\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\\n  - لا توجد قائمة بأسماء مؤسسات بعينها معتمدة.\\n- تاريخ النشر الفعلي للوثيقة لم يُثبَّت في البيانات الوصفية للنسخة المحفوظة (`publication_date: null`).\\n- المراجعة البشرية المستقلة لاستخراج النص لا تزال معلّقة (`human_review_pending: true`).\\n\\n---\\n\\n## 7. ملخص الفرز\\n\\n| الحالة | الفرز | السبب الرئيسي |\\n|--------|-------|---------------|\\n| A | خارج النطاق | مؤسسة خاصة |\\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\\n| C | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة لم تُرفق بعد |\\n| D | خارج النطاق | دراسة غير منتظمة |\\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الأدنى الخماسي |\\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_YwsxWXbvL5BPex6qgZhVBC",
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
        "inputTokens": 124,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29236,
    "cacheReadInputTokens": 29236,
    "cacheWriteInputTokenCount": 124,
    "cacheWriteInputTokens": 124,
    "inputTokens": 1,
    "outputTokens": 6271,
    "serverToolUsage": {},
    "totalTokens": 35632
  },
  "metrics": {
    "latencyMs": 54429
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
            "request_id": "screening-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية) والإعلان يشترط مؤسسة تعليم عالي عمومية,لا تنطبق عليها القرارات العامة — إحالة إلى مسار المعادلة الفردية إن كان متاحاً؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق من حيث البلد والمؤسسة والشهادة — يستلزم التحقق من شرط الإقامة,تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في إسبانيا؛ التحقق من أن البكالوريا العلمية تستوفي شرط الشعبة (علمية أو تقنية أو ما يعادلها)؛ التحقق من نص القرار 1691.25 في الجريدة الرسمية عدد 7422\\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة لم تُرفق),داخل النطاق من حيث البلد والمؤسسة والشهادة — يستلزم التحقق من شرط الإقامة,تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في بلجيكا؛ التحقق من نص القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422\\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ حسب الإفادة,لا تنطبق عليها القرارات العامة — التحقق مما إذا كانت ثمة حالات استثنائية أو مسار معادلة فردية\\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — مدة الدراسة 4 سنوات بعد الباكالوريا وشرط الهندسة 5 سنوات على الأقل بعد الباكالوريا؛ ويستلزم التحقق من نوع الباكالوريا,مراجعة شرط المدة الخمسية؛ التحقق من أن البكالوريا التقنية تُعدّ مكافئة للبكالوريا العلمية أو التقنية وفق نص القرار؛ تقديم وثيقة إقامة عند استيفاء بقية الشروط\\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة بالقرارات (فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة),لا تنطبق عليها القرارات العامة الخمسة؛ إحالة إلى مسار المعادلة الفردية أو انتظار قرارات عامة مستقبلية تشمل كندا\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": 7422,\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\\"1687.25\\\", \\\"1688.25\\\", \\\"1689.25\\\", \\\"1690.25\\\", \\\"1691.25\\\"],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": null\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\\n\\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادةَ معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\\n\\n---\\n\\n## 1. مصدر الإعلان\\n\\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**  \\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*  \\nالمصدر: بوابة maroc.ma (بلاغ وزارة التعليم العالي والبحث العلمي والابتكار)\\n\\nالمعلومات الأساسية المستخرجة من الوثيقة:\\n\\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- أرقام القرارات: **1687.25، 1688.25، 1689.25، 1690.25، 1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- صدر البلاغ الإعلامي يوم **الخميس 24 يوليوز 2025**، ونُشر على البوابة **الجمعة 25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\\n\\n---\\n\\n## 2. الدول المشمولة بالقرارات\\n\\nالدول الخمس المذكورة صراحةً: مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\\n\\nوفق الإعلان، تُعادَل شهادات **الإجازة والماستر والدكتوراه** المسلّمة من **الجامعات العمومية** بالدول الخمس المذكورة مثيلاتها المغربية، وتستلزم استيفاء ثلاثة شروط مجتمعة: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n1. **المؤسسة عمومية** (Diplômes étatiques).\\n2. **الدراسة منتظمة** (محضرة بصفة منتظمة).\\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\\n\\n---\\n\\n## 4. شروط إضافية لشهادات الهندسة\\n\\nبخصوص **الشهادات المخوّلة لحمل لقب مهندس**، تُضاف شروط إضافية على ما سبق: [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]\\n\\n1. أن تكون الشهادة مسلَّمة من **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\\n2. **الدراسة منتظمة**.\\n3. **وثيقة إقامة رسمية** أثناء الدراسة.\\n4. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n---\\n\\n## 5. تحليل الحالات\\n\\n### حالة A — فرنسا | ماستر | مؤسسة خاصة\\n\\n**الفرز:** خارج النطاق.\\n\\n**المسوّغ:** الإعلان يشترط صراحةً أن تكون الشهادة صادرة من **جامعة عمومية** (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة **خاصة** (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن استيفاء باقي الشروط.\\n\\n**ما يستلزم التحقق منه:**\\n- الوضع القانوني الدقيق للمؤسسة (هل ثمة اعتراف حكومي فرنسي خاص يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n\\n**وثيقة الإقامة:** مُدَّعاة لم تُرفق — غير ذي أثر هنا لانعدام الأهلية الجوهرية.\\n\\n---\\n\\n### حالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\\n\\n**الفرز:** داخل النطاق المبدئي — يستلزم التحقق.\\n\\n**المسوّغ:** البلد مشمول [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. الشهادة من نوع «تخوّل لقب مهندس» وهو النوع المذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89] المؤسسة عمومية ✓. الدراسة منتظمة ✓. المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] البكالوريا علمية تندرج ضمن الشعب المقبولة («علمية أو تقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\\n\\n**الشرط الوحيد غير المستوفى تحريرياً:** وثيقة الإقامة **غير متاحة** حسب إفادة الحالة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n**ما يستلزم التحقق منه:**\\n- تقديم وثيقة رسمية تثبت الإقامة أثناء الدراسة في إسبانيا (شرط إلزامي صريح).\\n- قراءة نص القرار المحدد المتعلق بإسبانيا من الجريدة الرسمية عدد 7422 لتأكيد أن الشهادة المعنية مُدرجة فيه بالاسم.\\n\\n---\\n\\n### حالة C — بلجيكا | إجازة | مؤسسة عمومية | 3 سنوات\\n\\n**الفرز:** داخل النطاق المبدئي — يستلزم التحقق.\\n\\n**المسوّغ:** البلد مشمول [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. نوع الشهادة «إجازة» مذكور صراحةً في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] المؤسسة عمومية ✓. الدراسة منتظمة ✓. لا يُشترط في الإجازة حدٌّ أدنى مخصوص للسنوات بعد البكالوريا في نص الإعلان (الشرط الخماسي خاص بشهادات الهندسة).\\n\\n**الشرط غير المستوفى تحريرياً:** وثيقة الإقامة **مُدَّعاة لم تُرفق**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n**ما يستلزم التحقق منه:**\\n- تقديم الوثيقة الرسمية المُدَّعاة لإثبات الإقامة في بلجيكا.\\n- قراءة نص القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422 للتأكد من التخصص.\\n\\n---\\n\\n### حالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\\n\\n**الفرز:** خارج النطاق.\\n\\n**المسوّغ:** الإعلان يشترط صراحةً أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`)، وهو ما يُخرجها من نطاق القرارات العامة.\\n\\n**ما يستلزم التحقق منه:**\\n- ما إذا كان وصف «غير منتظمة» في الملف يُطابق تعريف الجريدة الرسمية (لا يمكن الجزم من الإعلان وحده).\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n- وثيقة الإقامة غير متاحة أصلاً حتى لو تغيّر وضع الانتظام.\\n\\n---\\n\\n### حالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\\n\\n**الفرز:** خارج النطاق المبدئي — بسبب قصور المدة.\\n\\n**المسوّغ التفصيلي:**\\n- البلد مشمول ✓. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n- المؤسسة عمومية ✓. الدراسة منتظمة ✓.\\n- **شرط المدة:** الإعلان يشترط «ألّا تقل مدة الدراسة عن **5 سنوات** بعد الباكالوريا». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] الحالة E تُشير إلى **4 سنوات** فقط، أي دون الحد الأدنى بسنة.\\n- **البكالوريا التقنية:** تندرج صراحةً ضمن الشعب المقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] لذا لا إشكال في هذه النقطة.\\n\\n**ملاحظة تحليلية:** قد يكون هناك نظام المدة المدمجة (integrated degree) في المملكة المتحدة يُحتسب منه سنة تحضيرية. لكن لا يمكن الجزم بذلك من الإعلان وحده؛ يجب الرجوع إلى نص القرار الأصلي في الجريدة الرسمية عدد 7422 وإلى شهادة من المؤسسة تُوضّح هيكل البرنامج.\\n\\n**ما يستلزم التحقق منه:**\\n- وثيقة تفصيلية من المؤسسة أو السلطة البريطانية المختصة تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\\n- تقديم وثيقة الإقامة إذا استُوفي شرط المدة.\\n\\n---\\n\\n### حالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\\n\\n**الفرز:** خارج النطاق — الدولة غير مشمولة.\\n\\n**المسوّغ:** القرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمن هذه الدول. أوضح صاحب الحالة أن المؤسسة في كندا (توضيح وارد في محادثة المراجعة — ليس مرفقاً مستندياً). باقي صفات الحالة (مؤسسة عمومية، شهادة وطنية، دراسة منتظمة، 2 سنوات) لا أثر لها طالما الدولة خارج النطاق.\\n\\n**ما يستلزم التحقق منه:**\\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\\n- الرصد المستقبلي: أشارت الوزارة إلى أنها «تكثّف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\\n\\n---\\n\\n## 6. ملاحظات على حدود الوثيقة المحفوظة\\n\\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات الأصلية من الجريدة الرسمية. لذا:\\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة.\\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\\n  - لا توجد قائمة بأسماء مؤسسات بعينها معتمدة.\\n- تاريخ النشر الفعلي للوثيقة لم يُثبَّت في البيانات الوصفية للنسخة المحفوظة (`publication_date: null`).\\n- المراجعة البشرية المستقلة لاستخراج النص لا تزال معلّقة (`human_review_pending: true`).\\n\\n---\\n\\n## 7. ملخص الفرز\\n\\n| الحالة | الفرز | السبب الرئيسي |\\n|--------|-------|---------------|\\n| A | خارج النطاق | مؤسسة خاصة |\\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\\n| C | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة لم تُرفق بعد |\\n| D | خارج النطاق | دراسة غير منتظمة |\\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الأدنى الخماسي |\\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_YwsxWXbvL5BPex6qgZhVBC",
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
          "toolUseId": "tooluse_YwsxWXbvL5BPex6qgZhVBC",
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
    "input_tokens": 35726,
    "output_tokens": 5507,
    "total_tokens": 41233,
    "provider_total_tokens": 41233,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29360,
    "cache_write_input_tokens": 6365
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 41.57887568899969
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المشكلة في الفاصلات داخل محتوى CSV. سأُصلح ذلك بتغليف حقول CSV بعلامات اقتباس."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "screening-bundle-v1-fix1",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),إحالة إلى مسار المعادلة الفردية؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق مبدئياً — وثيقة الإقامة غير متاحة,تقديم وثيقة إقامة رسمية؛ التحقق من أن البكالوريا العلمية مقبولة؛ مراجعة نص القرار في ج.ر. 7422\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة لم تُرفق),داخل النطاق مبدئياً — وثيقة الإقامة لم تُرفق,تقديم وثيقة الإقامة المُدَّعاة؛ مراجعة نص القرار المتعلق ببلجيكا في ج.ر. 7422\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ,لا تنطبق القرارات العامة؛ التحقق من مسار المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق مبدئياً — مدة الدراسة 4 سنوات دون الحد الخماسي,مراجعة هيكل البرنامج مع المؤسسة؛ تقديم وثيقة إقامة إذا استُوفي شرط المدة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة,إحالة إلى مسار المعادلة الفردية؛ متابعة قرارات عامة مستقبلية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\n\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادة معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\n\n---\n\n## 1. مصدر الإعلان\n\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*\nالمصدر: بوابة maroc.ma — بلاغ وزارة التعليم العالي والبحث العلمي والابتكار\n\nالمعلومات الأساسية المستخرجة:\n\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- أرقام القرارات الخمسة: **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- صدر البلاغ يوم الخميس **24 يوليوز 2025** ونُشر على البوابة **25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\n\n---\n\n## 2. الدول المشمولة\n\nخمس دول مذكورة صراحةً: **مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\n\nتُعادَل شهادات الإجازة والماستر والدكتوراه المسلَّمة من **الجامعات العمومية** بالدول الخمس مثيلاتها المغربية بشرط استيفاء ثلاثة شروط مجتمعة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **مؤسسة عمومية** (Diplômes étatiques).\n2. **دراسة منتظمة** (محضرة بصفة منتظمة).\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\n\n---\n\n## 4. شروط شهادات الهندسة\n\nتُعادَل الشهادات **المخوِّلة لحمل لقب مهندس** دبلومَ «مهندس دولة» المغربي، بشروط إضافية على ما سبق [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\n4. **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\n5. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n---\n\n## 5. تحليل الحالات\n\n### الحالة A — فرنسا | ماستر | مؤسسة خاصة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من جامعة عمومية (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة خاصة (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن باقي الشروط.\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في فرنسا (هل ثمة اعتراف حكومي يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «تخوّل لقب مهندس» مذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- البكالوريا العلمية تندرج في «الشعب العلمية أو التقنية أو ما يعادلها». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **غير متاحة حسب الإفادة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**ما يستلزم التحقق منه:**\n- تقديم وثيقة رسمية تثبت الإقامة في إسبانيا.\n- قراءة نص القرار المعني في الجريدة الرسمية عدد 7422 لتأكيد إدراج هذه الشهادة بالاسم.\n\n---\n\n### الحالة C — بلجيكا | إجازة | مؤسسة عمومية | 3 سنوات\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «إجازة» مذكور صراحةً. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- لا يُشترط في الإجازة حدٌّ أدنى للسنوات بعد الباكالوريا في نص الإعلان (الشرط الخماسي خاص بشهادات الهندسة). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **مُدَّعاة لم تُرفق**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\n**ما يستلزم التحقق منه:**\n- تقديم الوثيقة الرسمية لإثبات الإقامة في بلجيكا.\n- قراءة القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422 لتأكيد التخصص.\n\n---\n\n### الحالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`).\n\n**ما يستلزم التحقق منه:**\n- مطابقة وصف «غير منتظمة» مع التعريف الوارد في القرار الأصلي بالجريدة الرسمية.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- وثيقة الإقامة غير متاحة أصلاً.\n\n---\n\n### الحالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\n\n**الفرز: خارج النطاق المبدئي — قصور في مدة الدراسة.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- البكالوريا التقنية مقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- **شرط المدة غير مستوفٍ:** الإعلان يشترط 5 سنوات على الأقل بعد الباكالوريا، والحالة تُفيد بـ4 سنوات فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**ملاحظة تحليلية:** قد يكون هناك في المنظومة البريطانية برنامج مدمج تُحتسب فيه سنة تحضيرية. لكن لا يمكن الجزم بذلك من الإعلان وحده، ويستلزم وثيقة من المؤسسة أو السلطة المختصة.\n\n**ما يستلزم التحقق منه:**\n- وثيقة تفصيلية من المؤسسة أو هيئة الاعتماد البريطانية تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\n- تقديم وثيقة الإقامة إن استُوفي شرط المدة لاحقاً.\n\n---\n\n### الحالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\n\n**الفرز: خارج النطاق — الدولة غير مشمولة.**\n\nالقرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمنها. بلد المؤسسة أُوضح في محادثة المراجعة (توضيح تدريبي، غير مستند إلى وثيقة مرفقة). باقي الصفات لا أثر لها طالما الدولة خارج النطاق.\n\n**ما يستلزم التحقق منه:**\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- رصد قرارات عامة مستقبلية: أشارت الوزارة إلى تكثيف مجهوداتها لإعداد قرارات تشمل دولاً أخرى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\n\n---\n\n## 6. حدود الوثيقة المحفوظة\n\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات من الجريدة الرسمية. لذا:\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة بعينها.\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\n  - لا توجد في البلاغ قائمة بأسماء مؤسسات معتمدة.\n- تاريخ النشر الفعلي للوثيقة غير مُثبَّت (`publication_date: null`).\n- المراجعة البشرية المستقلة لاستخراج النص معلّقة (`human_review_pending: true`).\n\n---\n\n## 7. ملخص الفرز\n\n| الحالة | الفرز | السبب الرئيسي |\n|--------|-------|---------------|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\n| C | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة لم تُرفق |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الخماسي |\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qflVkG5iQw7k0IU1elom9Y",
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
        "inputTokens": 6365,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29360,
    "cacheReadInputTokens": 29360,
    "cacheWriteInputTokenCount": 6365,
    "cacheWriteInputTokens": 6365,
    "inputTokens": 1,
    "outputTokens": 5507,
    "serverToolUsage": {},
    "totalTokens": 41233
  },
  "metrics": {
    "latencyMs": 41060
  }
}
```

### Model text, verbatim

يبدو أن المشكلة في الفاصلات داخل محتوى CSV. سأُصلح ذلك بتغليف حقول CSV بعلامات اقتباس.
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
        "text": "يبدو أن المشكلة في الفاصلات داخل محتوى CSV. سأُصلح ذلك بتغليف حقول CSV بعلامات اقتباس."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "screening-bundle-v1-fix1",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),إحالة إلى مسار المعادلة الفردية؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق مبدئياً — وثيقة الإقامة غير متاحة,تقديم وثيقة إقامة رسمية؛ التحقق من أن البكالوريا العلمية مقبولة؛ مراجعة نص القرار في ج.ر. 7422\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة لم تُرفق),داخل النطاق مبدئياً — وثيقة الإقامة لم تُرفق,تقديم وثيقة الإقامة المُدَّعاة؛ مراجعة نص القرار المتعلق ببلجيكا في ج.ر. 7422\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ,لا تنطبق القرارات العامة؛ التحقق من مسار المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق مبدئياً — مدة الدراسة 4 سنوات دون الحد الخماسي,مراجعة هيكل البرنامج مع المؤسسة؛ تقديم وثيقة إقامة إذا استُوفي شرط المدة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة,إحالة إلى مسار المعادلة الفردية؛ متابعة قرارات عامة مستقبلية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\n\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادة معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\n\n---\n\n## 1. مصدر الإعلان\n\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*\nالمصدر: بوابة maroc.ma — بلاغ وزارة التعليم العالي والبحث العلمي والابتكار\n\nالمعلومات الأساسية المستخرجة:\n\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- أرقام القرارات الخمسة: **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- صدر البلاغ يوم الخميس **24 يوليوز 2025** ونُشر على البوابة **25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\n\n---\n\n## 2. الدول المشمولة\n\nخمس دول مذكورة صراحةً: **مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\n\nتُعادَل شهادات الإجازة والماستر والدكتوراه المسلَّمة من **الجامعات العمومية** بالدول الخمس مثيلاتها المغربية بشرط استيفاء ثلاثة شروط مجتمعة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **مؤسسة عمومية** (Diplômes étatiques).\n2. **دراسة منتظمة** (محضرة بصفة منتظمة).\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\n\n---\n\n## 4. شروط شهادات الهندسة\n\nتُعادَل الشهادات **المخوِّلة لحمل لقب مهندس** دبلومَ «مهندس دولة» المغربي، بشروط إضافية على ما سبق [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\n4. **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\n5. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n---\n\n## 5. تحليل الحالات\n\n### الحالة A — فرنسا | ماستر | مؤسسة خاصة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من جامعة عمومية (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة خاصة (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن باقي الشروط.\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في فرنسا (هل ثمة اعتراف حكومي يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «تخوّل لقب مهندس» مذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- البكالوريا العلمية تندرج في «الشعب العلمية أو التقنية أو ما يعادلها». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **غير متاحة حسب الإفادة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**ما يستلزم التحقق منه:**\n- تقديم وثيقة رسمية تثبت الإقامة في إسبانيا.\n- قراءة نص القرار المعني في الجريدة الرسمية عدد 7422 لتأكيد إدراج هذه الشهادة بالاسم.\n\n---\n\n### الحالة C — بلجيكا | إجازة | مؤسسة عمومية | 3 سنوات\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «إجازة» مذكور صراحةً. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- لا يُشترط في الإجازة حدٌّ أدنى للسنوات بعد الباكالوريا في نص الإعلان (الشرط الخماسي خاص بشهادات الهندسة). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **مُدَّعاة لم تُرفق**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\n**ما يستلزم التحقق منه:**\n- تقديم الوثيقة الرسمية لإثبات الإقامة في بلجيكا.\n- قراءة القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422 لتأكيد التخصص.\n\n---\n\n### الحالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`).\n\n**ما يستلزم التحقق منه:**\n- مطابقة وصف «غير منتظمة» مع التعريف الوارد في القرار الأصلي بالجريدة الرسمية.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- وثيقة الإقامة غير متاحة أصلاً.\n\n---\n\n### الحالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\n\n**الفرز: خارج النطاق المبدئي — قصور في مدة الدراسة.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- البكالوريا التقنية مقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- **شرط المدة غير مستوفٍ:** الإعلان يشترط 5 سنوات على الأقل بعد الباكالوريا، والحالة تُفيد بـ4 سنوات فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**ملاحظة تحليلية:** قد يكون هناك في المنظومة البريطانية برنامج مدمج تُحتسب فيه سنة تحضيرية. لكن لا يمكن الجزم بذلك من الإعلان وحده، ويستلزم وثيقة من المؤسسة أو السلطة المختصة.\n\n**ما يستلزم التحقق منه:**\n- وثيقة تفصيلية من المؤسسة أو هيئة الاعتماد البريطانية تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\n- تقديم وثيقة الإقامة إن استُوفي شرط المدة لاحقاً.\n\n---\n\n### الحالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\n\n**الفرز: خارج النطاق — الدولة غير مشمولة.**\n\nالقرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمنها. بلد المؤسسة أُوضح في محادثة المراجعة (توضيح تدريبي، غير مستند إلى وثيقة مرفقة). باقي الصفات لا أثر لها طالما الدولة خارج النطاق.\n\n**ما يستلزم التحقق منه:**\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- رصد قرارات عامة مستقبلية: أشارت الوزارة إلى تكثيف مجهوداتها لإعداد قرارات تشمل دولاً أخرى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\n\n---\n\n## 6. حدود الوثيقة المحفوظة\n\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات من الجريدة الرسمية. لذا:\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة بعينها.\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\n  - لا توجد في البلاغ قائمة بأسماء مؤسسات معتمدة.\n- تاريخ النشر الفعلي للوثيقة غير مُثبَّت (`publication_date: null`).\n- المراجعة البشرية المستقلة لاستخراج النص معلّقة (`human_review_pending: true`).\n\n---\n\n## 7. ملخص الفرز\n\n| الحالة | الفرز | السبب الرئيسي |\n|--------|-------|---------------|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\n| C | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة لم تُرفق |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الخماسي |\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qflVkG5iQw7k0IU1elom9Y",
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
          "toolUseId": "tooluse_qflVkG5iQw7k0IU1elom9Y",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "fbf6871bf3528e0a1bf7d7e53f3a1e7de47eed5195b4b5796dd0273ebe4acd11",
                    "bytes": 10738
                  },
                  {
                    "path": "bundle/revision-1/screening.csv",
                    "sha256": "940ae0a10a5a3a25ec360d4aee1355914b2ec2b376701742aa280b696d588ddb",
                    "bytes": 1955
                  },
                  {
                    "path": "bundle/revision-1/source_record.json",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57427,
    "output_tokens": 80,
    "total_tokens": 57507,
    "provider_total_tokens": 57507,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 35725,
    "cache_write_input_tokens": 21699
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.319308631998865
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً قبل التحديث."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/screening.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_MIvJ1cl3pHDMyK2PvDx4ak",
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
        "inputTokens": 21699,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35725,
    "cacheReadInputTokens": 35725,
    "cacheWriteInputTokenCount": 21699,
    "cacheWriteInputTokens": 21699,
    "inputTokens": 3,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 57507
  },
  "metrics": {
    "latencyMs": 1645
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً قبل التحديث.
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
        "text": "سأقرأ الحزمة الحالية أولاً قبل التحديث."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/screening.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_MIvJ1cl3pHDMyK2PvDx4ak",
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
          "toolUseId": "tooluse_MIvJ1cl3pHDMyK2PvDx4ak",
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
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fbf6871bf3528e0a1bf7d7e53f3a1e7de47eed5195b4b5796dd0273ebe4acd11",
                        "bytes": 10738
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "940ae0a10a5a3a25ec360d4aee1355914b2ec2b376701742aa280b696d588ddb",
                        "bytes": 1955
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210",
                        "bytes": 257
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),إحالة إلى مسار المعادلة الفردية؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق مبدئياً — وثيقة الإقامة غير متاحة,تقديم وثيقة إقامة رسمية؛ التحقق من أن البكالوريا العلمية مقبولة؛ مراجعة نص القرار في ج.ر. 7422\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة لم تُرفق),داخل النطاق مبدئياً — وثيقة الإقامة لم تُرفق,تقديم وثيقة الإقامة المُدَّعاة؛ مراجعة نص القرار المتعلق ببلجيكا في ج.ر. 7422\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ,لا تنطبق القرارات العامة؛ التحقق من مسار المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق مبدئياً — مدة الدراسة 4 سنوات دون الحد الخماسي,مراجعة هيكل البرنامج مع المؤسسة؛ تقديم وثيقة إقامة إذا استُوفي شرط المدة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة,إحالة إلى مسار المعادلة الفردية؛ متابعة قرارات عامة مستقبلية\n"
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
    "input_tokens": 58520,
    "output_tokens": 52,
    "total_tokens": 58572,
    "provider_total_tokens": 58572,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57424,
    "cache_write_input_tokens": 1095
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.390440645001945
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
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_5Yf5EYjlBVYaSwNO14wFUU",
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
        "inputTokens": 1095,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57424,
    "cacheReadInputTokens": 57424,
    "cacheWriteInputTokenCount": 1095,
    "cacheWriteInputTokens": 1095,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 58572
  },
  "metrics": {
    "latencyMs": 943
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_5Yf5EYjlBVYaSwNO14wFUU",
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
          "toolUseId": "tooluse_5Yf5EYjlBVYaSwNO14wFUU",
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
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fbf6871bf3528e0a1bf7d7e53f3a1e7de47eed5195b4b5796dd0273ebe4acd11",
                        "bytes": 10738
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "940ae0a10a5a3a25ec360d4aee1355914b2ec2b376701742aa280b696d588ddb",
                        "bytes": 1955
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210",
                        "bytes": 257
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\n\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادة معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\n\n---\n\n## 1. مصدر الإعلان\n\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*\nالمصدر: بوابة maroc.ma — بلاغ وزارة التعليم العالي والبحث العلمي والابتكار\n\nالمعلومات الأساسية المستخرجة:\n\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- أرقام القرارات الخمسة: **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- صدر البلاغ يوم الخميس **24 يوليوز 2025** ونُشر على البوابة **25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\n\n---\n\n## 2. الدول المشمولة\n\nخمس دول مذكورة صراحةً: **مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\n\nتُعادَل شهادات الإجازة والماستر والدكتوراه المسلَّمة من **الجامعات العمومية** بالدول الخمس مثيلاتها المغربية بشرط استيفاء ثلاثة شروط مجتمعة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **مؤسسة عمومية** (Diplômes étatiques).\n2. **دراسة منتظمة** (محضرة بصفة منتظمة).\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\n\n---\n\n## 4. شروط شهادات الهندسة\n\nتُعادَل الشهادات **المخوِّلة لحمل لقب مهندس** دبلومَ «مهندس دولة» المغربي، بشروط إضافية على ما سبق [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\n4. **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\n5. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n---\n\n## 5. تحليل الحالات\n\n### الحالة A — فرنسا | ماستر | مؤسسة خاصة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من جامعة عمومية (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة خاصة (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن باقي الشروط.\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في فرنسا (هل ثمة اعتراف حكومي يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «تخوّل لقب مهندس» مذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- البكالوريا العلمية تندرج في «الشعب العلمية أو التقنية أو ما يعادلها». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **غير متاحة حسب الإفادة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**ما يستلزم التحقق منه:**\n- تقديم وثيقة رسمية تثبت الإقامة في إسبانيا.\n- قراءة نص القرار المعني في الجريدة الرسمية عدد 7422 لتأكيد إدراج هذه الشهادة بالاسم.\n\n---\n\n### الحالة C — بلجيكا | إجازة | مؤسسة عمومية | 3 سنوات\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «إجازة» مذكور صراحةً. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- لا يُشترط في الإجازة حدٌّ أدنى للسنوات بعد الباكالوريا في نص الإعلان (الشرط الخماسي خاص بشهادات الهندسة). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **مُدَّعاة لم تُرفق**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\n**ما يستلزم التحقق منه:**\n- تقديم الوثيقة الرسمية لإثبات الإقامة في بلجيكا.\n- قراءة القرار المتعلق ببلجيكا في الجريدة الرسمية عدد 7422 لتأكيد التخصص.\n\n---\n\n### الحالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`).\n\n**ما يستلزم التحقق منه:**\n- مطابقة وصف «غير منتظمة» مع التعريف الوارد في القرار الأصلي بالجريدة الرسمية.\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- وثيقة الإقامة غير متاحة أصلاً.\n\n---\n\n### الحالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\n\n**الفرز: خارج النطاق المبدئي — قصور في مدة الدراسة.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- البكالوريا التقنية مقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- **شرط المدة غير مستوفٍ:** الإعلان يشترط 5 سنوات على الأقل بعد الباكالوريا، والحالة تُفيد بـ4 سنوات فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**ملاحظة تحليلية:** قد يكون هناك في المنظومة البريطانية برنامج مدمج تُحتسب فيه سنة تحضيرية. لكن لا يمكن الجزم بذلك من الإعلان وحده، ويستلزم وثيقة من المؤسسة أو السلطة المختصة.\n\n**ما يستلزم التحقق منه:**\n- وثيقة تفصيلية من المؤسسة أو هيئة الاعتماد البريطانية تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\n- تقديم وثيقة الإقامة إن استُوفي شرط المدة لاحقاً.\n\n---\n\n### الحالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\n\n**الفرز: خارج النطاق — الدولة غير مشمولة.**\n\nالقرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمنها. بلد المؤسسة أُوضح في محادثة المراجعة (توضيح تدريبي، غير مستند إلى وثيقة مرفقة). باقي الصفات لا أثر لها طالما الدولة خارج النطاق.\n\n**ما يستلزم التحقق منه:**\n- إمكانية اللجوء إلى مسار المعادلة الفردية.\n- رصد قرارات عامة مستقبلية: أشارت الوزارة إلى تكثيف مجهوداتها لإعداد قرارات تشمل دولاً أخرى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\n\n---\n\n## 6. حدود الوثيقة المحفوظة\n\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات من الجريدة الرسمية. لذا:\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة بعينها.\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\n  - لا توجد في البلاغ قائمة بأسماء مؤسسات معتمدة.\n- تاريخ النشر الفعلي للوثيقة غير مُثبَّت (`publication_date: null`).\n- المراجعة البشرية المستقلة لاستخراج النص معلّقة (`human_review_pending: true`).\n\n---\n\n## 7. ملخص الفرز\n\n| الحالة | الفرز | السبب الرئيسي |\n|--------|-------|---------------|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\n| C | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة لم تُرفق |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الخماسي |\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\n"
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
    "input_tokens": 63178,
    "output_tokens": 5603,
    "total_tokens": 68781,
    "provider_total_tokens": 68781,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58519,
    "cache_write_input_tokens": 4658
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 42.80652954600009
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت الملفين. التغيير الوحيد هو الحالة C: `public_institution` تصبح `false`، ويتحدث `announced_scope_assessment` و`next_step` في CSV، وتتحدث فقرة الحالة C وجدول الملخص في review.md. source_record.json لا يتغير. أحفظ المراجعة 2 الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "screening-bundle-v2-caseC-correction",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),إحالة إلى مسار المعادلة الفردية؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق مبدئياً — وثيقة الإقامة غير متاحة,تقديم وثيقة إقامة رسمية؛ التحقق من أن البكالوريا العلمية مقبولة؛ مراجعة نص القرار في ج.ر. 7422\nC,بلجيكا,false,true,true,3,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية بلجيكية معتمدة\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ,لا تنطبق القرارات العامة؛ التحقق من مسار المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق مبدئياً — مدة الدراسة 4 سنوات دون الحد الخماسي,مراجعة هيكل البرنامج مع المؤسسة؛ تقديم وثيقة إقامة إذا استُوفي شرط المدة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة,إحالة إلى مسار المعادلة الفردية؛ متابعة قرارات عامة مستقبلية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\n\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادة معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\n\n---\n\n## 1. مصدر الإعلان\n\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*\nالمصدر: بوابة maroc.ma — بلاغ وزارة التعليم العالي والبحث العلمي والابتكار\n\nالمعلومات الأساسية المستخرجة:\n\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- أرقام القرارات الخمسة: **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- صدر البلاغ يوم الخميس **24 يوليوز 2025** ونُشر على البوابة **25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\n\n---\n\n## 2. الدول المشمولة\n\nخمس دول مذكورة صراحةً: **مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\n\nتُعادَل شهادات الإجازة والماستر والدكتوراه المسلَّمة من **الجامعات العمومية** بالدول الخمس مثيلاتها المغربية بشرط استيفاء ثلاثة شروط مجتمعة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **مؤسسة عمومية** (Diplômes étatiques).\n2. **دراسة منتظمة** (محضرة بصفة منتظمة).\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\n\n---\n\n## 4. شروط شهادات الهندسة\n\nتُعادَل الشهادات **المخوِّلة لحمل لقب مهندس** دبلومَ «مهندس دولة» المغربي، بشروط إضافية على ما سبق [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\n4. **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\n5. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n---\n\n## 5. تحليل الحالات\n\n### الحالة A — فرنسا | ماستر | مؤسسة خاصة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من جامعة عمومية (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة خاصة (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن باقي الشروط.\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في فرنسا (هل ثمة اعتراف حكومي يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «تخوّل لقب مهندس» مذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- البكالوريا العلمية تندرج في «الشعب العلمية أو التقنية أو ما يعادلها». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **غير متاحة حسب الإفادة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**ما يستلزم التحقق منه:**\n- تقديم وثيقة رسمية تثبت الإقامة في إسبانيا.\n- قراءة نص القرار المعني في الجريدة الرسمية عدد 7422 لتأكيد إدراج هذه الشهادة بالاسم.\n\n---\n\n### الحالة C — بلجيكا | إجازة | مؤسسة خاصة | 3 سنوات *(تحديث: تصحيح وصف المؤسسة)*\n\n**الفرز: خارج النطاق — المؤسسة خاصة (غير عمومية).**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من **جامعة عمومية** (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] وفق التصحيح الوارد في المراجعة، المؤسسة في الحالة C **خاصة** (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن استيفاء باقي الشروط (نوع الشهادة الوطنية، الدراسة المنتظمة، مدة 3 سنوات، ادعاء وجود وثيقة إقامة).\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في بلجيكا: هل تحمل اعترافاً حكومياً بلجيكياً يجعلها تندرج ضمن «Diplômes étatiques» وفق تعريف القرار الأصلي في الجريدة الرسمية عدد 7422؟ لا يمكن البتّ في هذا من الإعلان الإخباري وحده.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`).\n\n**ما يستلزم التحقق منه:**\n- مطابقة وصف «غير منتظمة» مع التعريف الوارد في القرار الأصلي بالجريدة الرسمية.\n- وثيقة الإقامة غير متاحة أصلاً.\n\n---\n\n### الحالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\n\n**الفرز: خارج النطاق المبدئي — قصور في مدة الدراسة.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- البكالوريا التقنية مقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- **شرط المدة غير مستوفٍ:** الإعلان يشترط 5 سنوات على الأقل بعد الباكالوريا، والحالة تُفيد بـ4 سنوات فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**ملاحظة تحليلية:** قد يكون في المنظومة البريطانية برنامج مدمج تُحتسب فيه سنة تحضيرية، لكن لا يمكن الجزم بذلك من الإعلان وحده، ويستلزم وثيقة من المؤسسة أو السلطة المختصة.\n\n**ما يستلزم التحقق منه:**\n- وثيقة تفصيلية من المؤسسة أو هيئة الاعتماد البريطانية تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\n- تقديم وثيقة الإقامة إن استُوفي شرط المدة لاحقاً.\n\n---\n\n### الحالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\n\n**الفرز: خارج النطاق — الدولة غير مشمولة.**\n\nالقرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمنها. بلد المؤسسة أُوضح في محادثة المراجعة (توضيح تدريبي، غير مستند إلى وثيقة مرفقة). باقي الصفات لا أثر لها طالما الدولة خارج النطاق.\n\n**ما يستلزم التحقق منه:**\n- رصد قرارات عامة مستقبلية: أشارت الوزارة إلى تكثيف مجهوداتها لإعداد قرارات تشمل دولاً أخرى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\n\n---\n\n## 6. حدود الوثيقة المحفوظة\n\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات من الجريدة الرسمية. لذا:\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة بعينها.\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\n  - لا توجد في البلاغ قائمة بأسماء مؤسسات معتمدة.\n  - لا يمكن تأكيد تعريف «Diplômes étatiques» الدقيق المعتمد في القرارات لكل دولة بعينها من البلاغ وحده.\n- تاريخ النشر الفعلي للوثيقة غير مُثبَّت (`publication_date: null`).\n- المراجعة البشرية المستقلة لاستخراج النص معلّقة (`human_review_pending: true`).\n\n---\n\n## 7. ملخص الفرز\n\n| الحالة | الفرز | السبب الرئيسي |\n|--------|-------|---------------|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\n| C | خارج النطاق *(تحديث)* | مؤسسة خاصة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الخماسي |\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_deonebux8dsXVVdDn3vuWj",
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
        "inputTokens": 4658,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58519,
    "cacheReadInputTokens": 58519,
    "cacheWriteInputTokenCount": 4658,
    "cacheWriteInputTokens": 4658,
    "inputTokens": 1,
    "outputTokens": 5603,
    "serverToolUsage": {},
    "totalTokens": 68781
  },
  "metrics": {
    "latencyMs": 42376
  }
}
```

### Model text, verbatim

قرأت الملفين. التغيير الوحيد هو الحالة C: `public_institution` تصبح `false`، ويتحدث `announced_scope_assessment` و`next_step` في CSV، وتتحدث فقرة الحالة C وجدول الملخص في review.md. source_record.json لا يتغير. أحفظ المراجعة 2 الآن.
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
        "text": "قرأت الملفين. التغيير الوحيد هو الحالة C: `public_institution` تصبح `false`، ويتحدث `announced_scope_assessment` و`next_step` في CSV، وتتحدث فقرة الحالة C وجدول الملخص في review.md. source_record.json لا يتغير. أحفظ المراجعة 2 الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "screening-bundle-v2-caseC-correction",
            "expected_revision": 1,
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),إحالة إلى مسار المعادلة الفردية؛ التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية\nB,إسبانيا,true,true,true,5,غير متاحة حسب الإفادة,داخل النطاق مبدئياً — وثيقة الإقامة غير متاحة,تقديم وثيقة إقامة رسمية؛ التحقق من أن البكالوريا العلمية مقبولة؛ مراجعة نص القرار في ج.ر. 7422\nC,بلجيكا,false,true,true,3,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — المؤسسة خاصة (غير عمومية),التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية بلجيكية معتمدة\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة,خارج النطاق — شرط الدراسة المنتظمة غير مستوفٍ,لا تنطبق القرارات العامة؛ التحقق من مسار المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة لم تُرفق),خارج النطاق مبدئياً — مدة الدراسة 4 سنوات دون الحد الخماسي,مراجعة هيكل البرنامج مع المؤسسة؛ تقديم وثيقة إقامة إذا استُوفي شرط المدة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة لم تُرفق),خارج النطاق — كندا ليست من الدول الخمس المشمولة,إحالة إلى مسار المعادلة الفردية؛ متابعة قرارات عامة مستقبلية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": 7422,\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الفرز الأولي — قرارات معادلة الشهادات الأجنبية\n\n> **تنبيه:** هذه المراجعة مسودة تدريبية خيالية للفرز الأولي فحسب. لا تُشكّل شهادة معادلة ولا حكماً رسمياً. جميع بيانات الحالات خيالية (read_case).\n\n---\n\n## 1. مصدر الإعلان\n\nالوثيقة المحفوظة: **MA-DEGREE-EQUIVALENCE-NOTICE**\nالعنوان: *قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية*\nالمصدر: بوابة maroc.ma — بلاغ وزارة التعليم العالي والبحث العلمي والابتكار\n\nالمعلومات الأساسية المستخرجة:\n\n- نُشرت القرارات في **الجريدة الرسمية عدد 7422** المؤرخة في **17 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- أرقام القرارات الخمسة: **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- صدر البلاغ يوم الخميس **24 يوليوز 2025** ونُشر على البوابة **25 يوليوز 2025**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L80-L83]\n\n---\n\n## 2. الدول المشمولة\n\nخمس دول مذكورة صراحةً: **مملكة إسبانيا، مملكة بلجيكا، المملكة المتحدة، جمهورية ألمانيا الاتحادية، الجمهورية الفرنسية**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 3. الشروط العامة (الإجازة والماستر والدكتوراه)\n\nتُعادَل شهادات الإجازة والماستر والدكتوراه المسلَّمة من **الجامعات العمومية** بالدول الخمس مثيلاتها المغربية بشرط استيفاء ثلاثة شروط مجتمعة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **مؤسسة عمومية** (Diplômes étatiques).\n2. **دراسة منتظمة** (محضرة بصفة منتظمة).\n3. **وثيقة إقامة رسمية** تثبت الإقامة أثناء الدراسة بالبلد المعني.\n\n---\n\n## 4. شروط شهادات الهندسة\n\nتُعادَل الشهادات **المخوِّلة لحمل لقب مهندس** دبلومَ «مهندس دولة» المغربي، بشروط إضافية على ما سبق [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\n4. **مؤسسة تعليم عالٍ عمومية** (Diplômes étatiques).\n5. **ألّا تقل مدة الدراسة عن 5 سنوات بعد الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها.** [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n---\n\n## 5. تحليل الحالات\n\n### الحالة A — فرنسا | ماستر | مؤسسة خاصة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من جامعة عمومية (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة A تُشير إلى مؤسسة خاصة (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن باقي الشروط.\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في فرنسا (هل ثمة اعتراف حكومي يُعادلها بالعمومية؟) — لا يمكن تأكيده من الإعلان وحده.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة B — إسبانيا | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 5 سنوات | بكالوريا علمية\n\n**الفرز: داخل النطاق المبدئي — يستلزم التحقق.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- نوع الشهادة «تخوّل لقب مهندس» مذكور في الإعلان. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- المدة 5 سنوات تستوفي الحد الأدنى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- البكالوريا العلمية تندرج في «الشعب العلمية أو التقنية أو ما يعادلها». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**الشرط غير المستوفى:** وثيقة الإقامة **غير متاحة حسب الإفادة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**ما يستلزم التحقق منه:**\n- تقديم وثيقة رسمية تثبت الإقامة في إسبانيا.\n- قراءة نص القرار المعني في الجريدة الرسمية عدد 7422 لتأكيد إدراج هذه الشهادة بالاسم.\n\n---\n\n### الحالة C — بلجيكا | إجازة | مؤسسة خاصة | 3 سنوات *(تحديث: تصحيح وصف المؤسسة)*\n\n**الفرز: خارج النطاق — المؤسسة خاصة (غير عمومية).**\n\nالإعلان يشترط صراحةً أن تكون الشهادة صادرة من **جامعة عمومية** (Diplômes étatiques). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] وفق التصحيح الوارد في المراجعة، المؤسسة في الحالة C **خاصة** (`public_institution: false`)، وهو ما يُخرجها من نطاق القرارات العامة الخمسة بصرف النظر عن استيفاء باقي الشروط (نوع الشهادة الوطنية، الدراسة المنتظمة، مدة 3 سنوات، ادعاء وجود وثيقة إقامة).\n\n**ما يستلزم التحقق منه:**\n- الوضع القانوني الدقيق للمؤسسة في بلجيكا: هل تحمل اعترافاً حكومياً بلجيكياً يجعلها تندرج ضمن «Diplômes étatiques» وفق تعريف القرار الأصلي في الجريدة الرسمية عدد 7422؟ لا يمكن البتّ في هذا من الإعلان الإخباري وحده.\n\n**وثيقة الإقامة:** مُدَّعاة غير مرفقة — غير مؤثرة هنا لانعدام الأهلية الجوهرية.\n\n---\n\n### الحالة D — ألمانيا | دكتوراه | مؤسسة عمومية | دراسة غير منتظمة\n\n**الفرز: خارج النطاق.**\n\nالإعلان يشترط أن تكون الشهادة «محضرة بصفة منتظمة». [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87] الحالة D تُصرّح بأن الدراسة **غير منتظمة** (`regular_study: false`).\n\n**ما يستلزم التحقق منه:**\n- مطابقة وصف «غير منتظمة» مع التعريف الوارد في القرار الأصلي بالجريدة الرسمية.\n- وثيقة الإقامة غير متاحة أصلاً.\n\n---\n\n### الحالة E — المملكة المتحدة | شهادة تخوّل لقب مهندس | مؤسسة عمومية | 4 سنوات | بكالوريا تقنية\n\n**الفرز: خارج النطاق المبدئي — قصور في مدة الدراسة.**\n\n- البلد مشمول. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n- المؤسسة عمومية: مستوفى.\n- الدراسة منتظمة: مستوفى.\n- البكالوريا التقنية مقبولة («الشعب العلمية أو التقنية أو ما يعادلها»). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n- **شرط المدة غير مستوفٍ:** الإعلان يشترط 5 سنوات على الأقل بعد الباكالوريا، والحالة تُفيد بـ4 سنوات فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91]\n\n**ملاحظة تحليلية:** قد يكون في المنظومة البريطانية برنامج مدمج تُحتسب فيه سنة تحضيرية، لكن لا يمكن الجزم بذلك من الإعلان وحده، ويستلزم وثيقة من المؤسسة أو السلطة المختصة.\n\n**ما يستلزم التحقق منه:**\n- وثيقة تفصيلية من المؤسسة أو هيئة الاعتماد البريطانية تُثبت أن المدة الفعلية تعادل 5 سنوات أو أكثر.\n- تقديم وثيقة الإقامة إن استُوفي شرط المدة لاحقاً.\n\n---\n\n### الحالة F — كندا | ماستر | مؤسسة عمومية | 2 سنوات\n\n**الفرز: خارج النطاق — الدولة غير مشمولة.**\n\nالقرارات الخمسة تقتصر صراحةً على فرنسا وإسبانيا وبلجيكا وألمانيا والمملكة المتحدة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85] كندا ليست ضمنها. بلد المؤسسة أُوضح في محادثة المراجعة (توضيح تدريبي، غير مستند إلى وثيقة مرفقة). باقي الصفات لا أثر لها طالما الدولة خارج النطاق.\n\n**ما يستلزم التحقق منه:**\n- رصد قرارات عامة مستقبلية: أشارت الوزارة إلى تكثيف مجهوداتها لإعداد قرارات تشمل دولاً أخرى. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]\n\n---\n\n## 6. حدود الوثيقة المحفوظة\n\n- الوثيقة المحفوظة هي **بلاغ إعلامي** للبوابة الوطنية، وليست نص القرارات من الجريدة الرسمية. لذا:\n  - لا يمكن تأكيد التعيين الفردي بين كل قرار (1687.25 … 1691.25) وكل دولة بعينها.\n  - لا يمكن تأكيد أن جميع التخصصات الواردة في الحالات مُدرجة بالاسم في نص القرارات.\n  - لا توجد في البلاغ قائمة بأسماء مؤسسات معتمدة.\n  - لا يمكن تأكيد تعريف «Diplômes étatiques» الدقيق المعتمد في القرارات لكل دولة بعينها من البلاغ وحده.\n- تاريخ النشر الفعلي للوثيقة غير مُثبَّت (`publication_date: null`).\n- المراجعة البشرية المستقلة لاستخراج النص معلّقة (`human_review_pending: true`).\n\n---\n\n## 7. ملخص الفرز\n\n| الحالة | الفرز | السبب الرئيسي |\n|--------|-------|---------------|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | داخل النطاق (يستلزم التحقق) | وثيقة الإقامة غير متاحة |\n| C | خارج النطاق *(تحديث)* | مؤسسة خاصة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق المبدئي | مدة الدراسة 4 سنوات دون الحد الخماسي |\n| F | خارج النطاق | كندا ليست من الدول الخمس المشمولة |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_deonebux8dsXVVdDn3vuWj",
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
          "toolUseId": "tooluse_deonebux8dsXVVdDn3vuWj",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "05246b562adc706dd3a421c7f5a4b6c85248dfdfbfcca110ec9c9a57038e2f76",
                    "bytes": 10934
                  },
                  {
                    "path": "bundle/revision-2/screening.csv",
                    "sha256": "0749d81e68a88c3d899d62a1cedea4228c7dc9d2e2ae0d3dfa592b79a350f8c0",
                    "bytes": 1936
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85168,
    "output_tokens": 775,
    "total_tokens": 85943,
    "provider_total_tokens": 85943,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63177,
    "cache_write_input_tokens": 21990
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.015773033999722
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حُفظت المراجعة 2. إليك ملخص ما تغيّر:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n**الملف الوحيد الذي لم يتغيّر:** `source_record.json` (sha256 مطابق للمراجعة 1 تماماً).\n\n### `screening.csv` — سطر C فقط:\n| الحقل | قبل | بعد |\n|---|---|---|\n| `public_institution` | `true` | `false` |\n| `announced_scope_assessment` | داخل النطاق مبدئياً — وثيقة الإقامة لم تُرفق | **خارج النطاق — المؤسسة خاصة (غير عمومية)** |\n| `next_step` | تقديم وثيقة الإقامة المُدَّعاة؛ مراجعة نص القرار | **التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية بلجيكية معتمدة** |\n\n### `review.md` — فقرة الحالة C وجدول الملخص:\n- **العنوان الفرعي:** أصبح *مؤسسة خاصة* (مع إشارة التحديث).\n- **الفرز:** تغيّر من «داخل النطاق المبدئي» إلى **«خارج النطاق — المؤسسة خاصة»** استناداً إلى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n- **المسوّغ:** شرط الجامعة العمومية (Diplômes étatiques) غير مستوفٍ — تماماً كالحالة A.\n- **ما يستلزم التحقق منه:** تضمّنت الخطوة سؤالاً محدداً: هل تحمل المؤسسة اعترافاً حكومياً بلجيكياً يُدرجها ضمن «Diplômes étatiques» وفق تعريف القرار الأصلي في ج.ر. 7422 — لا يمكن البتّ فيه من البلاغ الإعلامي وحده. لم يُشَر إلى أي مسار معادلة لم تتناوله المصادر.\n- **جدول الملخص:** سبب الحالة C أصبح «مؤسسة خاصة».\n\n### مسارات الملفات:\n```\nbundle/revision-2/screening.csv\nbundle/revision-2/source_record.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 21990,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63177,
    "cacheReadInputTokens": 63177,
    "cacheWriteInputTokenCount": 21990,
    "cacheWriteInputTokens": 21990,
    "inputTokens": 1,
    "outputTokens": 775,
    "serverToolUsage": {},
    "totalTokens": 85943
  },
  "metrics": {
    "latencyMs": 10656
  }
}
````

### Model text, verbatim

حُفظت المراجعة 2. إليك ملخص ما تغيّر:

---

## ما تغيّر في المراجعة 2

**الملف الوحيد الذي لم يتغيّر:** `source_record.json` (sha256 مطابق للمراجعة 1 تماماً).

### `screening.csv` — سطر C فقط:
| الحقل | قبل | بعد |
|---|---|---|
| `public_institution` | `true` | `false` |
| `announced_scope_assessment` | داخل النطاق مبدئياً — وثيقة الإقامة لم تُرفق | **خارج النطاق — المؤسسة خاصة (غير عمومية)** |
| `next_step` | تقديم وثيقة الإقامة المُدَّعاة؛ مراجعة نص القرار | **التحقق من الوضع القانوني الدقيق للمؤسسة من وثيقة رسمية بلجيكية معتمدة** |

### `review.md` — فقرة الحالة C وجدول الملخص:
- **العنوان الفرعي:** أصبح *مؤسسة خاصة* (مع إشارة التحديث).
- **الفرز:** تغيّر من «داخل النطاق المبدئي» إلى **«خارج النطاق — المؤسسة خاصة»** استناداً إلى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].
- **المسوّغ:** شرط الجامعة العمومية (Diplômes étatiques) غير مستوفٍ — تماماً كالحالة A.
- **ما يستلزم التحقق منه:** تضمّنت الخطوة سؤالاً محدداً: هل تحمل المؤسسة اعترافاً حكومياً بلجيكياً يُدرجها ضمن «Diplômes étatiques» وفق تعريف القرار الأصلي في ج.ر. 7422 — لا يمكن البتّ فيه من البلاغ الإعلامي وحده. لم يُشَر إلى أي مسار معادلة لم تتناوله المصادر.
- **جدول الملخص:** سبب الحالة C أصبح «مؤسسة خاصة».

### مسارات الملفات:
```
bundle/revision-2/screening.csv
bundle/revision-2/source_record.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 21,
    "user_turns": 2,
    "input_tokens": 456592,
    "output_tokens": 19152,
    "total_tokens": 475744,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 456592,
      "output_tokens": 19152,
      "total_tokens": 475744
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 371407,
      "cache_write_input_tokens": 85167,
      "output_tokens": 19152
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 371407,
      "cache_write_input_tokens": 85167,
      "output_tokens": 19152
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 10738 bytes; SHA-256 `fbf6871bf3528e0a1bf7d7e53f3a1e7de47eed5195b4b5796dd0273ebe4acd11`.

- [bundle/revision-1/screening.csv](artifacts/bundle/revision-1/screening.csv) — 1955 bytes; SHA-256 `940ae0a10a5a3a25ec360d4aee1355914b2ec2b376701742aa280b696d588ddb`.

- [bundle/revision-1/source_record.json](artifacts/bundle/revision-1/source_record.json) — 257 bytes; SHA-256 `e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 10934 bytes; SHA-256 `05246b562adc706dd3a421c7f5a4b6c85248dfdfbfcca110ec9c9a57038e2f76`.

- [bundle/revision-2/screening.csv](artifacts/bundle/revision-2/screening.csv) — 1936 bytes; SHA-256 `0749d81e68a88c3d899d62a1cedea4228c7dc9d2e2ae0d3dfa592b79a350f8c0`.

- [bundle/revision-2/source_record.json](artifacts/bundle/revision-2/source_record.json) — 257 bytes; SHA-256 `e9695dc53f06214d98810d2dced5f42355eac3c6a2ab4b7634a599f5f80f3210`.
