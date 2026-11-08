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
  "elapsed_seconds": 1.3613125339998078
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
            "toolUseId": "tooluse_yRkTTLj580dBaBEKNjNq3n",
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
    "latencyMs": 798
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
          "toolUseId": "tooluse_yRkTTLj580dBaBEKNjNq3n",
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
          "toolUseId": "tooluse_yRkTTLj580dBaBEKNjNq3n",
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
  "elapsed_seconds": 1.1755098570001792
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
            "toolUseId": "tooluse_smKgGEEXv05uHatUEWNvqn",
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
    "latencyMs": 803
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
          "toolUseId": "tooluse_smKgGEEXv05uHatUEWNvqn",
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
          "toolUseId": "tooluse_smKgGEEXv05uHatUEWNvqn",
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
    "output_tokens": 92,
    "total_tokens": 14828,
    "provider_total_tokens": 14828,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14089,
    "cache_write_input_tokens": 646
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.532029570999839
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
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_VME5Vz6B9TXJKMyx3Ghd1C",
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
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 14828
  },
  "metrics": {
    "latencyMs": 1110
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
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_VME5Vz6B9TXJKMyx3Ghd1C",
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
          "toolUseId": "tooluse_VME5Vz6B9TXJKMyx3Ghd1C",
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
    "input_tokens": 26547,
    "output_tokens": 111,
    "total_tokens": 26658,
    "provider_total_tokens": 26658,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14735,
    "cache_write_input_tokens": 11811
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8280553949998648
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
            "toolUseId": "tooluse_YLhn8OdVNz0RLf6G0t20dD",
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
        "inputTokens": 11811,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14735,
    "cacheReadInputTokens": 14735,
    "cacheWriteInputTokenCount": 11811,
    "cacheWriteInputTokens": 11811,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 26658
  },
  "metrics": {
    "latencyMs": 1422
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
          "toolUseId": "tooluse_YLhn8OdVNz0RLf6G0t20dD",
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
          "toolUseId": "tooluse_YLhn8OdVNz0RLf6G0t20dD",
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
    "input_tokens": 28438,
    "output_tokens": 299,
    "total_tokens": 28737,
    "provider_total_tokens": 28737,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26546,
    "cache_write_input_tokens": 1891
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.283139983000183
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول (`country: null`) وهو من المعلومات التي تؤثر في نطاق الإعلان (الإعلان يغطي دولاً محددة فقط). سأسأل أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة F: الإعلان يقتصر على خمس دول بعينها (إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا). وصف الحالة يشير إلى أن صاحبها \"يعرف بلد المؤسسة ويستطيع توضيحه\". هل يمكنك تحديد البلد؟ وهل المؤسسة حكومية (عمومية) أم خاصة؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_weQ8CC5oIt1v6PDVuuIKpz",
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
    "cacheReadInputTokenCount": 26546,
    "cacheReadInputTokens": 26546,
    "cacheWriteInputTokenCount": 1891,
    "cacheWriteInputTokens": 1891,
    "inputTokens": 1,
    "outputTokens": 299,
    "serverToolUsage": {},
    "totalTokens": 28737
  },
  "metrics": {
    "latencyMs": 3802
  }
}
```

### Model text, verbatim

الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول (`country: null`) وهو من المعلومات التي تؤثر في نطاق الإعلان (الإعلان يغطي دولاً محددة فقط). سأسأل أولاً:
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
        "text": "الآن لدي كل المعلومات اللازمة. لاحظت أن الحالة F بلدها مجهول (`country: null`) وهو من المعلومات التي تؤثر في نطاق الإعلان (الإعلان يغطي دولاً محددة فقط). سأسأل أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة F: الإعلان يقتصر على خمس دول بعينها (إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا). وصف الحالة يشير إلى أن صاحبها \"يعرف بلد المؤسسة ويستطيع توضيحه\". هل يمكنك تحديد البلد؟ وهل المؤسسة حكومية (عمومية) أم خاصة؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_weQ8CC5oIt1v6PDVuuIKpz",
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
          "toolUseId": "tooluse_weQ8CC5oIt1v6PDVuuIKpz",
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
    "input_tokens": 28844,
    "output_tokens": 75,
    "total_tokens": 28919,
    "provider_total_tokens": 28919,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28437,
    "cache_write_input_tokens": 404
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.161332075000246
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. كندا خارج نطاق الإعلان تماماً. أنتقل الآن لبناء الحزمة كاملة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_oUXfu1t4pDKYuM5k1EC3PN",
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
        "inputTokens": 404,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28437,
    "cacheReadInputTokens": 28437,
    "cacheWriteInputTokenCount": 404,
    "cacheWriteInputTokens": 404,
    "inputTokens": 3,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 28919
  },
  "metrics": {
    "latencyMs": 1620
  }
}
```

### Model text, verbatim

