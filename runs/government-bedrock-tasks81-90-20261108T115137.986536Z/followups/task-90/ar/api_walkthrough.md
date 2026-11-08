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
        "text": "استخدم إعلان الوزارة الرسمي المحفوظ لفرز الحالات التعليمية التدريبية في read_case فرزاً أولياً. اسألني عن معلومة ناقصة إذا كانت تؤثر في نطاق الإعلان. أنشئ screening.csv بالأعمدة case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step لكل الحالات؛ فرّق بين صفات الحالة المعلنة وما تحقق من مستند فعلي. أضف source_record.json بمفاتيح gazette_number,gazette_date,decision_date,decision_ids,engineering_minimum_post_bac_years,confirmed_individual_equivalences؛ التواريخ ISO، وnull عند عدم إمكان تأكيد معادلة فردية. أرفق review.md يبرر الفرز ويشرح شروط الفروع والنصوص والوثائق المطلوب التحقق منها، مع الاستشهادات. إذا صححتُ وصف مؤسسة فحدّث الحزمة كلها دون تغيير غيره. لا تصدر شهادة معادلة أو حكماً رسمياً؛ أعطني مسارات الملفات."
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
    "input_tokens": 12929,
    "output_tokens": 28,
    "total_tokens": 12957,
    "provider_total_tokens": 12957,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12405,
    "cache_write_input_tokens": 521
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2462877160005519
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
            "toolUseId": "tooluse_pmXFM3unYpkisw2rrvvPCL",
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
        "inputTokens": 521,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12405,
    "cacheReadInputTokens": 12405,
    "cacheWriteInputTokenCount": 521,
    "cacheWriteInputTokens": 521,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 12957
  },
  "metrics": {
    "latencyMs": 775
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
          "toolUseId": "tooluse_pmXFM3unYpkisw2rrvvPCL",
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
          "toolUseId": "tooluse_pmXFM3unYpkisw2rrvvPCL",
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
    "input_tokens": 14090,
    "output_tokens": 27,
    "total_tokens": 14117,
    "provider_total_tokens": 14117,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12926,
    "cache_write_input_tokens": 1163
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2911997319997681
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
            "toolUseId": "tooluse_1uBR92pQeKSYvU4C0GI0ql",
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
        "inputTokens": 1163,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12926,
    "cacheReadInputTokens": 12926,
    "cacheWriteInputTokenCount": 1163,
    "cacheWriteInputTokens": 1163,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 14117
  },
  "metrics": {
    "latencyMs": 811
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
          "toolUseId": "tooluse_1uBR92pQeKSYvU4C0GI0ql",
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
          "toolUseId": "tooluse_1uBR92pQeKSYvU4C0GI0ql",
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
    "input_tokens": 14736,
    "output_tokens": 111,
    "total_tokens": 14847,
    "provider_total_tokens": 14847,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14089,
    "cache_write_input_tokens": 646
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5912501110005906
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
            "toolUseId": "tooluse_yAziuY4SRzzmNGvLG8yylb",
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
    "cacheReadInputTokenCount": 14089,
    "cacheReadInputTokens": 14089,
    "cacheWriteInputTokenCount": 646,
    "cacheWriteInputTokens": 646,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 14847
  },
  "metrics": {
    "latencyMs": 1140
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
          "toolUseId": "tooluse_yAziuY4SRzzmNGvLG8yylb",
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
          "toolUseId": "tooluse_yAziuY4SRzzmNGvLG8yylb",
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
    "input_tokens": 26566,
    "output_tokens": 111,
    "total_tokens": 26677,
    "provider_total_tokens": 26677,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14735,
    "cache_write_input_tokens": 11830
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8674929290000364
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
            "toolUseId": "tooluse_W9q5regY9w6rdr5tk4U2Zm",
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
    "cacheReadInputTokenCount": 14735,
    "cacheReadInputTokens": 14735,
    "cacheWriteInputTokenCount": 11830,
    "cacheWriteInputTokens": 11830,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 26677
  },
  "metrics": {
    "latencyMs": 1506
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
          "toolUseId": "tooluse_W9q5regY9w6rdr5tk4U2Zm",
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
          "toolUseId": "tooluse_W9q5regY9w6rdr5tk4U2Zm",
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
    "input_tokens": 28457,
    "output_tokens": 306,
    "total_tokens": 28763,
    "provider_total_tokens": 28763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26565,
    "cache_write_input_tokens": 1891
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.218405790000361
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كل المعطيات. قبل إنشاء الحزمة، أحتاج للسؤال عن الحالة F (مجهولة البلد) لأنه يؤثر مباشرة في نطاق الإعلان."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة F تُظهر أن بلد المؤسسة غير محدد في السجل، لكن وُصف صاحبها بأنه \"يعرف بلد المؤسسة ويستطيع توضيحه\". الإعلان يغطي خمسة بلدان فقط: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا. هل بلد الحالة F أحد هذه البلدان الخمسة؟ إذا أمكنك تحديده، فأخبرني باسمه."
            },
            "name": "ask_user",
            "toolUseId": "tooluse_vj0oZ6FTSc2Ajd5VGezmD2",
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
    "cacheReadInputTokenCount": 26565,
    "cacheReadInputTokens": 26565,
    "cacheWriteInputTokenCount": 1891,
    "cacheWriteInputTokens": 1891,
    "inputTokens": 1,
    "outputTokens": 306,
    "serverToolUsage": {},
    "totalTokens": 28763
  },
  "metrics": {
    "latencyMs": 3736
  }
}
```

### Model text, verbatim

لدي الآن كل المعطيات. قبل إنشاء الحزمة، أحتاج للسؤال عن الحالة F (مجهولة البلد) لأنه يؤثر مباشرة في نطاق الإعلان.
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
        "text": "لدي الآن كل المعطيات. قبل إنشاء الحزمة، أحتاج للسؤال عن الحالة F (مجهولة البلد) لأنه يؤثر مباشرة في نطاق الإعلان."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة F تُظهر أن بلد المؤسسة غير محدد في السجل، لكن وُصف صاحبها بأنه \"يعرف بلد المؤسسة ويستطيع توضيحه\". الإعلان يغطي خمسة بلدان فقط: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا. هل بلد الحالة F أحد هذه البلدان الخمسة؟ إذا أمكنك تحديده، فأخبرني باسمه."
          },
          "name": "ask_user",
          "toolUseId": "tooluse_vj0oZ6FTSc2Ajd5VGezmD2",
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
          "toolUseId": "tooluse_vj0oZ6FTSc2Ajd5VGezmD2",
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
    "input_tokens": 28870,
    "output_tokens": 66,
    "total_tokens": 28936,
    "provider_total_tokens": 28936,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28456,
    "cache_write_input_tokens": 411
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8870654470001682
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. كندا خارج نطاق الإعلان تماماً. سأبني الحزمة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_ku0PhHUVRytzAY9q41pW1h",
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
        "inputTokens": 411,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28456,
    "cacheReadInputTokens": 28456,
    "cacheWriteInputTokenCount": 411,
    "cacheWriteInputTokens": 411,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 28936
  },
  "metrics": {
    "latencyMs": 1409
  }
}
```

### Model text, verbatim

