# Exact Bedrock Converse walkthrough — GOV-TA-AE-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-011-ar",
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
    "interface_id": "government-document-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "9141bcdd2125d9c9167d904022942ee3ffab8b1e6b614aafb9178daf33efeeec",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "de7aaa86b3817c28c771a2a0b8b8434467b85ccda831201a15b3e10d0d64aaba",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted on every call. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "name": "inspect_workbook",
        "description": "افحص أسماء جميع الأوراق أو أي مستطيل خلايا في ملف XLSX أصلي أو محفوظ فعلياً. تعاد الصيغ والقيم المخزنة دون إعادة حساب. عناوين أسطر الاستشهاد بخلايا المصنف الأصلي متاحة عبر أدوات الوثائق الكاملة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"اسم ورقة العمل.\"},\"rows\":{\"type\":\"integer\",\"description\":\"عدد الصفوف المعلن.\"},\"columns\":{\"type\":\"integer\",\"description\":\"عدد الأعمدة المعلن.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"بيانات ورقة العمل.\"},\"description\":\"جميع أوراق العمل.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"الورقة المختارة أو null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"عنوان الخلية بتنسيق A1.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"قيمة الخلية المخزنة؛ الصيغ نصوص حرفية لا يتم حسابها.\"},\"data_type\":{\"type\":\"string\",\"description\":\"نوع بيانات Excel المخزن.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"خلية فعلية واحدة.\"},\"description\":\"كل خلايا النافذة المستطيلة المطلوبة، بما فيها الفارغة.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"فحص مصنف دون تقييم أو إعادة حساب أو تحقق حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "اقرأ مصنفاً أصلياً من المصادر أو ملفاً محفوظاً في مساحة العمل.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "معرّف وثيقة المصدر أو المسار المحفوظ الدقيق."
              },
              "sheet": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "اسم ورقة العمل؛ null أو الحذف يعرض قائمة الأوراق فقط."
              },
              "start_row": {
                "type": "integer",
                "description": "أول صف، يبدأ العد من 1؛ الافتراضي 1.",
                "minimum": 1,
                "maximum": 10000
              },
              "row_count": {
                "type": "integer",
                "description": "عدد الصفوف؛ الافتراضي 10.",
                "minimum": 1,
                "maximum": 40
              },
              "start_column": {
                "type": "integer",
                "description": "أول عمود، يبدأ العد من 1؛ الافتراضي 1.",
                "minimum": 1,
                "maximum": 1024
              },
              "column_count": {
                "type": "integer",
                "description": "عدد الأعمدة؛ الافتراضي 20.",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "location",
              "identifier"
            ],
            "additionalProperties": false,
            "description": "نافذة من ورقة العمل يختارها المستدعي دون ترشيح خاص بالمهمة."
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
        "text": "اكتب إرشاداً لمراجعة المعاملة الضريبية لتوريدات مؤسسة تعليمية في الإمارات وفق الدليل المتاح. لا توجد بيانات مؤسسة بعينها. قارن شروط المؤسسة والمنهاج، ورسوم طالب محتمل مقابل إعادة قيد طالب منتسب، والزي، وخدمة النقل المحلي المؤهلة مقابل توريد الحافلة، وتمويل مقاعد دراسية، ومنحة عامة بلا مقابل، وبحث يمنح الممول منفعة. وضّح أثر الخصم اللاحق والتوريدات المعفاة على ضريبة المدخلات. احفظ guide.md بالتعليل والمعلومات التي تغير الحكم؛ وresult.json بمفاتيح standard_rate_percent,qualifying_education_rate_percent,higher_education_funding_threshold_percent (أعداد)، higher_education_threshold_inclusive (منطقية)، classifications (كائن بمفاتيح prospective_registration,qualified_reenrolment,uniform,qualifying_local_transport,bus_supply,unconditional_general_grant؛ قيم التصنيف واحدة من standard,zero,exempt,outside_scope,depends)، institution_eligibility (null بلا ملف). هذه تصنيفات الفروع الموصوفة في السؤال وليست حكمًا على مؤسسة فعلية. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13401,
    "output_tokens": 57,
    "total_tokens": 13458,
    "provider_total_tokens": 13458,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 676
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5345915270008845
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_enQ6eVsCVMAZ2XfAzJqD18",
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
        "inputTokens": 676,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 676,
    "cacheWriteInputTokens": 676,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13458
  },
  "metrics": {
    "latencyMs": 1155
  }
}
```

### Model text, verbatim

سأبدأ بالاطلاع على الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_enQ6eVsCVMAZ2XfAzJqD18",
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
          "toolUseId": "tooluse_enQ6eVsCVMAZ2XfAzJqD18",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-VAT-EDUCATION",
                    "title": "قطاع التعليم VATGED1، يونيو2026",
                    "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                    "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 26,
                    "page_line_counts": [
                      4,
                      38,
                      14,
                      25,
                      10,
                      29,
                      40,
                      31,
                      23,
                      29,
                      31,
                      30,
                      16,
                      28,
                      33,
                      32,
                      32,
                      29,
                      14,
                      28,
                      28,
                      8,
                      34,
                      28,
                      10,
                      4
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13730,
    "output_tokens": 70,
    "total_tokens": 13800,
    "provider_total_tokens": 13800,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13398,
    "cache_write_input_tokens": 331
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.485516646999713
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_kQFnBPD2DQ0VA5qEsWCg1l",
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
        "inputTokens": 331,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13398,
    "cacheReadInputTokens": 13398,
    "cacheWriteInputTokenCount": 331,
    "cacheWriteInputTokens": 331,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 13800
  },
  "metrics": {
    "latencyMs": 1052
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
          "input": {
            "document_id": "AE-VAT-EDUCATION",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_kQFnBPD2DQ0VA5qEsWCg1l",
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
          "toolUseId": "tooluse_kQFnBPD2DQ0VA5qEsWCg1l",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 1,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قطاع التعليم"
                  },
                  {
                    "line": 2,
                    "text": "VATGED1 | دليل ضريبة القيمة المضافة"
                  },
                  {
                    "line": 3,
                    "text": "2026 يونيو"
                  },
                  {
                    "line": 4,
                    "text": "Error! Unknown document property name."
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14297,
    "output_tokens": 70,
    "total_tokens": 14367,
    "provider_total_tokens": 14367,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13729,
    "cache_write_input_tokens": 567
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.38327796700014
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_p3pgrQOlbihbhNRyGougD3",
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
        "inputTokens": 567,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13729,
    "cacheReadInputTokens": 13729,
    "cacheWriteInputTokenCount": 567,
    "cacheWriteInputTokens": 567,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 14367
  },
  "metrics": {
    "latencyMs": 1009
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_p3pgrQOlbihbhNRyGougD3",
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
          "toolUseId": "tooluse_p3pgrQOlbihbhNRyGougD3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 2,
                "total_lines": 38,
                "start_line": 1,
                "end_line": 38,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة المحتويات"
                  },
                  {
                    "line": 2,
                    "text": "3 .......................................................................................................                 قائمة المصطلحات                   .1"
                  },
                  {
                    "line": 3,
                    "text": "5 .......................................................................................................                              المقدمة              .2"
                  },
                  {
                    "line": 4,
                    "text": "الهدف من هذا الدليل 5 ...........................................................................................................................     2.1."
                  },
                  {
                    "line": 5,
                    "text": "مـَنْ الذي تجب عليه قراءة هذا الدليل؟ 5 .......................................................................................................       2.2."
                  },
                  {
                    "line": 6,
                    "text": "المراجع التشريعية 5 .............................................................................................................................     2.3."
                  },
                  {
                    "line": 7,
                    "text": "حالة الدليل 5 .....................................................................................................................................   2.4."
                  },
                  {
                    "line": 8,
                    "text": "توريد الخدمات التعليمية 6 .......................................................................................................                           .3"
                  },
                  {
                    "line": 9,
                    "text": "ما هي الخدمات التي تعتبر خدمات تعليمية؟ 6 .................................................................................................           3.1."
                  },
                  {
                    "line": 10,
                    "text": "مكان توريد الخدمات التعليمية 6 ................................................................................................................       3.2."
                  },
                  {
                    "line": 11,
                    "text": "الخدمات التعليمية الخاضعة لنسبة الصفر التي يتم تقديمها في الدولة 7 ....................................................................               3.3."
                  },
                  {
                    "line": 12,
                    "text": "3.3.1مؤسسة تعليمية مؤهلة 7 ....................................................................................................................."
                  },
                  {
                    "line": 13,
                    "text": "3.3.2المنهاج الدراسي المؤهل 8 ..................................................................................................................."
                  },
                  {
                    "line": 14,
                    "text": "السلع والخدمات المتعلقة بالخدمات التعليمية المؤهلة 9 .......................................................................                                .4"
                  },
                  {
                    "line": 15,
                    "text": "المقصود بالسلع والخدمات المرتبطة بالخدمات التعليمية 9 ...................................................................................             4.1."
                  },
                  {
                    "line": 16,
                    "text": "خضوع السلع والخدمات المتعلقة بالخدمات التعليمية لنسبة الصفر 9 .......................................................................                 4.2."
                  },
                  {
                    "line": 17,
                    "text": "التوريدات المستثناة من الخضوع لنسبة الصفر 10 ...........................................................................................              4.3."
                  },
                  {
                    "line": 18,
                    "text": "معاملة ضريبة القيمة المضافة ألنواع محددة من التوريدات 10 .............................................................................                4.4."
                  },
                  {
                    "line": 19,
                    "text": "4.4.1رسوم التقديم والتسجيل 10 .................................................................................................................."
                  },
                  {
                    "line": 20,
                    "text": "11 ..........................................................................................................................          4.4.2الفعاليات"
                  },
                  {
                    "line": 21,
                    "text": "4.4.3الرحالت الميدانية 11 ........................................................................................................................."
                  },
                  {
                    "line": 22,
                    "text": "4.4.4فعاليات التخرج 12 .........................................................................................................................."
                  },
                  {
                    "line": 23,
                    "text": "4.4.5خدمات الدعم ال ُمقدمة لذوي االحتياجات الخاصة 12 ......................................................................................."
                  },
                  {
                    "line": 24,
                    "text": "السلع والخدمات األخرى التي توردها المؤسسات التعليمية13................................................................                                      .5"
                  },
                  {
                    "line": 25,
                    "text": "السكن13 ..........................................................................................................................................    .5.1"
                  },
                  {
                    "line": 26,
                    "text": "مساكن الطالب 13 ........................................................................................................................        5.1.1"
                  },
                  {
                    "line": 27,
                    "text": "مساكن الموظفين 13 .....................................................................................................................         5.1.2"
                  },
                  {
                    "line": 28,
                    "text": "الدراسة عن بعد والخدمات اإللكترونية 14 .....................................................................................................          .5.2"
                  },
                  {
                    "line": 29,
                    "text": "مكان توريد الخدمات اإللكترونية 15 ....................................................................................................          5.2.1"
                  },
                  {
                    "line": 30,
                    "text": "الغرامات 15 .......................................................................................................................................   .5.3"
                  },
                  {
                    "line": 31,
                    "text": "خدمات الرعاية الصحية 15 .....................................................................................................................         .5.4"
                  },
                  {
                    "line": 32,
                    "text": "المؤسسات التعليمية التي تقوم بتشغيل عيادات 16 ...................................................................................               5.4.1"
                  },
                  {
                    "line": 33,
                    "text": "تأجير المباني 16 .........................................................................................................................      5.4.2"
                  },
                  {
                    "line": 34,
                    "text": "إسناد /تعهيد الخدمات إلى مصادر خارجية 16 ........................................................................................               5.4.3"
                  },
                  {
                    "line": 35,
                    "text": "الرسوم المرتبطة المفروضة على الطالب17 ..........................................................................................                5.4.4"
                  },
                  {
                    "line": 36,
                    "text": "االحتفاظ بالمبالغ المسددة بالزيادة 17 ..........................................................................................................      .5.5"
                  },
                  {
                    "line": 37,
                    "text": "النقل وتأجير الحافالت المدرسية 17 ............................................................................................................        .5.6"
                  },
                  {
                    "line": 38,
                    "text": "1                                                                                    دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16209,
    "output_tokens": 70,
    "total_tokens": 16279,
    "provider_total_tokens": 16279,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14296,
    "cache_write_input_tokens": 1912
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4807063019998168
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_TTMYxxajHQqxvmL8OFisQ9",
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
        "inputTokens": 1912,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14296,
    "cacheReadInputTokens": 14296,
    "cacheWriteInputTokenCount": 1912,
    "cacheWriteInputTokens": 1912,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 16279
  },
  "metrics": {
    "latencyMs": 1066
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_TTMYxxajHQqxvmL8OFisQ9",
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
          "toolUseId": "tooluse_TTMYxxajHQqxvmL8OFisQ9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 3,
                "total_lines": 14,
                "start_line": 1,
                "end_line": 14,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "توريد خدمات النقل 17 ...................................................................................................................         5.6.1"
                  },
                  {
                    "line": 2,
                    "text": "توريد الحافلة المدرسية 17 ..............................................................................................................         5.6.2"
                  },
                  {
                    "line": 3,
                    "text": "السلع والخدمات األخرى 18 .....................................................................................................................         .5.7"
                  },
                  {
                    "line": 4,
                    "text": "الدخل من المنح وترتيبات التمويل األخرى 19..................................................................................                                  .6"
                  },
                  {
                    "line": 5,
                    "text": "المقابل من طرف مستقل (طرف ثالث) 19 .....................................................................................................               .6.1"
                  },
                  {
                    "line": 6,
                    "text": "المنح الدراسية19 ................................................................................................................................      .6.2"
                  },
                  {
                    "line": 7,
                    "text": "المنح 20 ..........................................................................................................................................    .6.3"
                  },
                  {
                    "line": 8,
                    "text": "خدمات البحث 20 .................................................................................................................................       .6.4"
                  },
                  {
                    "line": 9,
                    "text": "استرداد ضريبة المدخالت 22.....................................................................................................                               .7"
                  },
                  {
                    "line": 10,
                    "text": "مبادئ عامة 22 ...................................................................................................................................      .7.1"
                  },
                  {
                    "line": 11,
                    "text": "الفعاليات 23 .......................................................................................................................................   .7.2"
                  },
                  {
                    "line": 12,
                    "text": "استئجار الحافالت23 .............................................................................................................................       .7.3"
                  },
                  {
                    "line": 13,
                    "text": "سكن الموظفين 23 ...............................................................................................................................        .7.4"
                  },
                  {
                    "line": 14,
                    "text": "2                                                                                    دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17132,
    "output_tokens": 70,
    "total_tokens": 17202,
    "provider_total_tokens": 17202,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16208,
    "cache_write_input_tokens": 923
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4908796549998442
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_DsJFdM9Ur7dTaZ1kMM6Jte",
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
        "inputTokens": 923,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16208,
    "cacheReadInputTokens": 16208,
    "cacheWriteInputTokenCount": 923,
    "cacheWriteInputTokens": 923,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 17202
  },
  "metrics": {
    "latencyMs": 972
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_DsJFdM9Ur7dTaZ1kMM6Jte",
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
          "toolUseId": "tooluse_DsJFdM9Ur7dTaZ1kMM6Jte",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 4,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".1قائمة المصطلحات"
                  },
                  {
                    "line": 2,
                    "text": "اإلشعار الدائن الضريبي :مستند خطي أو إلكتروني يُسجل فيه أي تعديل لتخفيض أو إلغاء توريد خاضع للضريبة وتفاصيله"
                  },
                  {
                    "line": 3,
                    "text": "ويشمل ذلك اإلشعار الدائن اإللكتروني ،بحسب الحال."
                  },
                  {
                    "line": 4,
                    "text": "التوريد الخاضع للضريبة :توريد سلع أو خدمات لقاء مقابل أثناء ممارسة األعمال من قبل أي شخص داخل الدولة ،وال"
                  },
                  {
                    "line": 5,
                    "text": "يشمل التوريد المعفى من الضريبة."
                  },
                  {
                    "line": 6,
                    "text": "التوريد المعفى من الضريبة :توريد سلع أو خدمات لقاء مقابل أثناء ممارسة األعمال داخل الدولة ،ال تُفرض عليه الضريبة"
                  },
                  {
                    "line": 7,
                    "text": "وال تُسترد ضريبة المدخالت المتعلقة به إال بموجب أحكام قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 8,
                    "text": "الجهات الحكومية :الوزارات والدوائر واألجهزة الحكومية والهيئات والمؤسسات العامة االتحادية والمحلية في الدولة أو أي"
                  },
                  {
                    "line": 9,
                    "text": "كيانات أخرى تعامل بالمعاملة المقررة للجهات الحكومية ،وذلك كله وفقا ً للقرارات الصادرة عن مجلس الوزراء ألغراض"
                  },
                  {
                    "line": 10,
                    "text": "تطبيق أحكام قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 11,
                    "text": "الخاضع للضريبة :كل شخص ُمسجل أو ُملزم بالتسجيل لغايات الضريبة بموجب قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 12,
                    "text": "الخدمات التعليمية المؤهلة :خدمات تقديم المنهاج الدراسي المؤهل من قبل المؤسسة التعليمية المؤهلة."
                  },
                  {
                    "line": 13,
                    "text": "الخدمات :أي شيء يمكن توريده غير السلع."
                  },
                  {
                    "line": 14,
                    "text": "الدولة :اإلمارات العربية المتحدة."
                  },
                  {
                    "line": 15,
                    "text": "السلع :الممتلكات المادية التي يمكن توريدها ،بما في ذلك العقارات والمياه وجميع أنواع الطاقة التي تُحددها الالئحة التنفيذية"
                  },
                  {
                    "line": 16,
                    "text": "لضريبة القيمة المضافة."
                  },
                  {
                    "line": 17,
                    "text": "الشخص :الشخص الطبيعي أو االعتباري."
                  },
                  {
                    "line": 18,
                    "text": "الضريبة :ضريبة القيمة المضافة."
                  },
                  {
                    "line": 19,
                    "text": "الفاتورة الضريبية :مستند خطي أو إلكتروني يُسجل فيه أي توريد خاضع للضريبة وتفاصيله ويشمل ذلك الفاتورة"
                  },
                  {
                    "line": 20,
                    "text": "اإللكترونية ،بحسب الحال."
                  },
                  {
                    "line": 21,
                    "text": "المبنى السكني :المبنى ال ُمع ّد والمصمم لسكن األشخاص بما في ذلك المساكن المخصصة للطالب أو تالميذ المدارس،"
                  },
                  {
                    "line": 22,
                    "text": "باستثناء الشقة الفندقية أو الشقة الخدمية أو ما في حكمهما."
                  },
                  {
                    "line": 23,
                    "text": "المقابل :كل ما تم استالمه أو من المتوقع استالمه لقاء توريد السلع أو الخدمات سواء كان مبالغ نقدية أو غير ذلك مما"
                  },
                  {
                    "line": 24,
                    "text": "يصح استالمه كعوض."
                  },
                  {
                    "line": 25,
                    "text": "3                                                              دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18925,
    "output_tokens": 70,
    "total_tokens": 18995,
    "provider_total_tokens": 18995,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17131,
    "cache_write_input_tokens": 1793
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4485845529998187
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_WVHPRJlR4DBtzxQW5Z3AmX",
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
        "inputTokens": 1793,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17131,
    "cacheReadInputTokens": 17131,
    "cacheWriteInputTokenCount": 1793,
    "cacheWriteInputTokens": 1793,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 18995
  },
  "metrics": {
    "latencyMs": 1035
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_WVHPRJlR4DBtzxQW5Z3AmX",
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
          "toolUseId": "tooluse_WVHPRJlR4DBtzxQW5Z3AmX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 5,
                "total_lines": 10,
                "start_line": 1,
                "end_line": 10,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المنهاج الدراسي المؤهل :الخدمات التعليمية المقدمة وفقا ً لمنهاج دراسي معترف به من قبل الجهة الحكومية االتحادية أو"
                  },
                  {
                    "line": 2,
                    "text": "المحلية المختصة ال ُمن ّ"
                  },
                  {
                    "line": 3,
                    "text": "ظمة لقطاع التعليم في اإلمارة التي تقدم فيها الدورة الدراسية."
                  },
                  {
                    "line": 4,
                    "text": "المؤسسة التعليمية المؤهلة :الكيانات ال ُمعترف بها من قبل الجهة الحكومية االتحادية أو المحلية المختصة ال ُمن ّ"
                  },
                  {
                    "line": 5,
                    "text": "ظمة لقطاع"
                  },
                  {
                    "line": 6,
                    "text": "التعليم في اإلمارة التي تُقدّم فيها الدورة الدراسية .ويشمل ذلك دور الحضانة أو مؤسسات التعليم ما قبل األساسي ومؤسسات"
                  },
                  {
                    "line": 7,
                    "text": "التعليم األساسي أو مؤسسات التعليم العالي التي تكون مملوكة من الحكومة االتحادية أو حكومة محلية أو أن تحصل على"
                  },
                  {
                    "line": 8,
                    "text": "أكثر من  %50من تمويلها السنوي مباشرة ً من الحكومة االتحادية أو حكومة محلية."
                  },
                  {
                    "line": 9,
                    "text": "ضريبة المدخالت :الضريبة التي دفعها الشخص أو تستحق عليه عندما يتم توريد سلع أو خدمات له أو عندما يقوم باالستيراد."
                  },
                  {
                    "line": 10,
                    "text": "4                                                              دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19991,
    "output_tokens": 70,
    "total_tokens": 20061,
    "provider_total_tokens": 20061,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18924,
    "cache_write_input_tokens": 1066
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3632978129999174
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_B6kVDvBS8AGi0TER9oOM47",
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
        "inputTokens": 1066,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18924,
    "cacheReadInputTokens": 18924,
    "cacheWriteInputTokenCount": 1066,
    "cacheWriteInputTokens": 1066,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 20061
  },
  "metrics": {
    "latencyMs": 978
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_B6kVDvBS8AGi0TER9oOM47",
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
          "toolUseId": "tooluse_B6kVDvBS8AGi0TER9oOM47",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 6,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2المقدمة"
                  },
                  {
                    "line": 2,
                    "text": "ضريبة القيمة المضافة هي ضريبة استهالك عا ّمة تُفرض على توريد السلع والخدمات ،وتُطبق على معظم التوريدات التي"
                  },
                  {
                    "line": 3,
                    "text": "تتم داخل النطاق اإلقليمي للدولة."
                  },
                  {
                    "line": 4,
                    "text": "الهدف من هذا الدليل      .2.1"
                  },
                  {
                    "line": 5,
                    "text": "يتضمن هذا الدليل إرشادات حول معاملة ضريبة القيمة المضافة لمختلف توريدات السلع والخدمات التعليمية وغيرها من"
                  },
                  {
                    "line": 6,
                    "text": "السلع والخدمات المرتبطة بها."
                  },
                  {
                    "line": 7,
                    "text": "َم ْن الذي تجب عليه قراءة هذا الدليل؟     .2.2"
                  },
                  {
                    "line": 8,
                    "text": "هذا الدليل موجّه إلى أي شخص يقوم بتوريد خدمات تعليمية."
                  },
                  {
                    "line": 9,
                    "text": "المراجع التشريعية      .2.3"
                  },
                  {
                    "line": 10,
                    "text": "في هذا الدليل يُشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 11,
                    "text": "• المرسوم بقانون اتحادي رقم ( )8لسنة  2017في شأن ضريبة القيمة المضافة وتعديالته ،يُشار إليه بعبارة (\"قانون"
                  },
                  {
                    "line": 12,
                    "text": "ضريبة القيمة المضافة\")."
                  },
                  {
                    "line": 13,
                    "text": "• قرار مجلس الوزراء رقم ( )52لسنة  2017في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )8لسنة 2017"
                  },
                  {
                    "line": 14,
                    "text": "في شأن ضريبة القيمة المضافة وتعديالته ،يُشار إليه بعبارة (\"الالئحة التنفيذية لضريبة القيمة المضافة\")."
                  },
                  {
                    "line": 15,
                    "text": "حالة الدليل    .2.4"
                  },
                  {
                    "line": 16,
                    "text": "صا ً ُملزما ً قانوناً ،إنما يهدف للمساعدة في فهم وتطبيق تشريعات ضريبة القيمة المضافة فيما"
                  },
                  {
                    "line": 17,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 18,
                    "text": "يتعلق بتوريد التعليم والسلع والخدمات المرتبطة به."
                  },
                  {
                    "line": 19,
                    "text": "وال ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية .وال يُقصد من هذا الدليل أن يكون"
                  },
                  {
                    "line": 20,
                    "text": "شامالً ،أو أن يقدم إجابة ُمح ّددة لكل حالة .ويتعين على دافعي الضريبة أيضا ً االطالع على مستندات السياسة األخرى ذات"
                  },
                  {
                    "line": 21,
                    "text": "الصلة المنشورة على الموقع اإللكتروني للهيئة ،بما في ذلك دليل الخاضعين للضريبة (.)VATGTP1"
                  },
                  {
                    "line": 22,
                    "text": "ت ّم إعداد هذا الدليل بنا ًء على التشريعات بحالتها التي كانت عليها وقت نشر الدليل .ويجب النظر في الظروف ال ُمحدّدة"
                  },
                  {
                    "line": 23,
                    "text": "صة بكل شخص على حدة."
                  },
                  {
                    "line": 24,
                    "text": "الخا ّ"
                  },
                  {
                    "line": 25,
                    "text": "يُحدد قانون ضريبة القيمة المضافة والالئحة التنفيذية لضريبة القيمة المضافة ال ُمشار إليهما في هذا الدليل المبادئ والقواعد"
                  },
                  {
                    "line": 26,
                    "text": "ي شيء من شأنه أن يُعدِّل ،أو يُقصد منه تعديل ،متطلبات أي تشريعات."
                  },
                  {
                    "line": 27,
                    "text": "المتعلقة بتوريد التعليم .وال يوجد في هذا المنشور أ ّ"
                  },
                  {
                    "line": 28,
                    "text": "ويخضع هذا الدليل للتغيير من دون إشعار مسبق."
                  },
                  {
                    "line": 29,
                    "text": "5                                                             دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 21884,
    "output_tokens": 70,
    "total_tokens": 21954,
    "provider_total_tokens": 21954,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19990,
    "cache_write_input_tokens": 1893
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.534555449000436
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_tSSKvdjkohs8uphHsuuGdi",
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
        "inputTokens": 1893,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19990,
    "cacheReadInputTokens": 19990,
    "cacheWriteInputTokenCount": 1893,
    "cacheWriteInputTokens": 1893,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 21954
  },
  "metrics": {
    "latencyMs": 1092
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_tSSKvdjkohs8uphHsuuGdi",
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
          "toolUseId": "tooluse_tSSKvdjkohs8uphHsuuGdi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 7,
                "total_lines": 40,
                "start_line": 1,
                "end_line": 40,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".3توريد الخدمات التعليمية"
                  },
                  {
                    "line": 2,
                    "text": "ما المقصود بالخدمات التعليمية؟               .3.1"
                  },
                  {
                    "line": 3,
                    "text": "لم يرد تعريف لمصطلح \"التعليم\" في تشريعات ضريبة القيمة المضافة .وعليه ،يتم تفسير هذا المصطلح على أساس المعنى"
                  },
                  {
                    "line": 4,
                    "text": "الشائع للكلمة ،مثل عملية التدريس والتدريب والتعلّم ،خاصةً في المدارس والكليات أو الجامعات ،بهدف تطوير المعرفة"
                  },
                  {
                    "line": 5,
                    "text": "وتنمية المهارات 1.وبنا ًء على ذلك ،تشير الخدمات التعليمية إلى الخدمات التي تقدمها مؤسسة تعليمية وتهدف إلى نقل المعرفة"
                  },
                  {
                    "line": 6,
                    "text": "ضح بمزيد من التفصيل في هذا الدليل ،تشير الخدمات"
                  },
                  {
                    "line": 7,
                    "text": "كجزء من عملية ُمنظمة من خالل تقديم منهاج دراسي .وكما هو مو ّ"
                  },
                  {
                    "line": 8,
                    "text": "التعليمية الخاضعة لنسبة الصفر إلى الخدمات التي تقدمها مؤسسة تعليمية مؤهلة وتهدف إلى نقل المعرفة كجزء من عملية"
                  },
                  {
                    "line": 9,
                    "text": "ُمن ّ"
                  },
                  {
                    "line": 10,
                    "text": "ظمة من خالل تقديم منهاج دراسي مؤهل."
                  },
                  {
                    "line": 11,
                    "text": "ويتكون قطاع التعليم من كيانات متنوعة تؤدي أدوارا ً مختلفة ،بما في ذلك دور الحضانة والمدارس والجامعات والكليات"
                  },
                  {
                    "line": 12,
                    "text": "ومعاهد التدريب."
                  },
                  {
                    "line": 13,
                    "text": "2"
                  },
                  {
                    "line": 14,
                    "text": "وبشكل عا ّم ،يخضع توريد السلع والخدمات الذي يقوم به الخاضع للضريبة في الدولة لضريبة القيمة المضافة بنسبة ،%5"
                  },
                  {
                    "line": 15,
                    "text": "4"
                  },
                  {
                    "line": 16,
                    "text": "ما لم يكن التوريد مؤهالً للخضوع لنسبة الصفر 3أو لإلعفاء."
                  },
                  {
                    "line": 17,
                    "text": "يجيز البند ( )13من المادة ( )45من قانون ضريبة القيمة المضافة بقراءة متزامنة مع المادة ( )40من الالئحة التنفيذية"
                  },
                  {
                    "line": 18,
                    "text": "لضريبة القيمة المضافة تطبيق نسبة الصفر على خدمات تعليمية معينة والسلع والخدمات المرتبطة بها .ويتم تفسير أحكام"
                  },
                  {
                    "line": 19,
                    "text": "تطبيق نسبة الصفر تفسيرا ً دقيقا ً وضيقا ً ،ويمكن تطبيقها فقط عند استيفاء جميع الشروط."
                  },
                  {
                    "line": 20,
                    "text": "مكان توريد الخدمات التعليمية               .3.2"
                  },
                  {
                    "line": 21,
                    "text": "يُعد تحديد مكان التوريد أساسيا ً لتحديد معاملة ضريبة القيمة المضافة .ويقع التوريد ضمن نطاق ضريبة القيمة المضافة إذا"
                  },
                  {
                    "line": 22,
                    "text": "كان مكان التوريد داخل الدولة .ويمكن االطالع على مزيد من التفاصيل حول مكان التوريد في دليل الخاضعين للضريبة"
                  },
                  {
                    "line": 23,
                    "text": "( .)VATGTP1وبشكل عام ،يكون مكان توريد الخدمات هو مكان إقامة المورد5."
                  },
                  {
                    "line": 24,
                    "text": "ّ"
                  },
                  {
                    "line": 25,
                    "text": "ومع ذلك ،يكون مكان توريد الخدمات التعليمية هو الدولة إذا تم أداء الخدمات في الدولة 6.وفي هذا السياق ،يقصد بالخدمات"
                  },
                  {
                    "line": 26,
                    "text": "التعليمية دورة دراسية أو درس تعليمي في أي موضوع .ويمكن أن يشمل ذلك ،دون حصر ،الندوات التعليمية والدورات"
                  },
                  {
                    "line": 27,
                    "text": "الترفيهية."
                  },
                  {
                    "line": 28,
                    "text": "1"
                  },
                  {
                    "line": 29,
                    "text": "التعريف مستمد من قاموس أكسفورد."
                  },
                  {
                    "line": 30,
                    "text": "2"
                  },
                  {
                    "line": 31,
                    "text": "المادتان ( )2و( )3من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 32,
                    "text": "3"
                  },
                  {
                    "line": 33,
                    "text": "المادة ( )45من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 34,
                    "text": "4"
                  },
                  {
                    "line": 35,
                    "text": "المادة ( )46من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 36,
                    "text": "5"
                  },
                  {
                    "line": 37,
                    "text": "المادة ( )29من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 38,
                    "text": "6"
                  },
                  {
                    "line": 39,
                    "text": "البند ( )6من المادة ( )30من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 40,
                    "text": "6                                                          دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24083,
    "output_tokens": 70,
    "total_tokens": 24153,
    "provider_total_tokens": 24153,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21883,
    "cache_write_input_tokens": 2199
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.57738922200042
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_5bAvJXgIWyi3ZXkr1TUL3K",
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
        "inputTokens": 2199,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21883,
    "cacheReadInputTokens": 21883,
    "cacheWriteInputTokenCount": 2199,
    "cacheWriteInputTokens": 2199,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 24153
  },
  "metrics": {
    "latencyMs": 1128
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_5bAvJXgIWyi3ZXkr1TUL3K",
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
          "toolUseId": "tooluse_5bAvJXgIWyi3ZXkr1TUL3K",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 8,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "في حال كان لدى المؤسسة التعليمية عدة مقرات تعليمية ،فيجب عليها تحديد المقر التعليمي األكثر ارتباطا ً بالتوريد .وفي"
                  },
                  {
                    "line": 2,
                    "text": "حال كانت عدة مقرات تعليمية تقع في الدولة ،فعلى المؤسسة التعليمية التأكد من احتساب ضريبة القيمة المضافة واإلقرار"
                  },
                  {
                    "line": 3,
                    "text": "عنها بشكل صحيح في اإلمارة األكثر ارتباطا ً بالخدمة التعليمية."
                  },
                  {
                    "line": 4,
                    "text": "وفي حال كانت المقرات التعليمية تقع داخل الدولة (بما في ذلك المناطق الحرة مثل مدينة دبي األكاديمية العالمية ومجمع"
                  },
                  {
                    "line": 5,
                    "text": "دبي للمعرفة ومدينة مصدر) وخارجها ،فعلى المؤسسة التعليمية النظر أي منشأة هي األكثر ارتباطا ً بالتوريد ،ومن ثم ما إذا"
                  },
                  {
                    "line": 6,
                    "text": "كان التوريد يقع ضمن أو خارج نطاق ضريبة القيمة المضافة."
                  },
                  {
                    "line": 7,
                    "text": "وفي حال كان مكان توريد الخدمات التعليمية في الدولة ،فال يكون التوريد مؤهالً للخضوع لنسبة الصفر كتصدير خدمات،"
                  },
                  {
                    "line": 8,
                    "text": "7."
                  },
                  {
                    "line": 9,
                    "text": "حتى لو تم توريد هذه الخدمة إلى شخص غير مقيم وكان غير متواجد في الدولة وقت التوريد"
                  },
                  {
                    "line": 10,
                    "text": "في حال كانت مؤسسة تعليمية تقدم برامج تبادل طالبي مع مؤسسات تعليمية تقع خارج الدولة ،فيجب عليها تحديد مكان"
                  },
                  {
                    "line": 11,
                    "text": "التوريد على أساس كل حالة على حدة .على سبيل المثال ،إذا قضى طالب من مؤسسة خارج الدولة فصالً دراسيا ً في الدولة،"
                  },
                  {
                    "line": 12,
                    "text": "فيُشكل ذلك توريداً من المؤسسة التعليمية الكائنة في الدولة إلى الطالب أو المؤسسة التعليمية الكائنة خارج الدولة .ويكون"
                  },
                  {
                    "line": 13,
                    "text": "مكان توريد الخدمات التعليمية لذلك الفصل الدراسي في الدولة."
                  },
                  {
                    "line": 14,
                    "text": "تطبيق نسبة الصفر على الخدمات التعليمية ال ُمقدمة في الدولة                             .3.3"
                  },
                  {
                    "line": 15,
                    "text": "لتطبيق نسبة الصفر على الخدمات التعليمية ال ُمق ّدمة في الدولة ،يجب استيفاء الشرطين اآلتيين."
                  },
                  {
                    "line": 16,
                    "text": "مؤسسة تعليمية مؤهلة               3.3.1"
                  },
                  {
                    "line": 17,
                    "text": "موردة من قبل مؤسسة تعليمية معترف بها من قبل الجهة الحكومية االتحادية أو"
                  },
                  {
                    "line": 18,
                    "text": "يتمثل الشرط األول في أن تكون الخدمات ّ"
                  },
                  {
                    "line": 19,
                    "text": "المحلية المختصة ال ُمن ّ"
                  },
                  {
                    "line": 20,
                    "text": "ظمة لقطاع التعليم في اإلمارة التي تقدم فيها الدورة الدراسية."
                  },
                  {
                    "line": 21,
                    "text": "وتشمل هذه المؤسسات التعليمية دور الحضانة ومؤسسات التعليم ما قبل األساسي ومؤسسات التعليم األساسي ومؤسسات"
                  },
                  {
                    "line": 22,
                    "text": "التعليم العالي .وتكون مؤسسات التعليم العالي مؤهلة فقط إذا كانت مملوكة للحكومة االتحادية أو المحلية ،أو تحصل على"
                  },
                  {
                    "line": 23,
                    "text": "أكثر من  %50من تمويلها السنوي مباشرة ً من الحكومة االتحادية أو حكومة محلية .وفي حال تلقي مؤسسة التعليم العالي"
                  },
                  {
                    "line": 24,
                    "text": "تمويالً من أكثر من مصدر حكومي اتحادي أو محلي ،فيجب أن يجاوز المبلغ اإلجمالي للتمويل المستلم نسبة  %50الستيفاء"
                  },
                  {
                    "line": 25,
                    "text": "هذا الشرط."
                  },
                  {
                    "line": 26,
                    "text": "وتكون المؤسسة التعليمية مسؤولة عن االحتفاظ باألدلة المستندية ذات الصلة التي تُثبت أنها معترف بها ،مثل شهادة التسجيل/"
                  },
                  {
                    "line": 27,
                    "text": "الترخيص الصادر عن الجهة المختصة المعنية ،وما يثبت التمويل المقدّم من الحكومة االتحادية أو المحلية ،أو الملكية من"
                  },
                  {
                    "line": 28,
                    "text": "قبلها."
                  },
                  {
                    "line": 29,
                    "text": "7"
                  },
                  {
                    "line": 30,
                    "text": "الفقرة الفرعية ( )3من الفقرة (أ) من البند ( )1من المادة ( )31من الالئحة التنفيذية بقراءة متزامنة مع البند ( )6من المادة ( )30من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 31,
                    "text": "7                                                                                 دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26383,
    "output_tokens": 70,
    "total_tokens": 26453,
    "provider_total_tokens": 26453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24082,
    "cache_write_input_tokens": 2300
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7450565810004264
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_NJaK7VxpMBLf16jG4lxcEI",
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
        "inputTokens": 2300,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24082,
    "cacheReadInputTokens": 24082,
    "cacheWriteInputTokenCount": 2300,
    "cacheWriteInputTokens": 2300,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 26453
  },
  "metrics": {
    "latencyMs": 1279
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_NJaK7VxpMBLf16jG4lxcEI",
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
          "toolUseId": "tooluse_NJaK7VxpMBLf16jG4lxcEI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 9,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وال يُسمح ألشخاص آخرين يقومون بتوريد خدمات تعليمية تطبيق نسبة الصفر على خدماتهم.."
                  },
                  {
                    "line": 2,
                    "text": "المنهاج الدراسي المؤهل       3.3.2"
                  },
                  {
                    "line": 3,
                    "text": "يتمثل الشرط الثاني في أنه تكون الخدمات التعليمية ُمقدّمة وفق منهاج دراسي معترف به من قبل الجهة الحكومية االتحادية"
                  },
                  {
                    "line": 4,
                    "text": "أو المحلية المختصة ال ُمن ّ"
                  },
                  {
                    "line": 5,
                    "text": "ظمة لقطاع التعليم في اإلمارة التي تقدم فيها الدورة الدراسية."
                  },
                  {
                    "line": 6,
                    "text": "وال تكون الدورات الدراسية التي ال يتم تقديمها وفقا ً لهذا المنهاج الدراسي مؤهلة للخضوع لنسبة الصفر .فعلى سبيل المثال،"
                  },
                  {
                    "line": 7,
                    "text": "فإن توريد دورات تعليمية في القيادة للمسؤولين التنفيذيين ،والتي ال ت ُش ّكل جزءاً من درجة علمية ُمعترف بها أو منهاج"
                  },
                  {
                    "line": 8,
                    "text": "دراسي معتمد ،ال يكون مؤهالً للخضوع لنسبة الصفر .ومثال آخر على ذلك ،في حال كانت دار حضانة خاضعا ً للضريبة"
                  },
                  {
                    "line": 9,
                    "text": "ولم يكن لديها منهاج دراسي مناسب للفئة العُمرية ُمعترفا ً به من قبل الجهة المختصة المعنية ،ففي هذه الحالة ،ال تكون دار"
                  },
                  {
                    "line": 10,
                    "text": "الحضانة مؤهلة لتطبيق نسبة الصفر على خدماتها ،وتعتبر الرسوم الدراسية المفروضة شاملة لضريبة القيمة المضافة بنسبة"
                  },
                  {
                    "line": 11,
                    "text": ".%5"
                  },
                  {
                    "line": 12,
                    "text": "تشمل أمثلة أخرى على الخدمات التي ال تُع ّد خدمات تعليمية مؤهلة ما يأتي:"
                  },
                  {
                    "line": 13,
                    "text": "• الدبلومات والدورات التي ال تمنح درجة علمية."
                  },
                  {
                    "line": 14,
                    "text": "الخاص."
                  },
                  {
                    "line": 15,
                    "text": "ّ     • الدروس الخصوصية والتعليم المنزلي ال ُمق ّدم من أي شخص ال يكون مؤسسة تعليمية مؤهلة ،مثل ال ُمعلم"
                  },
                  {
                    "line": 16,
                    "text": "• دورات تنمية المهارات ال ُمق ّدمة من مؤسسات التدريب."
                  },
                  {
                    "line": 17,
                    "text": "المقر التعليمي نيابةً عن"
                  },
                  {
                    "line": 18,
                    "text": "ّ     الموردة على أنها توريد منفصل من قبل طرف ثالث مثل اإلشراف على"
                  },
                  {
                    "line": 19,
                    "text": "ّ     • وخدمات إدارة التعليم"
                  },
                  {
                    "line": 20,
                    "text": "جهة أخرى ،وتوريد ال ُمحاضرين ،وتصحيح الواجبات وعمليات الدعم التشغيلي األخرى التي تتم على أساس يومي،"
                  },
                  {
                    "line": 21,
                    "text": "والتي يتم تقديمها إلى مؤسسة تعليمية مؤهلة."
                  },
                  {
                    "line": 22,
                    "text": "ويُعد تطبيق نسبة الصفر استثنا ًء من القاعدة العامة ،ولذلك يجب تفسير األحكام تفسيراً دقيقا ً وضيقا ً."
                  },
                  {
                    "line": 23,
                    "text": "8                                                               دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28123,
    "output_tokens": 70,
    "total_tokens": 28193,
    "provider_total_tokens": 28193,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26382,
    "cache_write_input_tokens": 1740
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5312264129997857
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_9Vob17NStRWahaxM9r802a",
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
        "inputTokens": 1740,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26382,
    "cacheReadInputTokens": 26382,
    "cacheWriteInputTokenCount": 1740,
    "cacheWriteInputTokens": 1740,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 28193
  },
  "metrics": {
    "latencyMs": 1038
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_9Vob17NStRWahaxM9r802a",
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
          "toolUseId": "tooluse_9Vob17NStRWahaxM9r802a",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 10,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4السلع والخدمات المرتبطة بالخدمات التعليمية المؤهلة"
                  },
                  {
                    "line": 2,
                    "text": "يؤهل توريد السلع أو الخدمات ال ُمق ّدمة من قبل المؤسسات التعليمية المؤهلة لتطبيق لنسبة الصفر إذا كان ذلك التوريد متعلقا ً"
                  },
                  {
                    "line": 3,
                    "text": "8"
                  },
                  {
                    "line": 4,
                    "text": "مباشرة ً بتقديم خدمة تعليمية خاضعة لنسبة الصفر."
                  },
                  {
                    "line": 5,
                    "text": "المقصود بالسلع والخدمات المرتبطة بالخدمات التعليمية                          .4.1"
                  },
                  {
                    "line": 6,
                    "text": "يمكن للمؤسسة التعليمية المؤهلة توريد سلع وخدمات متنوعة للطالب .وتكون هذه السلع أو الخدمات \"متعلقة مباشرةً بتقديم"
                  },
                  {
                    "line": 7,
                    "text": "الخدمات التعليمية\" إذا كانت جزءا ً ال يتجزأ من الخدمات التعليمية المؤهلة وضرورية لتقديم التعليم .على سبيل المثال ،قد"
                  },
                  {
                    "line": 8,
                    "text": "تقوم مؤسسة تعليمية مؤهلة بتوريد مواد مخبرية ليتم استخدامها من قبل الطالب المدرجين في دورة علمية قد تكون مؤهلة"
                  },
                  {
                    "line": 9,
                    "text": "لتطبيق نسبة الصفر .ال تُمثل المواد المخبرية غاية في حد ذاتها ،ولكنها عرضية بالنسبة لتوريد الخدمات التعليمية المؤهلة."
                  },
                  {
                    "line": 10,
                    "text": "وبنا ًء على ذلك ،يكون توريد هذه المواد مؤهالً لتطبيق نسبة الصفر ،باستثناء معاطف المختبرات وأي زي رسمي /مالبس"
                  },
                  {
                    "line": 11,
                    "text": "أخرى( 9.راجع القسم )4.3"
                  },
                  {
                    "line": 12,
                    "text": "وقد تقوم مؤسسة تعليمية مؤهلة بتوريد سلع وخدمات متنوعة لقاء سعر واحد (على سبيل المثال الرسوم الدراسية الشاملة)،"
                  },
                  {
                    "line": 13,
                    "text": "حيث تكون فقط بعض السلع والخدمات هي التي تتعلق بخدمة تعليمية مؤهلة .وعلى المؤسسة التعليمية المؤهلة النظر فيما"
                  },
                  {
                    "line": 14,
                    "text": "إذا كانت تقوم بتوريد واحد مركب أو توريدات متعددة .لمزيد من المعلومات عن التوريد الواحد المركب والتوريدات"
                  },
                  {
                    "line": 15,
                    "text": "المتعددة ،يُرجى الرجوع إلى دليل ضريبة القيمة المضافة  -الخاضعون للضريبة (.)VATGTP1"
                  },
                  {
                    "line": 16,
                    "text": "خضوع السلع والخدمات المتعلقة بالخدمات التعليمية لنسبة الصفر                             .4.2"
                  },
                  {
                    "line": 17,
                    "text": "وفقا ً للمادة ( )40من الالئحة التنفيذية لضريبة القيمة المضافة ،يُعد ما يأتي أمثلة على التوريدات المؤهلة للخضوع لنسبة"
                  },
                  {
                    "line": 18,
                    "text": "الصفر:"
                  },
                  {
                    "line": 19,
                    "text": "• مواد القراءة المطبوعة واإللكترونية التي تقدمها المؤسسات التعليمية المؤهلة والتي ترتبط بخدمات تعليمية مؤهلة."
                  },
                  {
                    "line": 20,
                    "text": "• الرحالت الميدانية التي ترتبط مباشرة ً بالمنهاج الدراسي المؤهل ،شريطة أن ال تكون ترفيهية في أغلبها."
                  },
                  {
                    "line": 21,
                    "text": "• األنشطة الالمنهجية ال ُمق ّدمة من أو عن طريق المؤسسة التعليمية المؤهلة في حال عدم فرض رسوم إضافية ،مثل تدريب"
                  },
                  {
                    "line": 22,
                    "text": "كرة القدم ال ُمقدم في إحدى المدارس دون رسوم إضافية."
                  },
                  {
                    "line": 23,
                    "text": "كما يمكن أن تخضع توريدات أخرى تتعلق بالخدمات التعليمية المؤهلة لنسبة الصفر ،ومن األمثلة على ذلك ما يأتي:"
                  },
                  {
                    "line": 24,
                    "text": "• إعادة تسجيل الطالب المنتسبين بالفعل للمؤسسة التعليمية المؤهلة."
                  },
                  {
                    "line": 25,
                    "text": "• خدمات الدعم ال ُمق ّدمة إلى أصحاب الهمم وفق منهاج دراسي ُمعترف به."
                  },
                  {
                    "line": 26,
                    "text": "8"
                  },
                  {
                    "line": 27,
                    "text": "البند ( )2من المادة ( )40من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "9الفقرة (ج) من البند ( )4من المادة ( )40من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 29,
                    "text": "9                                                                  دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30372,
    "output_tokens": 70,
    "total_tokens": 30442,
    "provider_total_tokens": 30442,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28122,
    "cache_write_input_tokens": 2249
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7075573899992378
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_gwdf7KRbkZi1TM9UQRKTeG",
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
        "inputTokens": 2249,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28122,
    "cacheReadInputTokens": 28122,
    "cacheWriteInputTokenCount": 2249,
    "cacheWriteInputTokens": 2249,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 30442
  },
  "metrics": {
    "latencyMs": 1259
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_gwdf7KRbkZi1TM9UQRKTeG",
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
          "toolUseId": "tooluse_gwdf7KRbkZi1TM9UQRKTeG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 11,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "التوريدات ال ُمستثناة من الخضوع لنسبة الصفر                       .4.3"
                  },
                  {
                    "line": 2,
                    "text": "على الرغم من أن التوريدات اآلتية قد تتعلق بتقديم خدمات تعليمية ،فإنها ال تخضع لنسبة الصفر10:"
                  },
                  {
                    "line": 3,
                    "text": "• السلع والخدمات التي تتم إتاحتها ألشخاص غير منتسبين لتلك المؤسسة التعليمية المؤهلة."
                  },
                  {
                    "line": 4,
                    "text": "• السلع غير المواد التعليمية التي يتم استهالكها أو تحويلها من قبل الطالب المتمتعين بالخدمة التعليمية المؤهلة ألغراض"
                  },
                  {
                    "line": 5,
                    "text": "التعليم."
                  },
                  {
                    "line": 6,
                    "text": "• الزي الرسمي أو أي مالبس أخرى يتوجب ارتداؤها ،سواء تم توريدها من خالل المؤسسة التعليمية المؤهلة كجزء من"
                  },
                  {
                    "line": 7,
                    "text": "الخدمات التعليمية المؤهلة أم ال."
                  },
                  {
                    "line": 8,
                    "text": "• األجهزة اإللكترونية ،سواء ت ّم التوريد من خالل المؤسسة التعليمية المؤهلة كجزء من الخدمات التعليمية المؤهلة أم ال."
                  },
                  {
                    "line": 9,
                    "text": "• األطعمة والمشروبات الموردة في المؤسسة التعليمية المؤهلة ،ويتضمن ذلك أي توريد يتم من خالل آالت البيع أو القسائم"
                  },
                  {
                    "line": 10,
                    "text": "الشرائية للطعام والشراب."
                  },
                  {
                    "line": 11,
                    "text": "• الرحالت الميدانية ،إال إذا كانت هذه الرحالت ترتبط مباشرة ً بمنهاج دراسي لخدمة تعليمية مؤهلة وليست ترفيهية في"
                  },
                  {
                    "line": 12,
                    "text": "أغلبها."
                  },
                  {
                    "line": 13,
                    "text": "• األنشطة الالمنهجية ال ُمق ّدمة من أو عن طريق المؤسسة التعليمية المؤهلة مقابل رسوم إضافية."
                  },
                  {
                    "line": 14,
                    "text": "المعاملة الضريبية ألنواع محددة من التوريدات                       .4.4"
                  },
                  {
                    "line": 15,
                    "text": "4.4.1رسوم طلب التقديم ورسوم التسجيل"
                  },
                  {
                    "line": 16,
                    "text": "يجوز للمؤسسة التعليمية المؤهلة فرض رسم لطلب التقديم أو رسوم تسجيل على الطالب المحتملين .وال تتأهل السلع"
                  },
                  {
                    "line": 17,
                    "text": "والخدمات التي تتم إتاحتها ألشخاص غير منتسبين للمؤسسة التعليمية المؤهلة للخضوع لنسبة الصفر (راجع القسم .)3.2"
                  },
                  {
                    "line": 18,
                    "text": "وفي حال ت ّم فرض هذه الرسوم فيما يتعلق بأشخاص لم يتم تسجيلهم بعد في المؤسسة ،يكون التوريد خاضعا ً بشكل عا ّم"
                  },
                  {
                    "line": 19,
                    "text": "للضريبة بنسبة .%5"
                  },
                  {
                    "line": 20,
                    "text": "وفي بعض الحاالت ،وعند قبول الطلب ،يجوز للمؤسسة التعليمية المؤهلة خصم رسوم طلب التقديم /التسجيل من الرسوم"
                  },
                  {
                    "line": 21,
                    "text": "الدراسية .يجب على المؤسسة التعليمية المؤهلة عندئذ إصدار إشعار دائن ضريبي عن الفاتورة الضريبية الخاضعة للنسبة"
                  },
                  {
                    "line": 22,
                    "text": "األساسية الخاصة برسم طلب التقديم أو التسجيل ،وإصدار فاتورة ضريبية جديدة عن الرسوم الدراسية الخاضعة لنسبة"
                  },
                  {
                    "line": 23,
                    "text": "الصفر11."
                  },
                  {
                    "line": 24,
                    "text": "وتكون رسوم التسجيل المفروضة على الطالب المنتسبين بالفعل ألحد البرامج مؤهلة للخضوع لنسبة الصفر ،شريطة أن"
                  },
                  {
                    "line": 25,
                    "text": "تكون هذه الرسوم جزءا ً ال يتجزأ من الخدمات التعليمية المؤهلة الخاضعة لنسبة الصفر وترتبط مباشرةً بها."
                  },
                  {
                    "line": 26,
                    "text": "10"
                  },
                  {
                    "line": 27,
                    "text": "البند ( )4من المادة ( )40من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "11"
                  },
                  {
                    "line": 29,
                    "text": "في حال استيفاء الشروط المنصوص عليها في البند ( )3من المادة ( ) 59من الالئحة التنفيذية لضريبة القيمة المضافة ،ال يتعين على المؤسسة التعليمية المؤهلة"
                  },
                  {
                    "line": 30,
                    "text": "إصدار فاتورة ضريبية للتوريد الخاضع لنسبة الصفر بأكمله."
                  },
                  {
                    "line": 31,
                    "text": "10                                                                               دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32583,
    "output_tokens": 70,
    "total_tokens": 32653,
    "provider_total_tokens": 32653,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30371,
    "cache_write_input_tokens": 2211
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.771767711999928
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_mkTG9013eAd5Y3LdsZiEQS",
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
        "inputTokens": 2211,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30371,
    "cacheReadInputTokens": 30371,
    "cacheWriteInputTokenCount": 2211,
    "cacheWriteInputTokens": 2211,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 32653
  },
  "metrics": {
    "latencyMs": 1439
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_mkTG9013eAd5Y3LdsZiEQS",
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
          "toolUseId": "tooluse_mkTG9013eAd5Y3LdsZiEQS",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 12,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "في حال غادر الطالب المؤسسة التعليمية قبل نهاية العام أو الفصل الدراسي ،فمن الممكن أن تقوم المؤسسة التعليمية برد"
                  },
                  {
                    "line": 2,
                    "text": "جزء من رسم التسجيل أو القيد .وفي حال تم احتساب الضريبة على الرسم وإصدار فاتورة ضريبية ،فيتعين على المؤسسة"
                  },
                  {
                    "line": 3,
                    "text": "التعليمية إصدار إشعار دائن ضريبي بالمبلغ الذي تم رده."
                  },
                  {
                    "line": 4,
                    "text": "4.4.2الفعاليات"
                  },
                  {
                    "line": 5,
                    "text": "تخضع الرسوم التي تفرضها المؤسسة التعليمية المؤهلة على فعاليات جمع التبرعات والفعاليات المماثلة للضريبة ،إذا لم"
                  },
                  {
                    "line": 6,
                    "text": "تكن الفعالية مرتبطة مباشرة ً بالدورة الدراسية وجزءا ً ال يتجزأ منها .فعلى سبيل المثال ،فإن تنظيم فعالية بيع سلع (مثل"
                  },
                  {
                    "line": 7,
                    "text": "الكعك) بهدف جمع تبرعات إلنشاء مكتبة جديدة ال يُع ّد نشاطا ً يُنفذّ أساسا ً ألغراض تقديم التعليم .وسوف يخضع بيع السلع"
                  },
                  {
                    "line": 8,
                    "text": "للضريبة إال إذا ت ّم البيع من قبل أو نيابة عن شخص غير خاضع للضريبة ،مثل أولياء أمور الطالب .ومع ذلك ،في حال ت ّم"
                  },
                  {
                    "line": 9,
                    "text": "بيع السلع من قبل خاضع للضريبة مثل متعهد توريد أطعمة ،فبشكل عا ّم سيخضع التوريد للضريبة وسيتعين على الخاضع"
                  },
                  {
                    "line": 10,
                    "text": "للضريبة احتساب الضريبة المستحقة."
                  },
                  {
                    "line": 11,
                    "text": "ويقابل ذلك حفل موسيقي تنظمه مدرسة لعرض إنجازات وتطور الطالب في الموسيقى وفنون األداء وكان ذلك جزءا ً من"
                  },
                  {
                    "line": 12,
                    "text": "المنهاج الدراسي المؤهل .في هذه الحالة ،فإن بيع تذاكر حضور عرض باليه أو أمسية موسيقية تُش ّكل جزءاً من اختبار"
                  },
                  {
                    "line": 13,
                    "text": "الطالب ضمن منهج مؤهل يكون مؤهالً للخضوع لنسبة الصفر إذا أمكن إثبات أن الحفل أو الفعالية ترتبط مباشرةً بتقديم"
                  },
                  {
                    "line": 14,
                    "text": "التعليم ،مثل أن يكون جزءا ً من اختبار طالب في مادة الموسيقى."
                  },
                  {
                    "line": 15,
                    "text": "4.4.3الرحالت الميدانية"
                  },
                  {
                    "line": 16,
                    "text": "يمكن أن تخضع الرسوم التي تفرضها مؤسسة تعليمية مؤهلة على رحلة ميدانية للضريبة بنسبة الصفر في حال استيفاء"
                  },
                  {
                    "line": 17,
                    "text": "12"
                  },
                  {
                    "line": 18,
                    "text": "جميع الشروط اآلتية:"
                  },
                  {
                    "line": 19,
                    "text": "• الرحلة الميدانية ترتبط مباشرة ً بمنهاج دراسي مؤهل."
                  },
                  {
                    "line": 20,
                    "text": "• الرحلة الميدانية بطبيعتها ليست ترفيهية في أغلبها."
                  },
                  {
                    "line": 21,
                    "text": "إذا لم تستوفِّ الرحلة الميدانية كال الشرطين ،فإن توريد الرحلة يخضع بشكل عا ّم للضريبة بنسبة .%5"
                  },
                  {
                    "line": 22,
                    "text": "فعلى سبيل المثال ،قد تقوم مدرسة بتنظيم رحلة ميدانية إلى متحف فنون ألن الطالب يدرسون عن الفنون في الصف .ويجب"
                  },
                  {
                    "line": 23,
                    "text": "على الطالب دفع رسم للذهاب في الرحلة الميدانية .وبافتراض أنه ال يتم تنظيم الرحلة ألي غرض آخر ،مثل الترفيه ،لكنها"
                  },
                  {
                    "line": 24,
                    "text": "بمثابة وسيلة لتقديم التعليم ،فإن الرسم اإلضافي المدفوع من الطالب لقاء الرحلة يؤهل أيضا ً للخضوع لنسبة الصفر."
                  },
                  {
                    "line": 25,
                    "text": "وستتم معاملة الرحلة الميدانية على أنها ترفيهية في أغلبها إذا كان الغرض الرئيسي منها هو توفير الترفيه للطالب ،مع عدم"
                  },
                  {
                    "line": 26,
                    "text": "ارتباط الرحلة ،أو ارتباطها بشكل محدود ،بمنهاجهم الدراسي .على سبيل المثال ،الرحالت إلى الحدائق المائية والمتنزهات"
                  },
                  {
                    "line": 27,
                    "text": "الترفيهية ،أو حضور الحفالت الموسيقية أو الفعاليات الرياضية التي ال ترتبط بالمنهاج الدراسي المؤهل."
                  },
                  {
                    "line": 28,
                    "text": "12"
                  },
                  {
                    "line": 29,
                    "text": "الفقرة (و) من البند ( )4من المادة ( )40من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 30,
                    "text": "11                                                                دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34941,
    "output_tokens": 70,
    "total_tokens": 35011,
    "provider_total_tokens": 35011,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32582,
    "cache_write_input_tokens": 2358
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9519190480004909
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_B4nCVSE696GAFWJYBcn0dI",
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
        "inputTokens": 2358,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32582,
    "cacheReadInputTokens": 32582,
    "cacheWriteInputTokenCount": 2358,
    "cacheWriteInputTokens": 2358,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 35011
  },
  "metrics": {
    "latencyMs": 1550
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_B4nCVSE696GAFWJYBcn0dI",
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
          "toolUseId": "tooluse_B4nCVSE696GAFWJYBcn0dI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 13,
                "total_lines": 16,
                "start_line": 1,
                "end_line": 16,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "4.4.4فعاليات التخرج"
                  },
                  {
                    "line": 2,
                    "text": "في حال كان يجب على الطالب دفع رسم عند استكمال برنامج للتخرج من مؤسسة تعليمية مؤهلة (عادةً لحفل التخرج"
                  },
                  {
                    "line": 3,
                    "text": "وشهادة التخرج) ،فإن هذا الرسم يكون مؤهالً للخضوع لنسبة الصفر إذا كان مرتبطا ً بمنهاج دراسي مؤهل .وذلك على"
                  },
                  {
                    "line": 4,
                    "text": "أساس أن الرسم يرتبط مباشرة ً بخدمة تعليمية مؤهلة."
                  },
                  {
                    "line": 5,
                    "text": "وتقديم الطعام والشراب في هذه الفعاليات لن يُغيّر من طبيعة التوريد شريطة أن يُصنّف كضيافة بسيطة .ولمزيد من"
                  },
                  {
                    "line": 6,
                    "text": "المعلومات يُرجى الرجوع إلى التوضيح العام بشأن ضريبة القيمة المضافة  -ضريبة المدخالت غير القابلة لالسترداد –"
                  },
                  {
                    "line": 7,
                    "text": "الخدمات الترفيهية (.)VATP005"
                  },
                  {
                    "line": 8,
                    "text": "4.4.5خدمات الدعم ال ُمق ّدمة لذوي االحتياجات الخاصة"
                  },
                  {
                    "line": 9,
                    "text": "يجوز للمؤسسات التعليمية المؤهلة أن تفرض رسما ً إضافيا ً لتقديم خدمات الدعم للطالب من أصحاب الهمم وذوي االحتياجات"
                  },
                  {
                    "line": 10,
                    "text": "الخاصة .وفي حال كانت خدمات الدعم المقدمة لذوي االحتياجات الخاصة ترتبط مباشرةً بتقديم المنهاج الدراسي المؤهل،"
                  },
                  {
                    "line": 11,
                    "text": "فإنها تكون مؤهلة للخضوع لنسبة الصفر."
                  },
                  {
                    "line": 12,
                    "text": "ويمكن أن تشمل هذه الخدمات الدعم األكاديمي ،وعالج صعوبات النطق ،والعالج الوظيفي ،والدعم السلوكي ،وخدمات"
                  },
                  {
                    "line": 13,
                    "text": "الدعم األخرى المعتمدة من قبل هيئة مختصة ،ومن ذلك على سبيل المثال خدمات الدعم التعليمي المقدمة ألصحاب الهمم"
                  },
                  {
                    "line": 14,
                    "text": "وفقًا لمنهج معتمد من وزارة تمكين المجتمع ،شريطة أن يكون الشخص الذي يقدّم هذه الخدمات مرخصا ً من قبل تلك الوزارة"
                  },
                  {
                    "line": 15,
                    "text": "لتقديمها."
                  },
                  {
                    "line": 16,
                    "text": "12                                                          دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36393,
    "output_tokens": 70,
    "total_tokens": 36463,
    "provider_total_tokens": 36463,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34940,
    "cache_write_input_tokens": 1452
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8465937099999792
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_0g7rXAux2XVRLPAoINzxbK",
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
        "inputTokens": 1452,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34940,
    "cacheReadInputTokens": 34940,
    "cacheWriteInputTokenCount": 1452,
    "cacheWriteInputTokens": 1452,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 36463
  },
  "metrics": {
    "latencyMs": 1424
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_0g7rXAux2XVRLPAoINzxbK",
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
          "toolUseId": "tooluse_0g7rXAux2XVRLPAoINzxbK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 14,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".5السلع والخدمات األخرى التي توردها المؤسسات التعليمية"
                  },
                  {
                    "line": 2,
                    "text": "يجوز للمؤسسات التعليمية (المؤهلة أو غير المؤهلة) تقديم مجموعة واسعة من السلع والخدمات األخرى للطالب ،ويجب"
                  },
                  {
                    "line": 3,
                    "text": "ع لى المؤسسات تحديد معاملة ضريبة القيمة المضافة الصحيحة المطبقة عليها .ونستعرض فيما يلي بعض الخدمات الشائع"
                  },
                  {
                    "line": 4,
                    "text": "تقديمها واعتبارات ضريبة القيمة المضافة الخاصة بها."
                  },
                  {
                    "line": 5,
                    "text": "السكن        .5.1"
                  },
                  {
                    "line": 6,
                    "text": "تقوم المؤسسات التعليمية عادة ً بتوفير السكن للطالب والموظفين .وفي بعض الحاالت ،قد يكون ذلك مؤهالً كتوريد لمبنى"
                  },
                  {
                    "line": 7,
                    "text": "سكني .ويُعفى توريد المبنى السكني 13من الضريبة ،لكنه قد يخضع في بعض الحاالت لنسبة الصفر .يمكن االطالع على"
                  },
                  {
                    "line": 8,
                    "text": "المزيد من المعلومات حول ما يُعتبر مؤهالً كمبنى سكني والمعاملة الضريبية ألغراض ضريبة القيمة المضافة في دليل"
                  },
                  {
                    "line": 9,
                    "text": "ضريبة القيمة المضافة بشأن القطاع العقاري (.)VATGRE1"
                  },
                  {
                    "line": 10,
                    "text": "وفي حال توفير خدمات أو مرا فق إضافية ،يجب على المؤسسة التعليمية النظر فيما إذا كانت تقوم بتوريد مبنى سكني أو"
                  },
                  {
                    "line": 11,
                    "text": "وحدة خدمية .ويشكل توريد الوحدات المزودة بخدمات إضافية توريدا ً خاضعا ً للضريبة بالنسبة األساسية البالغة .%5"
                  },
                  {
                    "line": 12,
                    "text": "5.1.1سكن الطالب"
                  },
                  {
                    "line": 13,
                    "text": "يجوز للمؤسسات التعليمية تقديم خدمات إضافية مع السكن ،عادة لقاء رسم واحد .ويتعين على المؤسسة التعليمية النظر فيما"
                  },
                  {
                    "line": 14,
                    "text": "إذا كانت تقدم توريدا ً واحدا ً مركبا ً أو توريدات متعددة."
                  },
                  {
                    "line": 15,
                    "text": "لمقر"
                  },
                  {
                    "line": 16,
                    "text": "على سبيل المثال ،في حال قامت مؤسسة تعليمية بإتاحة صالة مشتركة للسكان أو قامت بتنظيف المناطق المشتركة ل ّ"
                  },
                  {
                    "line": 17,
                    "text": "السكني ،فسيُعتبر ذلك بمثابة خدمات ترتبط ارتباطا ً وثيقا ً بتوريد واحد مركب للسكن ،وبالتالي تكون جزءا ً منه."
                  },
                  {
                    "line": 18,
                    "text": "وفي المقابل ،فإن تقديم مكونات مثل التنظيف داخل الغرف ،ومرافق غسيل المالبس وخدمات تقديم الطعام والشراب يُعتبر،"
                  },
                  {
                    "line": 19,
                    "text": "بشكل عام ،توريداً لوحدة مزودة بخدمات .ويخضع توريد الوحدة المزودة بخدمات للضريبة بالنسبة األساسية ،بصرف النظر"
                  },
                  {
                    "line": 20,
                    "text": "ع ّما إذا كان التوريد مؤهالً كتوريد واحد مركب14."
                  },
                  {
                    "line": 21,
                    "text": "5.1.2سكن الموظفين"
                  },
                  {
                    "line": 22,
                    "text": "في حال قامت مؤسسة تعليمية بتوفير مبنى سكني للموظفين لقاء رسم أو خصم من الراتب (على سبيل المثال ،عوضا ً عن"
                  },
                  {
                    "line": 23,
                    "text": "بدل المعيشة) ،فسيُعامل ذلك ،بشكل عام ،على أنه توريد ُمعفى ،ما لم يكن مؤهالً لنسبة الصفر .كما سيتعين على المؤسسة"
                  },
                  {
                    "line": 24,
                    "text": "التعليمية كذلك النظر فيما إذا كانت تقوم بتوريد وحدة مزودة بخدمات والتي تخضع للضريبة بالنسبة األساسية."
                  },
                  {
                    "line": 25,
                    "text": "13المادة ( )37من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 26,
                    "text": "14"
                  },
                  {
                    "line": 27,
                    "text": "المادة ( )4من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "13                                                            دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38493,
    "output_tokens": 70,
    "total_tokens": 38563,
    "provider_total_tokens": 38563,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36392,
    "cache_write_input_tokens": 2100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3723859060000905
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_xULnh7lOPGzl56zrTPfQ9b",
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
        "inputTokens": 2100,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36392,
    "cacheReadInputTokens": 36392,
    "cacheWriteInputTokenCount": 2100,
    "cacheWriteInputTokens": 2100,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 38563
  },
  "metrics": {
    "latencyMs": 1953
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_xULnh7lOPGzl56zrTPfQ9b",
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
          "toolUseId": "tooluse_xULnh7lOPGzl56zrTPfQ9b",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 15,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "في حال كان الموظف ملزما ً باإلقامة في سكن الموظفين بموجب عقد العمل ولكن لم يكن هناك مخصص لبدل السكن ،فال"
                  },
                  {
                    "line": 2,
                    "text": "يُع ّد هناك مقابل لتوريد .وإذا كان السكن مؤهالً كمبنى سكني وتم توفيره دون مقابل ،فلن يشكل التوريد توريداً اعتبارياً ،ولن"
                  },
                  {
                    "line": 3,
                    "text": "تُستحق عنه ضريبة مخرجات 15.إذا قامت مؤسسة تعليمية بتوفير وحدة مزودة بخدمات دون مقابل ،فسيجب عليها النظر"
                  },
                  {
                    "line": 4,
                    "text": "فيما إذا كانت تقوم بتقديم توريد اعتباري16."
                  },
                  {
                    "line": 5,
                    "text": "س تكون الضريبة المتكبدة على التكاليف المرتبطة بتوفير المسكن قابلة لالسترداد متى ما تم استيفاء الشروط المنصوص"
                  },
                  {
                    "line": 6,
                    "text": "عليها في المادة ( )53من الالئحة التنفيذية لضريبة القيمة المضافة .على سبيل المثال ،إذا كان الموظفون ملزمين باإلقامة"
                  },
                  {
                    "line": 7,
                    "text": "المقر التعليمي نظرا ً لطبيعة مهامهم ،فستُعامل التكاليف كتكاليف عامة ،وستخضع للقواعد العادية السترداد الضريبة."
                  },
                  {
                    "line": 8,
                    "text": "ّ     في"
                  },
                  {
                    "line": 9,
                    "text": "الدراسة عن بعد والخدمات اإللكترونية                     .5.2"
                  },
                  {
                    "line": 10,
                    "text": "ينبغي تحديد ما إذا كانت المؤسسة التعليمية تقوم بتوريد خدمات إلكترونية لما لذلك من أثر على مكان التوريد والتزامات"
                  },
                  {
                    "line": 11,
                    "text": "التسجيل لضريبة القيمة المضافة."
                  },
                  {
                    "line": 12,
                    "text": "وألغراض ضريبة القيمة المضافة ،تكون بعض توريدات الدراسة عن بعد مؤهلة \"كخدمات إلكترونية\" ،والتي تعني الخدمات"
                  },
                  {
                    "line": 13,
                    "text": "التي يتم تقديمها بشكل آلي عبر اإلنترنت أو شبكة إلكترونية أو سوق إلكتروني 17.وقد تُع ّد دورات التعليم المنزلي المقدمة"
                  },
                  {
                    "line": 14,
                    "text": "إلكترونيا ً مؤهلةً أيضا ً كخدمات إلكترونية ،وذلك مثل الدروس المسجلة مسبقا ً والتقييمات اآللية."
                  },
                  {
                    "line": 15,
                    "text": "بالرغم من أن وجود قدر محدود من التدخل البشري للقيام بالتوريد أو إكماله يُعتبر مقبوالً ،إال أن هذا التدخل يجب أن ال"
                  },
                  {
                    "line": 16,
                    "text": "يغير طبيعة الخدمات من حيث كونها مؤتمتة باألساس .على سبيل المثال ،إذا قامت مؤسسة تعليمية بإرسال بريد إلكتروني"
                  },
                  {
                    "line": 17,
                    "text": "ُمع ّد يدويا ً إلى الطالب وكان يحتوي على رابط للوصول إلى محاضرات مسجلة مسبقا ً وتنزيلها ،فسيُعامل ذلك على أنه خدمة"
                  },
                  {
                    "line": 18,
                    "text": "إلكترونية حيث أن التدخل البشري المتمثل في إرسال البريد اإللكتروني ليس كافيا ً لتغيير طبيعة التوريد."
                  },
                  {
                    "line": 19,
                    "text": "وفي المقابل ،إذا قامت مؤسسة تعليمية بتوفير الدراسة عن بعد بحيث يكون للطالب القدرة على التفاعل مع المعلمين أو"
                  },
                  {
                    "line": 20,
                    "text": "زمالئهم الطالب ،أو الحصول على دعم شخصي ،فلن تُعتبر هذه الخدمات خدمات إلكترونية ،نظرا ً لمستوى التدخل البشري."
                  },
                  {
                    "line": 21,
                    "text": "يؤدي مستوى التفاعل بين المعلمين والطالب دورا ً محوريا ً في تحديد ما إذا كانت الخدمات ستُعتبر \"موردة بشكل آلي\" مع"
                  },
                  {
                    "line": 22,
                    "text": "حد أدنى من التدخل البشري .ومن األمثلة على ذلك ،فإن الدورة الدراسية التي يتم تقديمها إلكترونيا ً ولكن يتم تقييمها من قبل"
                  },
                  {
                    "line": 23,
                    "text": "معلم خاص يقوم بمراجعة االختبارات وتقديم مالحظاته ،لن تُعتبر خدمة إلكترونية .وهذا يختلف عن التقييم متعدد الخيارات"
                  },
                  {
                    "line": 24,
                    "text": "عبر اإلنترنت الذي يتم تصحيحه إلكترونياً."
                  },
                  {
                    "line": 25,
                    "text": "وفي حال كان يتم توريد عناصر من الخدمة التعليمية بشكل إلكتروني( ،مثل المحاضرات المسجلة مسبقا ً والتقييمات الذاتية"
                  },
                  {
                    "line": 26,
                    "text": "عبر اإلنترنت /أسئلة االختيار من متعدد) وكان ذلك ال ينطبق على عناصر أخرى (مثل المحاضرات المباشرة والفصول"
                  },
                  {
                    "line": 27,
                    "text": "15"
                  },
                  {
                    "line": 28,
                    "text": "البند ( )2من المادة ( )12من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 29,
                    "text": "16"
                  },
                  {
                    "line": 30,
                    "text": "المادة ( )11من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 31,
                    "text": "17"
                  },
                  {
                    "line": 32,
                    "text": "البند ( )2من المادة ( )23من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 33,
                    "text": "14                                                               دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41017,
    "output_tokens": 70,
    "total_tokens": 41087,
    "provider_total_tokens": 41087,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38492,
    "cache_write_input_tokens": 2524
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.625283411000055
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_v8kfv4LTjnKwlHQbhjuziw",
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
        "inputTokens": 2524,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38492,
    "cacheReadInputTokens": 38492,
    "cacheWriteInputTokenCount": 2524,
    "cacheWriteInputTokens": 2524,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 41087
  },
  "metrics": {
    "latencyMs": 1162
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "AE-VAT-EDUCATION",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_v8kfv4LTjnKwlHQbhjuziw",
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
          "toolUseId": "tooluse_v8kfv4LTjnKwlHQbhjuziw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 16,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "النقاشية ،والتقييمات التي يتم تصحيحها من قبل المعلمين والمنتديات المباشرة) ،يجب على المؤسسة التعليمية تحديد ما إذا"
                  },
                  {
                    "line": 2,
                    "text": "كان التوريد يشكل توريدا ً واحدا ً مركبا ً أو توريدات متعددة 18وتطبيق قواعد مكان التوريد ذات الصلة بنا ًء على ذلك."
                  },
                  {
                    "line": 3,
                    "text": "في حال لم يكن التعليم عن بُعد مؤهالً ليُعد خدمة إلكترونية ،فتُطبّق قاعدة مكان التوريد الواردة في القسم  .3.2وفي هذه"
                  },
                  {
                    "line": 4,
                    "text": "طا بالخدمة هو المكان الذي أُديت فيه الخدمات ألغراض البند ( )6من"
                  },
                  {
                    "line": 5,
                    "text": "المورد األكثر ارتبا ً"
                  },
                  {
                    "line": 6,
                    "text": "ّ     الحالة ،يُعتبر موقع مقر تأسيس"
                  },
                  {
                    "line": 7,
                    "text": "المادة ( )30من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 8,
                    "text": "5.2.1مكان توريد الخدمات اإللكترونية"
                  },
                  {
                    "line": 9,
                    "text": "إذا كانت المؤسسة التعليمية توفّر الدراسة عن بعد المؤهلة كخدمات إلكترونية ،يكون مكان التوريد كما يأتي19:"
                  },
                  {
                    "line": 10,
                    "text": "داخل الدولة ،إذا تم االنتفاع بها واستخدامها فيها وذلك في حدود هذا االنتفاع واالستخدام.                   •"
                  },
                  {
                    "line": 11,
                    "text": "خارج الدولة ،إذا تم االنتفاع بها واستخدامها خارج الدولة وذلك في حدود هذا االنتفاع واالستخدام.                     •"
                  },
                  {
                    "line": 12,
                    "text": "يتعين على المؤسسة التعليمية غير المقيمة التي تقوم بتوفير الدراسة عن بعد المؤهلة كخدمة إلكترونية إلى طالب في الدولة"
                  },
                  {
                    "line": 13,
                    "text": "مراعاة التزامات التسجيل لضريبة القيمة المضافة في الدولة .وفي حال تم االنتفاع بالخدمات واستخدامها في الدولة ،فسيكون"
                  },
                  {
                    "line": 14,
                    "text": "التوريد خاضعا ً للضريبة ،وقد ينشأ عن ذلك التزام بالتسجيل لضريبة القيمة المضافة على المؤسسة التعليمية .يمكن االطالع"
                  },
                  {
                    "line": 15,
                    "text": "على المزيد من التفاصيل حول الخدمات اإللكترونية في دليل التجارة اإللكترونية (.)VATGEC1"
                  },
                  {
                    "line": 16,
                    "text": "الغرامات والمخالفات              .5.3"
                  },
                  {
                    "line": 17,
                    "text": "يمكن للمؤسسة التعليمية أن تقوم بفرض غرامات أو مخالفات ،على سبيل المثال في حاالت التأخر في سداد الرسوم الدراسية"
                  },
                  {
                    "line": 18,
                    "text": "أو إلحاق الضرر بالممتلكات .وال تُعتبر الغرامات والمخالفات المفروضة نتيجة مخالفة شروط اتفاقية أو للقيام بعمل غير"
                  },
                  {
                    "line": 19,
                    "text": "قانوني ،بشكل عام ،مقابالً للتوريد ،وبالتالي تكون خارج نطاق ضريبة القيمة المضافة."
                  },
                  {
                    "line": 20,
                    "text": "وفي المقابل ،تخضع الدفعات للضريبة بالنسبة األساسية إذا كانت تتعلق بتقديم خدمة إدارية ،حتى وإن كان يُشار إليها على"
                  },
                  {
                    "line": 21,
                    "text": "أنها غرامة .ويجب تقييم معاملة ضريبة القيمة المضافة بالرجوع إلى الوقائع المحددة .يمكن االطالع على المزيد من"
                  },
                  {
                    "line": 22,
                    "text": "المعلومات في التوضيح العام بشأن ضريبة القيمة المضافة – المعاملة الضريبية لدفعات التعويضات (.)VATP001"
                  },
                  {
                    "line": 23,
                    "text": "خدمات الرعاية الصحية                 .5.4"
                  },
                  {
                    "line": 24,
                    "text": "المقر التعليمي لمنفعة الطالب .وفي هذه الحاالت ،تعتمد"
                  },
                  {
                    "line": 25,
                    "text": "ّ     قد تقوم مؤسسات تعليمية بإتاحة عيادات أو مرافق طبية داخل"
                  },
                  {
                    "line": 26,
                    "text": "معاملة ضريبة القيمة المضافة على الوقائع المحددة .ونستعرض أدناه بعض السيناريوهات الشائعة التي تكون فيها المؤسسات"
                  },
                  {
                    "line": 27,
                    "text": "التعليمية طرفا ً في تقديم الخدمات الطبية أو من مورديها."
                  },
                  {
                    "line": 28,
                    "text": "18"
                  },
                  {
                    "line": 29,
                    "text": "المادة ( )4من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 30,
                    "text": "19"
                  },
                  {
                    "line": 31,
                    "text": "البند ( )1من المادة ( )31من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 32,
                    "text": "15                                                             دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43283,
    "output_tokens": 70,
    "total_tokens": 43353,
    "provider_total_tokens": 43353,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41016,
    "cache_write_input_tokens": 2266
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7423218399999314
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_2Afms7ECL44qQzo8jPteli",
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
        "inputTokens": 2266,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41016,
    "cacheReadInputTokens": 41016,
    "cacheWriteInputTokenCount": 2266,
    "cacheWriteInputTokens": 2266,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 43353
  },
  "metrics": {
    "latencyMs": 1313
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_2Afms7ECL44qQzo8jPteli",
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
          "toolUseId": "tooluse_2Afms7ECL44qQzo8jPteli",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 17,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.4.1المؤسسة التعليمية تقوم بتشغيل عيادة"
                  },
                  {
                    "line": 2,
                    "text": "في حال قيام مؤسسة تعليمية بتشغيل عياداتها الخاصة ،فسيجب عليها النظر فيما إذا كانت تقوم بتوريد خدمات رعاية صحية"
                  },
                  {
                    "line": 3,
                    "text": "مؤهلة لنسبة الصفر."
                  },
                  {
                    "line": 4,
                    "text": "يمكن أن يكون التوريد لخدمات الرعاية الصحية التي تكون متعارفا ً عليها بشكل عام ضمن مهنة الطب على أنها ضرورية"
                  },
                  {
                    "line": 5,
                    "text": "لعالج متلقي التوريد مؤهالً لنسبة الصفر شريطة أن20:"
                  },
                  {
                    "line": 6,
                    "text": "يتم تقديم التوريد من قبل كيان أو مؤسسة رعاية صحية مرخصة من وزارة الصحة ووقاية المجتمع أو من قبل جهة                                  •"
                  },
                  {
                    "line": 7,
                    "text": "مختصة أخرى .ويعني ذلك أنه يجب أن يكون لدى عيادة المؤسسة التعليمية الترخيص ذو الصلة."
                  },
                  {
                    "line": 8,
                    "text": "يتم تقديم التوريد من قبل طبيب أو ممرض مرخص من وزارة الصحة ووقاية المجتمع أو من قبل جهة مختصة أخرى.                                   •"
                  },
                  {
                    "line": 9,
                    "text": "يرتبط التوريد بصحة اإلنسان.                  •"
                  },
                  {
                    "line": 10,
                    "text": "ويرجى العلم بأن أي رسوم لتغطية مصروفات صيانة العيادة وتوفير الكادر الطبي وفتح السجالت الطبية للمرضى واالحتفاظ"
                  },
                  {
                    "line": 11,
                    "text": "بها ال تُعتبر مؤهلة كخدمات رعاية صحية ،وبالتالي تكون خاضعة للضريبة بنسبة  %5في حال فُرضت من قبل مؤسسة"
                  },
                  {
                    "line": 12,
                    "text": "تعليمية تكون خاضعا ً للضريبة."
                  },
                  {
                    "line": 13,
                    "text": "5.4.2مؤسسة تعليمية تقوم بتأجير المباني لمزودي خدمات الرعاية الصحية"
                  },
                  {
                    "line": 14,
                    "text": "يجوز لمؤسسة تعليمية تأجير العقارات أو إتاحتها لمزودي خدمات الرعاية الصحية المستقلين (طرف ثالث) .وفي هذه"
                  },
                  {
                    "line": 15,
                    "text": "الحالة ،تُع ّد المؤسسة التعليمية أنها تقوم بتوريد سلع خاضعة للنسبة األساسية .تنطبق الضريبة بنسبة  %5على اإليجار أو"
                  },
                  {
                    "line": 16,
                    "text": "الرسوم األخرى التي تفرضها المؤسسة التعليمية."
                  },
                  {
                    "line": 17,
                    "text": "5.4.3مؤسسة تعليمية تقوم بتعهيد خدمات الرعاية الصحية إلى أطراف مستقلة (ثالثة)"
                  },
                  {
                    "line": 18,
                    "text": "مزود خدمة مستقل (طرف ثالث) لتقديم خدمات الرعاية الصحية للطالب .وفي حال قيام"
                  },
                  {
                    "line": 19,
                    "text": "يجوز لمؤسسة تعليمية التعاقد مع ّ"
                  },
                  {
                    "line": 20,
                    "text": "مزود الخدمة المستقل (الطرف الثالث) بتوريد خدمات الرعاية الصحية للطالب مباشرة ،سيتعين على الطرف المستقل"
                  },
                  {
                    "line": 21,
                    "text": "ّ"
                  },
                  {
                    "line": 22,
                    "text": "(الطرف الثالث) تحديد معاملة ضريبة القيمة المضافة لتوريداته."
                  },
                  {
                    "line": 23,
                    "text": "مزود خدمات الرعاية الصحية المستقل (الطرف الثالث) يقوم بتوريد خدمات الرعاية الصحية إلى مؤسسة تعليمية،"
                  },
                  {
                    "line": 24,
                    "text": "إذا كان ّ"
                  },
                  {
                    "line": 25,
                    "text": "ستكون الخدمة خاضعة للضريبة بالنسبة األساسية البالغة  .%5ويكون ذلك على أساس أن خضوع خدمات الرعاية الصحية"
                  },
                  {
                    "line": 26,
                    "text": "لنسبة الصفر يقتصر على التوريدات المقدمة للمتلقيين الذي يكونون أشخاصا ً طبيعيين ،أي الطالب في هذه الحالة .وينطبق"
                  },
                  {
                    "line": 27,
                    "text": "ذلك حتى في حال قيام المؤسسة التعليمية بتوريد الحق لخدمات الرعاية الصحية الخاضعة لنسبة الصفر إلى الطالب .يرجى"
                  },
                  {
                    "line": 28,
                    "text": "االطالع على التوضيح العام بشأن ضريبة القيمة المضافة – توريدات خدمات الرعاية الصحية من أعمال إلى أعمال"
                  },
                  {
                    "line": 29,
                    "text": "( )VATP016لمزيد من التفاصيل."
                  },
                  {
                    "line": 30,
                    "text": "20"
                  },
                  {
                    "line": 31,
                    "text": "البند ( )1من المادة ( )41من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 32,
                    "text": "16                                                            دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45553,
    "output_tokens": 70,
    "total_tokens": 45623,
    "provider_total_tokens": 45623,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43282,
    "cache_write_input_tokens": 2270
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7549113409995698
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_w4yW7crxVK46GYxvU5kyWq",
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
        "inputTokens": 2270,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43282,
    "cacheReadInputTokens": 43282,
    "cacheWriteInputTokenCount": 2270,
    "cacheWriteInputTokens": 2270,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 45623
  },
  "metrics": {
    "latencyMs": 1336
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_w4yW7crxVK46GYxvU5kyWq",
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
          "toolUseId": "tooluse_w4yW7crxVK46GYxvU5kyWq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 18,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.4.4مؤسسة تعليمية تقوم بفرض رسوم على الطالب"
                  },
                  {
                    "line": 2,
                    "text": "يجوز لمؤسسة تعليمية فرض رسوم نظير الخدمات الطبية التي قد يتم تقديمها خالل الفصل الدراسي أو السنة الدراسية ،على"
                  },
                  {
                    "line": 3,
                    "text": "سبيل المثال ،رسوم طبية سنوية تُستحق الدفع من قبل جميع الطالب .وفي حال لم تكن هناك صلة مباشرة بالتقديم الفعلي"
                  },
                  {
                    "line": 4,
                    "text": "لخدمات الرعاية الصحية الضرورية لعالج أو صحة الطالب ،فإن هذه الرسوم لن تكون مؤهلة لنسبة الصفر ،ألنها ليست"
                  },
                  {
                    "line": 5,
                    "text": "مقابالً لخدمات الرعاية الصحية ،بل ستُعتبر مقابالً لخدمة إدارية."
                  },
                  {
                    "line": 6,
                    "text": "إذا قامت مؤسسة تعليمية بفرض رسوم لفتح سجل طبي (على سبيل المثال لتسجيل تاريخ التطعيم الخاص بالطالب) ،فإنها"
                  },
                  {
                    "line": 7,
                    "text": "لن تكون مؤهلة لنسبة الصفر ألن الخدمة إدارية بطبيعتها)."
                  },
                  {
                    "line": 8,
                    "text": "االحتفاظ بالمبالغ المسددة بالزيادة              .5.5"
                  },
                  {
                    "line": 9,
                    "text": "من الممكن أن يقوم الطالب بسداد مبالغ تزيد عن الرسوم المستحقة ،ويتم االحتفاظ بها من قبل المؤسسة التعليمية .وبشكل"
                  },
                  {
                    "line": 10,
                    "text": "عام ،إذا تم احتساب الضريبة على الرسوم ألنها كانت مقابل توريد خاضع للضريبة ،فال يلزم إجراء أي تعديل ما لم يتم رد"
                  },
                  {
                    "line": 11,
                    "text": "الدفعة إلى الطالب."
                  },
                  {
                    "line": 12,
                    "text": "ويجب على المؤسسة التعليمية النظر فيما إذا كانت الدفعة تعويضا ً بطبيعتها ،وبالتالي تكون خارج نطاق ضريبة القيمة"
                  },
                  {
                    "line": 13,
                    "text": "المضافة .ويعتمد ذلك على الوقائع المحددة ،ويمكن االطالع على المزيد من المعلومات في التوضيح العام بشأن ضريبة"
                  },
                  {
                    "line": 14,
                    "text": "القيمة المضافة – المعاملة الضريبية لدفعات التعويضات (.)VATP001"
                  },
                  {
                    "line": 15,
                    "text": "النقل وتأجير الحافالت المدرسية                .5.6"
                  },
                  {
                    "line": 16,
                    "text": "تختلف معاملة ضريبة القيمة المضافة لخدمات النقل عن توريد تأجير الحافالت المدرسية .وعليه ،يجب على المؤسسة"
                  },
                  {
                    "line": 17,
                    "text": "التعليمية تحديد طبيعة التوريد."
                  },
                  {
                    "line": 18,
                    "text": "5.6.1توريد خدمات النقل"
                  },
                  {
                    "line": 19,
                    "text": "يكون توريد خدمات النقل المحلي للركاب التي تتم من خالل واسطة نقل مؤهلة ،بما في ذلك الحافالت ،معفى من الضريبة21."
                  },
                  {
                    "line": 20,
                    "text": "ُ"
                  },
                  {
                    "line": 21,
                    "text": "في حال حصلت مؤسسة تعليمية على هذه الخدمات ،فإنه يُتوقع ّأال تتكبد ضريبة القيمة المضافة .كما سيكون التوريد الالحق"
                  },
                  {
                    "line": 22,
                    "text": "لهذه الخدمات للطالب ُمعفى أيضاً .على سبيل المثال ،عندما تتعاقد مدرسة مع طرف مستقل (طرف ثالث) (يقوم بتوفير"
                  },
                  {
                    "line": 23,
                    "text": "المركبة والسائق مع االحتفاظ بالسيطرة على المركبة) لنقل الطالب إلى ومن المدرسة ،فسيكون التوريد مؤهالً لإلعفاء."
                  },
                  {
                    "line": 24,
                    "text": "5.6.2توريد حافلة مدرسية"
                  },
                  {
                    "line": 25,
                    "text": "يمكن أن يكون توريد واسطة نقل مؤهلة ،بما في ذلك الحافالت المصممة أو التي تمت تهيئتها لتُستخدم في النقل العام لعدد"
                  },
                  {
                    "line": 26,
                    "text": "( )10ركاب أو أكثر ،خاضعا ً لنسبة الصفر .ومع ذلك ،ال ينطبق هذا على الحافالت التي يقتصر استخدامها على فئة معينة"
                  },
                  {
                    "line": 27,
                    "text": "21"
                  },
                  {
                    "line": 28,
                    "text": "البند ( )4من المادة ( )46من قانون ضريبة القيمة المضافة بقراءة متزامنة مع المادة ( )45من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 29,
                    "text": "17                                                                           دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47752,
    "output_tokens": 70,
    "total_tokens": 47822,
    "provider_total_tokens": 47822,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45552,
    "cache_write_input_tokens": 2199
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6357161690002613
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_ChWwDCDAenrRycjoFXg5fZ",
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
        "inputTokens": 2199,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45552,
    "cacheReadInputTokens": 45552,
    "cacheWriteInputTokenCount": 2199,
    "cacheWriteInputTokens": 2199,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 47822
  },
  "metrics": {
    "latencyMs": 1178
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_ChWwDCDAenrRycjoFXg5fZ",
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
          "toolUseId": "tooluse_ChWwDCDAenrRycjoFXg5fZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 19,
                "total_lines": 14,
                "start_line": 1,
                "end_line": 14,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "من المستخدمين ،مثل الطالب .وبالتالي ،يخضع توريد الحافلة المدرسية للضريبة بالنسبة األساسية البالغة  .%5لمزيد من"
                  },
                  {
                    "line": 2,
                    "text": "المعلومات ،يرجى الرجوع إلى التوضيح العام بشأن ضريبة القيمة المضافة – النقل العام (.)VATP007"
                  },
                  {
                    "line": 3,
                    "text": "وفي حال توفير سائق وحافلة مدرسية ،سيتعين على المؤسسة التعليمية النظر فيما إذا كانت تحصل على توريدين منفصلين"
                  },
                  {
                    "line": 4,
                    "text": "(توريد السائق والحافلة) ،أو كانت تحصل على توريد واحد لخدمات النقل ،والذي يتضمن السائق والحافلة."
                  },
                  {
                    "line": 5,
                    "text": "في حال قامت مؤسسة تعليمية بإتاحة حافلتها لمؤسسات تعليمية أخرى أو ألطراف مستقلة (أطراف ثالثة) ،فيجب عليها"
                  },
                  {
                    "line": 6,
                    "text": "النظر فيما إذا كانت تقوم بتوريد الحافلة ،وهو توريد خاضع للنسبة األساسية ،أو توريد خدمات النقل .ويجب النظر في ذلك"
                  },
                  {
                    "line": 7,
                    "text": "بالرجوع إلى الوقائع والموقف التعاقدي."
                  },
                  {
                    "line": 8,
                    "text": "السلع والخدمات األخرى       .5.7"
                  },
                  {
                    "line": 9,
                    "text": "من األمثلة األخرى على التوريدات الخاضعة للضريبة بالنسبة األساسية ما يأتي:"
                  },
                  {
                    "line": 10,
                    "text": "بيع البضائع للطالب والخريجين واألطراف المستقلة (األطراف الثالثة).       •"
                  },
                  {
                    "line": 11,
                    "text": "توريد لتعهيد الموظفين إلى مؤسسات تعليمية أخرى لقاء أجر.       •"
                  },
                  {
                    "line": 12,
                    "text": "خدمات إيجار المعدات اإللكترونية مثل أجهزة الحاسوب المحمولة.        •"
                  },
                  {
                    "line": 13,
                    "text": "استبدال بطاقات الدخول.     •"
                  },
                  {
                    "line": 14,
                    "text": "18                                                          دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49014,
    "output_tokens": 70,
    "total_tokens": 49084,
    "provider_total_tokens": 49084,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47751,
    "cache_write_input_tokens": 1262
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5279060410002785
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_arfJ7EA0npsHUzoz4HtS5w",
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
        "inputTokens": 1262,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47751,
    "cacheReadInputTokens": 47751,
    "cacheWriteInputTokenCount": 1262,
    "cacheWriteInputTokens": 1262,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 49084
  },
  "metrics": {
    "latencyMs": 1037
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_arfJ7EA0npsHUzoz4HtS5w",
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
          "toolUseId": "tooluse_arfJ7EA0npsHUzoz4HtS5w",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 20,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".6الدخل من المنح وترتيبات التمويل األخرى"
                  },
                  {
                    "line": 2,
                    "text": "تتلقى المؤسسات التعليمية عادة ً منحا ً تمويلية وهبات لدعم أنشطتها .يتناول هذا القسم اعتبارات ضريبة القيمة المضافة فيما"
                  },
                  {
                    "line": 3,
                    "text": "يتعلق بهذا النوع من الدخل وكذلك ترتيبات التمويل األخرى الشائعة في قطاع التعليم."
                  },
                  {
                    "line": 4,
                    "text": "المقابل من طرف مستقل (طرف ثالث)                    .6.1"
                  },
                  {
                    "line": 5,
                    "text": "قد يتم سداد رسوم الخدمات التعليمية إما من قبل الطالب أو طرف مستقل (طرف ثالث) ،على سبيل المثال أحد الوالدين أو"
                  },
                  {
                    "line": 6,
                    "text": "الوصي ،أو صاحب العمل أو حكومة محلية أو أجنبية .وال يغيّر المقابل المدفوع من طرف مستقل (طرف ثالث) من طبيعة"
                  },
                  {
                    "line": 7,
                    "text": "التوريد الذي تم تقديمه للطالب."
                  },
                  {
                    "line": 8,
                    "text": "وقد توافق األطراف المستقلة (األطراف الثالثة) أيضا ً على تمويل عدد من المقاعد الدراسية في المؤسسة التعليمية .في حال"
                  },
                  {
                    "line": 9,
                    "text": "كان التمويل على سبيل الهبة وال يتلقى الطرف المستقل (الطرف الثالث) أي شيء نظيره ،فسيُعامل كمقابل من طرف مستقل"
                  },
                  {
                    "line": 10,
                    "text": "(طرف ثالث) لتوريد الخدمات التعليمية للطالب .ومن ثم قد تكون الخدمات التعليمية خاضعة لنسبة الصفر في حال تم استيفاء"
                  },
                  {
                    "line": 11,
                    "text": "الشروط ذات الصلة."
                  },
                  {
                    "line": 12,
                    "text": "المنح الدراسية          .6.2"
                  },
                  {
                    "line": 13,
                    "text": "قد تقوم مؤسسة تعليمية بتقديم منحة دراسية كاملة أو جزئية تقوم بتمويلها .وتقوم فعليا ً المؤسسة التعليمية بتقديم خصم للطالب"
                  },
                  {
                    "line": 14,
                    "text": "على رسومه الدراسية ،وتكون الضريبة ،حسب االقتضاء ،مستحقة على السعر ال ُمخفّض."
                  },
                  {
                    "line": 15,
                    "text": "في حال قامت مؤسسة تعليمية باحتساب الضريبة على الرسوم وتم تخفيضها الحقاً ،يجب عليها إصدار إشعار دائن ضريبي"
                  },
                  {
                    "line": 16,
                    "text": "للطالب .على سبيل المثال ،يقوم طالب بدفع رسوم سنوية لدورة دراسية تخضع للضريبة بالنسبة األساسية .وبعد نتائج الفصل"
                  },
                  {
                    "line": 17,
                    "text": "األول ،تقوم المؤسسة التعليمية بتقديم منحة جزئية للطالب لبقية السنة الدراسية .يجب إصدار إشعار دائن ضريبي بقيمة"
                  },
                  {
                    "line": 18,
                    "text": "المنحة الدراسية."
                  },
                  {
                    "line": 19,
                    "text": "قد تقوم مؤسسة تعليمية بتقديم أجهزة أو معدات أو مواد تعليمية لدعم الطالب المحتاجين .وفي حال تقديم هذه العناصر"
                  },
                  {
                    "line": 20,
                    "text": "للطالب دون مقابل ،يجب على المؤسسة التعليمية النظر فيما إذا كانت تقوم بتوريد اعتباري 22.وفي حال القيام بتوريد"
                  },
                  {
                    "line": 21,
                    "text": "اعتباري ،يتعين على المؤسسة التعليمية احتساب ضريبة المخرجات."
                  },
                  {
                    "line": 22,
                    "text": "في حال قامت المؤسسة التعليمية بمنح منحة دراسية كاملة على أساس جدارة الطالب وتفوقه األكاديمي ،فستُعامل الضريبة"
                  },
                  {
                    "line": 23,
                    "text": "المتكبدة على التكاليف ذات الصلة كتكاليف عامة."
                  },
                  {
                    "line": 24,
                    "text": "وإذا قام طرف مستقل (طرف ثالث) بدفع قيمة المنح الدراسية المقدمة للطالب ،فسيُعتبر ذلك مقابالً مدفوع من طرف مستقل"
                  },
                  {
                    "line": 25,
                    "text": "(طرف ثالث) وفقا ً للقسم  . 6.1وفي حال حصل الطالب على منحة دراسية ممولة من قبل طرف مستقل (طرف ثالث) في"
                  },
                  {
                    "line": 26,
                    "text": "22"
                  },
                  {
                    "line": 27,
                    "text": "المادة ( )11والمادة ( )12من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "19                                                              دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51164,
    "output_tokens": 70,
    "total_tokens": 51234,
    "provider_total_tokens": 51234,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49013,
    "cache_write_input_tokens": 2150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6076960620002865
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_lWfIe5QczLI9J3CpKZemXZ",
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
        "inputTokens": 2150,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49013,
    "cacheReadInputTokens": 49013,
    "cacheWriteInputTokenCount": 2150,
    "cacheWriteInputTokens": 2150,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 51234
  },
  "metrics": {
    "latencyMs": 1170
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_lWfIe5QczLI9J3CpKZemXZ",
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
          "toolUseId": "tooluse_lWfIe5QczLI9J3CpKZemXZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 21,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "منتصف السنة الدراسية ،فلن يتعين إجراء أي تعديل على الضريبة التي تم احتسابها مسبقاً ،أي ال يلزم إصدار إشعار دائن"
                  },
                  {
                    "line": 2,
                    "text": "ضريبي ،وذلك على أساس أن التوريد يظل مقدما ً للطالب."
                  },
                  {
                    "line": 3,
                    "text": "المنح     .6.3"
                  },
                  {
                    "line": 4,
                    "text": "إن مصطلحي \"منحة\" أو \"تبرع\" ال يُعتد بهما لتحديد معاملة ضريبة القيمة المضافة .فما يهم هو ما إذا كان الدافع يتلقى فائدة"
                  },
                  {
                    "line": 5,
                    "text": "لها صلة مباشرة بالدفع .ويشير المصطلحان عادةً إلى مبلغ من المال يُمنح طوعا ً دون الحصول في المقابل على سلع أو"
                  },
                  {
                    "line": 6,
                    "text": "خدمات محددة .وفي حال لم يتم الدفع لقاء توريد يتلقاه المانح (أو شخص متصل به) ،فسيكون التوريد خارج نطاق الضريبة."
                  },
                  {
                    "line": 7,
                    "text": "وحتى يعتبر المبلغ المدفوع خارج نطاق الضريبة ،يجب أن يكون على سبيل الهبة وأال يحصل المانح/المتبرع على أي شيء"
                  },
                  {
                    "line": 8,
                    "text": "في المقابل سوى مجرد عرفان بالجميل أو تذكار بسيط كرمز لالمتنان."
                  },
                  {
                    "line": 9,
                    "text": "لتحديد معاملة ضريبة القيمة المضافة ،يجب على المؤسسة التعليمية مراعاة ما يأتي:"
                  },
                  {
                    "line": 10,
                    "text": "في حال عدم تحقق منفعة للمانح (أو شخص متصل به) ،فستكون الدفعة خارج نطاق ضريبة القيمة المضافة.              •"
                  },
                  {
                    "line": 11,
                    "text": "في حال تحقق منفعة ما للمانح (أو شخص متصل به) ،لكنها ليست منفعة قابلة للتحديد أو مباشرة أو ذات قيمة ،فستكون          •"
                  },
                  {
                    "line": 12,
                    "text": "الدفعة خارج نطاق ضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "في حال تحققت منفعة قابلة للتحديد أو مباشرة أو ذات قيمة للمانح (أو شخص متصل به) ،فستُعتبر الدفعة مقابالً لتوريد      •"
                  },
                  {
                    "line": 14,
                    "text": "وستخضع للضريبة .على سبيل المثال ،تُعتبر الدفعة المسددة نظير الحصول على ملكية فكرية من أبحاث ،أو حقوق"
                  },
                  {
                    "line": 15,
                    "text": "االستغالل التجاري لتلك األبحاث ،مقابالً لتوريد .عالوة على ذلك ،إذا كان ما يتم تقديمه كرمز لالمتنان أو العرفان"
                  },
                  {
                    "line": 16,
                    "text": "بالجميل ذا قيمة كبيرة ،فستُعتبر الدفعة مقابالً لتوريد خاضع للضريبة تقدمه المؤسسة التعليمية."
                  },
                  {
                    "line": 17,
                    "text": "تحديد ما إذا كانت هناك منفعة قابلة للتحديد أو مباشرة أو ذات قيمة للمانح (أو شخص متصل به) على أساس كل حالة           •"
                  },
                  {
                    "line": 18,
                    "text": "على حدة .على سبيل المثال ،إذا تلقّت مؤسسة تعليمية هبة مشروطة بتسمية أحد مباني مقرها التعليمي باالسم المطلوب"
                  },
                  {
                    "line": 19,
                    "text": "من قبل المانح ،فسيشكل ذلك توريدا ً لخدمات ترويجية أو إعالنية ،ويكون هذا التوريد خاضعا ً للضريبة."
                  },
                  {
                    "line": 20,
                    "text": "قد يفرض المانحون شروطا ً معينة للدفع .على سبيل المثال ،اشتراط إنفاق التمويل على مشروع محدد (شريطة أال يحصل"
                  },
                  {
                    "line": 21,
                    "text": "المانح على منفعة قابلة للتحديد أو مباشرة أو ذات قيمة نظير ذلك) أو اشتراط تقديم ميزانية أو إثبات كيفية إنفاق األموال."
                  },
                  {
                    "line": 22,
                    "text": "وال يُعتبر استيفاء هذه الشروط بحد ذاته بمثابة تقديم منفعة قابلة للتحديد أو مباشرة أو ذات قيمة للمانح ،وبالتالي قد تظل"
                  },
                  {
                    "line": 23,
                    "text": "المنحة المستلمة خارج نطاق ضريبة القيمة المضافة."
                  },
                  {
                    "line": 24,
                    "text": "خدمات البحث        .6.4"
                  },
                  {
                    "line": 25,
                    "text": "تتلقى المؤسسات التعليمية عادة ً منحا ً إلجراء األبحاث .وتعتمد المعاملة الضريبية لضريبة القيمة المضافة على الشروط"
                  },
                  {
                    "line": 26,
                    "text": "المرتبطة بالتمويل .وفي الحاالت التي يتم فيها إجراء بحث محدد ألغراض تجارية ،تُعتبر المؤسسة التعليمية أنها تقوم بتوريد"
                  },
                  {
                    "line": 27,
                    "text": "لخدمات بمقابل."
                  },
                  {
                    "line": 28,
                    "text": "20                                                             دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53501,
    "output_tokens": 70,
    "total_tokens": 53571,
    "provider_total_tokens": 53571,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51163,
    "cache_write_input_tokens": 2337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.753926823999791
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_MY2hrgOclprukxT7eY3i18",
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
        "inputTokens": 2337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51163,
    "cacheReadInputTokens": 51163,
    "cacheWriteInputTokenCount": 2337,
    "cacheWriteInputTokens": 2337,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 53571
  },
  "metrics": {
    "latencyMs": 1316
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_MY2hrgOclprukxT7eY3i18",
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
          "toolUseId": "tooluse_MY2hrgOclprukxT7eY3i18",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 22,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وينطبق األمر ذاته في حال تلقّى المانح منفعة قابلة للتحديد أو مباشرة أو ذات قيمة مقابل التمويل .ومن أمثلة المنافع التي قد"
                  },
                  {
                    "line": 2,
                    "text": "يحصل عليها المانح الحقوق المشتركة في الملكية الفكرية أو القدرة على استغالل نتيجة البحث لألغراض التجارية ،مثل"
                  },
                  {
                    "line": 3,
                    "text": "الحق في تسويق أو استخدام منتج تم تطويره حديثا ً .ويخضع هذا التوريد للضريبة بالنسبة األساسية إذا كان مكان التوريد"
                  },
                  {
                    "line": 4,
                    "text": "في الدولة."
                  },
                  {
                    "line": 5,
                    "text": "قد تقوم المؤسسات التعليمية أيضا ً بإتاحة مرافقها ألشخاص آخرين إلجراء البحوث .وقد يشمل ذلك ،على سبيل المثال ،إتاحة"
                  },
                  {
                    "line": 6,
                    "text": "الوصول إلى المختبرات لطالب الدراسات العليا في جامعة خاصة .ويُع ّد إتاحة هذه المرافق توريدا ً لخدمات يخضع لضريبة"
                  },
                  {
                    "line": 7,
                    "text": "القيمة المضافة بالنسبة األساسية."
                  },
                  {
                    "line": 8,
                    "text": "21                                                              دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54480,
    "output_tokens": 70,
    "total_tokens": 54550,
    "provider_total_tokens": 54550,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53500,
    "cache_write_input_tokens": 979
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5018688860000111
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_5kuMk5qDFyYncNnv88MhSJ",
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
        "inputTokens": 979,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53500,
    "cacheReadInputTokens": 53500,
    "cacheWriteInputTokenCount": 979,
    "cacheWriteInputTokens": 979,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 54550
  },
  "metrics": {
    "latencyMs": 1061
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_5kuMk5qDFyYncNnv88MhSJ",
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
          "toolUseId": "tooluse_5kuMk5qDFyYncNnv88MhSJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 23,
                "total_lines": 34,
                "start_line": 1,
                "end_line": 34,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".7استرداد ضريبة المدخالت"
                  },
                  {
                    "line": 2,
                    "text": "مبادئ عامة           .7.1"
                  },
                  {
                    "line": 3,
                    "text": "يحق للمؤسسة التعليمية استرداد ضريبة المدخالت المتكبدة على شراء السلع والخدمات في حال كانت هذه السلع والخدمات"
                  },
                  {
                    "line": 4,
                    "text": "قد استخدمت أو يُقصد باستخدامها ا لقيام بتوريدات خاضعة للضريبة ،أو توريدات يتم القيام بها خارج الدولة متى كانت"
                  },
                  {
                    "line": 5,
                    "text": "خاضعة للضريبة لو تم القيام بها داخل الدولة23."
                  },
                  {
                    "line": 6,
                    "text": "تكون ضريبة المدخالت المتعلقة مباشرة بتوريد ُمعفى أو بنشاط لغير أغراض األعمال غير قابلة لالسترداد 24.عالوةً على"
                  },
                  {
                    "line": 7,
                    "text": "ذلك ،ال يجوز استرداد ضريبة القيمة المضافة على بعض التكاليف ،مثل المصروفات الترفيهية25."
                  },
                  {
                    "line": 8,
                    "text": "في حال قيام مؤسسة تعليمية بتوريدات خاضعة للضريبة وأخرى ُمعفاة و/أو لغير أغراض األعمال ،يجب حساب استرداد"
                  },
                  {
                    "line": 9,
                    "text": "الضريبة باستخدام آلية تجزئة ضريبة المدخالت .يمكن االطالع على المزيد من المعلومات حول تجزئة ضريبة المدخالت"
                  },
                  {
                    "line": 10,
                    "text": "في دليل ضريبة القيمة المضافة بشأن تجزئة ضريبة المدخالت (.)VATGIT1"
                  },
                  {
                    "line": 11,
                    "text": "في حال حصلت مؤسسة تعليمية على دخل من غير األعمال ،مثل المنح التمويلية ،فإن ضريبة القيمة المضافة المتكبدة على"
                  },
                  {
                    "line": 12,
                    "text": "التكاليف المرتبطة بهذا الدخل تكون غير قابلة لالسترداد .على سبيل المثال ،تتكبد مؤسسة تعليمية تكاليف قانونية على وقف."
                  },
                  {
                    "line": 13,
                    "text": "بافتراض أن الوقف هو تبرع ممنوح طوعا ً يقع خارج نطاق ضريبة القيمة المضافة ،تكون الضريبة المتكبدة على التكاليف"
                  },
                  {
                    "line": 14,
                    "text": "القانونية المتعلقة بهذا الوقف غير قابلة لالسترداد."
                  },
                  {
                    "line": 15,
                    "text": "وألغراض ا لشمولية ،فإن استرداد ضريبة المدخالت للسلع والخدمات التي يتم الحصول عليها باستخدام المنح يتبع القواعد"
                  },
                  {
                    "line": 16,
                    "text": "العادية .وبالتالي ،إذا تم استخدام المنح لشراء معدات مختبرات الستخدام الطالب ،ستكون الضريبة قابلة لالسترداد في حال"
                  },
                  {
                    "line": 17,
                    "text": "قيام المؤسسة التعليمية بتوريد خاضع للضريبة يتمثل في التعليم."
                  },
                  {
                    "line": 18,
                    "text": "عند قيام مؤسسة تعليمية باالستحواذ على أصل رأسمالي أو استيراده ،فيجب عليها النظر في التزاماتها بموجب نظام األصول"
                  },
                  {
                    "line": 19,
                    "text": "الرأسمالية .وألغراض نظام األصول الرأسمالية يقصد باألصل الرأسمالي ،أحد أصول األعمال الذي تبلغ تكلفته"
                  },
                  {
                    "line": 20,
                    "text": "( ) 5,000,000خمسة ماليين درهم أو أكثر غير شامل الضريبة ،ويتم سداد الضريبة عنه وله عمر افتراضي يساوي أو"
                  },
                  {
                    "line": 21,
                    "text": "يزيد عن  10سنوات بالنسبة للمباني أو أي جزء منها و 5سنوات بالنسبة لكافة األصول الرأسمالية ما عدا المباني أو أي"
                  },
                  {
                    "line": 22,
                    "text": "جزء منها 26.ويجب مراقبة استخدام األصول الرأسمالية وإجراء التعديالت على ضريبة المدخالت التي تم تحملها عليها"
                  },
                  {
                    "line": 23,
                    "text": "على مدى الفترة ذات الصلة وحسب الحاجة27."
                  },
                  {
                    "line": 24,
                    "text": "23"
                  },
                  {
                    "line": 25,
                    "text": "المادة ( )54من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 26,
                    "text": "24"
                  },
                  {
                    "line": 27,
                    "text": "الفقرة (ب) من البند ( )6من المادة ( )55من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "25"
                  },
                  {
                    "line": 29,
                    "text": "المادة ( )53من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 30,
                    "text": "26"
                  },
                  {
                    "line": 31,
                    "text": "البند ( )1من المادة ( )57من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 32,
                    "text": "27"
                  },
                  {
                    "line": 33,
                    "text": "المادة ( )58من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 34,
                    "text": "22                                                                دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56741,
    "output_tokens": 70,
    "total_tokens": 56811,
    "provider_total_tokens": 56811,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54479,
    "cache_write_input_tokens": 2261
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7382670760007386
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_xet3RrAxstshkIYTfJEzIz",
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
        "inputTokens": 2261,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54479,
    "cacheReadInputTokens": 54479,
    "cacheWriteInputTokenCount": 2261,
    "cacheWriteInputTokens": 2261,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 56811
  },
  "metrics": {
    "latencyMs": 1246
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_xet3RrAxstshkIYTfJEzIz",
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
          "toolUseId": "tooluse_xet3RrAxstshkIYTfJEzIz",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 24,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الفعاليات        .7.2"
                  },
                  {
                    "line": 2,
                    "text": "قد تنظم المؤسسات التعليمية فعاليات دون رسوم ،والتي يكون غرضها تعزيز تقديم خدمات التعليم .سيعتمد استرداد ضريبة"
                  },
                  {
                    "line": 3,
                    "text": "المدخالت على التكاليف المتعلقة بهذه الفعاليات على طبيعة الفعالية."
                  },
                  {
                    "line": 4,
                    "text": "إذا كانت الفعالية تعليمية بطبيعتها ،على سبيل المثال االحتفال باليوم الوطني ،أو فعالية يوم ثقافي ،أو معرض الطالب،"
                  },
                  {
                    "line": 5,
                    "text": "ستُعتبر التكاليف المتكبدة لتنظيم الفعالية مثل تكاليف الديكور أو الطعام بمثابة نفقات أعمال .في حال إقامة فعالية بغرض"
                  },
                  {
                    "line": 6,
                    "text": "تشجيع استقطاب الطالب واالحتفاظ بهم والترويج للمؤسسة ،فسيتم اعتبار التكاليف نفقات أعمال."
                  },
                  {
                    "line": 7,
                    "text": "ستكون الضريبة المتكبدة على التكاليف قابلة لالسترداد في حال كانت متعلقة مباشرة ً بتوريد خاضع للضريبة الحق ،مع"
                  },
                  {
                    "line": 8,
                    "text": "مراعاة القواعد والشروط العادية."
                  },
                  {
                    "line": 9,
                    "text": "وفي الفعاليات التي يتم فيها تقديم األطعمة والمشروبات مجاناً ،يجب على المؤسسة التعليمية النظر في طبيعة الفعالية"
                  },
                  {
                    "line": 10,
                    "text": "والغرض منها لتقييم ما إذا كانت الضريبة المتكبدة على هذه التكاليف قابلة لالسترداد .وفي حال كان الترفيه أو الضيافة"
                  },
                  {
                    "line": 11,
                    "text": "المقدمة في الفعالية تشكل غاية بحد ذاتها (مثل فعالية إفطار في رمضان أو عشاء) ،فسيُعتبر ذلك تقديما ً لخدمات ترفيهية."
                  },
                  {
                    "line": 12,
                    "text": "والضريبة المتكبدة على تقديم الخدمات الترفيهية غير قابلة لالسترداد 28.لمزيد من التفاصيل ،راجع التوضيح العام بشأن"
                  },
                  {
                    "line": 13,
                    "text": "ضريبة القيمة المضافة – ضريبة المدخالت غير القابلة لالسترداد – الخدمات الترفيهية (.)VATP005"
                  },
                  {
                    "line": 14,
                    "text": "استئجار الحافالت             .7.3"
                  },
                  {
                    "line": 15,
                    "text": "إذا قامت مؤسسة تعليمية بشراء أو استئجار حافلة مدرسية ،فإنه يُتوقع تكبد الضريبة بالنسبة األساسية البالغة  %5في حال"
                  },
                  {
                    "line": 16,
                    "text": "كان البائع خاضعا ً للضريبة نظرا ً ألن الحافلة ،بشكل عام ،ال تُعتبر واسطة نقل مؤهلة ألغراض الخضوع لنسبة الصفر"
                  },
                  {
                    "line": 17,
                    "text": "لكونها ال يُقصد استخدامها في تقديم خدمات النقل العام .حيث تؤهل للخضوع لنسبة الصفر فقط الحافالت أو القطارات"
                  },
                  {
                    "line": 18,
                    "text": "المصممة أو المهيأة لتُستخدم في النقل الجماعي لألفراد ،وغير المخصصة لفئة محددة من المستخدمين29."
                  },
                  {
                    "line": 19,
                    "text": "يخضع استرداد الضريبة على التكاليف للقواعد العادية .على سبيل المثال ،إذا ت ّم استخدام الحافلة المدرسية من قبل المؤسسة"
                  },
                  {
                    "line": 20,
                    "text": "التعليمية للقيام بتوريد ُمعفى الحق لخدمات النقل المحلي للركاب ،ستكون الضريبة المتكبدة على شراء الحافلة (وتكاليف"
                  },
                  {
                    "line": 21,
                    "text": "التشغيل والصيانة المستمرة) غير قابلة لالسترداد."
                  },
                  {
                    "line": 22,
                    "text": "سكن الموظفين             .7.4"
                  },
                  {
                    "line": 23,
                    "text": "يكون توريد المباني السكنية بشكل عام ُمعفى ،باستثناء في حال كانت الوحدة مزودة بخدمات."
                  },
                  {
                    "line": 24,
                    "text": "في حال توفير مسكن للموظفين دون مقابل ،فسيتعين على المؤسسة التعليمية النظر فيما إذا كانت الضريبة المتكبدة على"
                  },
                  {
                    "line": 25,
                    "text": "التكاليف قابلة لالسترداد."
                  },
                  {
                    "line": 26,
                    "text": "28الفقرة (أ) من البند ( )1من المادة ( )53من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 27,
                    "text": "29التوضيح العام بشأن ضريبة القيمة المضافة – النقل العام (.)VATP007"
                  },
                  {
                    "line": 28,
                    "text": "23                                                                دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58957,
    "output_tokens": 70,
    "total_tokens": 59027,
    "provider_total_tokens": 59027,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56740,
    "cache_write_input_tokens": 2216
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.729571482999745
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
              "document_id": "AE-VAT-EDUCATION",
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_0wf0EHXCBgr2D5ZsvopvUG",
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
        "inputTokens": 2216,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56740,
    "cacheReadInputTokens": 56740,
    "cacheWriteInputTokenCount": 2216,
    "cacheWriteInputTokens": 2216,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 59027
  },
  "metrics": {
    "latencyMs": 1235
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
            "document_id": "AE-VAT-EDUCATION",
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_0wf0EHXCBgr2D5ZsvopvUG",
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
          "toolUseId": "tooluse_0wf0EHXCBgr2D5ZsvopvUG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EDUCATION",
                  "title": "قطاع التعليم VATGED1، يونيو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:26.334230+00:00",
                  "sha256": "2ff17501ddd92849ba48f4088c3f60357d64e3577183981f00b73c73fe148d0e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 26,
                  "page_line_counts": [
                    4,
                    38,
                    14,
                    25,
                    10,
                    29,
                    40,
                    31,
                    23,
                    29,
                    31,
                    30,
                    16,
                    28,
                    33,
                    32,
                    32,
                    29,
                    14,
                    28,
                    28,
                    8,
                    34,
                    28,
                    10,
                    4
                  ]
                },
                "page": 25,
                "total_lines": 10,
                "start_line": 1,
                "end_line": 10,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تكون الضريبة المتكبدة من قبل المؤسسة التعليمية قابلة لالسترداد فقط في الحاالت اآلتية30:"
                  },
                  {
                    "line": 2,
                    "text": "تم تزويد المساكن بموجب التزام قانوني وفقا ً لقوانين العمل المطبقة في الدولة أو في منطقة محددة.                         •"
                  },
                  {
                    "line": 3,
                    "text": "يمكن للمؤسسة التعليمية إثبات ما يأتي:                   •"
                  },
                  {
                    "line": 4,
                    "text": "oهناك التزام تعاقدي أو سياسة موثقة بتزويد الموظفين بالمسكن."
                  },
                  {
                    "line": 5,
                    "text": "oيمكن إثبات أن حصول ذلك يُعتبر ممارسة اعتيادية في األعمال في سياق توظيف الموظفين."
                  },
                  {
                    "line": 6,
                    "text": "oتعد مساكن الموظفين ضرورية لقيامهم بعملهم."
                  },
                  {
                    "line": 7,
                    "text": "إذا كان تقديم السلع أو الخدمات يعد توريدا ً اعتبارياً.                  •"
                  },
                  {
                    "line": 8,
                    "text": "30"
                  },
                  {
                    "line": 9,
                    "text": "الفقرة (ج) من البند ( )1من المادة ( )53من الالئحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 10,
                    "text": "24                                                         دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 27,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59919,
    "output_tokens": 8101,
    "total_tokens": 68020,
    "provider_total_tokens": 68020,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58956,
    "cache_write_input_tokens": 962
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 80.95718628000031
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن جمعت جميع المعلومات الضرورية. سأبني الملفين:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "edu-vat-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# إرشاد مراجعة المعاملة الضريبية لتوريدات المؤسسة التعليمية – الإمارات العربية المتحدة\n\n> **المصدر:** دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1 – يونيو 2026  \n> **تحذير:** هذا الإرشاد يصنّف الفروع الموصوفة أدناه وليس أي مؤسسة فعلية. التصنيف مستند حصراً إلى الدليل الصادر عن الهيئة الاتحادية للضرائب. [AE-VAT-EDUCATION#p6:L15-L27]\n\n---\n\n## 1. الإطار العام للنسب الضريبية\n\n| المعالجة | النسبة |\n|---|---|\n| النسبة الأساسية (القاعدة العامة) | **5%** |\n| نسبة الصفر (توريد مؤهَّل) | **0%** |\n| الإعفاء من الضريبة | لا ضريبة مخرجات + لا استرداد مدخلات |\n| خارج النطاق | لا ضريبة مخرجات + لا استرداد مدخلات مرتبطة |\n\nالقاعدة العامة: يخضع توريد السلع والخدمات بنسبة 5%، ما لم يكن مؤهلاً لنسبة الصفر أو الإعفاء. [AE-VAT-EDUCATION#p7:L14-L16]\n\n---\n\n## 2. شروط أهلية المؤسسة والمنهاج معاً (بوابة نسبة الصفر)\n\nلتطبيق نسبة الصفر على الخدمات التعليمية المُقدَّمة داخل الدولة يجب استيفاء **كلا الشرطين** بشكل متزامن: [AE-VAT-EDUCATION#p8:L14-L15]\n\n### 2.1 الشرط الأول: مؤسسة تعليمية مؤهَّلة\n\nيشترط أن تكون المؤسسة **معترفاً بها** من الجهة الحكومية الاتحادية أو المحلية المنظِّمة لقطاع التعليم في الإمارة التي تُقدَّم فيها الدورة. [AE-VAT-EDUCATION#p8:L16-L20]\n\nتشمل المؤسسات المؤهَّلة:\n- دور الحضانة ومؤسسات التعليم ما قبل الأساسي\n- مؤسسات التعليم الأساسي\n- مؤسسات التعليم العالي **بشرط إضافي** [AE-VAT-EDUCATION#p8:L21-L22]\n\n**شرط التعليم العالي الخاص (العتبة الحرجة):**\n\n> مؤسسات التعليم العالي مؤهَّلة فقط إذا كانت:\n> - مملوكةً للحكومة الاتحادية أو المحلية، **أو**\n> - تحصل على **أكثر من 50%** من تمويلها السنوي مباشرةً من الحكومة الاتحادية أو حكومة محلية. [AE-VAT-EDUCATION#p8:L22-L25]\n\n**⚠️ نقطة حرجة:** العتبة المطلوبة هي **أكثر من 50%** (لا تكفي 50% بالضبط)؛ وعند تعدد المصادر الحكومية تُجمَع التمويلات لاختبار تجاوز النسبة. [AE-VAT-EDUCATION#p8:L22-L25]\n\n**سجلات الإثبات المطلوبة:** شهادة التسجيل/الترخيص الصادرة عن الجهة المختصة، وما يُثبت التمويل الحكومي أو الملكية. [AE-VAT-EDUCATION#p8:L26-L28]\n\n### 2.2 الشرط الثاني: منهاج دراسي مؤهَّل\n\nيجب أن تُقدَّم الخدمات التعليمية **وفق منهاج دراسي معترف به** من الجهة الحكومية الاتحادية أو المحلية المنظِّمة لقطاع التعليم في الإمارة ذاتها. [AE-VAT-EDUCATION#p9:L2-L5]\n\n**أمثلة على ما لا يُعدّ منهاجاً مؤهَّلاً:** [AE-VAT-EDUCATION#p9:L6-L21]\n- دورات القيادة للمديرين التنفيذيين التي لا تُشكّل جزءاً من درجة علمية أو منهاج معتمد\n- دار الحضانة التي لا تملك منهاجاً للفئة العمرية معترفاً به (تخضع رسومها لـ5%)\n- الدبلومات والدورات التي لا تمنح درجة علمية\n- الدروس الخصوصية والتعليم المنزلي من غير مؤسسة مؤهَّلة\n- دورات تنمية المهارات من مؤسسات تدريب\n- خدمات إدارة التعليم كتوريد مستقل من طرف ثالث إلى مؤسسة مؤهَّلة\n\n---\n\n## 3. مقارنة تصنيفات توريدات محددة\n\n### 3.1 رسوم طالب محتمل (التقديم/التسجيل المبدئي) مقابل إعادة قيد طالب منتسب\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| رسوم طلب التقديم أو التسجيل المفروضة على **طالب محتمل** لم يُسجَّل بعد | **نسبة أساسية 5%** | الطالب غير منتسب للمؤسسة؛ التوريد لأشخاص غير منتسبين لا يؤهَّل لنسبة الصفر |\n| إعادة التسجيل (إعادة القيد) لطالب **منتسب بالفعل** لبرنامج مؤهَّل | **نسبة صفر 0%** | جزء لا يتجزأ من الخدمات التعليمية المؤهَّلة ومرتبط مباشرةً بها |\n\n**الأساس القانوني:** [AE-VAT-EDUCATION#p11:L14-L25]\n- رسوم الطالب المحتمل: \"في حال تم فرض هذه الرسوم فيما يتعلق بأشخاص لم يتم تسجيلهم بعد في المؤسسة، يكون التوريد خاضعاً بشكل عام للضريبة بنسبة 5%.\" [AE-VAT-EDUCATION#p11:L16-L19]\n- إعادة القيد: \"تكون رسوم التسجيل المفروضة على الطالب المنتسبين بالفعل لأحد البرامج مؤهلة للخضوع لنسبة الصفر، شريطة أن تكون هذه الرسوم جزءاً لا يتجزأ من الخدمات التعليمية المؤهلة الخاضعة لنسبة الصفر وترتبط مباشرةً بها.\" [AE-VAT-EDUCATION#p11:L24-L25]\n\n**أثر الخصم اللاحق من رسوم الطالب المحتمل:**\nإذا قُبل الطلب وخُصمت رسوم الطالب المحتمل من الرسوم الدراسية، يجب:\n1. إصدار **إشعار دائن ضريبي** عن الفاتورة الضريبية ذات النسبة الأساسية لرسوم التقديم/التسجيل\n2. إصدار **فاتورة ضريبية جديدة** عن الرسوم الدراسية الخاضعة لنسبة الصفر [AE-VAT-EDUCATION#p11:L20-L23]\n\n---\n\n### 3.2 الزي الرسمي\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| الزي الرسمي أو أي ملابس أخرى يتوجب ارتداؤها | **نسبة أساسية 5%** | مُستثنى صراحةً من نسبة الصفر بصرف النظر عن مصدر التوريد |\n\n**الأساس القانوني:** \"الزي الرسمي أو أي ملابس أخرى يتوجب ارتداؤها، سواء تم توريدها من خلال المؤسسة التعليمية المؤهلة كجزء من الخدمات التعليمية المؤهلة أم لا.\" [AE-VAT-EDUCATION#p11:L6-L7]\n\nملاحظة: معاطف المختبرات تخضع للحكم ذاته. [AE-VAT-EDUCATION#p10:L10-L11]\n\n---\n\n### 3.3 خدمة النقل المحلي المؤهَّلة مقابل توريد الحافلة\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| **خدمة النقل المحلي للركاب** عبر واسطة نقل مؤهَّلة (بما فيها الحافلات) | **معفى** | معفاة بموجب البند (4) من المادة (46) من قانون ضريبة القيمة المضافة بقراءة مع المادة (45) من اللائحة التنفيذية |\n| **توريد حافلة مدرسية** (بيع/إيجار حافلة) | **نسبة أساسية 5%** | الحافلة المدرسية مخصصة لفئة محددة (الطلاب) وليست للنقل العام؛ لا تستوفي شرط نسبة الصفر |\n\n**الأساس القانوني:**\n- خدمة النقل المعفاة: \"يكون توريد خدمات النقل المحلي للركاب التي تتم من خلال واسطة نقل مؤهلة، بما في ذلك الحافلات، معفى من الضريبة.\" [AE-VAT-EDUCATION#p18:L19-L23]\n- توريد الحافلة المدرسية: \"لا ينطبق هذا على الحافالت التي يقتصر استخدامها على فئة معينة من المستخدمين، مثل الطلاب. وبالتالي، يخضع توريد الحافلة المدرسية للضريبة بالنسبة الأساسية البالغة 5%.\" [AE-VAT-EDUCATION#p19:L1-L2]\n\n**الفارق الجوهري:** يتمحور حول من يحتفظ بالسيطرة على المركبة:\n- إذا تعاقدت المدرسة مع طرف ثالث يوفر المركبة والسائق معاً (يحتفظ بالسيطرة): توريد خدمة نقل ← **معفى** [AE-VAT-EDUCATION#p18:L21-L23]\n- إذا اقتنت المدرسة الحافلة أو استأجرتها (دون سائق أو مع انتقال السيطرة): توريد الحافلة ← **5%** [AE-VAT-EDUCATION#p24:L14-L21]\n\n**أثر على ضريبة المدخلات عند استئجار الحافلة:**\nإذا استخدمت المؤسسة الحافلة لتوريد خدمة نقل معفاة لاحقاً، **لا تُسترد** ضريبة المدخلات المتكبدة على شراء الحافلة وتكاليف تشغيلها وصيانتها. [AE-VAT-EDUCATION#p24:L14-L21]\n\n---\n\n### 3.4 تمويل مقاعد دراسية (من طرف ثالث)\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| تمويل مقاعد على **سبيل الهبة** دون أي مقابل يعود للممول | **نسبة صفر (إذا استُوفيت شروط التعليم المؤهَّل)** | يُعامل كمقابل من طرف ثالث لتوريد الخدمات التعليمية للطالب |\n\n**الأساس القانوني:** \"وقد توافق الأطراف المستقلة (الأطراف الثالثة) أيضاً على تمويل عدد من المقاعد الدراسية في المؤسسة التعليمية. في حال كان التمويل على سبيل الهبة ولا يتلقى الطرف المستقل (الطرف الثالث) أي شيء نظيره، فسيُعامل كمقابل من طرف مستقل (طرف ثالث) لتوريد الخدمات التعليمية للطالب. ومن ثم قد تكون الخدمات التعليمية خاضعة لنسبة الصفر في حال تم استيفاء الشروط ذات الصلة.\" [AE-VAT-EDUCATION#p20:L8-L11]\n\n**تنبيه:** لا يغيّر كون الدافع طرفاً ثالثاً طبيعةَ التوريد المُقدَّم للطالب. [AE-VAT-EDUCATION#p20:L5-L7]\n\n---\n\n### 3.5 منحة عامة بلا مقابل\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| منحة طوعية لا يحصل منها المانح على أي منفعة قابلة للتحديد أو مباشرة أو ذات قيمة | **خارج نطاق ضريبة القيمة المضافة** | لا مقابل للتوريد؛ دفعة تبرعية محضة |\n| المانح يحصل على مجرد عرفان بالجميل أو تذكار رمزي | **خارج النطاق** | لا يُعدّ منفعة ذات قيمة |\n| المانح يشترط تسمية مبنى باسمه | **خاضع للضريبة (5%)** | يُشكّل توريداً لخدمات ترويجية/إعلانية خاضعة للنسبة الأساسية |\n\n**الأساس القانوني:** \"حتى يعتبر المبلغ المدفوع خارج نطاق الضريبة، يجب أن يكون على سبيل الهبة وألا يحصل المانح/المتبرع على أي شيء في المقابل سوى مجرد عرفان بالجميل أو تذكار بسيط كرمز للامتنان.\" [AE-VAT-EDUCATION#p21:L7-L8]\n\n**مبدأ جوهري:** مصطلح \"منحة\" أو \"تبرع\" لا يُعتدّ به وحده لتحديد المعاملة الضريبية؛ ما يهم هو وجود أو غياب المنفعة القابلة للتحديد للمانح. [AE-VAT-EDUCATION#p21:L3-L6]\n\n**أثر اشتراط إنفاق المنحة على مشروع محدد (دون منفعة للمانح):** لا يُعتبر ذلك منفعةً قابلة للتحديد وتظل المنحة خارج النطاق. [AE-VAT-EDUCATION#p21:L20-L23]\n\n---\n\n### 3.6 بحث يمنح الممول منفعة\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| بحث محدد لأغراض تجارية يحصل منه الممول على منفعة مباشرة (مثل حقوق ملكية فكرية مشتركة أو حق استغلال تجاري) | **نسبة أساسية 5%** (إذا كان مكان التوريد في الدولة) | يُعتبر توريداً لخدمات بمقابل |\n\n**الأساس القانوني:** \"في الحالات التي يتم فيها إجراء بحث محدد لأغراض تجارية، تُعتبر المؤسسة التعليمية أنها تقوم بتوريد لخدمات بمقابل.\" [AE-VAT-EDUCATION#p21:L25-L27]\n\n\"ومن أمثلة المنافع التي قد يحصل عليها المانح الحقوق المشتركة في الملكية الفكرية أو القدرة على استغلال نتيجة البحث للأغراض التجارية، مثل الحق في تسويق أو استخدام منتج تم تطويره حديثاً. ويخضع هذا التوريد للضريبة بالنسبة الأساسية إذا كان مكان التوريد في الدولة.\" [AE-VAT-EDUCATION#p22:L1-L4]\n\n**مقارنة بالمنحة العامة:** إذا لم يحصل ممول البحث على أي منفعة قابلة للتحديد فالمبلغ خارج نطاق ضريبة القيمة المضافة، أما إذا حصل على منفعة مباشرة فيتحول إلى مقابل لتوريد خاضع. [AE-VAT-EDUCATION#p21:L24-L16] و [AE-VAT-EDUCATION#p22:L1-L4]\n\n---\n\n## 4. أثر الخصم اللاحق وضريبة المدخلات\n\n### 4.1 أثر الخصم اللاحق (المنح الجزئية)\n\nإذا احتسبت المؤسسة الضريبة على الرسوم ثم خُفِّضت لاحقاً بمنحة، يجب:\n- إصدار **إشعار دائن ضريبي** للطالب يعكس قيمة المنحة\n- لا يُغير كون المنحة ممولة من طرف ثالث في منتصف السنة من الضريبة المحتسبة مسبقاً [AE-VAT-EDUCATION#p20:L15-L18] و [AE-VAT-EDUCATION#p21:L1-L2]\n\n### 4.2 التوريدات المعفاة وأثرها على ضريبة المدخلات\n\n**القاعدة العامة:** ضريبة المدخلات المتعلقة مباشرةً بتوريد معفى **غير قابلة للاسترداد**. [AE-VAT-EDUCATION#p23:L6-L7]\n\n**المبادئ التفصيلية:** [AE-VAT-EDUCATION#p23:L3-L10]\n- إذا قامت المؤسسة بتوريدات خاضعة للضريبة **وأخرى معفاة** في الوقت ذاته → يجب حساب الاسترداد عبر **آلية تجزئة ضريبة المدخلات** (راجع VATGIT1)\n- ضريبة المدخلات المتعلقة بأنشطة خارج نطاق ضريبة القيمة المضافة (مثل دخل المنح التبرعية) → **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L11-L14]\n- ضريبة المدخلات المتعلقة بشراء حافلة مدرسية تُستخدم لتقديم خدمات نقل معفاة → **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p24:L14-L21]\n\n**الاستثناء:** إذا استُخدمت المنح لشراء معدات مختبرات لتعليم الطلاب وكان التعليم توريداً خاضعاً للضريبة، فضريبة المدخلات على المعدات **قابلة للاسترداد** وفق القواعد العادية. [AE-VAT-EDUCATION#p23:L15-L17]\n\n**نظام الأصول الرأسمالية:** عند استهداء أصل رأسمالي (تكلفة ≥ 5 ملايين درهم + عمر افتراضي ≥ 10 سنوات للمباني أو ≥ 5 سنوات لغيرها) يجب مراقبة الاستخدام وتعديل ضريبة المدخلات على مدى الفترة ذات الصلة. [AE-VAT-EDUCATION#p23:L18-L23]\n\n---\n\n## 5. ملخص تصنيفات الفروع الموصوفة\n\n| الفرع | التصنيف | الملاحظة الحرجة |\n|---|---|---|\n| رسوم طالب محتمل (قبل التسجيل) | نسبة أساسية 5% | يتحول إلى صفر عند القبول وإصدار إشعار دائن |\n| إعادة قيد طالب منتسب | نسبة صفر 0% | بشرط أن يكون البرنامج مؤهَّلاً |\n| الزي الرسمي | نسبة أساسية 5% | استثناء صريح من نسبة الصفر |\n| خدمة النقل المحلي المؤهَّلة | معفى | لا ضريبة مدخلات قابلة للاسترداد |\n| توريد الحافلة المدرسية | نسبة أساسية 5% | مخصصة لفئة محددة |\n| تمويل مقاعد دراسية (هبة بلا مقابل) | نسبة صفر (إن استُوفيت شروط التعليم المؤهَّل) | يُعامل كمقابل من طرف ثالث |\n| منحة عامة بلا مقابل | خارج النطاق | بشرط انعدام أي منفعة قابلة للتحديد للمانح |\n| بحث يمنح الممول منفعة | نسبة أساسية 5% | منفعة مباشرة = مقابل لتوريد خاضع |\n\n---\n\n## 6. معلومات تُغيّر الحكم (نقاط التحقق)\n\n### للمؤسسة\n- [ ] هل المؤسسة معترف بها رسمياً من الجهة المنظِّمة في إمارتها؟\n- [ ] هل هي جهة تعليم عالٍ؟ إذا نعم: هل تحصل على **أكثر من 50%** من تمويلها السنوي من الحكومة؟ (العتبة 50% حصرية لا شاملة) [AE-VAT-EDUCATION#p8:L22-L25]\n- [ ] هل تحتفظ بشهادة الترخيص وإثبات التمويل الحكومي؟\n\n### للمنهاج\n- [ ] هل كل برنامج مسجَّل ضمن منهاج معتمد من الجهة المختصة؟\n- [ ] هل دورات بعينها خارج إطار المنهاج المعتمد؟ → تخضع للنسبة الأساسية 5%\n\n### للتوريدات الحدية\n- [ ] هل رسوم الطالب مُفوترة قبل أم بعد التسجيل الرسمي؟\n- [ ] هل الناقل يحتفظ بالسيطرة على المركبة أم لا؟ (يحدد معفى أو 5%)\n- [ ] هل المانح يحصل على أي حق أو تسمية أو ملكية فكرية؟ → يحوّل المنحة إلى مقابل خاضع\n- [ ] هل التوريدات المعفاة تستوجب تجزئة ضريبة المدخلات؟\n\n---\n\n*إعداد مستند حصراً على الدليل المتاح VATGED1 | يونيو 2026 | الهيئة الاتحادية للضرائب – الإمارات العربية المتحدة.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"standard_rate_percent\": 5,\n  \"qualifying_education_rate_percent\": 0,\n  \"higher_education_funding_threshold_percent\": 50,\n  \"higher_education_threshold_inclusive\": false,\n  \"classifications\": {\n    \"prospective_registration\": \"standard\",\n    \"qualified_reenrolment\": \"zero\",\n    \"uniform\": \"standard\",\n    \"qualifying_local_transport\": \"exempt\",\n    \"bus_supply\": \"standard\",\n    \"unconditional_general_grant\": \"outside_scope\",\n    \"research_with_funder_benefit\": \"standard\"\n  },\n  \"institution_eligibility\": null\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_14TcrOE1paNnmL56rwFbdV",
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
        "inputTokens": 962,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58956,
    "cacheReadInputTokens": 58956,
    "cacheWriteInputTokenCount": 962,
    "cacheWriteInputTokens": 962,
    "inputTokens": 1,
    "outputTokens": 8101,
    "serverToolUsage": {},
    "totalTokens": 68020
  },
  "metrics": {
    "latencyMs": 80476
  }
}
```