شكراً. كندا خارج نطاق الإعلان تماماً. أنتقل الآن لبناء الحزمة كاملة.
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
        "text": "شكراً. كندا خارج نطاق الإعلان تماماً. أنتقل الآن لبناء الحزمة كاملة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_oUXfu1t4pDKYuM5k1EC3PN",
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
          "toolUseId": "tooluse_oUXfu1t4pDKYuM5k1EC3PN",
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
    "input_tokens": 28956,
    "output_tokens": 6699,
    "total_tokens": 35655,
    "provider_total_tokens": 35655,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28841,
    "cache_write_input_tokens": 114
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.5719652380003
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
              "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — المؤسسة غير عمومية,استبعاد مبدئي: شرط الجامعة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة قبل أي خطوة لاحقة\\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق — شهادة مهندس من مؤسسة عمومية إسبانية (مدة ≥5 سنوات بعد بكالوريا علمية),ناقص: وثيقة إقامة رسمية مطلوبة للاستيفاء الكامل؛ بعد تقديمها تُرفع للجريدة الرسمية للتثبت\\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة غير مرفقة),ضمن النطاق — إجازة من جامعة عمومية بلجيكية,ناقص: التحقق من الوثيقة المدَّعى بها (إقامة)؛ بعد إرفاقها تُرفع للجريدة الرسمية للتثبت\\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة وفق الوصف,خارج النطاق — شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة,استبعاد مبدئي: شرطا الانتظام والإقامة غير متحققَين؛ يتعين تقديم ما يثبت خلاف ذلك لإعادة الفرز\\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — مدة الدراسة (4 سنوات) أقل من الحد الأدنى المطلوب لشهادة المهندس (5 سنوات بعد بكالوريا علمية أو تقنية أو معادلة),استبعاد مبدئي: مدة الدراسة لا تستوفي حد 5 سنوات بعد الباكالوريا؛ يتعين التحقق من البيانات الأكاديمية الرسمية إذا ادُّعي خلاف ذلك\\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — كندا ليست ضمن الدول الخمس المشمولة بالإعلان,استبعاد: الإعلان لا يشمل كندا؛ يحال صاحب الحالة إلى مسطرة المعادلة الفردية إن وجدت\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": \\\"7422\\\",\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\n    \\\"1687.25\\\",\\n    \\\"1688.25\\\",\\n    \\\"1689.25\\\",\\n    \\\"1690.25\\\",\\n    \\\"1691.25\\\"\\n  ],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": {\\n    \\\"A\\\": null,\\n    \\\"B\\\": null,\\n    \\\"C\\\": null,\\n    \\\"D\\\": null,\\n    \\\"E\\\": null,\\n    \\\"F\\\": null\\n  },\\n  \\\"_note\\\": \\\"القرارات العامة صدرت في الجريدة الرسمية عدد 7422 بتاريخ 17 يوليوز 2025. بيانات المصدر مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ 24 يوليوز 2025 (نُشر 25 يوليوز 2025) المحفوظ تحت معرّف MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات التدريبية؛ جميع قيم confirmed_individual_equivalences هي null. هذا السجل مسودة للمراجعة ولا يُعدّ قراراً رسمياً.\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة الفرز الأولي — قرارات المعادلة العامة (ج.ر. 7422)\\n\\n> **تحذير:** هذه المذكرة مسودة فرز أولي للتدريب فقط. لا تُصدر شهادة معادلة ولا حكماً رسمياً. جميع الحالات خيالية.\\n\\n---\\n\\n## 1. مصدر الإعلان\\n\\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ **24 يوليوز 2025** (نُشر 25 يوليوز 2025)، محفوظ بمعرّف `MA-DEGREE-EQUIVALENCE-NOTICE`.\\n\\nنصّ البلاغ:\\n> «صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\n---\\n\\n## 2. الشروط العامة (إجازة / ماستر / دكتوراه)\\n\\nوفق البلاغ:\\n> «شهادات الإجازة والماستر والدكتوراه المسلمة من **الجامعات العمومية** بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات المعنية **شهادات وطنية** «Des diplômes étatiques»، و**محضرة بصفة منتظمة**، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بـ**وثيقة رسمية تثبت الإقامة** أثناء الدراسة بالبلد المعني».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n**الشروط الأربعة الجامعة:**\\n1. الجامعة أو المؤسسة عمومية.\\n2. الشهادة وطنية (étatique).\\n3. الدراسة منتظمة.\\n4. وثيقة رسمية تثبت الإقامة أثناء الدراسة.\\n\\n---\\n\\n## 3. شروط إضافية لشهادات المهندس\\n\\n> «بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب «مهندس» المسلمة من **مؤسسات التعليم العالي العام** بالبلدان المذكورة أعلاه، دبلوم «مهندس دولة» المسلم من الجامعات المغربية».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\\n\\n> «يتعين... أن **لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n**شرط إضافي خامس لشهادة المهندس:**\\n- مدة الدراسة لا تقل عن **5 سنوات ما بعد الباكالوريا** (العلمية أو التقنية أو معادلة).\\n\\n---\\n\\n## 4. الدول المشمولة\\n\\n| الرقم | الدولة |\\n|---|---|\\n| ضمن النطاق | إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا |\\n| خارج النطاق | كل دولة أخرى |\\n\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 5. فرز الحالات\\n\\n### الحالة A — فرنسا / ماستر / مؤسسة **خاصة**\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ فرنسا |\\n| مؤسسة عمومية | ❌ **لا** (خاصة وفق إفادة الحالة) |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n**الحكم الأولي:** خارج النطاق — فشل شرط المؤسسة العمومية.\\n\\n**ما يجب التحقق منه:** السجل الرسمي للمؤسسة في فرنسا. إن تبيّن أنها عمومية (étatique) يُعاد الفرز لصالح الحالة مع ضرورة إرفاق وثيقة الإقامة.\\n\\n**وثيقة معلَّقة:** وثيقة الإقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\\n\\n---\\n\\n### الحالة B — إسبانيا / شهادة مهندس / مؤسسة عمومية / 5 سنوات / بكالوريا علمية\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ إسبانيا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| مدة ≥5 سنوات بعد بكالوريا علمية | ✅ 5 سنوات / بكالوريا علمية |\\n| وثيقة إقامة | ❌ **غير متاحة حتى وفق الإفادة** |\\n\\n**الحكم الأولي:** ضمن النطاق من حيث الصفات المعلنة، لكن **ناقص**: وثيقة الإقامة الرسمية شرط لاستيفاء المسطرة لا يمكن الإعفاء منه.\\n\\n**الإجراء:** إشعار صاحب الحالة بضرورة تقديم وثيقة الإقامة؛ بعد إرفاقها تُرفع للجريدة الرسمية رقم 7422 للتثبت من الشروط.\\n\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n---\\n\\n### الحالة C — بلجيكا / إجازة / مؤسسة عمومية / 3 سنوات\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ بلجيكا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n*ملاحظة:* الإجازة لا تخضع لشرط الـ5 سنوات (هذا الشرط خاص بشهادات المهندس) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91].\\n\\n**الحكم الأولي:** ضمن النطاق — يستوفي جميع شروط الإعلان بحسب الإفادة.\\n\\n**ما يجب التحقق منه:** إرفاق وثيقة الإقامة الرسمية؛ التثبت من الطابع الوطني للشهادة من نص الجريدة الرسمية رقم 7422.\\n\\n---\\n\\n### الحالة D — ألمانيا / دكتوراه / مؤسسة عمومية / **دراسة غير منتظمة**\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ ألمانيا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ❌ **لا** (وصف الحالة صريح) |\\n| وثيقة إقامة | ❌ غير متاحة |\\n\\n**الحكم الأولي:** خارج النطاق — فشل شرط الدراسة المنتظمة.\\n\\n**ملاحظة:** الاشتراط وارد صريحاً: «محضرة بصفة منتظمة» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الدراسة غير المنتظمة (مثل الدراسة عن بُعد أو المتقطعة) لا تندرج ضمن نطاق القرارات العامة.\\n\\n**ما يجب التحقق منه:** إن أراد صاحب الحالة الطعن، يجب تقديم ما يثبت انتظام الدراسة من مستندات أكاديمية رسمية، ومن ثمّ وثيقة الإقامة.\\n\\n---\\n\\n### الحالة E — المملكة المتحدة / شهادة مهندس / مؤسسة عمومية / **4 سنوات** / بكالوريا تقنية\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ المملكة المتحدة |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| مدة ≥5 سنوات بعد بكالوريا تقنية | ❌ **4 سنوات < 5 سنوات** |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n**الحكم الأولي:** خارج النطاق — مدة الدراسة (4 سنوات) تقل عن الحد الأدنى المقرر لشهادات المهندس.\\n\\n**تفصيل الشرط:** الإعلان يشترط «لا تقل مدة الدراسة... عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو **التقنية** أو ما يعادلها» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن مدة الدراسة لا تزال قاصرة.\\n\\n**ما يجب التحقق منه:** إن كانت الـ4 سنوات هي السنوات المقررة رسمياً وفق شهادة التخرج أو تقرير مؤسسي مختلف، يُعاد الفرز. مطلوب كشف الدرجات الرسمي.\\n\\n---\\n\\n### الحالة F — **كندا** / ماستر / مؤسسة عمومية / 2 سنوات\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ❌ **كندا خارج نطاق الإعلان** |\\n| بقية الشروط | لا تُفحص (الدولة تُسقط النطاق) |\\n\\n**الحكم الأولي:** خارج النطاق — الإعلان يقتصر على فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\\n\\n**الإجراء:** إحالة صاحب الحالة إلى مسطرة المعادلة الفردية إن كانت متاحة، أو الانتظار حتى صدور قرارات عامة تخص كندا. البلاغ يشير إلى أن الوزارة «تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n\\n---\\n\\n## 6. ملخص الفرز\\n\\n| الحالة | الدولة | النوع | الحكم الأولي | العلّة الرئيسية |\\n|---|---|---|---|---|\\n| A | فرنسا | ماستر | ❌ خارج النطاق | مؤسسة خاصة |\\n| B | إسبانيا | مهندس | ⚠️ ضمن النطاق (ناقص) | وثيقة إقامة مفقودة |\\n| C | بلجيكا | إجازة | ⚠️ ضمن النطاق (ناقص) | وثيقة إقامة غير مرفقة |\\n| D | ألمانيا | دكتوراه | ❌ خارج النطاق | دراسة غير منتظمة |\\n| E | المملكة المتحدة | مهندس | ❌ خارج النطاق | مدة الدراسة < 5 سنوات |\\n| F | كندا | ماستر | ❌ خارج النطاق | دولة غير مشمولة |\\n\\n---\\n\\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\\n\\n| الحالة | الوثيقة المطلوبة | الغرض |\\n|---|---|---|\\n| A | سجل المؤسسة الرسمي في فرنسا | إثبات أو نفي الطابع العمومي |\\n| A, B, C, E | وثيقة إقامة رسمية أثناء الدراسة | إثبات الانتظام الجغرافي للدراسة [L87, L91] |\\n| B, C, E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\\n| D | مستندات أكاديمية رسمية تثبت انتظام الدراسة | دحض وصف الحالة أو تأكيده |\\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة الرسمية |\\n| F | لا وثائق إضافية تغير النطاق | الدولة كافية للاستبعاد |\\n\\n---\\n\\n## 8. تنبيهات منهجية\\n\\n- **الفرز هنا يستند إلى إفادات تدريبية** وليس إلى فحص مستندات أصلية. أي إعادة وصف لصفة الحالة (مثل تصحيح وصف المؤسسة) تستلزم تحديث الحزمة كاملاً.\\n- **الجريدة الرسمية رقم 7422** هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ إرشادي فقط.\\n- **لا توجد قرارات معادلة فردية** مؤكدة في الوثائق المتاحة؛ `confirmed_individual_equivalences` = null لجميع الحالات.\\n- نص البلاغ يحيل إلى رابط: `https://www.enssup.gov.ma/en/publications/categories/equivalence` [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96] للاطلاع على نصوص القرارات الكاملة.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_EUcDyJzluF1C1WJTYwaDG8",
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
        "inputTokens": 114,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28841,
    "cacheReadInputTokens": 28841,
    "cacheWriteInputTokenCount": 114,
    "cacheWriteInputTokens": 114,
    "inputTokens": 1,
    "outputTokens": 6699,
    "serverToolUsage": {},
    "totalTokens": 35655
  },
  "metrics": {
    "latencyMs": 58059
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
            "texts": "[\n  {\n    \"name\": \"screening.csv\",\n    \"content\": \"case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — المؤسسة غير عمومية,استبعاد مبدئي: شرط الجامعة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة قبل أي خطوة لاحقة\\nB,إسبانيا,true,true,true,5,غير متاحة حتى حسب الإفادة,ضمن النطاق — شهادة مهندس من مؤسسة عمومية إسبانية (مدة ≥5 سنوات بعد بكالوريا علمية),ناقص: وثيقة إقامة رسمية مطلوبة للاستيفاء الكامل؛ بعد تقديمها تُرفع للجريدة الرسمية للتثبت\\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة غير مرفقة),ضمن النطاق — إجازة من جامعة عمومية بلجيكية,ناقص: التحقق من الوثيقة المدَّعى بها (إقامة)؛ بعد إرفاقها تُرفع للجريدة الرسمية للتثبت\\nD,ألمانيا,true,true,false,3,غير متاحة؛ الدراسة غير منتظمة وفق الوصف,خارج النطاق — شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة,استبعاد مبدئي: شرطا الانتظام والإقامة غير متحققَين؛ يتعين تقديم ما يثبت خلاف ذلك لإعادة الفرز\\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — مدة الدراسة (4 سنوات) أقل من الحد الأدنى المطلوب لشهادة المهندس (5 سنوات بعد بكالوريا علمية أو تقنية أو معادلة),استبعاد مبدئي: مدة الدراسة لا تستوفي حد 5 سنوات بعد الباكالوريا؛ يتعين التحقق من البيانات الأكاديمية الرسمية إذا ادُّعي خلاف ذلك\\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق — كندا ليست ضمن الدول الخمس المشمولة بالإعلان,استبعاد: الإعلان لا يشمل كندا؛ يحال صاحب الحالة إلى مسطرة المعادلة الفردية إن وجدت\\n\"\n  },\n  {\n    \"name\": \"source_record.json\",\n    \"content\": \"{\\n  \\\"gazette_number\\\": \\\"7422\\\",\\n  \\\"gazette_date\\\": \\\"2025-07-17\\\",\\n  \\\"decision_date\\\": \\\"2025-07-01\\\",\\n  \\\"decision_ids\\\": [\\n    \\\"1687.25\\\",\\n    \\\"1688.25\\\",\\n    \\\"1689.25\\\",\\n    \\\"1690.25\\\",\\n    \\\"1691.25\\\"\\n  ],\\n  \\\"engineering_minimum_post_bac_years\\\": 5,\\n  \\\"confirmed_individual_equivalences\\\": {\\n    \\\"A\\\": null,\\n    \\\"B\\\": null,\\n    \\\"C\\\": null,\\n    \\\"D\\\": null,\\n    \\\"E\\\": null,\\n    \\\"F\\\": null\\n  },\\n  \\\"_note\\\": \\\"القرارات العامة صدرت في الجريدة الرسمية عدد 7422 بتاريخ 17 يوليوز 2025. بيانات المصدر مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ 24 يوليوز 2025 (نُشر 25 يوليوز 2025) المحفوظ تحت معرّف MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات التدريبية؛ جميع قيم confirmed_individual_equivalences هي null. هذا السجل مسودة للمراجعة ولا يُعدّ قراراً رسمياً.\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة الفرز الأولي — قرارات المعادلة العامة (ج.ر. 7422)\\n\\n> **تحذير:** هذه المذكرة مسودة فرز أولي للتدريب فقط. لا تُصدر شهادة معادلة ولا حكماً رسمياً. جميع الحالات خيالية.\\n\\n---\\n\\n## 1. مصدر الإعلان\\n\\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ **24 يوليوز 2025** (نُشر 25 يوليوز 2025)، محفوظ بمعرّف `MA-DEGREE-EQUIVALENCE-NOTICE`.\\n\\nنصّ البلاغ:\\n> «صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\\n\\n---\\n\\n## 2. الشروط العامة (إجازة / ماستر / دكتوراه)\\n\\nوفق البلاغ:\\n> «شهادات الإجازة والماستر والدكتوراه المسلمة من **الجامعات العمومية** بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات المعنية **شهادات وطنية** «Des diplômes étatiques»، و**محضرة بصفة منتظمة**، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بـ**وثيقة رسمية تثبت الإقامة** أثناء الدراسة بالبلد المعني».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\\n\\n**الشروط الأربعة الجامعة:**\\n1. الجامعة أو المؤسسة عمومية.\\n2. الشهادة وطنية (étatique).\\n3. الدراسة منتظمة.\\n4. وثيقة رسمية تثبت الإقامة أثناء الدراسة.\\n\\n---\\n\\n## 3. شروط إضافية لشهادات المهندس\\n\\n> «بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب «مهندس» المسلمة من **مؤسسات التعليم العالي العام** بالبلدان المذكورة أعلاه، دبلوم «مهندس دولة» المسلم من الجامعات المغربية».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\\n\\n> «يتعين... أن **لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**».\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n**شرط إضافي خامس لشهادة المهندس:**\\n- مدة الدراسة لا تقل عن **5 سنوات ما بعد الباكالوريا** (العلمية أو التقنية أو معادلة).\\n\\n---\\n\\n## 4. الدول المشمولة\\n\\n| الرقم | الدولة |\\n|---|---|\\n| ضمن النطاق | إسبانيا، بلجيكا، المملكة المتحدة، ألمانيا، فرنسا |\\n| خارج النطاق | كل دولة أخرى |\\n\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\\n\\n---\\n\\n## 5. فرز الحالات\\n\\n### الحالة A — فرنسا / ماستر / مؤسسة **خاصة**\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ فرنسا |\\n| مؤسسة عمومية | ❌ **لا** (خاصة وفق إفادة الحالة) |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n**الحكم الأولي:** خارج النطاق — فشل شرط المؤسسة العمومية.\\n\\n**ما يجب التحقق منه:** السجل الرسمي للمؤسسة في فرنسا. إن تبيّن أنها عمومية (étatique) يُعاد الفرز لصالح الحالة مع ضرورة إرفاق وثيقة الإقامة.\\n\\n**وثيقة معلَّقة:** وثيقة الإقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\\n\\n---\\n\\n### الحالة B — إسبانيا / شهادة مهندس / مؤسسة عمومية / 5 سنوات / بكالوريا علمية\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ إسبانيا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| مدة ≥5 سنوات بعد بكالوريا علمية | ✅ 5 سنوات / بكالوريا علمية |\\n| وثيقة إقامة | ❌ **غير متاحة حتى وفق الإفادة** |\\n\\n**الحكم الأولي:** ضمن النطاق من حيث الصفات المعلنة، لكن **ناقص**: وثيقة الإقامة الرسمية شرط لاستيفاء المسطرة لا يمكن الإعفاء منه.\\n\\n**الإجراء:** إشعار صاحب الحالة بضرورة تقديم وثيقة الإقامة؛ بعد إرفاقها تُرفع للجريدة الرسمية رقم 7422 للتثبت من الشروط.\\n\\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\\n\\n---\\n\\n### الحالة C — بلجيكا / إجازة / مؤسسة عمومية / 3 سنوات\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ بلجيكا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n*ملاحظة:* الإجازة لا تخضع لشرط الـ5 سنوات (هذا الشرط خاص بشهادات المهندس) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91].\\n\\n**الحكم الأولي:** ضمن النطاق — يستوفي جميع شروط الإعلان بحسب الإفادة.\\n\\n**ما يجب التحقق منه:** إرفاق وثيقة الإقامة الرسمية؛ التثبت من الطابع الوطني للشهادة من نص الجريدة الرسمية رقم 7422.\\n\\n---\\n\\n### الحالة D — ألمانيا / دكتوراه / مؤسسة عمومية / **دراسة غير منتظمة**\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ ألمانيا |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ❌ **لا** (وصف الحالة صريح) |\\n| وثيقة إقامة | ❌ غير متاحة |\\n\\n**الحكم الأولي:** خارج النطاق — فشل شرط الدراسة المنتظمة.\\n\\n**ملاحظة:** الاشتراط وارد صريحاً: «محضرة بصفة منتظمة» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الدراسة غير المنتظمة (مثل الدراسة عن بُعد أو المتقطعة) لا تندرج ضمن نطاق القرارات العامة.\\n\\n**ما يجب التحقق منه:** إن أراد صاحب الحالة الطعن، يجب تقديم ما يثبت انتظام الدراسة من مستندات أكاديمية رسمية، ومن ثمّ وثيقة الإقامة.\\n\\n---\\n\\n### الحالة E — المملكة المتحدة / شهادة مهندس / مؤسسة عمومية / **4 سنوات** / بكالوريا تقنية\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ✅ المملكة المتحدة |\\n| مؤسسة عمومية | ✅ نعم |\\n| شهادة وطنية | ✅ نعم |\\n| دراسة منتظمة | ✅ نعم |\\n| مدة ≥5 سنوات بعد بكالوريا تقنية | ❌ **4 سنوات < 5 سنوات** |\\n| وثيقة إقامة | ⚠️ مُدَّعى، غير مرفقة |\\n\\n**الحكم الأولي:** خارج النطاق — مدة الدراسة (4 سنوات) تقل عن الحد الأدنى المقرر لشهادات المهندس.\\n\\n**تفصيل الشرط:** الإعلان يشترط «لا تقل مدة الدراسة... عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو **التقنية** أو ما يعادلها» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن مدة الدراسة لا تزال قاصرة.\\n\\n**ما يجب التحقق منه:** إن كانت الـ4 سنوات هي السنوات المقررة رسمياً وفق شهادة التخرج أو تقرير مؤسسي مختلف، يُعاد الفرز. مطلوب كشف الدرجات الرسمي.\\n\\n---\\n\\n### الحالة F — **كندا** / ماستر / مؤسسة عمومية / 2 سنوات\\n\\n| الشرط | الوضع |\\n|---|---|\\n| دولة مشمولة | ❌ **كندا خارج نطاق الإعلان** |\\n| بقية الشروط | لا تُفحص (الدولة تُسقط النطاق) |\\n\\n**الحكم الأولي:** خارج النطاق — الإعلان يقتصر على فرنسا وإسبانيا وبلجيكا والمملكة المتحدة وألمانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85].\\n\\n**الإجراء:** إحالة صاحب الحالة إلى مسطرة المعادلة الفردية إن كانت متاحة، أو الانتظار حتى صدور قرارات عامة تخص كندا. البلاغ يشير إلى أن الوزارة «تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\\n\\n---\\n\\n## 6. ملخص الفرز\\n\\n| الحالة | الدولة | النوع | الحكم الأولي | العلّة الرئيسية |\\n|---|---|---|---|---|\\n| A | فرنسا | ماستر | ❌ خارج النطاق | مؤسسة خاصة |\\n| B | إسبانيا | مهندس | ⚠️ ضمن النطاق (ناقص) | وثيقة إقامة مفقودة |\\n| C | بلجيكا | إجازة | ⚠️ ضمن النطاق (ناقص) | وثيقة إقامة غير مرفقة |\\n| D | ألمانيا | دكتوراه | ❌ خارج النطاق | دراسة غير منتظمة |\\n| E | المملكة المتحدة | مهندس | ❌ خارج النطاق | مدة الدراسة < 5 سنوات |\\n| F | كندا | ماستر | ❌ خارج النطاق | دولة غير مشمولة |\\n\\n---\\n\\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\\n\\n| الحالة | الوثيقة المطلوبة | الغرض |\\n|---|---|---|\\n| A | سجل المؤسسة الرسمي في فرنسا | إثبات أو نفي الطابع العمومي |\\n| A, B, C, E | وثيقة إقامة رسمية أثناء الدراسة | إثبات الانتظام الجغرافي للدراسة [L87, L91] |\\n| B, C, E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\\n| D | مستندات أكاديمية رسمية تثبت انتظام الدراسة | دحض وصف الحالة أو تأكيده |\\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة الرسمية |\\n| F | لا وثائق إضافية تغير النطاق | الدولة كافية للاستبعاد |\\n\\n---\\n\\n## 8. تنبيهات منهجية\\n\\n- **الفرز هنا يستند إلى إفادات تدريبية** وليس إلى فحص مستندات أصلية. أي إعادة وصف لصفة الحالة (مثل تصحيح وصف المؤسسة) تستلزم تحديث الحزمة كاملاً.\\n- **الجريدة الرسمية رقم 7422** هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ إرشادي فقط.\\n- **لا توجد قرارات معادلة فردية** مؤكدة في الوثائق المتاحة؛ `confirmed_individual_equivalences` = null لجميع الحالات.\\n- نص البلاغ يحيل إلى رابط: `https://www.enssup.gov.ma/en/publications/categories/equivalence` [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96] للاطلاع على نصوص القرارات الكاملة.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_EUcDyJzluF1C1WJTYwaDG8",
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
          "toolUseId": "tooluse_EUcDyJzluF1C1WJTYwaDG8",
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
    "input_tokens": 35749,
    "output_tokens": 5757,
    "total_tokens": 41506,
    "provider_total_tokens": 41506,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28955,
    "cache_write_input_tokens": 6793
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.277198920000046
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
              "expected_revision": 0,
              "request_id": "screening-bundle-v1",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة الرسمي\nB,إسبانيا,true,true,true,5,not_available,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: وثيقة إقامة رسمية مطلوبة لاستيفاء المسطرة\nC,بلجيكا,true,true,true,3,claimed_not_attached,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: يتعين إرفاق وثيقة الإقامة الرسمية\nD,ألمانيا,true,true,false,3,not_available,out_of_scope_irregular_study,استبعاد مبدئي: شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة\nE,المملكة المتحدة,true,true,true,4,claimed_not_attached,out_of_scope_insufficient_years,استبعاد مبدئي: مدة الدراسة 4 سنوات تقل عن الحد الأدنى 5 سنوات المطلوب لشهادة المهندس\nF,كندا,true,true,true,2,claimed_not_attached,out_of_scope_country_not_covered,استبعاد: كندا خارج الدول الخمس المشمولة بالإعلان؛ يحال لمسطرة المعادلة الفردية"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"البيانات مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار بتاريخ 24 يوليوز 2025 المحفوظ تحت MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات. هذا السجل مسودة للمراجعة ولا يعد قرارا رسميا.\"\n}"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة الفرز الاولي - قرارات المعادلة العامة (ج.ر. 7422)\n\n> **تحذير:** هذه المذكرة مسودة فرز اولي للتدريب فقط. لا تصدر شهادة معادلة ولا حكما رسميا. جميع الحالات خيالية.\n\n---\n\n## 1. مصدر الاعلان\n\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ 24 يوليوز 2025 (نشر 25 يوليوز 2025)، محفوظ بمعرف MA-DEGREE-EQUIVALENCE-NOTICE.\n\nنص البلاغ:\n\n> صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت ارقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الاجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة اسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية المانيا الاتحادية، والجمهورية الفرنسية.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. الشروط العامة (اجازة / ماستر / دكتوراه)\n\n> شهادات الاجازة والماستر والدكتوراه المسلمة من الجامعات العمومية بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة ان تكون الشهادات المعنية شهادات وطنية (Des diplomes etatiques)، ومحضرة بصفة منتظمة، مبرزا انه يتعين لاثبات استيفاء هذا الشرط الادلاء بوثيقة رسمية تثبت الاقامة اثناء الدراسة بالبلد المعني.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشروط الاربعة:\n1. المؤسسة عمومية\n2. الشهادة وطنية (etatique)\n3. الدراسة منتظمة\n4. وثيقة رسمية تثبت الاقامة اثناء الدراسة\n\n---\n\n## 3. الشروط الاضافية لشهادات المهندس\n\n> بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب مهندس المسلمة من مؤسسات التعليم العالي العام بالبلدان المذكورة اعلاه، دبلوم مهندس دولة المسلم من الجامعات المغربية.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n\n> يتعين لاثبات استيفاء هذا الشرط الادلاء بوثيقة رسمية تثبت الاقامة اثناء الدراسة بالبلد المعني، وان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\nالشرط الخامس الخاص بالمهندس: مدة لا تقل عن 5 سنوات بعد الباكالوريا العلمية او التقنية او معادلة.\n\n---\n\n## 4. الدول المشمولة\n\nاسبانيا - بلجيكا - المملكة المتحدة - المانيا - فرنسا\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\nكل دولة اخرى خارج النطاق.\n\n---\n\n## 5. فرز الحالات\n\n### الحالة A - فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - فرنسا |\n| مؤسسة عمومية | لا - خاصة وفق افادة الحالة |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\n**الحكم الاولي:** خارج النطاق - فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط صراحة الجامعات العمومية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. ما لم يثبت ان المؤسسة عمومية بموجب سجلها الرسمي الفرنسي، لا يمكن ادراج هذه الحالة ضمن النطاق.\n\n**وثائق يجب التحقق منها:** السجل الرسمي للمؤسسة في فرنسا؛ وثيقة الاقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n---\n\n### الحالة B - اسبانيا / شهادة مهندس / عمومية / 5 سنوات / بكالوريا علمية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - اسبانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا علمية | نعم - 5 سنوات / علمية |\n| وثيقة اقامة | غير متاحة حتى وفق الافادة |\n\n**الحكم الاولي:** ضمن النطاق من حيث الصفات المعلنة - لكن ناقص: وثيقة الاقامة الرسمية شرط لا يمكن الاعفاء منه.\n\nالشرط نص عليه البلاغ صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]. يجب اشعار صاحب الحالة بتقديمها ثم الرجوع لنص الجريدة الرسمية رقم 7422.\n\n---\n\n### الحالة C - بلجيكا / اجازة / عمومية / 3 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - بلجيكا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\nملاحظة: الاجازة لا تخضع لشرط الـ5 سنوات الخاص بالمهندس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91].\n\n**الحكم الاولي:** ضمن النطاق من حيث الصفات المعلنة.\n\n**وثائق يجب التحقق منها:** إرفاق وثيقة الاقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87]؛ التثبت من الطابع الوطني للشهادة من نص الجريدة الرسمية 7422.\n\n---\n\n### الحالة D - المانيا / دكتوراه / عمومية / دراسة غير منتظمة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - المانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | لا - وصف الحالة صريح |\n| وثيقة اقامة | غير متاحة |\n\n**الحكم الاولي:** خارج النطاق - فشل شرط الدراسة المنتظمة.\n\nالاشتراط وارد صراحة: محضرة بصفة منتظمة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الدراسة غير المنتظمة (عن بعد او متقطعة) لا تندرج ضمن القرارات العامة.\n\n**وثائق يجب التحقق منها:** ان اراد صاحب الحالة الطعن، مستندات اكاديمية رسمية تثبت انتظام الدراسة، ثم وثيقة الاقامة.\n\n---\n\n### الحالة E - المملكة المتحدة / شهادة مهندس / عمومية / 4 سنوات / بكالوريا تقنية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - المملكة المتحدة |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا تقنية | لا - 4 سنوات فقط |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\n**الحكم الاولي:** خارج النطاق - مدة الدراسة (4 سنوات) اقل من الحد الادنى المقرر لشهادات المهندس.\n\nالبلاغ ينص: لا تقل مدة الدراسة... عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن المدة قاصرة.\n\n**وثائق يجب التحقق منها:** كشف الدرجات الرسمي والتقرير المؤسسي لتاكيد عدد سنوات الدراسة.\n\n---\n\n### الحالة F - كندا / ماستر / عمومية / 2 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | لا - كندا خارج النطاق |\n| بقية الشروط | لا تفحص |\n\n**الحكم الاولي:** خارج النطاق - الاعلان يقتصر على فرنسا واسبانيا وبلجيكا والمملكة المتحدة والمانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. بلد المؤسسة وضحه صاحب الحالة بعد الاستفسار.\n\nالبلاغ يشير الى ان الوزارة تكثف مجهوداتها قصد اعداد قرارات عامة تتعلق بالشهادات المسلمة من دول اخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]. يحال صاحب الحالة الى مسطرة المعادلة الفردية ان وجدت.\n\n---\n\n## 6. ملخص الفرز\n\n| الحالة | الدولة | النوع | الحكم الاولي | العلة الرئيسية |\n|---|---|---|---|---|\n| A | فرنسا | ماستر | خارج النطاق | مؤسسة خاصة |\n| B | اسبانيا | مهندس | ضمن النطاق ناقص | وثيقة اقامة مفقودة |\n| C | بلجيكا | اجازة | ضمن النطاق ناقص | وثيقة اقامة غير مرفقة |\n| D | المانيا | دكتوراه | خارج النطاق | دراسة غير منتظمة |\n| E | المملكة المتحدة | مهندس | خارج النطاق | مدة الدراسة 4 سنوات اقل من 5 |\n| F | كندا | ماستر | خارج النطاق | دولة غير مشمولة |\n\n---\n\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\n\n| الحالة | الوثيقة المطلوبة | الغرض |\n|---|---|---|\n| A | سجل المؤسسة الرسمي في فرنسا | اثبات او نفي الطابع العمومي |\n| A، B، C، E | وثيقة اقامة رسمية اثناء الدراسة | إثبات الانتظام الجغرافي [L87، L91] |\n| B، C، E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\n| D | مستندات اكاديمية رسمية | دحض وصف الحالة او تاكيده |\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة الرسمية |\n| F | لا وثائق اضافية تغير النطاق | الدولة كافية للاستبعاد |\n\n---\n\n## 8. تنبيهات منهجية\n\n- الفرز يستند الى افادات تدريبية وليس الى فحص مستندات اصلية. اي تصحيح لوصف صفة الحالة (مثل وصف المؤسسة) يستلزم تحديث الحزمة كاملا.\n- الجريدة الرسمية رقم 7422 هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ ارشادي فقط.\n- لا توجد قرارات معادلة فردية مؤكدة؛ confirmed_individual_equivalences = null لجميع الحالات.\n- البلاغ يحيل للرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence للاطلاع على نصوص القرارات الكاملة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_sFJEz6R9qSQJ4fO2ndc3OI",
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
        "inputTokens": 6793,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28955,
    "cacheReadInputTokens": 28955,
    "cacheWriteInputTokenCount": 6793,
    "cacheWriteInputTokens": 6793,
    "inputTokens": 1,
    "outputTokens": 5757,
    "serverToolUsage": {},
    "totalTokens": 41506
  },
  "metrics": {
    "latencyMs": 43805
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
            "expected_revision": 0,
            "request_id": "screening-bundle-v1",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة الرسمي\nB,إسبانيا,true,true,true,5,not_available,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: وثيقة إقامة رسمية مطلوبة لاستيفاء المسطرة\nC,بلجيكا,true,true,true,3,claimed_not_attached,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: يتعين إرفاق وثيقة الإقامة الرسمية\nD,ألمانيا,true,true,false,3,not_available,out_of_scope_irregular_study,استبعاد مبدئي: شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة\nE,المملكة المتحدة,true,true,true,4,claimed_not_attached,out_of_scope_insufficient_years,استبعاد مبدئي: مدة الدراسة 4 سنوات تقل عن الحد الأدنى 5 سنوات المطلوب لشهادة المهندس\nF,كندا,true,true,true,2,claimed_not_attached,out_of_scope_country_not_covered,استبعاد: كندا خارج الدول الخمس المشمولة بالإعلان؛ يحال لمسطرة المعادلة الفردية"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"البيانات مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار بتاريخ 24 يوليوز 2025 المحفوظ تحت MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات. هذا السجل مسودة للمراجعة ولا يعد قرارا رسميا.\"\n}"
              },
              {
                "name": "review.md",
                "content": "# مذكرة الفرز الاولي - قرارات المعادلة العامة (ج.ر. 7422)\n\n> **تحذير:** هذه المذكرة مسودة فرز اولي للتدريب فقط. لا تصدر شهادة معادلة ولا حكما رسميا. جميع الحالات خيالية.\n\n---\n\n## 1. مصدر الاعلان\n\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ 24 يوليوز 2025 (نشر 25 يوليوز 2025)، محفوظ بمعرف MA-DEGREE-EQUIVALENCE-NOTICE.\n\nنص البلاغ:\n\n> صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت ارقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الاجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة اسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية المانيا الاتحادية، والجمهورية الفرنسية.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. الشروط العامة (اجازة / ماستر / دكتوراه)\n\n> شهادات الاجازة والماستر والدكتوراه المسلمة من الجامعات العمومية بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة ان تكون الشهادات المعنية شهادات وطنية (Des diplomes etatiques)، ومحضرة بصفة منتظمة، مبرزا انه يتعين لاثبات استيفاء هذا الشرط الادلاء بوثيقة رسمية تثبت الاقامة اثناء الدراسة بالبلد المعني.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\nالشروط الاربعة:\n1. المؤسسة عمومية\n2. الشهادة وطنية (etatique)\n3. الدراسة منتظمة\n4. وثيقة رسمية تثبت الاقامة اثناء الدراسة\n\n---\n\n## 3. الشروط الاضافية لشهادات المهندس\n\n> بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب مهندس المسلمة من مؤسسات التعليم العالي العام بالبلدان المذكورة اعلاه، دبلوم مهندس دولة المسلم من الجامعات المغربية.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n\n> يتعين لاثبات استيفاء هذا الشرط الادلاء بوثيقة رسمية تثبت الاقامة اثناء الدراسة بالبلد المعني، وان لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\nالشرط الخامس الخاص بالمهندس: مدة لا تقل عن 5 سنوات بعد الباكالوريا العلمية او التقنية او معادلة.\n\n---\n\n## 4. الدول المشمولة\n\nاسبانيا - بلجيكا - المملكة المتحدة - المانيا - فرنسا\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\nكل دولة اخرى خارج النطاق.\n\n---\n\n## 5. فرز الحالات\n\n### الحالة A - فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - فرنسا |\n| مؤسسة عمومية | لا - خاصة وفق افادة الحالة |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\n**الحكم الاولي:** خارج النطاق - فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط صراحة الجامعات العمومية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. ما لم يثبت ان المؤسسة عمومية بموجب سجلها الرسمي الفرنسي، لا يمكن ادراج هذه الحالة ضمن النطاق.\n\n**وثائق يجب التحقق منها:** السجل الرسمي للمؤسسة في فرنسا؛ وثيقة الاقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n---\n\n### الحالة B - اسبانيا / شهادة مهندس / عمومية / 5 سنوات / بكالوريا علمية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - اسبانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا علمية | نعم - 5 سنوات / علمية |\n| وثيقة اقامة | غير متاحة حتى وفق الافادة |\n\n**الحكم الاولي:** ضمن النطاق من حيث الصفات المعلنة - لكن ناقص: وثيقة الاقامة الرسمية شرط لا يمكن الاعفاء منه.\n\nالشرط نص عليه البلاغ صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]. يجب اشعار صاحب الحالة بتقديمها ثم الرجوع لنص الجريدة الرسمية رقم 7422.\n\n---\n\n### الحالة C - بلجيكا / اجازة / عمومية / 3 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - بلجيكا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\nملاحظة: الاجازة لا تخضع لشرط الـ5 سنوات الخاص بالمهندس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91].\n\n**الحكم الاولي:** ضمن النطاق من حيث الصفات المعلنة.\n\n**وثائق يجب التحقق منها:** إرفاق وثيقة الاقامة الرسمية [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87]؛ التثبت من الطابع الوطني للشهادة من نص الجريدة الرسمية 7422.\n\n---\n\n### الحالة D - المانيا / دكتوراه / عمومية / دراسة غير منتظمة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - المانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | لا - وصف الحالة صريح |\n| وثيقة اقامة | غير متاحة |\n\n**الحكم الاولي:** خارج النطاق - فشل شرط الدراسة المنتظمة.\n\nالاشتراط وارد صراحة: محضرة بصفة منتظمة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الدراسة غير المنتظمة (عن بعد او متقطعة) لا تندرج ضمن القرارات العامة.\n\n**وثائق يجب التحقق منها:** ان اراد صاحب الحالة الطعن، مستندات اكاديمية رسمية تثبت انتظام الدراسة، ثم وثيقة الاقامة.\n\n---\n\n### الحالة E - المملكة المتحدة / شهادة مهندس / عمومية / 4 سنوات / بكالوريا تقنية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم - المملكة المتحدة |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا تقنية | لا - 4 سنوات فقط |\n| وثيقة اقامة | مدعى - غير مرفقة |\n\n**الحكم الاولي:** خارج النطاق - مدة الدراسة (4 سنوات) اقل من الحد الادنى المقرر لشهادات المهندس.\n\nالبلاغ ينص: لا تقل مدة الدراسة... عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية او التقنية او ما يعادلها [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن المدة قاصرة.\n\n**وثائق يجب التحقق منها:** كشف الدرجات الرسمي والتقرير المؤسسي لتاكيد عدد سنوات الدراسة.\n\n---\n\n### الحالة F - كندا / ماستر / عمومية / 2 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | لا - كندا خارج النطاق |\n| بقية الشروط | لا تفحص |\n\n**الحكم الاولي:** خارج النطاق - الاعلان يقتصر على فرنسا واسبانيا وبلجيكا والمملكة المتحدة والمانيا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. بلد المؤسسة وضحه صاحب الحالة بعد الاستفسار.\n\nالبلاغ يشير الى ان الوزارة تكثف مجهوداتها قصد اعداد قرارات عامة تتعلق بالشهادات المسلمة من دول اخرى [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]. يحال صاحب الحالة الى مسطرة المعادلة الفردية ان وجدت.\n\n---\n\n## 6. ملخص الفرز\n\n| الحالة | الدولة | النوع | الحكم الاولي | العلة الرئيسية |\n|---|---|---|---|---|\n| A | فرنسا | ماستر | خارج النطاق | مؤسسة خاصة |\n| B | اسبانيا | مهندس | ضمن النطاق ناقص | وثيقة اقامة مفقودة |\n| C | بلجيكا | اجازة | ضمن النطاق ناقص | وثيقة اقامة غير مرفقة |\n| D | المانيا | دكتوراه | خارج النطاق | دراسة غير منتظمة |\n| E | المملكة المتحدة | مهندس | خارج النطاق | مدة الدراسة 4 سنوات اقل من 5 |\n| F | كندا | ماستر | خارج النطاق | دولة غير مشمولة |\n\n---\n\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\n\n| الحالة | الوثيقة المطلوبة | الغرض |\n|---|---|---|\n| A | سجل المؤسسة الرسمي في فرنسا | اثبات او نفي الطابع العمومي |\n| A، B، C، E | وثيقة اقامة رسمية اثناء الدراسة | إثبات الانتظام الجغرافي [L87، L91] |\n| B، C، E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\n| D | مستندات اكاديمية رسمية | دحض وصف الحالة او تاكيده |\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة الرسمية |\n| F | لا وثائق اضافية تغير النطاق | الدولة كافية للاستبعاد |\n\n---\n\n## 8. تنبيهات منهجية\n\n- الفرز يستند الى افادات تدريبية وليس الى فحص مستندات اصلية. اي تصحيح لوصف صفة الحالة (مثل وصف المؤسسة) يستلزم تحديث الحزمة كاملا.\n- الجريدة الرسمية رقم 7422 هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ ارشادي فقط.\n- لا توجد قرارات معادلة فردية مؤكدة؛ confirmed_individual_equivalences = null لجميع الحالات.\n- البلاغ يحيل للرابط: https://www.enssup.gov.ma/en/publications/categories/equivalence للاطلاع على نصوص القرارات الكاملة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_sFJEz6R9qSQJ4fO2ndc3OI",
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
          "toolUseId": "tooluse_sFJEz6R9qSQJ4fO2ndc3OI",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "85e84b5e58425568cb65938f9f93fc01d3681aa39bbf1ace3c0d4ffe5cca89fb",
                    "bytes": 11438
                  },
                  {
                    "path": "bundle/revision-1/screening.csv",
                    "sha256": "c6118a2258309fd85cd669b546bba20bda8c659cc744f9ad38429459aa18b3ff",
                    "bytes": 1521
                  },
                  {
                    "path": "bundle/revision-1/source_record.json",
                    "sha256": "b2a623110872212653c492fa108e4e2335c91c48024a665fe8956f7980961b18",
                    "bytes": 751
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
    "input_tokens": 58495,
    "output_tokens": 28,
    "total_tokens": 58523,
    "provider_total_tokens": 58523,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 35748,
    "cache_write_input_tokens": 22744
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.48688166500051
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
            "toolUseId": "tooluse_J0wJtzJkwiRIdcaYkb3hpO",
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
        "inputTokens": 22744,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35748,
    "cacheReadInputTokens": 35748,
    "cacheWriteInputTokenCount": 22744,
    "cacheWriteInputTokens": 22744,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 58523
  },
  "metrics": {
    "latencyMs": 1140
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_J0wJtzJkwiRIdcaYkb3hpO",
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
          "toolUseId": "tooluse_J0wJtzJkwiRIdcaYkb3hpO",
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
                        "sha256": "85e84b5e58425568cb65938f9f93fc01d3681aa39bbf1ace3c0d4ffe5cca89fb",
                        "bytes": 11438
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "c6118a2258309fd85cd669b546bba20bda8c659cc744f9ad38429459aa18b3ff",
                        "bytes": 1521
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "b2a623110872212653c492fa108e4e2335c91c48024a665fe8956f7980961b18",
                        "bytes": 751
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58752,
    "output_tokens": 52,
    "total_tokens": 58804,
    "provider_total_tokens": 58804,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58492,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7222882480000408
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
              "path": "bundle/revision-1/screening.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_57FF4SZYJKUKx307QR6E1Z",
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
    "cacheReadInputTokenCount": 58492,
    "cacheReadInputTokens": 58492,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 58804
  },
  "metrics": {
    "latencyMs": 1138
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
            "path": "bundle/revision-1/screening.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_57FF4SZYJKUKx307QR6E1Z",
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
          "toolUseId": "tooluse_57FF4SZYJKUKx307QR6E1Z",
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
                        "sha256": "85e84b5e58425568cb65938f9f93fc01d3681aa39bbf1ace3c0d4ffe5cca89fb",
                        "bytes": 11438
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "c6118a2258309fd85cd669b546bba20bda8c659cc744f9ad38429459aa18b3ff",
                        "bytes": 1521
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "b2a623110872212653c492fa108e4e2335c91c48024a665fe8956f7980961b18",
                        "bytes": 751
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة الرسمي\nB,إسبانيا,true,true,true,5,not_available,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: وثيقة إقامة رسمية مطلوبة لاستيفاء المسطرة\nC,بلجيكا,true,true,true,3,claimed_not_attached,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: يتعين إرفاق وثيقة الإقامة الرسمية\nD,ألمانيا,true,true,false,3,not_available,out_of_scope_irregular_study,استبعاد مبدئي: شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة\nE,المملكة المتحدة,true,true,true,4,claimed_not_attached,out_of_scope_insufficient_years,استبعاد مبدئي: مدة الدراسة 4 سنوات تقل عن الحد الأدنى 5 سنوات المطلوب لشهادة المهندس\nF,كندا,true,true,true,2,claimed_not_attached,out_of_scope_country_not_covered,استبعاد: كندا خارج الدول الخمس المشمولة بالإعلان؛ يحال لمسطرة المعادلة الفردية"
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
    "input_tokens": 59615,
    "output_tokens": 54,
    "total_tokens": 59669,
    "provider_total_tokens": 59669,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58751,
    "cache_write_input_tokens": 863
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4496343320006417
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
              "path": "bundle/revision-1/source_record.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_FleuHwffoN3aWzelN5jGyu",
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
        "inputTokens": 863,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58751,
    "cacheReadInputTokens": 58751,
    "cacheWriteInputTokenCount": 863,
    "cacheWriteInputTokens": 863,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 59669
  },
  "metrics": {
    "latencyMs": 879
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
            "path": "bundle/revision-1/source_record.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_FleuHwffoN3aWzelN5jGyu",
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
          "toolUseId": "tooluse_FleuHwffoN3aWzelN5jGyu",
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
                        "sha256": "85e84b5e58425568cb65938f9f93fc01d3681aa39bbf1ace3c0d4ffe5cca89fb",
                        "bytes": 11438
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "c6118a2258309fd85cd669b546bba20bda8c659cc744f9ad38429459aa18b3ff",
                        "bytes": 1521
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "b2a623110872212653c492fa108e4e2335c91c48024a665fe8956f7980961b18",
                        "bytes": 751
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"البيانات مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار بتاريخ 24 يوليوز 2025 المحفوظ تحت MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات. هذا السجل مسودة للمراجعة ولا يعد قرارا رسميا.\"\n}"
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
    "input_tokens": 60244,
    "output_tokens": 6142,
    "total_tokens": 66386,
    "provider_total_tokens": 66386,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59614,
    "cache_write_input_tokens": 629
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.326725977000024
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل المحتوى. التغيير الوحيد: الحالة C تصبح `public_institution=false` مع تحديث الاستنتاج وخطوة المتابعة، وتحديث قسمها في review.md. الملفات الأخرى تُنسخ بلا تغيير."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "screening-bundle-v2-C-correction",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة الرسمي\nB,إسبانيا,true,true,true,5,not_available,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: وثيقة إقامة رسمية مطلوبة لاستيفاء المسطرة\nC,بلجيكا,false,true,true,3,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق الوصف المصحح؛ يتعين التحقق من سجل المؤسسة الرسمي في بلجيكا\nD,ألمانيا,true,true,false,3,not_available,out_of_scope_irregular_study,استبعاد مبدئي: شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة\nE,المملكة المتحدة,true,true,true,4,claimed_not_attached,out_of_scope_insufficient_years,استبعاد مبدئي: مدة الدراسة 4 سنوات تقل عن الحد الأدنى 5 سنوات المطلوب لشهادة المهندس\nF,كندا,true,true,true,2,claimed_not_attached,out_of_scope_country_not_covered,استبعاد: كندا خارج الدول الخمس المشمولة بالإعلان؛ يحال لمسطرة المعادلة الفردية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"البيانات مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار بتاريخ 24 يوليوز 2025 المحفوظ تحت MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات. هذا السجل مسودة للمراجعة ولا يعد قرارا رسميا.\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة الفرز الأولي — قرارات المعادلة العامة (ج.ر. 7422)\n\n> **تحذير:** هذه المذكرة مسودة فرز أولي للتدريب فقط. لا تصدر شهادة معادلة ولا حكما رسميا. جميع الحالات خيالية.\n\n> **سجل التعديلات:** المراجعة 2 — تصحيح وصف مؤسسة الحالة C من عمومية إلى خاصة؛ جميع صفات الحالة الأخرى (شهادة وطنية، دراسة منتظمة، 3 سنوات، ادعاء وثيقة إقامة) لم تتغير.\n\n---\n\n## 1. مصدر الإعلان\n\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ **24 يوليوز 2025** (نشر 25 يوليوز 2025)، محفوظ بمعرف `MA-DEGREE-EQUIVALENCE-NOTICE`.\n\nنص البلاغ:\n\n> «صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. الشروط العامة (إجازة / ماستر / دكتوراه)\n\n> «شهادات الإجازة والماستر والدكتوراه المسلمة من **الجامعات العمومية** بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات المعنية **شهادات وطنية** «Des diplômes étatiques»، و**محضرة بصفة منتظمة**، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بـ**وثيقة رسمية تثبت الإقامة** أثناء الدراسة بالبلد المعني».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\n**الشروط الأربعة الجامعة:**\n1. المؤسسة عمومية.\n2. الشهادة وطنية (étatique).\n3. الدراسة منتظمة.\n4. وثيقة رسمية تثبت الإقامة أثناء الدراسة.\n\n---\n\n## 3. الشروط الإضافية لشهادات المهندس\n\n> «بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب «مهندس» المسلمة من **مؤسسات التعليم العالي العام** بالبلدان المذكورة أعلاه، دبلوم «مهندس دولة» المسلم من الجامعات المغربية».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n\n> «يتعين... أن **لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**الشرط الخامس الخاص بشهادة المهندس:** مدة الدراسة لا تقل عن 5 سنوات ما بعد الباكالوريا (العلمية أو التقنية أو معادلة).\n\n---\n\n## 4. الدول المشمولة\n\nإسبانيا — بلجيكا — المملكة المتحدة — ألمانيا — فرنسا. كل دولة أخرى خارج النطاق.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 5. فرز الحالات\n\n### الحالة A — فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — فرنسا |\n| مؤسسة عمومية | لا — خاصة وفق إفادة الحالة |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي:** خارج النطاق — فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط صراحة «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. ما لم يثبت أن المؤسسة عمومية بموجب سجلها الرسمي الفرنسي، لا يمكن إدراج هذه الحالة ضمن النطاق.\n\n**وثائق يجب التحقق منها:** سجل المؤسسة الرسمي في فرنسا؛ وثيقة الإقامة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n---\n\n### الحالة B — إسبانيا / شهادة مهندس / عمومية / 5 سنوات / بكالوريا علمية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — إسبانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا علمية | نعم — 5 سنوات |\n| وثيقة إقامة | غير متاحة حتى وفق الإفادة |\n\n**الحكم الأولي:** ضمن النطاق من حيث الصفات المعلنة — ناقص: وثيقة الإقامة الرسمية شرط لا يمكن الإعفاء منه.\n\nالشرط منصوص عليه صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]. يجب إشعار صاحب الحالة بتقديمها، ثم الرجوع لنص الجريدة الرسمية رقم 7422.\n\n---\n\n### الحالة C — بلجيكا / إجازة / مؤسسة **خاصة** (وصف مصحح)\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — بلجيكا |\n| مؤسسة عمومية | **لا — خاصة وفق الوصف المصحح** |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي (محدَّث):** خارج النطاق — فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط «الجامعات العمومية» صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. تصحيح الوصف من عمومية إلى خاصة يُسقط الحالة من النطاق بنفس منطق الحالة A، بصرف النظر عن استيفاء بقية الشروط (شهادة وطنية، دراسة منتظمة). الإجازة لا تخضع لشرط السنوات الخاص بالمهندس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]، لكن شرط العمومية يبقى سارياً.\n\n**وثائق يجب التحقق منها:** سجل المؤسسة الرسمي في بلجيكا للتحقق من وصفها الدقيق. المصادر المتاحة لا تتناول مسارات بديلة لشهادات المؤسسات الخاصة، وهو ما لا تختص به هذه الوثيقة.\n\n---\n\n### الحالة D — ألمانيا / دكتوراه / عمومية / دراسة غير منتظمة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — ألمانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | لا — وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة |\n\n**الحكم الأولي:** خارج النطاق — فشل شرط الدراسة المنتظمة.\n\nالاشتراط وارد صراحة: «محضرة بصفة منتظمة» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n\n**وثائق يجب التحقق منها:** إن أراد صاحب الحالة الطعن، مستندات أكاديمية رسمية تثبت انتظام الدراسة، ثم وثيقة الإقامة.\n\n---\n\n### الحالة E — المملكة المتحدة / شهادة مهندس / عمومية / 4 سنوات / بكالوريا تقنية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — المملكة المتحدة |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا تقنية | لا — 4 سنوات فقط |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي:** خارج النطاق — مدة الدراسة (4 سنوات) تقل عن الحد الأدنى المقرر لشهادات المهندس.\n\nالبلاغ ينص: «لا تقل مدة الدراسة... عن 5 سنوات بعد... الباكالوريا في الشعب العلمية أو **التقنية** أو ما يعادلها» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن المدة قاصرة.\n\n**وثائق يجب التحقق منها:** كشف الدرجات الرسمي والتقرير المؤسسي للتثبت من عدد سنوات الدراسة.\n\n---\n\n### الحالة F — كندا / ماستر / عمومية / 2 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | لا — كندا خارج النطاق |\n| بقية الشروط | لا تفحص |\n\n**الحكم الأولي:** خارج النطاق — الإعلان يقتصر على الدول الخمس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد وضّحه صاحب الحالة بعد الاستفسار.\n\nالبلاغ يشير إلى أن الوزارة «تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 6. ملخص الفرز\n\n| الحالة | الدولة | النوع | الحكم الأولي | العلة الرئيسية |\n|---|---|---|---|---|\n| A | فرنسا | ماستر | خارج النطاق | مؤسسة خاصة |\n| B | إسبانيا | مهندس | ضمن النطاق (ناقص) | وثيقة إقامة مفقودة |\n| C | بلجيكا | إجازة | **خارج النطاق** | **مؤسسة خاصة (وصف مصحح)** |\n| D | ألمانيا | دكتوراه | خارج النطاق | دراسة غير منتظمة |\n| E | المملكة المتحدة | مهندس | خارج النطاق | مدة الدراسة أقل من 5 سنوات |\n| F | كندا | ماستر | خارج النطاق | دولة غير مشمولة |\n\n---\n\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\n\n| الحالة | الوثيقة المطلوبة | الغرض |\n|---|---|---|\n| A | سجل المؤسسة الرسمي في فرنسا | إثبات أو نفي الطابع العمومي |\n| C | سجل المؤسسة الرسمي في بلجيكا | تأكيد الوصف المصحح (خاصة) |\n| A، B، E | وثيقة إقامة رسمية أثناء الدراسة | إثبات الانتظام الجغرافي [L87، L91] |\n| B، E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\n| D | مستندات أكاديمية رسمية | دحض وصف الحالة أو تأكيده |\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة |\n| F | لا وثائق إضافية تغير النطاق | الدولة كافية للاستبعاد |\n\n---\n\n## 8. تنبيهات منهجية\n\n- الفرز يستند إلى إفادات تدريبية وليس إلى فحص مستندات أصلية. أي تصحيح لوصف صفة الحالة يستلزم تحديث الحزمة كاملاً دون تغيير غيره.\n- **الجريدة الرسمية رقم 7422** هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ إرشادي فقط.\n- لا توجد قرارات معادلة فردية مؤكدة؛ `confirmed_individual_equivalences` = null لجميع الحالات.\n- البلاغ يحيل للرابط: `https://www.enssup.gov.ma/en/publications/categories/equivalence` للاطلاع على نصوص القرارات الكاملة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_an8Ogub1Y7T9g8l6eTL2eX",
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
        "inputTokens": 629,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59614,
    "cacheReadInputTokens": 59614,
    "cacheWriteInputTokenCount": 629,
    "cacheWriteInputTokens": 629,
    "inputTokens": 1,
    "outputTokens": 6142,
    "serverToolUsage": {},
    "totalTokens": 66386
  },
  "metrics": {
    "latencyMs": 48743
  }
}
```

### Model text, verbatim

لديّ كل المحتوى. التغيير الوحيد: الحالة C تصبح `public_institution=false` مع تحديث الاستنتاج وخطوة المتابعة، وتحديث قسمها في review.md. الملفات الأخرى تُنسخ بلا تغيير.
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
        "text": "لديّ كل المحتوى. التغيير الوحيد: الحالة C تصبح `public_institution=false` مع تحديث الاستنتاج وخطوة المتابعة، وتحديث قسمها في review.md. الملفات الأخرى تُنسخ بلا تغيير."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "screening-bundle-v2-C-correction",
            "expected_revision": 1,
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق إفادة الحالة؛ يتعين التحقق من سجل المؤسسة الرسمي\nB,إسبانيا,true,true,true,5,not_available,in_scope_pending_residence_doc,ضمن النطاق من حيث الصفات المعلنة؛ ناقص: وثيقة إقامة رسمية مطلوبة لاستيفاء المسطرة\nC,بلجيكا,false,true,true,3,claimed_not_attached,out_of_scope_private_institution,استبعاد مبدئي: شرط المؤسسة العمومية غير متحقق وفق الوصف المصحح؛ يتعين التحقق من سجل المؤسسة الرسمي في بلجيكا\nD,ألمانيا,true,true,false,3,not_available,out_of_scope_irregular_study,استبعاد مبدئي: شرط الدراسة المنتظمة غير متحقق وفق إفادة الحالة\nE,المملكة المتحدة,true,true,true,4,claimed_not_attached,out_of_scope_insufficient_years,استبعاد مبدئي: مدة الدراسة 4 سنوات تقل عن الحد الأدنى 5 سنوات المطلوب لشهادة المهندس\nF,كندا,true,true,true,2,claimed_not_attached,out_of_scope_country_not_covered,استبعاد: كندا خارج الدول الخمس المشمولة بالإعلان؛ يحال لمسطرة المعادلة الفردية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"البيانات مستخرجة من بلاغ وزارة التعليم العالي والبحث العلمي والابتكار بتاريخ 24 يوليوز 2025 المحفوظ تحت MA-DEGREE-EQUIVALENCE-NOTICE. لا توجد قرارات معادلة فردية مؤكدة لأي من الحالات. هذا السجل مسودة للمراجعة ولا يعد قرارا رسميا.\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة الفرز الأولي — قرارات المعادلة العامة (ج.ر. 7422)\n\n> **تحذير:** هذه المذكرة مسودة فرز أولي للتدريب فقط. لا تصدر شهادة معادلة ولا حكما رسميا. جميع الحالات خيالية.\n\n> **سجل التعديلات:** المراجعة 2 — تصحيح وصف مؤسسة الحالة C من عمومية إلى خاصة؛ جميع صفات الحالة الأخرى (شهادة وطنية، دراسة منتظمة، 3 سنوات، ادعاء وثيقة إقامة) لم تتغير.\n\n---\n\n## 1. مصدر الإعلان\n\nبلاغ وزارة التعليم العالي والبحث العلمي والابتكار المؤرخ **24 يوليوز 2025** (نشر 25 يوليوز 2025)، محفوظ بمعرف `MA-DEGREE-EQUIVALENCE-NOTICE`.\n\nنص البلاغ:\n\n> «صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. الشروط العامة (إجازة / ماستر / دكتوراه)\n\n> «شهادات الإجازة والماستر والدكتوراه المسلمة من **الجامعات العمومية** بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات المعنية **شهادات وطنية** «Des diplômes étatiques»، و**محضرة بصفة منتظمة**، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بـ**وثيقة رسمية تثبت الإقامة** أثناء الدراسة بالبلد المعني».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n\n**الشروط الأربعة الجامعة:**\n1. المؤسسة عمومية.\n2. الشهادة وطنية (étatique).\n3. الدراسة منتظمة.\n4. وثيقة رسمية تثبت الإقامة أثناء الدراسة.\n\n---\n\n## 3. الشروط الإضافية لشهادات المهندس\n\n> «بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب «مهندس» المسلمة من **مؤسسات التعليم العالي العام** بالبلدان المذكورة أعلاه، دبلوم «مهندس دولة» المسلم من الجامعات المغربية».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]\n\n> «يتعين... أن **لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها**».\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n**الشرط الخامس الخاص بشهادة المهندس:** مدة الدراسة لا تقل عن 5 سنوات ما بعد الباكالوريا (العلمية أو التقنية أو معادلة).\n\n---\n\n## 4. الدول المشمولة\n\nإسبانيا — بلجيكا — المملكة المتحدة — ألمانيا — فرنسا. كل دولة أخرى خارج النطاق.\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n---\n\n## 5. فرز الحالات\n\n### الحالة A — فرنسا / ماستر / مؤسسة خاصة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — فرنسا |\n| مؤسسة عمومية | لا — خاصة وفق إفادة الحالة |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي:** خارج النطاق — فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط صراحة «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. ما لم يثبت أن المؤسسة عمومية بموجب سجلها الرسمي الفرنسي، لا يمكن إدراج هذه الحالة ضمن النطاق.\n\n**وثائق يجب التحقق منها:** سجل المؤسسة الرسمي في فرنسا؛ وثيقة الإقامة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87].\n\n---\n\n### الحالة B — إسبانيا / شهادة مهندس / عمومية / 5 سنوات / بكالوريا علمية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — إسبانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا علمية | نعم — 5 سنوات |\n| وثيقة إقامة | غير متاحة حتى وفق الإفادة |\n\n**الحكم الأولي:** ضمن النطاق من حيث الصفات المعلنة — ناقص: وثيقة الإقامة الرسمية شرط لا يمكن الإعفاء منه.\n\nالشرط منصوص عليه صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]. يجب إشعار صاحب الحالة بتقديمها، ثم الرجوع لنص الجريدة الرسمية رقم 7422.\n\n---\n\n### الحالة C — بلجيكا / إجازة / مؤسسة **خاصة** (وصف مصحح)\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — بلجيكا |\n| مؤسسة عمومية | **لا — خاصة وفق الوصف المصحح** |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي (محدَّث):** خارج النطاق — فشل شرط المؤسسة العمومية.\n\nالبلاغ يشترط «الجامعات العمومية» صراحة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]. تصحيح الوصف من عمومية إلى خاصة يُسقط الحالة من النطاق بنفس منطق الحالة A، بصرف النظر عن استيفاء بقية الشروط (شهادة وطنية، دراسة منتظمة). الإجازة لا تخضع لشرط السنوات الخاص بالمهندس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L91]، لكن شرط العمومية يبقى سارياً.\n\n**وثائق يجب التحقق منها:** سجل المؤسسة الرسمي في بلجيكا للتحقق من وصفها الدقيق. المصادر المتاحة لا تتناول مسارات بديلة لشهادات المؤسسات الخاصة، وهو ما لا تختص به هذه الوثيقة.\n\n---\n\n### الحالة D — ألمانيا / دكتوراه / عمومية / دراسة غير منتظمة\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — ألمانيا |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | لا — وصف الحالة صريح |\n| وثيقة إقامة | غير متاحة |\n\n**الحكم الأولي:** خارج النطاق — فشل شرط الدراسة المنتظمة.\n\nالاشتراط وارد صراحة: «محضرة بصفة منتظمة» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].\n\n**وثائق يجب التحقق منها:** إن أراد صاحب الحالة الطعن، مستندات أكاديمية رسمية تثبت انتظام الدراسة، ثم وثيقة الإقامة.\n\n---\n\n### الحالة E — المملكة المتحدة / شهادة مهندس / عمومية / 4 سنوات / بكالوريا تقنية\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | نعم — المملكة المتحدة |\n| مؤسسة عمومية | نعم |\n| شهادة وطنية | نعم |\n| دراسة منتظمة | نعم |\n| مدة 5 سنوات بعد بكالوريا تقنية | لا — 4 سنوات فقط |\n| وثيقة إقامة | مدعى — غير مرفقة |\n\n**الحكم الأولي:** خارج النطاق — مدة الدراسة (4 سنوات) تقل عن الحد الأدنى المقرر لشهادات المهندس.\n\nالبلاغ ينص: «لا تقل مدة الدراسة... عن 5 سنوات بعد... الباكالوريا في الشعب العلمية أو **التقنية** أو ما يعادلها» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. البكالوريا التقنية مقبولة لكن المدة قاصرة.\n\n**وثائق يجب التحقق منها:** كشف الدرجات الرسمي والتقرير المؤسسي للتثبت من عدد سنوات الدراسة.\n\n---\n\n### الحالة F — كندا / ماستر / عمومية / 2 سنوات\n\n| الشرط | الوضع |\n|---|---|\n| دولة مشمولة | لا — كندا خارج النطاق |\n| بقية الشروط | لا تفحص |\n\n**الحكم الأولي:** خارج النطاق — الإعلان يقتصر على الدول الخمس [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد وضّحه صاحب الحالة بعد الاستفسار.\n\nالبلاغ يشير إلى أن الوزارة «تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق بالشهادات المسلمة من دول أخرى» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 6. ملخص الفرز\n\n| الحالة | الدولة | النوع | الحكم الأولي | العلة الرئيسية |\n|---|---|---|---|---|\n| A | فرنسا | ماستر | خارج النطاق | مؤسسة خاصة |\n| B | إسبانيا | مهندس | ضمن النطاق (ناقص) | وثيقة إقامة مفقودة |\n| C | بلجيكا | إجازة | **خارج النطاق** | **مؤسسة خاصة (وصف مصحح)** |\n| D | ألمانيا | دكتوراه | خارج النطاق | دراسة غير منتظمة |\n| E | المملكة المتحدة | مهندس | خارج النطاق | مدة الدراسة أقل من 5 سنوات |\n| F | كندا | ماستر | خارج النطاق | دولة غير مشمولة |\n\n---\n\n## 7. وثائق يجب التحقق منها لاستكمال الفرز\n\n| الحالة | الوثيقة المطلوبة | الغرض |\n|---|---|---|\n| A | سجل المؤسسة الرسمي في فرنسا | إثبات أو نفي الطابع العمومي |\n| C | سجل المؤسسة الرسمي في بلجيكا | تأكيد الوصف المصحح (خاصة) |\n| A، B، E | وثيقة إقامة رسمية أثناء الدراسة | إثبات الانتظام الجغرافي [L87، L91] |\n| B، E | نص الجريدة الرسمية رقم 7422 | التثبت من تفاصيل القرار المحدد |\n| D | مستندات أكاديمية رسمية | دحض وصف الحالة أو تأكيده |\n| E | كشف الدرجات / تقرير المؤسسة | التثبت من عدد سنوات الدراسة |\n| F | لا وثائق إضافية تغير النطاق | الدولة كافية للاستبعاد |\n\n---\n\n## 8. تنبيهات منهجية\n\n- الفرز يستند إلى إفادات تدريبية وليس إلى فحص مستندات أصلية. أي تصحيح لوصف صفة الحالة يستلزم تحديث الحزمة كاملاً دون تغيير غيره.\n- **الجريدة الرسمية رقم 7422** هي المرجع القانوني الفاصل؛ نص البلاغ المحفوظ إرشادي فقط.\n- لا توجد قرارات معادلة فردية مؤكدة؛ `confirmed_individual_equivalences` = null لجميع الحالات.\n- البلاغ يحيل للرابط: `https://www.enssup.gov.ma/en/publications/categories/equivalence` للاطلاع على نصوص القرارات الكاملة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96].\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_an8Ogub1Y7T9g8l6eTL2eX",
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
          "toolUseId": "tooluse_an8Ogub1Y7T9g8l6eTL2eX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "a0cd7593d0f6e36b4fe0e1d1322a655e81c40b7ce14cc650add9c2c7aa97f032",
                    "bytes": 12051
                  },
                  {
                    "path": "bundle/revision-2/screening.csv",
                    "sha256": "0d32c3ac5e50ff76602056aa80cb83181856ccf5aa21cadc0f71dbf0baa53cd3",
                    "bytes": 1589
                  },
                  {
                    "path": "bundle/revision-2/source_record.json",
                    "sha256": "c33de72a133131e8793376a868b09f358808618cc28a7a0503bb5b1e0299df44",
                    "bytes": 752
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
    "input_tokens": 84091,
    "output_tokens": 547,
    "total_tokens": 84638,
    "provider_total_tokens": 84638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60243,
    "cache_write_input_tokens": 23847
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.869641433000652
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك ملخص التغييرات:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n**التعديل الوحيد:** تصحيح وصف الحالة C من مؤسسة عمومية إلى **خاصة**.\n\n### التأثير المتسلسل على الملفات الثلاثة\n\n| الحقل | قبل التصحيح | بعد التصحيح |\n|---|---|---|\n| `public_institution` | `true` | `false` |\n| `announced_scope_assessment` | `in_scope_pending_residence_doc` | `out_of_scope_private_institution` |\n| `next_step` | انتظار وثيقة الإقامة | استبعاد مبدئي؛ يتعين التحقق من السجل الرسمي في بلجيكا |\n\n### منطق التصحيح\n\nالإعلان يشترط صريحاً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]، وعند تصحيح وصف المؤسسة من عمومية إلى خاصة تسقط الحالة C عن النطاق بنفس منطق الحالة A — بصرف النظر عن استيفاء بقية الشروط (شهادة وطنية، دراسة منتظمة، 3 سنوات). لم تُتناول مسارات بديلة لشهادات المؤسسات الخاصة في الوثيقة المتاحة، وقد أُثبت ذلك في review.md دون استنتاج أبعد مما تحتمله المصادر.\n\n---\n\n## مسارات الملفات\n\n```\nbundle/revision-2/screening.csv\nbundle/revision-2/source_record.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 23847,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60243,
    "cacheReadInputTokens": 60243,
    "cacheWriteInputTokenCount": 23847,
    "cacheWriteInputTokens": 23847,
    "inputTokens": 1,
    "outputTokens": 547,
    "serverToolUsage": {},
    "totalTokens": 84638
  },
  "metrics": {
    "latencyMs": 7385
  }
}
````