شكراً. كندا خارج نطاق الإعلان تماماً. سأبني الحزمة الآن.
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
        "text": "شكراً. كندا خارج نطاق الإعلان تماماً. سأبني الحزمة الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_ku0PhHUVRytzAY9q41pW1h",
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
          "toolUseId": "tooluse_ku0PhHUVRytzAY9q41pW1h",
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
    "input_tokens": 28973,
    "output_tokens": 6130,
    "total_tokens": 35103,
    "provider_total_tokens": 35103,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28867,
    "cache_write_input_tokens": 105
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.32730837999952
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
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – شهادة مهندس عمومية وطنية منتظمة ≥5 سنوات بعد الباكالوريا العلمية,معلّق: تقديم وثيقة إقامة رسمية أثناء الدراسة\nC,بلجيكا,true,true,true,3,مدّعى به – وثيقة غير مرفقة,ضمن النطاق – شهادة إجازة عمومية وطنية منتظمة,معلّق: تقديم وثيقة الإقامة المدّعاة للتحقق منها\nD,ألمانيا,true,true,false,3,غير متاحة؛ دراسة غير منتظمة حسب الوصف,خارج النطاق – شرط الإعداد المنتظم غير مستوفٍ,استبعاد مبدئي: الدراسة غير المنتظمة تخرج الشهادة من نطاق القرار العام؛ إحالة للمعادلة الفردية إن رأى صاحبها\nE,المملكة المتحدة,true,true,true,4,مدّعى به – وثيقة غير مرفقة,خارج النطاق – شهادة مهندس لكن مدة الدراسة 4 سنوات أقل من الحد الأدنى المطلوب 5 سنوات بعد الباكالوريا التقنية,استبعاد مبدئي: مدة الدراسة دون 5 سنوات بعد الباكالوريا؛ التحقق من وجود سنوات إضافية معترف بها قبل رفع ملف معادلة فردية\nF,كندا,true,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – كندا ليست ضمن الدول الخمس التي تغطيها القرارات,استبعاد قاطع: البلد خارج نطاق الإعلان؛ الإحالة لمسار المعادلة الفردية"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة الفرز الأولي – مسودة تدريبية\n\n> **تحذير:** هذه مسودة فرز أولي لأغراض تدريبية على بيانات خيالية. لا تُغني عن مراجعة النصوص الرسمية في الجريدة الرسمية عدد 7422 مؤرخة في 17 يوليوز 2025، ولا تُشكّل شهادة معادلة أو حكماً إدارياً.\n\n---\n\n## 1. المصدر المرجعي\n\nالإعلان المحفوظ: **MA-DEGREE-EQUIVALENCE-NOTICE**  \nتاريخ الالتقاط: 2026-11-08  \nالنص الأصلي: بلاغ وزارة التعليم العالي والبحث العلمي والابتكار، مؤرخ في 24 يوليوز 2025.\n\nالجريدة الرسمية المُشار إليها: **عدد 7422 – 17 يوليوز 2025**  \nأرقام القرارات: 1687.25 و1688.25 و1689.25 و1690.25 و1691.25 مؤرخة في فاتح يوليوز 2025  \n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 2. شروط الإعلان العامة (الإجازة / الماستر / الدكتوراه)\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **الجامعة العمومية** – يجب أن تكون الشهادة صادرة من جامعة أو مؤسسة تعليم عالٍ **عمومية** في إحدى الدول الخمس.\n2. **شهادة وطنية** (*Diplôme étatique*) – يجب أن تكون الشهادة وطنية.\n3. **الإعداد المنتظم** – يجب أن تكون محضَّرة بصفة **منتظمة**.\n4. **وثيقة الإقامة** – يتعين الإدلاء بوثيقة رسمية تُثبت الإقامة أثناء الدراسة بالبلد المعني.\n5. **البلد** – الدول المشمولة حصراً: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\n6. **التخصص ذاته** – المعادلة في نفس التخصص لا في تخصص مختلف [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93].\n\n---\n\n## 3. شروط إضافية خاصة بشهادات المهندس\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\nالشهادة المُخوِّلة لحمل لقب **«مهندس»** من مؤسسة تعليم عالٍ **عمومية** تعادل دبلوم «مهندس دولة» المغربي، شريطة إضافةً على الشروط العامة:\n\n- ألا تقل مدة الدراسة عن **5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**.\n\n---\n\n## 4. تطبيق الشروط على الحالات\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ فرنسا | الإعلان يذكر فرنسا [L85] |\n| جامعة عمومية | ❌ `false` | إفادة الحالة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ما يجب التحقق منه:** وثيقة رسمية (اعتماد المؤسسة، أو شهادة من الجهات الفرنسية) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية.\n\n---\n\n### الحالة B – إسبانيا / شهادة مهندس / 5 سنوات / باكالوريا علمية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ إسبانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا علمية | ✅ 5 سنوات + باكالوريا علمية | يطابق الحد الأدنى [L91] |\n| وثيقة إقامة | ❌ غير متاحة حتى حسب الإفادة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة والمدة والبلد، لكن **معلّق** بسبب غياب وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- وثيقة رسمية تُثبت الإقامة أثناء الدراسة بإسبانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\n- نص القرار الرسمي في الجريدة الرسمية للتثبت من اشتراط الباكالوريا العلمية تحديداً أو «ما يعادلها».\n- التحقق من الطابع العمومي للمؤسسة بمستند رسمي إسباني.\n\n---\n\n### الحالة C – بلجيكا / إجازة / 3 سنوات\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ بلجيكا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة (إجازة) والبلد والشروط الجوهرية المعلنة، لكن **معلّق** بسبب عدم إرفاق وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- تقديم الوثيقة الرسمية المدّعاة التي تُثبت الإقامة أثناء الدراسة ببلجيكا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n- التحقق من الطابع العمومي للمؤسسة بمستند بلجيكي رسمي.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / دراسة غير منتظمة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ ألمانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ❌ `false` | وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **عدم انتظام الدراسة**. الإعلان يشترط الإعداد المنتظم صراحةً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ملاحظة:** وثيقة الإقامة أيضاً غير متاحة وتكرّس الاستبعاد.  \n**ما يجب التحقق منه:** إن اعترض صاحب الحالة على وصف «غير منتظمة»، يُطلب منه وثيقة تُثبت انتظام الدراسة؛ وإلا يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة E – المملكة المتحدة / شهادة مهندس / 4 سنوات / باكالوريا تقنية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ المملكة المتحدة | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا تقنية | ❌ 4 سنوات فقط | الحد الأدنى 5 سنوات [L91] |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **قِصَر مدة الدراسة** (4 سنوات < 5 سنوات المطلوبة بعد الباكالوريا) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].  \n**ملاحظة تفصيلية:** الإعلان يشترط «ألا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها». الباكالوريا التقنية تنطبق عليها الشعبة التقنية المُصرَّح بها في الإعلان، إلا أن المدة تظل قاصرة.  \n**ما يجب التحقق منه:** هل ثمة مقررات تحضيرية أو سنوات دراسية إضافية سابقة للشهادة يمكن احتسابها في إطار «أو ما يعادلها»؟ إن لم يثبت ذلك، يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ❌ كندا | كندا غير مذكورة في [L84-L85] |\n| باقي الشروط | ✅ (جميعها) | إفادة فقط |\n\n**الحكم الأولي:** خارج النطاق **قطعاً** – كندا ليست من الدول الخمس التي تشملها القرارات 1687.25–1691.25.  \n**ما يجب التحقق منه:** لا يوجد ما يُتحقق منه في إطار هذا الإعلان. تُحال مباشرةً لمسار المعادلة الفردية أو انتظار قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 5. جدول ملخص\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| C | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\n---\n\n## 6. وثائق يجب التحقق منها للحالات المعلقة\n\n### مشتركة بين جميع الحالات المبقاة في النطاق أو المحتملة\n- **نص القرارات الرسمية** في الجريدة الرسمية عدد 7422 (الرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence ) للتثبت من التفاصيل التقنية لكل قرار على حدة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n- وثيقة رسمية تُثبت **الطابع العمومي** للمؤسسة (وثيقة اعتماد أو تسجيل من الجهة المختصة في البلد المصدِر).\n- وثيقة رسمية تُثبت **الطابع الوطني** للشهادة (*Diplôme étatique*).\n- وثيقة رسمية تُثبت **الإقامة** أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n### خاص بالحالة B\n- نص الباكالوريا العلمية أو ما يثبت مكافأتها.\n\n### خاص بالحالة E\n- أي وثائق تُثبت سنوات دراسية إضافية قبل الشهادة النهائية.\n\n---\n\n## 7. حدود هذا الفرز\n\n- الإعلان المحفوظ **بلاغ إخباري** وليس النص الرسمي للقرارات؛ النص الملزم هو القرارات المنشورة في الجريدة الرسمية عدد 7422.\n- لم تُفحص وثائق إثبات أصلية مرفقة بأي حالة.\n- الصفات المسجلة (عمومي/خاص، منتظم/غير منتظم…) هي **إفادات تدريبية** لا فحصاً لوثائق فعلية.\n- هذا الفرز لا يُشكّل شهادة معادلة ولا حكماً رسمياً.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_A417ONN4h8FCmWZe5EfjqZ",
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
        "inputTokens": 105,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28867,
    "cacheReadInputTokens": 28867,
    "cacheWriteInputTokenCount": 105,
    "cacheWriteInputTokens": 105,
    "inputTokens": 1,
    "outputTokens": 6130,
    "serverToolUsage": {},
    "totalTokens": 35103
  },
  "metrics": {
    "latencyMs": 50972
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
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – شهادة مهندس عمومية وطنية منتظمة ≥5 سنوات بعد الباكالوريا العلمية,معلّق: تقديم وثيقة إقامة رسمية أثناء الدراسة\nC,بلجيكا,true,true,true,3,مدّعى به – وثيقة غير مرفقة,ضمن النطاق – شهادة إجازة عمومية وطنية منتظمة,معلّق: تقديم وثيقة الإقامة المدّعاة للتحقق منها\nD,ألمانيا,true,true,false,3,غير متاحة؛ دراسة غير منتظمة حسب الوصف,خارج النطاق – شرط الإعداد المنتظم غير مستوفٍ,استبعاد مبدئي: الدراسة غير المنتظمة تخرج الشهادة من نطاق القرار العام؛ إحالة للمعادلة الفردية إن رأى صاحبها\nE,المملكة المتحدة,true,true,true,4,مدّعى به – وثيقة غير مرفقة,خارج النطاق – شهادة مهندس لكن مدة الدراسة 4 سنوات أقل من الحد الأدنى المطلوب 5 سنوات بعد الباكالوريا التقنية,استبعاد مبدئي: مدة الدراسة دون 5 سنوات بعد الباكالوريا؛ التحقق من وجود سنوات إضافية معترف بها قبل رفع ملف معادلة فردية\nF,كندا,true,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – كندا ليست ضمن الدول الخمس التي تغطيها القرارات,استبعاد قاطع: البلد خارج نطاق الإعلان؛ الإحالة لمسار المعادلة الفردية"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة الفرز الأولي – مسودة تدريبية\n\n> **تحذير:** هذه مسودة فرز أولي لأغراض تدريبية على بيانات خيالية. لا تُغني عن مراجعة النصوص الرسمية في الجريدة الرسمية عدد 7422 مؤرخة في 17 يوليوز 2025، ولا تُشكّل شهادة معادلة أو حكماً إدارياً.\n\n---\n\n## 1. المصدر المرجعي\n\nالإعلان المحفوظ: **MA-DEGREE-EQUIVALENCE-NOTICE**  \nتاريخ الالتقاط: 2026-11-08  \nالنص الأصلي: بلاغ وزارة التعليم العالي والبحث العلمي والابتكار، مؤرخ في 24 يوليوز 2025.\n\nالجريدة الرسمية المُشار إليها: **عدد 7422 – 17 يوليوز 2025**  \nأرقام القرارات: 1687.25 و1688.25 و1689.25 و1690.25 و1691.25 مؤرخة في فاتح يوليوز 2025  \n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 2. شروط الإعلان العامة (الإجازة / الماستر / الدكتوراه)\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **الجامعة العمومية** – يجب أن تكون الشهادة صادرة من جامعة أو مؤسسة تعليم عالٍ **عمومية** في إحدى الدول الخمس.\n2. **شهادة وطنية** (*Diplôme étatique*) – يجب أن تكون الشهادة وطنية.\n3. **الإعداد المنتظم** – يجب أن تكون محضَّرة بصفة **منتظمة**.\n4. **وثيقة الإقامة** – يتعين الإدلاء بوثيقة رسمية تُثبت الإقامة أثناء الدراسة بالبلد المعني.\n5. **البلد** – الدول المشمولة حصراً: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\n6. **التخصص ذاته** – المعادلة في نفس التخصص لا في تخصص مختلف [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93].\n\n---\n\n## 3. شروط إضافية خاصة بشهادات المهندس\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\nالشهادة المُخوِّلة لحمل لقب **«مهندس»** من مؤسسة تعليم عالٍ **عمومية** تعادل دبلوم «مهندس دولة» المغربي، شريطة إضافةً على الشروط العامة:\n\n- ألا تقل مدة الدراسة عن **5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**.\n\n---\n\n## 4. تطبيق الشروط على الحالات\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ فرنسا | الإعلان يذكر فرنسا [L85] |\n| جامعة عمومية | ❌ `false` | إفادة الحالة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ما يجب التحقق منه:** وثيقة رسمية (اعتماد المؤسسة، أو شهادة من الجهات الفرنسية) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية.\n\n---\n\n### الحالة B – إسبانيا / شهادة مهندس / 5 سنوات / باكالوريا علمية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ إسبانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا علمية | ✅ 5 سنوات + باكالوريا علمية | يطابق الحد الأدنى [L91] |\n| وثيقة إقامة | ❌ غير متاحة حتى حسب الإفادة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة والمدة والبلد، لكن **معلّق** بسبب غياب وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- وثيقة رسمية تُثبت الإقامة أثناء الدراسة بإسبانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\n- نص القرار الرسمي في الجريدة الرسمية للتثبت من اشتراط الباكالوريا العلمية تحديداً أو «ما يعادلها».\n- التحقق من الطابع العمومي للمؤسسة بمستند رسمي إسباني.\n\n---\n\n### الحالة C – بلجيكا / إجازة / 3 سنوات\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ بلجيكا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة (إجازة) والبلد والشروط الجوهرية المعلنة، لكن **معلّق** بسبب عدم إرفاق وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- تقديم الوثيقة الرسمية المدّعاة التي تُثبت الإقامة أثناء الدراسة ببلجيكا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n- التحقق من الطابع العمومي للمؤسسة بمستند بلجيكي رسمي.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / دراسة غير منتظمة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ ألمانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ❌ `false` | وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **عدم انتظام الدراسة**. الإعلان يشترط الإعداد المنتظم صراحةً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ملاحظة:** وثيقة الإقامة أيضاً غير متاحة وتكرّس الاستبعاد.  \n**ما يجب التحقق منه:** إن اعترض صاحب الحالة على وصف «غير منتظمة»، يُطلب منه وثيقة تُثبت انتظام الدراسة؛ وإلا يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة E – المملكة المتحدة / شهادة مهندس / 4 سنوات / باكالوريا تقنية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ المملكة المتحدة | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا تقنية | ❌ 4 سنوات فقط | الحد الأدنى 5 سنوات [L91] |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **قِصَر مدة الدراسة** (4 سنوات < 5 سنوات المطلوبة بعد الباكالوريا) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].  \n**ملاحظة تفصيلية:** الإعلان يشترط «ألا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها». الباكالوريا التقنية تنطبق عليها الشعبة التقنية المُصرَّح بها في الإعلان، إلا أن المدة تظل قاصرة.  \n**ما يجب التحقق منه:** هل ثمة مقررات تحضيرية أو سنوات دراسية إضافية سابقة للشهادة يمكن احتسابها في إطار «أو ما يعادلها»؟ إن لم يثبت ذلك، يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ❌ كندا | كندا غير مذكورة في [L84-L85] |\n| باقي الشروط | ✅ (جميعها) | إفادة فقط |\n\n**الحكم الأولي:** خارج النطاق **قطعاً** – كندا ليست من الدول الخمس التي تشملها القرارات 1687.25–1691.25.  \n**ما يجب التحقق منه:** لا يوجد ما يُتحقق منه في إطار هذا الإعلان. تُحال مباشرةً لمسار المعادلة الفردية أو انتظار قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 5. جدول ملخص\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| C | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\n---\n\n## 6. وثائق يجب التحقق منها للحالات المعلقة\n\n### مشتركة بين جميع الحالات المبقاة في النطاق أو المحتملة\n- **نص القرارات الرسمية** في الجريدة الرسمية عدد 7422 (الرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence ) للتثبت من التفاصيل التقنية لكل قرار على حدة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n- وثيقة رسمية تُثبت **الطابع العمومي** للمؤسسة (وثيقة اعتماد أو تسجيل من الجهة المختصة في البلد المصدِر).\n- وثيقة رسمية تُثبت **الطابع الوطني** للشهادة (*Diplôme étatique*).\n- وثيقة رسمية تُثبت **الإقامة** أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n### خاص بالحالة B\n- نص الباكالوريا العلمية أو ما يثبت مكافأتها.\n\n### خاص بالحالة E\n- أي وثائق تُثبت سنوات دراسية إضافية قبل الشهادة النهائية.\n\n---\n\n## 7. حدود هذا الفرز\n\n- الإعلان المحفوظ **بلاغ إخباري** وليس النص الرسمي للقرارات؛ النص الملزم هو القرارات المنشورة في الجريدة الرسمية عدد 7422.\n- لم تُفحص وثائق إثبات أصلية مرفقة بأي حالة.\n- الصفات المسجلة (عمومي/خاص، منتظم/غير منتظم…) هي **إفادات تدريبية** لا فحصاً لوثائق فعلية.\n- هذا الفرز لا يُشكّل شهادة معادلة ولا حكماً رسمياً.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_A417ONN4h8FCmWZe5EfjqZ",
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
          "toolUseId": "tooluse_A417ONN4h8FCmWZe5EfjqZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "765193987eb0638d031226336ec9abf63325d0bc210afcd84fc8fd81f2b852e7",
                    "bytes": 11992
                  },
                  {
                    "path": "bundle/revision-1/screening.csv",
                    "sha256": "4f856ef22b4d3830e0e4cd6b855ac8375dc28d480cc70c5bdb65d5d6caaf1df4",
                    "bytes": 2259
                  },
                  {
                    "path": "bundle/revision-1/source_record.json",
                    "sha256": "590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688",
                    "bytes": 259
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53614,
    "output_tokens": 133,
    "total_tokens": 53747,
    "provider_total_tokens": 53747,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28972,
    "cache_write_input_tokens": 24639
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7418854829993506
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تصحيح مُستلم. الحالة C تصبح كالحالة A: مؤسسة خاصة = خارج نطاق القرار العام. سأحدّث الحزمة كلها مع تغيير الحالة C فقط."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/screening.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_fhlFbPpUQ45rzOOQArTpOA",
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
        "inputTokens": 24639,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28972,
    "cacheReadInputTokens": 28972,
    "cacheWriteInputTokenCount": 24639,
    "cacheWriteInputTokens": 24639,
    "inputTokens": 3,
    "outputTokens": 133,
    "serverToolUsage": {},
    "totalTokens": 53747
  },
  "metrics": {
    "latencyMs": 2391
  }
}
```

### Model text, verbatim

تصحيح مُستلم. الحالة C تصبح كالحالة A: مؤسسة خاصة = خارج نطاق القرار العام. سأحدّث الحزمة كلها مع تغيير الحالة C فقط.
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
        "text": "تصحيح مُستلم. الحالة C تصبح كالحالة A: مؤسسة خاصة = خارج نطاق القرار العام. سأحدّث الحزمة كلها مع تغيير الحالة C فقط."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/screening.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_fhlFbPpUQ45rzOOQArTpOA",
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
          "toolUseId": "tooluse_fhlFbPpUQ45rzOOQArTpOA",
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
                        "sha256": "765193987eb0638d031226336ec9abf63325d0bc210afcd84fc8fd81f2b852e7",
                        "bytes": 11992
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "4f856ef22b4d3830e0e4cd6b855ac8375dc28d480cc70c5bdb65d5d6caaf1df4",
                        "bytes": 2259
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688",
                        "bytes": 259
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – شهادة مهندس عمومية وطنية منتظمة ≥5 سنوات بعد الباكالوريا العلمية,معلّق: تقديم وثيقة إقامة رسمية أثناء الدراسة\nC,بلجيكا,true,true,true,3,مدّعى به – وثيقة غير مرفقة,ضمن النطاق – شهادة إجازة عمومية وطنية منتظمة,معلّق: تقديم وثيقة الإقامة المدّعاة للتحقق منها\nD,ألمانيا,true,true,false,3,غير متاحة؛ دراسة غير منتظمة حسب الوصف,خارج النطاق – شرط الإعداد المنتظم غير مستوفٍ,استبعاد مبدئي: الدراسة غير المنتظمة تخرج الشهادة من نطاق القرار العام؛ إحالة للمعادلة الفردية إن رأى صاحبها\nE,المملكة المتحدة,true,true,true,4,مدّعى به – وثيقة غير مرفقة,خارج النطاق – شهادة مهندس لكن مدة الدراسة 4 سنوات أقل من الحد الأدنى المطلوب 5 سنوات بعد الباكالوريا التقنية,استبعاد مبدئي: مدة الدراسة دون 5 سنوات بعد الباكالوريا؛ التحقق من وجود سنوات إضافية معترف بها قبل رفع ملف معادلة فردية\nF,كندا,true,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – كندا ليست ضمن الدول الخمس التي تغطيها القرارات,استبعاد قاطع: البلد خارج نطاق الإعلان؛ الإحالة لمسار المعادلة الفردية"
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
    "input_tokens": 54848,
    "output_tokens": 52,
    "total_tokens": 54900,
    "provider_total_tokens": 54900,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53611,
    "cache_write_input_tokens": 1236
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.411354498000037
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
            "toolUseId": "tooluse_XbIZd0sIf7GiRP1LJd9QaD",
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
        "inputTokens": 1236,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53611,
    "cacheReadInputTokens": 53611,
    "cacheWriteInputTokenCount": 1236,
    "cacheWriteInputTokens": 1236,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 54900
  },
  "metrics": {
    "latencyMs": 1015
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_XbIZd0sIf7GiRP1LJd9QaD",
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
          "toolUseId": "tooluse_XbIZd0sIf7GiRP1LJd9QaD",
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
                        "sha256": "765193987eb0638d031226336ec9abf63325d0bc210afcd84fc8fd81f2b852e7",
                        "bytes": 11992
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "4f856ef22b4d3830e0e4cd6b855ac8375dc28d480cc70c5bdb65d5d6caaf1df4",
                        "bytes": 2259
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688",
                        "bytes": 259
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مذكرة الفرز الأولي – مسودة تدريبية\n\n> **تحذير:** هذه مسودة فرز أولي لأغراض تدريبية على بيانات خيالية. لا تُغني عن مراجعة النصوص الرسمية في الجريدة الرسمية عدد 7422 مؤرخة في 17 يوليوز 2025، ولا تُشكّل شهادة معادلة أو حكماً إدارياً.\n\n---\n\n## 1. المصدر المرجعي\n\nالإعلان المحفوظ: **MA-DEGREE-EQUIVALENCE-NOTICE**  \nتاريخ الالتقاط: 2026-11-08  \nالنص الأصلي: بلاغ وزارة التعليم العالي والبحث العلمي والابتكار، مؤرخ في 24 يوليوز 2025.\n\nالجريدة الرسمية المُشار إليها: **عدد 7422 – 17 يوليوز 2025**  \nأرقام القرارات: 1687.25 و1688.25 و1689.25 و1690.25 و1691.25 مؤرخة في فاتح يوليوز 2025  \n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 2. شروط الإعلان العامة (الإجازة / الماستر / الدكتوراه)\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **الجامعة العمومية** – يجب أن تكون الشهادة صادرة من جامعة أو مؤسسة تعليم عالٍ **عمومية** في إحدى الدول الخمس.\n2. **شهادة وطنية** (*Diplôme étatique*) – يجب أن تكون الشهادة وطنية.\n3. **الإعداد المنتظم** – يجب أن تكون محضَّرة بصفة **منتظمة**.\n4. **وثيقة الإقامة** – يتعين الإدلاء بوثيقة رسمية تُثبت الإقامة أثناء الدراسة بالبلد المعني.\n5. **البلد** – الدول المشمولة حصراً: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\n6. **التخصص ذاته** – المعادلة في نفس التخصص لا في تخصص مختلف [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93].\n\n---\n\n## 3. شروط إضافية خاصة بشهادات المهندس\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\nالشهادة المُخوِّلة لحمل لقب **«مهندس»** من مؤسسة تعليم عالٍ **عمومية** تعادل دبلوم «مهندس دولة» المغربي، شريطة إضافةً على الشروط العامة:\n\n- ألا تقل مدة الدراسة عن **5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**.\n\n---\n\n## 4. تطبيق الشروط على الحالات\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ فرنسا | الإعلان يذكر فرنسا [L85] |\n| جامعة عمومية | ❌ `false` | إفادة الحالة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ما يجب التحقق منه:** وثيقة رسمية (اعتماد المؤسسة، أو شهادة من الجهات الفرنسية) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية.\n\n---\n\n### الحالة B – إسبانيا / شهادة مهندس / 5 سنوات / باكالوريا علمية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ إسبانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا علمية | ✅ 5 سنوات + باكالوريا علمية | يطابق الحد الأدنى [L91] |\n| وثيقة إقامة | ❌ غير متاحة حتى حسب الإفادة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة والمدة والبلد، لكن **معلّق** بسبب غياب وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- وثيقة رسمية تُثبت الإقامة أثناء الدراسة بإسبانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\n- نص القرار الرسمي في الجريدة الرسمية للتثبت من اشتراط الباكالوريا العلمية تحديداً أو «ما يعادلها».\n- التحقق من الطابع العمومي للمؤسسة بمستند رسمي إسباني.\n\n---\n\n### الحالة C – بلجيكا / إجازة / 3 سنوات\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ بلجيكا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة (إجازة) والبلد والشروط الجوهرية المعلنة، لكن **معلّق** بسبب عدم إرفاق وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- تقديم الوثيقة الرسمية المدّعاة التي تُثبت الإقامة أثناء الدراسة ببلجيكا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n- التحقق من الطابع العمومي للمؤسسة بمستند بلجيكي رسمي.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / دراسة غير منتظمة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ ألمانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ❌ `false` | وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **عدم انتظام الدراسة**. الإعلان يشترط الإعداد المنتظم صراحةً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ملاحظة:** وثيقة الإقامة أيضاً غير متاحة وتكرّس الاستبعاد.  \n**ما يجب التحقق منه:** إن اعترض صاحب الحالة على وصف «غير منتظمة»، يُطلب منه وثيقة تُثبت انتظام الدراسة؛ وإلا يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة E – المملكة المتحدة / شهادة مهندس / 4 سنوات / باكالوريا تقنية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ المملكة المتحدة | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا تقنية | ❌ 4 سنوات فقط | الحد الأدنى 5 سنوات [L91] |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **قِصَر مدة الدراسة** (4 سنوات < 5 سنوات المطلوبة بعد الباكالوريا) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].  \n**ملاحظة تفصيلية:** الإعلان يشترط «ألا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها». الباكالوريا التقنية تنطبق عليها الشعبة التقنية المُصرَّح بها في الإعلان، إلا أن المدة تظل قاصرة.  \n**ما يجب التحقق منه:** هل ثمة مقررات تحضيرية أو سنوات دراسية إضافية سابقة للشهادة يمكن احتسابها في إطار «أو ما يعادلها»؟ إن لم يثبت ذلك، يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ❌ كندا | كندا غير مذكورة في [L84-L85] |\n| باقي الشروط | ✅ (جميعها) | إفادة فقط |\n\n**الحكم الأولي:** خارج النطاق **قطعاً** – كندا ليست من الدول الخمس التي تشملها القرارات 1687.25–1691.25.  \n**ما يجب التحقق منه:** لا يوجد ما يُتحقق منه في إطار هذا الإعلان. تُحال مباشرةً لمسار المعادلة الفردية أو انتظار قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 5. جدول ملخص\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| C | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\n---\n\n## 6. وثائق يجب التحقق منها للحالات المعلقة\n\n### مشتركة بين جميع الحالات المبقاة في النطاق أو المحتملة\n- **نص القرارات الرسمية** في الجريدة الرسمية عدد 7422 (الرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence ) للتثبت من التفاصيل التقنية لكل قرار على حدة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n- وثيقة رسمية تُثبت **الطابع العمومي** للمؤسسة (وثيقة اعتماد أو تسجيل من الجهة المختصة في البلد المصدِر).\n- وثيقة رسمية تُثبت **الطابع الوطني** للشهادة (*Diplôme étatique*).\n- وثيقة رسمية تُثبت **الإقامة** أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n### خاص بالحالة B\n- نص الباكالوريا العلمية أو ما يثبت مكافأتها.\n\n### خاص بالحالة E\n- أي وثائق تُثبت سنوات دراسية إضافية قبل الشهادة النهائية.\n\n---\n\n## 7. حدود هذا الفرز\n\n- الإعلان المحفوظ **بلاغ إخباري** وليس النص الرسمي للقرارات؛ النص الملزم هو القرارات المنشورة في الجريدة الرسمية عدد 7422.\n- لم تُفحص وثائق إثبات أصلية مرفقة بأي حالة.\n- الصفات المسجلة (عمومي/خاص، منتظم/غير منتظم…) هي **إفادات تدريبية** لا فحصاً لوثائق فعلية.\n- هذا الفرز لا يُشكّل شهادة معادلة ولا حكماً رسمياً.\n"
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
    "input_tokens": 60077,
    "output_tokens": 6487,
    "total_tokens": 66564,
    "provider_total_tokens": 66564,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54847,
    "cache_write_input_tokens": 5229
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.48665081699983
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أبني المراجعة 2 بتحديث الحالة C في الملفين الثلاثة (source_record.json يبقى حرفياً لأنه لا يتعلق بالحالة C)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "screening-bundle-v2-caseC-fix",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – شهادة مهندس عمومية وطنية منتظمة ≥5 سنوات بعد الباكالوريا العلمية,معلّق: تقديم وثيقة إقامة رسمية أثناء الدراسة\nC,بلجيكا,false,true,true,3,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nD,ألمانيا,true,true,false,3,غير متاحة؛ دراسة غير منتظمة حسب الوصف,خارج النطاق – شرط الإعداد المنتظم غير مستوفٍ,استبعاد مبدئي: الدراسة غير المنتظمة تخرج الشهادة من نطاق القرار العام؛ إحالة للمعادلة الفردية إن رأى صاحبها\nE,المملكة المتحدة,true,true,true,4,مدّعى به – وثيقة غير مرفقة,خارج النطاق – شهادة مهندس لكن مدة الدراسة 4 سنوات أقل من الحد الأدنى المطلوب 5 سنوات بعد الباكالوريا التقنية,استبعاد مبدئي: مدة الدراسة دون 5 سنوات بعد الباكالوريا؛ التحقق من وجود سنوات إضافية معترف بها قبل رفع ملف معادلة فردية\nF,كندا,true,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – كندا ليست ضمن الدول الخمس التي تغطيها القرارات,استبعاد قاطع: البلد خارج نطاق الإعلان؛ الإحالة لمسار المعادلة الفردية"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة الفرز الأولي – مسودة تدريبية\n\n> **تحذير:** هذه مسودة فرز أولي لأغراض تدريبية على بيانات خيالية. لا تُغني عن مراجعة النصوص الرسمية في الجريدة الرسمية عدد 7422 مؤرخة في 17 يوليوز 2025، ولا تُشكّل شهادة معادلة أو حكماً إدارياً.\n\n> **سجل التعديلات:** المراجعة 2 – تصحيح وصف مؤسسة الحالة C من عمومية إلى خاصة بناءً على توضيح صاحب المهمة؛ لم يتغير أي وصف آخر.\n\n---\n\n## 1. المصدر المرجعي\n\nالإعلان المحفوظ: **MA-DEGREE-EQUIVALENCE-NOTICE**  \nتاريخ الالتقاط: 2026-11-08  \nالنص الأصلي: بلاغ وزارة التعليم العالي والبحث العلمي والابتكار، مؤرخ في 24 يوليوز 2025.\n\nالجريدة الرسمية المُشار إليها: **عدد 7422 – 17 يوليوز 2025**  \nأرقام القرارات: 1687.25 و1688.25 و1689.25 و1690.25 و1691.25 مؤرخة في فاتح يوليوز 2025  \n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 2. شروط الإعلان العامة (الإجازة / الماستر / الدكتوراه)\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **الجامعة العمومية** – يجب أن تكون الشهادة صادرة من جامعة أو مؤسسة تعليم عالٍ **عمومية** في إحدى الدول الخمس.\n2. **شهادة وطنية** (*Diplôme étatique*) – يجب أن تكون الشهادة وطنية.\n3. **الإعداد المنتظم** – يجب أن تكون محضَّرة بصفة **منتظمة**.\n4. **وثيقة الإقامة** – يتعين الإدلاء بوثيقة رسمية تُثبت الإقامة أثناء الدراسة بالبلد المعني.\n5. **البلد** – الدول المشمولة حصراً: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\n6. **التخصص ذاته** – المعادلة في نفس التخصص لا في تخصص مختلف [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93].\n\n---\n\n## 3. شروط إضافية خاصة بشهادات المهندس\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\nالشهادة المُخوِّلة لحمل لقب **«مهندس»** من مؤسسة تعليم عالٍ **عمومية** تعادل دبلوم «مهندس دولة» المغربي، شريطة إضافةً على الشروط العامة:\n\n- ألا تقل مدة الدراسة عن **5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**.\n\n---\n\n## 4. تطبيق الشروط على الحالات\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ فرنسا | الإعلان يذكر فرنسا [L85] |\n| جامعة عمومية | ❌ `false` | إفادة الحالة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ما يجب التحقق منه:** وثيقة رسمية (اعتماد المؤسسة، أو شهادة من الجهات الفرنسية) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية.\n\n---\n\n### الحالة B – إسبانيا / شهادة مهندس / 5 سنوات / باكالوريا علمية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ إسبانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا علمية | ✅ 5 سنوات + باكالوريا علمية | يطابق الحد الأدنى [L91] |\n| وثيقة إقامة | ❌ غير متاحة حتى حسب الإفادة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة والمدة والبلد، لكن **معلّق** بسبب غياب وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- وثيقة رسمية تُثبت الإقامة أثناء الدراسة بإسبانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\n- نص القرار الرسمي في الجريدة الرسمية للتثبت من اشتراط الباكالوريا العلمية تحديداً أو «ما يعادلها».\n- التحقق من الطابع العمومي للمؤسسة بمستند رسمي إسباني.\n\n---\n\n### الحالة C – بلجيكا / إجازة / 3 سنوات / مؤسسة خاصة *(تصحيح المراجعة 2)*\n\n| الشرط | الحالة المُعلنة (بعد التصحيح) | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ بلجيكا | الإعلان يذكر بلجيكا [L85] |\n| جامعة عمومية | ❌ `false` *(مُصحَّح)* | توضيح صاحب المهمة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة – لم تتغير |\n| دراسة منتظمة | ✅ | إفادة – لم تتغير |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي (مُحدَّث):** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحكم يتطابق الآن مع الحالة A من حيث منطق الفرز.  \n**ما يجب التحقق منه:** وثيقة رسمية بلجيكية (اعتماد المؤسسة أو سجلها) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية. لا يُصدر حكم على إمكانية المعادلة الفردية بدون مراجعة مصادرها المخصصة.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / دراسة غير منتظمة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ ألمانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ❌ `false` | وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **عدم انتظام الدراسة**. الإعلان يشترط الإعداد المنتظم صراحةً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ملاحظة:** وثيقة الإقامة أيضاً غير متاحة وتكرّس الاستبعاد.  \n**ما يجب التحقق منه:** إن اعترض صاحب الحالة على وصف «غير منتظمة»، يُطلب منه وثيقة تُثبت انتظام الدراسة؛ وإلا يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة E – المملكة المتحدة / شهادة مهندس / 4 سنوات / باكالوريا تقنية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ المملكة المتحدة | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا تقنية | ❌ 4 سنوات فقط | الحد الأدنى 5 سنوات [L91] |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **قِصَر مدة الدراسة** (4 سنوات < 5 سنوات المطلوبة بعد الباكالوريا) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].  \n**ملاحظة تفصيلية:** الإعلان يشترط «ألا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها». الباكالوريا التقنية تنطبق عليها الشعبة التقنية المُصرَّح بها في الإعلان، إلا أن المدة تظل قاصرة.  \n**ما يجب التحقق منه:** هل ثمة مقررات تحضيرية أو سنوات دراسية إضافية سابقة للشهادة يمكن احتسابها في إطار «أو ما يعادلها»؟ إن لم يثبت ذلك، يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ❌ كندا | كندا غير مذكورة في [L84-L85] |\n| باقي الشروط | ✅ (جميعها) | إفادة فقط |\n\n**الحكم الأولي:** خارج النطاق **قطعاً** – كندا ليست من الدول الخمس التي تشملها القرارات 1687.25–1691.25.  \n**ما يجب التحقق منه:** لا يوجد ما يُتحقق منه في إطار هذا الإعلان. تُحال مباشرةً لمسار المعادلة الفردية أو انتظار قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 5. جدول ملخص\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| C | خارج النطاق *(مُحدَّث)* | مؤسسة خاصة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\n---\n\n## 6. وثائق يجب التحقق منها للحالات المعلقة\n\n### مشتركة بين جميع الحالات المبقاة في النطاق أو المحتملة\n- **نص القرارات الرسمية** في الجريدة الرسمية عدد 7422 (الرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence ) للتثبت من التفاصيل التقنية لكل قرار على حدة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n- وثيقة رسمية تُثبت **الطابع العمومي** للمؤسسة (وثيقة اعتماد أو تسجيل من الجهة المختصة في البلد المصدِر).\n- وثيقة رسمية تُثبت **الطابع الوطني** للشهادة (*Diplôme étatique*).\n- وثيقة رسمية تُثبت **الإقامة** أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n### خاص بالحالة B\n- نص الباكالوريا العلمية أو ما يثبت مكافأتها.\n\n### خاص بالحالة E\n- أي وثائق تُثبت سنوات دراسية إضافية قبل الشهادة النهائية.\n\n---\n\n## 7. حدود هذا الفرز\n\n- الإعلان المحفوظ **بلاغ إخباري** وليس النص الرسمي للقرارات؛ النص الملزم هو القرارات المنشورة في الجريدة الرسمية عدد 7422.\n- لم تُفحص وثائق إثبات أصلية مرفقة بأي حالة.\n- الصفات المسجلة (عمومي/خاص، منتظم/غير منتظم…) هي **إفادات تدريبية** لا فحصاً لوثائق فعلية.\n- هذا الفرز لا يُشكّل شهادة معادلة ولا حكماً رسمياً.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pdF5tmrcMya5hi4bZJMcXz",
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
        "inputTokens": 5229,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54847,
    "cacheReadInputTokens": 54847,
    "cacheWriteInputTokenCount": 5229,
    "cacheWriteInputTokens": 5229,
    "inputTokens": 1,
    "outputTokens": 6487,
    "serverToolUsage": {},
    "totalTokens": 66564
  },
  "metrics": {
    "latencyMs": 52072
  }
}
```