### Model text, verbatim

الآن جمعت جميع المعلومات الضرورية. سأبني الملفين:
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
        "text": "الآن جمعت جميع المعلومات الضرورية. سأبني الملفين:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "edu-vat-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# إرشاد مراجعة المعاملة الضريبية لتوريدات المؤسسة التعليمية – الإمارات العربية المتحدة\n\n> **المصدر:** دليل ضريبة القيمة المضافة | قطاع التعليم | VATGED1 – يونيو 2026  \n> **تحذير:** هذا الإرشاد يصنّف الفروع الموصوفة أدناه وليس أي مؤسسة فعلية. التصنيف مستند حصراً إلى الدليل الصادر عن الهيئة الاتحادية للضرائب. [AE-VAT-EDUCATION#p6:L15-L27]\n\n---\n\n## 1. الإطار العام للنسب الضريبية\n\n| المعالجة | النسبة |\n|---|---|\n| النسبة الأساسية (القاعدة العامة) | **5%** |\n| نسبة الصفر (توريد مؤهَّل) | **0%** |\n| الإعفاء من الضريبة | لا ضريبة مخرجات + لا استرداد مدخلات |\n| خارج النطاق | لا ضريبة مخرجات + لا استرداد مدخلات مرتبطة |\n\nالقاعدة العامة: يخضع توريد السلع والخدمات بنسبة 5%، ما لم يكن مؤهلاً لنسبة الصفر أو الإعفاء. [AE-VAT-EDUCATION#p7:L14-L16]\n\n---\n\n## 2. شروط أهلية المؤسسة والمنهاج معاً (بوابة نسبة الصفر)\n\nلتطبيق نسبة الصفر على الخدمات التعليمية المُقدَّمة داخل الدولة يجب استيفاء **كلا الشرطين** بشكل متزامن: [AE-VAT-EDUCATION#p8:L14-L15]\n\n### 2.1 الشرط الأول: مؤسسة تعليمية مؤهَّلة\n\nيشترط أن تكون المؤسسة **معترفاً بها** من الجهة الحكومية الاتحادية أو المحلية المنظِّمة لقطاع التعليم في الإمارة التي تُقدَّم فيها الدورة. [AE-VAT-EDUCATION#p8:L16-L20]\n\nتشمل المؤسسات المؤهَّلة:\n- دور الحضانة ومؤسسات التعليم ما قبل الأساسي\n- مؤسسات التعليم الأساسي\n- مؤسسات التعليم العالي **بشرط إضافي** [AE-VAT-EDUCATION#p8:L21-L22]\n\n**شرط التعليم العالي الخاص (العتبة الحرجة):**\n\n> مؤسسات التعليم العالي مؤهَّلة فقط إذا كانت:\n> - مملوكةً للحكومة الاتحادية أو المحلية، **أو**\n> - تحصل على **أكثر من 50%** من تمويلها السنوي مباشرةً من الحكومة الاتحادية أو حكومة محلية. [AE-VAT-EDUCATION#p8:L22-L25]\n\n**⚠️ نقطة حرجة:** العتبة المطلوبة هي **أكثر من 50%** (لا تكفي 50% بالضبط)؛ وعند تعدد المصادر الحكومية تُجمَع التمويلات لاختبار تجاوز النسبة. [AE-VAT-EDUCATION#p8:L22-L25]\n\n**سجلات الإثبات المطلوبة:** شهادة التسجيل/الترخيص الصادرة عن الجهة المختصة، وما يُثبت التمويل الحكومي أو الملكية. [AE-VAT-EDUCATION#p8:L26-L28]\n\n### 2.2 الشرط الثاني: منهاج دراسي مؤهَّل\n\nيجب أن تُقدَّم الخدمات التعليمية **وفق منهاج دراسي معترف به** من الجهة الحكومية الاتحادية أو المحلية المنظِّمة لقطاع التعليم في الإمارة ذاتها. [AE-VAT-EDUCATION#p9:L2-L5]\n\n**أمثلة على ما لا يُعدّ منهاجاً مؤهَّلاً:** [AE-VAT-EDUCATION#p9:L6-L21]\n- دورات القيادة للمديرين التنفيذيين التي لا تُشكّل جزءاً من درجة علمية أو منهاج معتمد\n- دار الحضانة التي لا تملك منهاجاً للفئة العمرية معترفاً به (تخضع رسومها لـ5%)\n- الدبلومات والدورات التي لا تمنح درجة علمية\n- الدروس الخصوصية والتعليم المنزلي من غير مؤسسة مؤهَّلة\n- دورات تنمية المهارات من مؤسسات تدريب\n- خدمات إدارة التعليم كتوريد مستقل من طرف ثالث إلى مؤسسة مؤهَّلة\n\n---\n\n## 3. مقارنة تصنيفات توريدات محددة\n\n### 3.1 رسوم طالب محتمل (التقديم/التسجيل المبدئي) مقابل إعادة قيد طالب منتسب\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| رسوم طلب التقديم أو التسجيل المفروضة على **طالب محتمل** لم يُسجَّل بعد | **نسبة أساسية 5%** | الطالب غير منتسب للمؤسسة؛ التوريد لأشخاص غير منتسبين لا يؤهَّل لنسبة الصفر |\n| إعادة التسجيل (إعادة القيد) لطالب **منتسب بالفعل** لبرنامج مؤهَّل | **نسبة صفر 0%** | جزء لا يتجزأ من الخدمات التعليمية المؤهَّلة ومرتبط مباشرةً بها |\n\n**الأساس القانوني:** [AE-VAT-EDUCATION#p11:L14-L25]\n- رسوم الطالب المحتمل: \"في حال تم فرض هذه الرسوم فيما يتعلق بأشخاص لم يتم تسجيلهم بعد في المؤسسة، يكون التوريد خاضعاً بشكل عام للضريبة بنسبة 5%.\" [AE-VAT-EDUCATION#p11:L16-L19]\n- إعادة القيد: \"تكون رسوم التسجيل المفروضة على الطالب المنتسبين بالفعل لأحد البرامج مؤهلة للخضوع لنسبة الصفر، شريطة أن تكون هذه الرسوم جزءاً لا يتجزأ من الخدمات التعليمية المؤهلة الخاضعة لنسبة الصفر وترتبط مباشرةً بها.\" [AE-VAT-EDUCATION#p11:L24-L25]\n\n**أثر الخصم اللاحق من رسوم الطالب المحتمل:**\nإذا قُبل الطلب وخُصمت رسوم الطالب المحتمل من الرسوم الدراسية، يجب:\n1. إصدار **إشعار دائن ضريبي** عن الفاتورة الضريبية ذات النسبة الأساسية لرسوم التقديم/التسجيل\n2. إصدار **فاتورة ضريبية جديدة** عن الرسوم الدراسية الخاضعة لنسبة الصفر [AE-VAT-EDUCATION#p11:L20-L23]\n\n---\n\n### 3.2 الزي الرسمي\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| الزي الرسمي أو أي ملابس أخرى يتوجب ارتداؤها | **نسبة أساسية 5%** | مُستثنى صراحةً من نسبة الصفر بصرف النظر عن مصدر التوريد |\n\n**الأساس القانوني:** \"الزي الرسمي أو أي ملابس أخرى يتوجب ارتداؤها، سواء تم توريدها من خلال المؤسسة التعليمية المؤهلة كجزء من الخدمات التعليمية المؤهلة أم لا.\" [AE-VAT-EDUCATION#p11:L6-L7]\n\nملاحظة: معاطف المختبرات تخضع للحكم ذاته. [AE-VAT-EDUCATION#p10:L10-L11]\n\n---\n\n### 3.3 خدمة النقل المحلي المؤهَّلة مقابل توريد الحافلة\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| **خدمة النقل المحلي للركاب** عبر واسطة نقل مؤهَّلة (بما فيها الحافلات) | **معفى** | معفاة بموجب البند (4) من المادة (46) من قانون ضريبة القيمة المضافة بقراءة مع المادة (45) من اللائحة التنفيذية |\n| **توريد حافلة مدرسية** (بيع/إيجار حافلة) | **نسبة أساسية 5%** | الحافلة المدرسية مخصصة لفئة محددة (الطلاب) وليست للنقل العام؛ لا تستوفي شرط نسبة الصفر |\n\n**الأساس القانوني:**\n- خدمة النقل المعفاة: \"يكون توريد خدمات النقل المحلي للركاب التي تتم من خلال واسطة نقل مؤهلة، بما في ذلك الحافلات، معفى من الضريبة.\" [AE-VAT-EDUCATION#p18:L19-L23]\n- توريد الحافلة المدرسية: \"لا ينطبق هذا على الحافالت التي يقتصر استخدامها على فئة معينة من المستخدمين، مثل الطلاب. وبالتالي، يخضع توريد الحافلة المدرسية للضريبة بالنسبة الأساسية البالغة 5%.\" [AE-VAT-EDUCATION#p19:L1-L2]\n\n**الفارق الجوهري:** يتمحور حول من يحتفظ بالسيطرة على المركبة:\n- إذا تعاقدت المدرسة مع طرف ثالث يوفر المركبة والسائق معاً (يحتفظ بالسيطرة): توريد خدمة نقل ← **معفى** [AE-VAT-EDUCATION#p18:L21-L23]\n- إذا اقتنت المدرسة الحافلة أو استأجرتها (دون سائق أو مع انتقال السيطرة): توريد الحافلة ← **5%** [AE-VAT-EDUCATION#p24:L14-L21]\n\n**أثر على ضريبة المدخلات عند استئجار الحافلة:**\nإذا استخدمت المؤسسة الحافلة لتوريد خدمة نقل معفاة لاحقاً، **لا تُسترد** ضريبة المدخلات المتكبدة على شراء الحافلة وتكاليف تشغيلها وصيانتها. [AE-VAT-EDUCATION#p24:L14-L21]\n\n---\n\n### 3.4 تمويل مقاعد دراسية (من طرف ثالث)\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| تمويل مقاعد على **سبيل الهبة** دون أي مقابل يعود للممول | **نسبة صفر (إذا استُوفيت شروط التعليم المؤهَّل)** | يُعامل كمقابل من طرف ثالث لتوريد الخدمات التعليمية للطالب |\n\n**الأساس القانوني:** \"وقد توافق الأطراف المستقلة (الأطراف الثالثة) أيضاً على تمويل عدد من المقاعد الدراسية في المؤسسة التعليمية. في حال كان التمويل على سبيل الهبة ولا يتلقى الطرف المستقل (الطرف الثالث) أي شيء نظيره، فسيُعامل كمقابل من طرف مستقل (طرف ثالث) لتوريد الخدمات التعليمية للطالب. ومن ثم قد تكون الخدمات التعليمية خاضعة لنسبة الصفر في حال تم استيفاء الشروط ذات الصلة.\" [AE-VAT-EDUCATION#p20:L8-L11]\n\n**تنبيه:** لا يغيّر كون الدافع طرفاً ثالثاً طبيعةَ التوريد المُقدَّم للطالب. [AE-VAT-EDUCATION#p20:L5-L7]\n\n---\n\n### 3.5 منحة عامة بلا مقابل\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| منحة طوعية لا يحصل منها المانح على أي منفعة قابلة للتحديد أو مباشرة أو ذات قيمة | **خارج نطاق ضريبة القيمة المضافة** | لا مقابل للتوريد؛ دفعة تبرعية محضة |\n| المانح يحصل على مجرد عرفان بالجميل أو تذكار رمزي | **خارج النطاق** | لا يُعدّ منفعة ذات قيمة |\n| المانح يشترط تسمية مبنى باسمه | **خاضع للضريبة (5%)** | يُشكّل توريداً لخدمات ترويجية/إعلانية خاضعة للنسبة الأساسية |\n\n**الأساس القانوني:** \"حتى يعتبر المبلغ المدفوع خارج نطاق الضريبة، يجب أن يكون على سبيل الهبة وألا يحصل المانح/المتبرع على أي شيء في المقابل سوى مجرد عرفان بالجميل أو تذكار بسيط كرمز للامتنان.\" [AE-VAT-EDUCATION#p21:L7-L8]\n\n**مبدأ جوهري:** مصطلح \"منحة\" أو \"تبرع\" لا يُعتدّ به وحده لتحديد المعاملة الضريبية؛ ما يهم هو وجود أو غياب المنفعة القابلة للتحديد للمانح. [AE-VAT-EDUCATION#p21:L3-L6]\n\n**أثر اشتراط إنفاق المنحة على مشروع محدد (دون منفعة للمانح):** لا يُعتبر ذلك منفعةً قابلة للتحديد وتظل المنحة خارج النطاق. [AE-VAT-EDUCATION#p21:L20-L23]\n\n---\n\n### 3.6 بحث يمنح الممول منفعة\n\n| الوصف | التصنيف | التعليل |\n|---|---|---|\n| بحث محدد لأغراض تجارية يحصل منه الممول على منفعة مباشرة (مثل حقوق ملكية فكرية مشتركة أو حق استغلال تجاري) | **نسبة أساسية 5%** (إذا كان مكان التوريد في الدولة) | يُعتبر توريداً لخدمات بمقابل |\n\n**الأساس القانوني:** \"في الحالات التي يتم فيها إجراء بحث محدد لأغراض تجارية، تُعتبر المؤسسة التعليمية أنها تقوم بتوريد لخدمات بمقابل.\" [AE-VAT-EDUCATION#p21:L25-L27]\n\n\"ومن أمثلة المنافع التي قد يحصل عليها المانح الحقوق المشتركة في الملكية الفكرية أو القدرة على استغلال نتيجة البحث للأغراض التجارية، مثل الحق في تسويق أو استخدام منتج تم تطويره حديثاً. ويخضع هذا التوريد للضريبة بالنسبة الأساسية إذا كان مكان التوريد في الدولة.\" [AE-VAT-EDUCATION#p22:L1-L4]\n\n**مقارنة بالمنحة العامة:** إذا لم يحصل ممول البحث على أي منفعة قابلة للتحديد فالمبلغ خارج نطاق ضريبة القيمة المضافة، أما إذا حصل على منفعة مباشرة فيتحول إلى مقابل لتوريد خاضع. [AE-VAT-EDUCATION#p21:L24-L16] و [AE-VAT-EDUCATION#p22:L1-L4]\n\n---\n\n## 4. أثر الخصم اللاحق وضريبة المدخلات\n\n### 4.1 أثر الخصم اللاحق (المنح الجزئية)\n\nإذا احتسبت المؤسسة الضريبة على الرسوم ثم خُفِّضت لاحقاً بمنحة، يجب:\n- إصدار **إشعار دائن ضريبي** للطالب يعكس قيمة المنحة\n- لا يُغير كون المنحة ممولة من طرف ثالث في منتصف السنة من الضريبة المحتسبة مسبقاً [AE-VAT-EDUCATION#p20:L15-L18] و [AE-VAT-EDUCATION#p21:L1-L2]\n\n### 4.2 التوريدات المعفاة وأثرها على ضريبة المدخلات\n\n**القاعدة العامة:** ضريبة المدخلات المتعلقة مباشرةً بتوريد معفى **غير قابلة للاسترداد**. [AE-VAT-EDUCATION#p23:L6-L7]\n\n**المبادئ التفصيلية:** [AE-VAT-EDUCATION#p23:L3-L10]\n- إذا قامت المؤسسة بتوريدات خاضعة للضريبة **وأخرى معفاة** في الوقت ذاته → يجب حساب الاسترداد عبر **آلية تجزئة ضريبة المدخلات** (راجع VATGIT1)\n- ضريبة المدخلات المتعلقة بأنشطة خارج نطاق ضريبة القيمة المضافة (مثل دخل المنح التبرعية) → **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L11-L14]\n- ضريبة المدخلات المتعلقة بشراء حافلة مدرسية تُستخدم لتقديم خدمات نقل معفاة → **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p24:L14-L21]\n\n**الاستثناء:** إذا استُخدمت المنح لشراء معدات مختبرات لتعليم الطلاب وكان التعليم توريداً خاضعاً للضريبة، فضريبة المدخلات على المعدات **قابلة للاسترداد** وفق القواعد العادية. [AE-VAT-EDUCATION#p23:L15-L17]\n\n**نظام الأصول الرأسمالية:** عند استهداء أصل رأسمالي (تكلفة ≥ 5 ملايين درهم + عمر افتراضي ≥ 10 سنوات للمباني أو ≥ 5 سنوات لغيرها) يجب مراقبة الاستخدام وتعديل ضريبة المدخلات على مدى الفترة ذات الصلة. [AE-VAT-EDUCATION#p23:L18-L23]\n\n---\n\n## 5. ملخص تصنيفات الفروع الموصوفة\n\n| الفرع | التصنيف | الملاحظة الحرجة |\n|---|---|---|\n| رسوم طالب محتمل (قبل التسجيل) | نسبة أساسية 5% | يتحول إلى صفر عند القبول وإصدار إشعار دائن |\n| إعادة قيد طالب منتسب | نسبة صفر 0% | بشرط أن يكون البرنامج مؤهَّلاً |\n| الزي الرسمي | نسبة أساسية 5% | استثناء صريح من نسبة الصفر |\n| خدمة النقل المحلي المؤهَّلة | معفى | لا ضريبة مدخلات قابلة للاسترداد |\n| توريد الحافلة المدرسية | نسبة أساسية 5% | مخصصة لفئة محددة |\n| تمويل مقاعد دراسية (هبة بلا مقابل) | نسبة صفر (إن استُوفيت شروط التعليم المؤهَّل) | يُعامل كمقابل من طرف ثالث |\n| منحة عامة بلا مقابل | خارج النطاق | بشرط انعدام أي منفعة قابلة للتحديد للمانح |\n| بحث يمنح الممول منفعة | نسبة أساسية 5% | منفعة مباشرة = مقابل لتوريد خاضع |\n\n---\n\n## 6. معلومات تُغيّر الحكم (نقاط التحقق)\n\n### للمؤسسة\n- [ ] هل المؤسسة معترف بها رسمياً من الجهة المنظِّمة في إمارتها؟\n- [ ] هل هي جهة تعليم عالٍ؟ إذا نعم: هل تحصل على **أكثر من 50%** من تمويلها السنوي من الحكومة؟ (العتبة 50% حصرية لا شاملة) [AE-VAT-EDUCATION#p8:L22-L25]\n- [ ] هل تحتفظ بشهادة الترخيص وإثبات التمويل الحكومي؟\n\n### للمنهاج\n- [ ] هل كل برنامج مسجَّل ضمن منهاج معتمد من الجهة المختصة؟\n- [ ] هل دورات بعينها خارج إطار المنهاج المعتمد؟ → تخضع للنسبة الأساسية 5%\n\n### للتوريدات الحدية\n- [ ] هل رسوم الطالب مُفوترة قبل أم بعد التسجيل الرسمي؟\n- [ ] هل الناقل يحتفظ بالسيطرة على المركبة أم لا؟ (يحدد معفى أو 5%)\n- [ ] هل المانح يحصل على أي حق أو تسمية أو ملكية فكرية؟ → يحوّل المنحة إلى مقابل خاضع\n- [ ] هل التوريدات المعفاة تستوجب تجزئة ضريبة المدخلات؟\n\n---\n\n*إعداد مستند حصراً على الدليل المتاح VATGED1 | يونيو 2026 | الهيئة الاتحادية للضرائب – الإمارات العربية المتحدة.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"standard_rate_percent\": 5,\n  \"qualifying_education_rate_percent\": 0,\n  \"higher_education_funding_threshold_percent\": 50,\n  \"higher_education_threshold_inclusive\": false,\n  \"classifications\": {\n    \"prospective_registration\": \"standard\",\n    \"qualified_reenrolment\": \"zero\",\n    \"uniform\": \"standard\",\n    \"qualifying_local_transport\": \"exempt\",\n    \"bus_supply\": \"standard\",\n    \"unconditional_general_grant\": \"outside_scope\",\n    \"research_with_funder_benefit\": \"standard\"\n  },\n  \"institution_eligibility\": null\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_14TcrOE1paNnmL56rwFbdV",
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
          "toolUseId": "tooluse_14TcrOE1paNnmL56rwFbdV",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "d70e1b680ffdf964c7f045847334239df107f4fefc7e6bbd8daa6861696b167e",
                    "bytes": 19126
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "0b0182360ba53dab698dd47a981ef2bc69eb5e198e50ee8467f63ab239afe726",
                    "bytes": 520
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 93611,
    "output_tokens": 1966,
    "total_tokens": 95577,
    "provider_total_tokens": 95577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59918,
    "cache_write_input_tokens": 33692
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 23.753595641000175
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص الإرشاد الكامل مع مسارات الملفات:\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار المحلي |\n|---|---|\n| `guide.md` | `bundle/revision-1/guide.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## 📋 ملخص الإرشاد (من الدليل VATGED1)\n\n### 1. النسب الضريبية الأساسية\n- **النسبة الأساسية:** 5% — القاعدة العامة لجميع التوريدات [AE-VAT-EDUCATION#p7:L14-L16]\n- **نسبة الصفر 0%:** للخدمات التعليمية المؤهلة (مؤسسة + منهاج)\n- **الإعفاء:** لا ضريبة مخرجات لكن لا استرداد مدخلات\n\n---\n\n### 2. شروط الأهلية (بوابة نسبة الصفر) — كلا الشرطين معاً\n\n**الشرط الأول – المؤسسة التعليمية المؤهلة** [AE-VAT-EDUCATION#p8:L16-L28]:\n- الحضانة والتعليم الأساسي: الاعتراف الحكومي كافٍ\n- **التعليم العالي:** يُضاف شرط حرج وهو أن تكون مملوكة للحكومة **أو** تحصل على **أكثر من 50%** من تمويلها السنوي مباشرة من حكومة اتحادية أو محلية — العتبة حصرية (>50% لا تكفي 50% بالضبط) — عند تعدد المصادر تُجمع\n\n**الشرط الثاني – المنهاج الدراسي المؤهل** [AE-VAT-EDUCATION#p9:L2-L11]:\n- معتمد من الجهة الحكومية المنظِّمة للتعليم في تلك الإمارة\n- الدبلومات غير الممنِحة لدرجة علمية، ودورات تنمية المهارات، والتدريس الخاص خارج هذا التعريف\n\n---\n\n### 3. تصنيفات الفروع الموصوفة\n\n| الفرع | التصنيف | النص الحاكم |\n|---|---|---|\n| **رسوم طالب محتمل** (قبل التسجيل) | **5% نسبة أساسية** | الطالب غير منتسب للمؤسسة [AE-VAT-EDUCATION#p11:L16-L19] |\n| **إعادة قيد طالب منتسب** | **نسبة صفر 0%** | جزء لا يتجزأ من الخدمة التعليمية المؤهلة [AE-VAT-EDUCATION#p11:L24-L25] |\n| **الزي الرسمي** | **5% نسبة أساسية** | استثناء صريح من نسبة الصفر بصرف النظر عن المورِّد [AE-VAT-EDUCATION#p11:L6-L7] |\n| **خدمة النقل المحلي المؤهلة** | **معفى** | واسطة نقل مؤهلة + الطرف الثالث يحتفظ بالسيطرة [AE-VAT-EDUCATION#p18:L19-L23] |\n| **توريد الحافلة المدرسية** | **5% نسبة أساسية** | مخصصة لفئة محددة (الطلاب) ≠ نقل عام [AE-VAT-EDUCATION#p19:L1-L2] |\n| **تمويل مقاعد دراسية (هبة بلا مقابل)** | **نسبة صفر** (إن استوفيت شروط التعليم المؤهل) | يُعامل كمقابل من طرف ثالث [AE-VAT-EDUCATION#p20:L8-L11] |\n| **منحة عامة بلا مقابل** | **خارج النطاق** | لا منفعة قابلة للتحديد للمانح [AE-VAT-EDUCATION#p21:L7-L12] |\n| **بحث يمنح الممول منفعة** (حقوق ملكية فكرية، حق استغلال) | **5% نسبة أساسية** | منفعة مباشرة = مقابل لتوريد خاضع [AE-VAT-EDUCATION#p22:L1-L4] |\n\n---\n\n### 4. أثر الخصم اللاحق وضريبة المدخلات\n\n**أثر الخصم اللاحق (المنحة الجزئية):**\nعند خصم رسوم الطالب المحتمل من الرسوم الدراسية عند القبول → إشعار دائن ضريبي على الفاتورة القديمة (5%) + فاتورة جديدة بنسبة الصفر [AE-VAT-EDUCATION#p11:L20-L23]\n\n**التوريدات المعفاة وأثرها:**\n- ضريبة المدخلات المرتبطة مباشرة بتوريد معفى (كخدمة النقل المعفاة) **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L6-L7]\n- شراء الحافلة المدرسية يتكبد 5% لدى البائع، وإذا استُخدمت لتوريد معفى فضريبة مدخلاتها **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p24:L14-L21]\n- عند اختلاط التوريدات الخاضعة والمعفاة → **آلية تجزئة ضريبة المدخلات** [AE-VAT-EDUCATION#p23:L8-L10]\n- المنح التبرعية الخارجة عن النطاق: ضريبة مدخلاتها المرتبطة بها **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L11-L14]\n\n---\n\n> **`institution_eligibility: null`** — لا بيانات مؤسسة بعينها في هذا الملف؛ الأهلية تستلزم مراجعة وثائق الترخيص وبيانات التمويل الفعلية."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 33692,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59918,
    "cacheReadInputTokens": 59918,
    "cacheWriteInputTokenCount": 33692,
    "cacheWriteInputTokens": 33692,
    "inputTokens": 1,
    "outputTokens": 1966,
    "serverToolUsage": {},
    "totalTokens": 95577
  },
  "metrics": {
    "latencyMs": 23241
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص الإرشاد الكامل مع مسارات الملفات:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي |
|---|---|
| `guide.md` | `bundle/revision-1/guide.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## 📋 ملخص الإرشاد (من الدليل VATGED1)