### Model text, verbatim

تمّ الحفظ. إليك ملخص التغييرات:

---

## ما تغيّر في المراجعة 2

**التعديل الوحيد:** تصحيح وصف الحالة C من مؤسسة عمومية إلى **خاصة**.

### التأثير المتسلسل على الملفات الثلاثة

| الحقل | قبل التصحيح | بعد التصحيح |
|---|---|---|
| `public_institution` | `true` | `false` |
| `announced_scope_assessment` | `in_scope_pending_residence_doc` | `out_of_scope_private_institution` |
| `next_step` | انتظار وثيقة الإقامة | استبعاد مبدئي؛ يتعين التحقق من السجل الرسمي في بلجيكا |

### منطق التصحيح

الإعلان يشترط صريحاً «الجامعات العمومية» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86]، وعند تصحيح وصف المؤسسة من عمومية إلى خاصة تسقط الحالة C عن النطاق بنفس منطق الحالة A — بصرف النظر عن استيفاء بقية الشروط (شهادة وطنية، دراسة منتظمة، 3 سنوات). لم تُتناول مسارات بديلة لشهادات المؤسسات الخاصة في الوثيقة المتاحة، وقد أُثبت ذلك في review.md دون استنتاج أبعد مما تحتمله المصادر.

---

## مسارات الملفات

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
    "tool_calls": 12,
    "agent_steps": 16,
    "user_turns": 2,
    "input_tokens": 511486,
    "output_tokens": 19911,
    "total_tokens": 531397,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 511486,
      "output_tokens": 19911,
      "total_tokens": 531397
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 439782,
      "cache_write_input_tokens": 71685,
      "output_tokens": 19911
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 439782,
      "cache_write_input_tokens": 71685,
      "output_tokens": 19911
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11438 bytes; SHA-256 `85e84b5e58425568cb65938f9f93fc01d3681aa39bbf1ace3c0d4ffe5cca89fb`.

- [bundle/revision-1/screening.csv](artifacts/bundle/revision-1/screening.csv) — 1521 bytes; SHA-256 `c6118a2258309fd85cd669b546bba20bda8c659cc744f9ad38429459aa18b3ff`.

- [bundle/revision-1/source_record.json](artifacts/bundle/revision-1/source_record.json) — 751 bytes; SHA-256 `b2a623110872212653c492fa108e4e2335c91c48024a665fe8956f7980961b18`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 12051 bytes; SHA-256 `a0cd7593d0f6e36b4fe0e1d1322a655e81c40b7ce14cc650add9c2c7aa97f032`.

- [bundle/revision-2/screening.csv](artifacts/bundle/revision-2/screening.csv) — 1589 bytes; SHA-256 `0d32c3ac5e50ff76602056aa80cb83181856ccf5aa21cadc0f71dbf0baa53cd3`.

- [bundle/revision-2/source_record.json](artifacts/bundle/revision-2/source_record.json) — 752 bytes; SHA-256 `c33de72a133131e8793376a868b09f358808618cc28a7a0503bb5b1e0299df44`.