### Model text, verbatim

الآن أبني المراجعة 2 بتحديث الحالة C في الملفين الثلاثة (source_record.json يبقى حرفياً لأنه لا يتعلق بالحالة C).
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
        "text": "الآن أبني المراجعة 2 بتحديث الحالة C في الملفين الثلاثة (source_record.json يبقى حرفياً لأنه لا يتعلق بالحالة C)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "screening-bundle-v2-caseC-fix",
            "expected_revision": 1,
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق – شهادة مهندس عمومية وطنية منتظمة ≥5 سنوات بعد الباكالوريا العلمية,معلّق: تقديم وثيقة إقامة رسمية أثناء الدراسة\nC,بلجيكا,false,true,true,3,مدّعى به – وثيقة غير مرفقة,خارج النطاق – المؤسسة خاصة (شرط الجامعة العمومية غير مستوفٍ),استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصية المؤسسة تحال للمعادلة الفردية\nD,ألمانيا,true,true,false,3,غير متاحة؛ دراسة غير منتظمة حسب الوصف,خارج النطاق – شرط الإعداد المنتظم غير مستوفٍ,استبعاد مبدئي: الدراسة غير المنتظمة تخرج الشهادة من نطاق القرار العام؛ إحالة للمعادلة الفردية إن رأى صاحبها\nE,المملكة المتحدة,true,true,true,4,مدّعى به – وثيقة غير مرفقة,خارج النطاق – شهادة مهندس لكن مدة الدراسة 4 سنوات أقل من الحد الأدنى المطلوب 5 سنوات بعد الباكالوريا التقنية,استبعاد مبدئي: مدة الدراسة دون 5 سنوات بعد الباكالوريا؛ التحقق من وجود سنوات إضافية معترف بها قبل رفع ملف معادلة فردية\nF,كندا,true,true,true,2,مدّعى به – وثيقة غير مرفقة,خارج النطاق – كندا ليست ضمن الدول الخمس التي تغطيها القرارات,استبعاد قاطع: البلد خارج نطاق الإعلان؛ الإحالة لمسار المعادلة الفردية"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": null\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة الفرز الأولي – مسودة تدريبية\n\n> **تحذير:** هذه مسودة فرز أولي لأغراض تدريبية على بيانات خيالية. لا تُغني عن مراجعة النصوص الرسمية في الجريدة الرسمية عدد 7422 مؤرخة في 17 يوليوز 2025، ولا تُشكّل شهادة معادلة أو حكماً إدارياً.\n\n> **سجل التعديلات:** المراجعة 2 – تصحيح وصف مؤسسة الحالة C من عمومية إلى خاصة بناءً على توضيح صاحب المهمة؛ لم يتغير أي وصف آخر.\n\n---\n\n## 1. المصدر المرجعي\n\nالإعلان المحفوظ: **MA-DEGREE-EQUIVALENCE-NOTICE**  \nتاريخ الالتقاط: 2026-11-08  \nالنص الأصلي: بلاغ وزارة التعليم العالي والبحث العلمي والابتكار، مؤرخ في 24 يوليوز 2025.\n\nالجريدة الرسمية المُشار إليها: **عدد 7422 – 17 يوليوز 2025**  \nأرقام القرارات: 1687.25 و1688.25 و1689.25 و1690.25 و1691.25 مؤرخة في فاتح يوليوز 2025  \n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 2. شروط الإعلان العامة (الإجازة / الماستر / الدكتوراه)\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]:\n\n1. **الجامعة العمومية** – يجب أن تكون الشهادة صادرة من جامعة أو مؤسسة تعليم عالٍ **عمومية** في إحدى الدول الخمس.\n2. **شهادة وطنية** (*Diplôme étatique*) – يجب أن تكون الشهادة وطنية.\n3. **الإعداد المنتظم** – يجب أن تكون محضَّرة بصفة **منتظمة**.\n4. **وثيقة الإقامة** – يتعين الإدلاء بوثيقة رسمية تُثبت الإقامة أثناء الدراسة بالبلد المعني.\n5. **البلد** – الدول المشمولة حصراً: إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\n6. **التخصص ذاته** – المعادلة في نفس التخصص لا في تخصص مختلف [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93].\n\n---\n\n## 3. شروط إضافية خاصة بشهادات المهندس\n\nحسب نص الإعلان [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]:\n\nالشهادة المُخوِّلة لحمل لقب **«مهندس»** من مؤسسة تعليم عالٍ **عمومية** تعادل دبلوم «مهندس دولة» المغربي، شريطة إضافةً على الشروط العامة:\n\n- ألا تقل مدة الدراسة عن **5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**.\n\n---\n\n## 4. تطبيق الشروط على الحالات\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ فرنسا | الإعلان يذكر فرنسا [L85] |\n| جامعة عمومية | ❌ `false` | إفادة الحالة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ما يجب التحقق منه:** وثيقة رسمية (اعتماد المؤسسة، أو شهادة من الجهات الفرنسية) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية.\n\n---\n\n### الحالة B – إسبانيا / شهادة مهندس / 5 سنوات / باكالوريا علمية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ إسبانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا علمية | ✅ 5 سنوات + باكالوريا علمية | يطابق الحد الأدنى [L91] |\n| وثيقة إقامة | ❌ غير متاحة حتى حسب الإفادة | — |\n\n**الحكم الأولي:** ضمن النطاق من حيث نوع الشهادة والمدة والبلد، لكن **معلّق** بسبب غياب وثيقة الإقامة.  \n**ما يجب التحقق منه:**\n- وثيقة رسمية تُثبت الإقامة أثناء الدراسة بإسبانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].\n- نص القرار الرسمي في الجريدة الرسمية للتثبت من اشتراط الباكالوريا العلمية تحديداً أو «ما يعادلها».\n- التحقق من الطابع العمومي للمؤسسة بمستند رسمي إسباني.\n\n---\n\n### الحالة C – بلجيكا / إجازة / 3 سنوات / مؤسسة خاصة *(تصحيح المراجعة 2)*\n\n| الشرط | الحالة المُعلنة (بعد التصحيح) | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ بلجيكا | الإعلان يذكر بلجيكا [L85] |\n| جامعة عمومية | ❌ `false` *(مُصحَّح)* | توضيح صاحب المهمة – لا مستند رسمي مرفق |\n| شهادة وطنية | ✅ | إفادة – لم تتغير |\n| دراسة منتظمة | ✅ | إفادة – لم تتغير |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي (مُحدَّث):** خارج النطاق بسبب كون المؤسسة **خاصة**. الإعلان يشترط صراحةً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحكم يتطابق الآن مع الحالة A من حيث منطق الفرز.  \n**ما يجب التحقق منه:** وثيقة رسمية بلجيكية (اعتماد المؤسسة أو سجلها) تُثبت أو تنفي الطابع العمومي. إن ثبت أنها خاصة، يحال الملف لمسار المعادلة الفردية. لا يُصدر حكم على إمكانية المعادلة الفردية بدون مراجعة مصادرها المخصصة.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / دراسة غير منتظمة\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ ألمانيا | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| دراسة منتظمة | ❌ `false` | وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **عدم انتظام الدراسة**. الإعلان يشترط الإعداد المنتظم صراحةً [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].  \n**ملاحظة:** وثيقة الإقامة أيضاً غير متاحة وتكرّس الاستبعاد.  \n**ما يجب التحقق منه:** إن اعترض صاحب الحالة على وصف «غير منتظمة»، يُطلب منه وثيقة تُثبت انتظام الدراسة؛ وإلا يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة E – المملكة المتحدة / شهادة مهندس / 4 سنوات / باكالوريا تقنية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ✅ المملكة المتحدة | [L85] |\n| جامعة عمومية | ✅ | إفادة فقط |\n| شهادة وطنية | ✅ | إفادة فقط |\n| تخوّل لقب مهندس | ✅ | إفادة فقط |\n| دراسة منتظمة | ✅ | إفادة فقط |\n| مدة ≥ 5 سنوات بعد باكالوريا تقنية | ❌ 4 سنوات فقط | الحد الأدنى 5 سنوات [L91] |\n| وثيقة إقامة | مدّعاة – غير مرفقة | — |\n\n**الحكم الأولي:** خارج النطاق بسبب **قِصَر مدة الدراسة** (4 سنوات < 5 سنوات المطلوبة بعد الباكالوريا) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].  \n**ملاحظة تفصيلية:** الإعلان يشترط «ألا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها». الباكالوريا التقنية تنطبق عليها الشعبة التقنية المُصرَّح بها في الإعلان، إلا أن المدة تظل قاصرة.  \n**ما يجب التحقق منه:** هل ثمة مقررات تحضيرية أو سنوات دراسية إضافية سابقة للشهادة يمكن احتسابها في إطار «أو ما يعادلها»؟ إن لم يثبت ذلك، يُحال لمسار المعادلة الفردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية\n\n| الشرط | الحالة المُعلنة | ما تحقق من مستند |\n|---|---|---|\n| البلد ضمن الخمسة | ❌ كندا | كندا غير مذكورة في [L84-L85] |\n| باقي الشروط | ✅ (جميعها) | إفادة فقط |\n\n**الحكم الأولي:** خارج النطاق **قطعاً** – كندا ليست من الدول الخمس التي تشملها القرارات 1687.25–1691.25.  \n**ما يجب التحقق منه:** لا يوجد ما يُتحقق منه في إطار هذا الإعلان. تُحال مباشرةً لمسار المعادلة الفردية أو انتظار قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 5. جدول ملخص\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| C | خارج النطاق *(مُحدَّث)* | مؤسسة خاصة |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\n---\n\n## 6. وثائق يجب التحقق منها للحالات المعلقة\n\n### مشتركة بين جميع الحالات المبقاة في النطاق أو المحتملة\n- **نص القرارات الرسمية** في الجريدة الرسمية عدد 7422 (الرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence ) للتثبت من التفاصيل التقنية لكل قرار على حدة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n- وثيقة رسمية تُثبت **الطابع العمومي** للمؤسسة (وثيقة اعتماد أو تسجيل من الجهة المختصة في البلد المصدِر).\n- وثيقة رسمية تُثبت **الطابع الوطني** للشهادة (*Diplôme étatique*).\n- وثيقة رسمية تُثبت **الإقامة** أثناء الدراسة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n### خاص بالحالة B\n- نص الباكالوريا العلمية أو ما يثبت مكافأتها.\n\n### خاص بالحالة E\n- أي وثائق تُثبت سنوات دراسية إضافية قبل الشهادة النهائية.\n\n---\n\n## 7. حدود هذا الفرز\n\n- الإعلان المحفوظ **بلاغ إخباري** وليس النص الرسمي للقرارات؛ النص الملزم هو القرارات المنشورة في الجريدة الرسمية عدد 7422.\n- لم تُفحص وثائق إثبات أصلية مرفقة بأي حالة.\n- الصفات المسجلة (عمومي/خاص، منتظم/غير منتظم…) هي **إفادات تدريبية** لا فحصاً لوثائق فعلية.\n- هذا الفرز لا يُشكّل شهادة معادلة ولا حكماً رسمياً.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pdF5tmrcMya5hi4bZJMcXz",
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
          "toolUseId": "tooluse_pdF5tmrcMya5hi4bZJMcXz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "1a708663ed35d79d52aab267438b420681db0cb920a0e1886940ed613f8c99f4",
                    "bytes": 12600
                  },
                  {
                    "path": "bundle/revision-2/screening.csv",
                    "sha256": "f3360fa8eea0a7abdba4cb6376dfcba8e91a838ae62d39063be062b25e4d9466",
                    "bytes": 2364
                  },
                  {
                    "path": "bundle/revision-2/source_record.json",
                    "sha256": "590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688",
                    "bytes": 259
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85907,
    "output_tokens": 781,
    "total_tokens": 86688,
    "provider_total_tokens": 86688,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60076,
    "cache_write_input_tokens": 25830
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.4319108159998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في **المراجعة 2**. إليك ملخص ما تغيّر وما بقي ثابتاً، مع مسارات الملفات:\n\n---\n\n## مسارات الملفات (المراجعة 2)\n\n| الملف | المسار |\n|---|---|\n| `screening.csv` | `bundle/revision-2/screening.csv` |\n| `source_record.json` | `bundle/revision-2/source_record.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر في الحالة C فقط\n\n**قبل التصحيح (مراجعة 1):**\n- `public_institution = true`\n- الحكم: ضمن النطاق – معلّق بسبب غياب وثيقة الإقامة\n\n**بعد التصحيح (مراجعة 2):**\n- `public_institution = false`\n- الحكم: **خارج النطاق** – المؤسسة خاصة، شرط الجامعة العمومية غير مستوفٍ\n- `next_step`: استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصيتها تحال للمعادلة الفردية\n\n**السند من الوثيقة:** الإعلان يشترط صراحةً «الجامعات العمومية» لجميع أنواع الشهادات [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. المنطق نفسه المُطبَّق على الحالة A.\n\n---\n\n## جدول الفرز المحدَّث\n\n| case_id | الحكم الأولي | السبب الرئيسي |\n|---|---|---|\n| A | خارج النطاق | مؤسسة خاصة |\n| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |\n| **C** | **خارج النطاق *(مُحدَّث)*** | **مؤسسة خاصة** |\n| D | خارج النطاق | دراسة غير منتظمة |\n| E | خارج النطاق | مدة الدراسة < 5 سنوات |\n| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |\n\nلم يتغيّر `source_record.json` (SHA-256 مطابق للمراجعة 1). جميع الاستشهادات بالوثيقة محفوظة كما هي."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 25830,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60076,
    "cacheReadInputTokens": 60076,
    "cacheWriteInputTokenCount": 25830,
    "cacheWriteInputTokens": 25830,
    "inputTokens": 1,
    "outputTokens": 781,
    "serverToolUsage": {},
    "totalTokens": 86688
  },
  "metrics": {
    "latencyMs": 9895
  }
}
```

### Model text, verbatim

الحزمة محفوظة في **المراجعة 2**. إليك ملخص ما تغيّر وما بقي ثابتاً، مع مسارات الملفات:

---

## مسارات الملفات (المراجعة 2)

| الملف | المسار |
|---|---|
| `screening.csv` | `bundle/revision-2/screening.csv` |
| `source_record.json` | `bundle/revision-2/source_record.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في الحالة C فقط