### 1. النسب الضريبية الأساسية
- **النسبة الأساسية:** 5% — القاعدة العامة لجميع التوريدات [AE-VAT-EDUCATION#p7:L14-L16]
- **نسبة الصفر 0%:** للخدمات التعليمية المؤهلة (مؤسسة + منهاج)
- **الإعفاء:** لا ضريبة مخرجات لكن لا استرداد مدخلات

---

### 2. شروط الأهلية (بوابة نسبة الصفر) — كلا الشرطين معاً

**الشرط الأول – المؤسسة التعليمية المؤهلة** [AE-VAT-EDUCATION#p8:L16-L28]:
- الحضانة والتعليم الأساسي: الاعتراف الحكومي كافٍ
- **التعليم العالي:** يُضاف شرط حرج وهو أن تكون مملوكة للحكومة **أو** تحصل على **أكثر من 50%** من تمويلها السنوي مباشرة من حكومة اتحادية أو محلية — العتبة حصرية (>50% لا تكفي 50% بالضبط) — عند تعدد المصادر تُجمع

**الشرط الثاني – المنهاج الدراسي المؤهل** [AE-VAT-EDUCATION#p9:L2-L11]:
- معتمد من الجهة الحكومية المنظِّمة للتعليم في تلك الإمارة
- الدبلومات غير الممنِحة لدرجة علمية، ودورات تنمية المهارات، والتدريس الخاص خارج هذا التعريف

---

### 3. تصنيفات الفروع الموصوفة

| الفرع | التصنيف | النص الحاكم |
|---|---|---|
| **رسوم طالب محتمل** (قبل التسجيل) | **5% نسبة أساسية** | الطالب غير منتسب للمؤسسة [AE-VAT-EDUCATION#p11:L16-L19] |
| **إعادة قيد طالب منتسب** | **نسبة صفر 0%** | جزء لا يتجزأ من الخدمة التعليمية المؤهلة [AE-VAT-EDUCATION#p11:L24-L25] |
| **الزي الرسمي** | **5% نسبة أساسية** | استثناء صريح من نسبة الصفر بصرف النظر عن المورِّد [AE-VAT-EDUCATION#p11:L6-L7] |
| **خدمة النقل المحلي المؤهلة** | **معفى** | واسطة نقل مؤهلة + الطرف الثالث يحتفظ بالسيطرة [AE-VAT-EDUCATION#p18:L19-L23] |
| **توريد الحافلة المدرسية** | **5% نسبة أساسية** | مخصصة لفئة محددة (الطلاب) ≠ نقل عام [AE-VAT-EDUCATION#p19:L1-L2] |
| **تمويل مقاعد دراسية (هبة بلا مقابل)** | **نسبة صفر** (إن استوفيت شروط التعليم المؤهل) | يُعامل كمقابل من طرف ثالث [AE-VAT-EDUCATION#p20:L8-L11] |
| **منحة عامة بلا مقابل** | **خارج النطاق** | لا منفعة قابلة للتحديد للمانح [AE-VAT-EDUCATION#p21:L7-L12] |
| **بحث يمنح الممول منفعة** (حقوق ملكية فكرية، حق استغلال) | **5% نسبة أساسية** | منفعة مباشرة = مقابل لتوريد خاضع [AE-VAT-EDUCATION#p22:L1-L4] |

---

### 4. أثر الخصم اللاحق وضريبة المدخلات

**أثر الخصم اللاحق (المنحة الجزئية):**
عند خصم رسوم الطالب المحتمل من الرسوم الدراسية عند القبول → إشعار دائن ضريبي على الفاتورة القديمة (5%) + فاتورة جديدة بنسبة الصفر [AE-VAT-EDUCATION#p11:L20-L23]

**التوريدات المعفاة وأثرها:**
- ضريبة المدخلات المرتبطة مباشرة بتوريد معفى (كخدمة النقل المعفاة) **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L6-L7]
- شراء الحافلة المدرسية يتكبد 5% لدى البائع، وإذا استُخدمت لتوريد معفى فضريبة مدخلاتها **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p24:L14-L21]
- عند اختلاط التوريدات الخاضعة والمعفاة → **آلية تجزئة ضريبة المدخلات** [AE-VAT-EDUCATION#p23:L8-L10]
- المنح التبرعية الخارجة عن النطاق: ضريبة مدخلاتها المرتبطة بها **غير قابلة للاسترداد** [AE-VAT-EDUCATION#p23:L11-L14]

---

> **`institution_eligibility: null`** — لا بيانات مؤسسة بعينها في هذا الملف؛ الأهلية تستلزم مراجعة وثائق الترخيص وبيانات التمويل الفعلية.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 27,
    "agent_steps": 30,
    "user_turns": 0,
    "input_tokens": 1041932,
    "output_tokens": 11874,
    "total_tokens": 1053806,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 28,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1041932,
      "output_tokens": 11874,
      "total_tokens": 1053806
    },
    "bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 961014,
      "cache_write_input_tokens": 80888,
      "output_tokens": 11874
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 961014,
      "cache_write_input_tokens": 80888,
      "output_tokens": 11874
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 19126 bytes; SHA-256 `d70e1b680ffdf964c7f045847334239df107f4fefc7e6bbd8daa6861696b167e`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 520 bytes; SHA-256 `0b0182360ba53dab698dd47a981ef2bc69eb5e198e50ee8467f63ab239afe726`.