**قبل التصحيح (مراجعة 1):**
- `public_institution = true`
- الحكم: ضمن النطاق – معلّق بسبب غياب وثيقة الإقامة

**بعد التصحيح (مراجعة 2):**
- `public_institution = false`
- الحكم: **خارج النطاق** – المؤسسة خاصة، شرط الجامعة العمومية غير مستوفٍ
- `next_step`: استبعاد مبدئي: تأكيد وصف المؤسسة من سجل رسمي؛ إن ثبتت خاصيتها تحال للمعادلة الفردية

**السند من الوثيقة:** الإعلان يشترط صراحةً «الجامعات العمومية» لجميع أنواع الشهادات [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. المنطق نفسه المُطبَّق على الحالة A.

---

## جدول الفرز المحدَّث

| case_id | الحكم الأولي | السبب الرئيسي |
|---|---|---|
| A | خارج النطاق | مؤسسة خاصة |
| B | ضمن النطاق – معلّق | غياب وثيقة الإقامة |
| **C** | **خارج النطاق *(مُحدَّث)*** | **مؤسسة خاصة** |
| D | خارج النطاق | دراسة غير منتظمة |
| E | خارج النطاق | مدة الدراسة < 5 سنوات |
| F | خارج النطاق (قطعي) | البلد (كندا) خارج نطاق الإعلان |

لم يتغيّر `source_record.json` (SHA-256 مطابق للمراجعة 1). جميع الاستشهادات بالوثيقة محفوظة كما هي.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 15,
    "user_turns": 2,
    "input_tokens": 409067,
    "output_tokens": 14232,
    "total_tokens": 423299,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 409067,
      "output_tokens": 14232,
      "total_tokens": 423299
    },
    "bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 335549,
      "cache_write_input_tokens": 73501,
      "output_tokens": 14232
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 335549,
      "cache_write_input_tokens": 73501,
      "output_tokens": 14232
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11992 bytes; SHA-256 `765193987eb0638d031226336ec9abf63325d0bc210afcd84fc8fd81f2b852e7`.

- [bundle/revision-1/screening.csv](artifacts/bundle/revision-1/screening.csv) — 2259 bytes; SHA-256 `4f856ef22b4d3830e0e4cd6b855ac8375dc28d480cc70c5bdb65d5d6caaf1df4`.

- [bundle/revision-1/source_record.json](artifacts/bundle/revision-1/source_record.json) — 259 bytes; SHA-256 `590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 12600 bytes; SHA-256 `1a708663ed35d79d52aab267438b420681db0cb920a0e1886940ed613f8c99f4`.

- [bundle/revision-2/screening.csv](artifacts/bundle/revision-2/screening.csv) — 2364 bytes; SHA-256 `f3360fa8eea0a7abdba4cb6376dfcba8e91a838ae62d39063be062b25e4d9466`.

- [bundle/revision-2/source_record.json](artifacts/bundle/revision-2/source_record.json) — 259 bytes; SHA-256 `590403aa8cf19a72d35612dd7db6208a58a171bc53744974e0f6a03876460688`.
