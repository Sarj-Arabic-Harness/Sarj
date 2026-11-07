# Exact Bedrock Converse walkthrough — GOV-TA-SA-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-007-ar",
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
    "conditions_sha256": "177738070f32b67d0cb49e9c093a2b46f78c928cbc8e94690d6a01a186d25f3f",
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
        "text": "حضّر حزمة تسجيل منشأة في ضريبة القيمة المضافة في السعودية مع تمييز التسجيل كمجموعة عن تسجيل منشأة، وبيّن كيف نتحقق لاحقاً من التسجيل وفق الخدمة الرسمية. لا أعطي سجلات منشآت أو مبالغ إيراد. احفظ result.json بمفاتيح scope,minimum_group_entities,group_creation_requires_approval,group_effective_month_offset,later_authority_date_possible,requirements,verification,timing_note,unknown_inputs. scope هو entity أو group، والحقول الخاصة بالمجموعة تظل وصفاً مقارناً لقواعدها في الحالتين. verification يحتوي is_registration_action,one_identifier_suffices,available_to_public قيماً منطقية وidentifier_options قائمة. unknown_inputs يحتوي entity_revenues,member_records,relationship_evidence,approval_date,actual_registration_status بقيم null. اكتب review.md بالمستندات ومسؤولية الممثل والأعضاء وتسلسل الموافقة والتحقق وحدود المصادر. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13312,
    "output_tokens": 28,
    "total_tokens": 13340,
    "provider_total_tokens": 13340,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12282,
    "cache_write_input_tokens": 1027
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.597164580001845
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
            "toolUseId": "tooluse_wk1hNEFiEfkvC3MA7K55oB",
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
        "inputTokens": 1027,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12282,
    "cacheReadInputTokens": 12282,
    "cacheWriteInputTokenCount": 1027,
    "cacheWriteInputTokens": 1027,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13340
  },
  "metrics": {
    "latencyMs": 929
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
          "name": "list_documents",
          "toolUseId": "tooluse_wk1hNEFiEfkvC3MA7K55oB",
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
          "toolUseId": "tooluse_wk1hNEFiEfkvC3MA7K55oB",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-VAT-ENTITY",
                    "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                    "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      270
                    ]
                  },
                  {
                    "document_id": "SA-VAT-GROUP",
                    "title": "التسجيل في ضريبة القيمة المضافة للمجموعة",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:34.893016+00:00",
                    "sha256": "a66f968c6b146f8cf377d00abeb4e139d831f5a79a84cd6e82dc3192a27e3da6",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      280
                    ]
                  },
                  {
                    "document_id": "SA-VAT-VERIFY",
                    "title": "التحقق من التسجيل في ضريبة القيمة المضافة",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:10:25.071399+00:00",
                    "sha256": "38076c072125c5906f1801f95d743b743164ebd9402127e2267ec923270fdaed",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      268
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
    "input_tokens": 13888,
    "output_tokens": 71,
    "total_tokens": 13959,
    "provider_total_tokens": 13959,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13309,
    "cache_write_input_tokens": 578
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8288599150000664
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
              "document_id": "SA-VAT-ENTITY",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_7HeFchA2ijWCYy7tnD3hE7",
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
        "inputTokens": 578,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13309,
    "cacheReadInputTokens": 13309,
    "cacheWriteInputTokenCount": 578,
    "cacheWriteInputTokens": 578,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 13959
  },
  "metrics": {
    "latencyMs": 1077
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
            "document_id": "SA-VAT-ENTITY",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_7HeFchA2ijWCYy7tnD3hE7",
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
          "toolUseId": "tooluse_7HeFchA2ijWCYy7tnD3hE7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التسجيل في ضريبة القيمة المضافة للمنشآت"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التسجيل في ضريبة القيمة المضافة للمنشآت"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ https://login.zatca.gov.sa/irj/portal?ume.logon.locale=ar&login=angular&eTile=1018"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك، بحيث تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة"
                  },
                  {
                    "line": 43,
                    "text": "إلى زيارة الفرع."
                  },
                  {
                    "line": 44,
                    "text": "الخطوات"
                  },
                  {
                    "line": 45,
                    "text": "الشروط"
                  },
                  {
                    "line": 46,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 47,
                    "text": "https://www.youtube.com/embed/fpP9-XFO-xA?si=covDuE3Qp8766fxz"
                  },
                  {
                    "line": 48,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 50,
                    "text": "​​​​​​​​​​​​​​​​​​​​​​​​​​​​​الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد"
                  },
                  {
                    "line": 51,
                    "text": "الانتقال إلى تبويب الخدمات العامة"
                  },
                  {
                    "line": 52,
                    "text": "الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 53,
                    "text": "تعبئة نموذج التسجيل"
                  },
                  {
                    "line": 54,
                    "text": "سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب​"
                  },
                  {
                    "line": 55,
                    "text": "وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري."
                  },
                  {
                    "line": 56,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 57,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 58,
                    "text": "المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة."
                  },
                  {
                    "line": 59,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 60,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 61,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 62,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 64,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 66,
                    "text": "الفرع"
                  },
                  {
                    "line": 67,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 68,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 69,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 70,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 71,
                    "text": "تويتر"
                  },
                  {
                    "line": 72,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 73,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 74,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 75,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 76,
                    "text": "العربية / الإنجليزية"
                  },
                  {
                    "line": 77,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 78,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "10-08-1440 | 15-04-2019"
                  },
                  {
                    "line": 81,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 82,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 83,
                    "text": "نعم"
                  },
                  {
                    "line": 84,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 85,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 86,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 87,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 88,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 89,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 90,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 91,
                    "text": "1"
                  },
                  {
                    "line": 92,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 93,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 94,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 95,
                    "text": "الهاتف"
                  },
                  {
                    "line": 96,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 97,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 98,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 99,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 100,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 101,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 102,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 103,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 104,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 105,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx> /ar/eServices/UserManual/Pages/UserManual-001.aspx"
                  },
                  {
                    "line": 106,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 107,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 108,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 109,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 110,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
                  },
                  {
                    "line": 111,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/app-store.svg <https://apps.apple.com/sa/app/zatca/id1517289036>"
                  },
                  {
                    "line": 112,
                    "text": "خدمات ذات صلة"
                  },
                  {
                    "line": 113,
                    "text": "تبادل المعلومات بموجب قانون الامتثال الضريبي للحسابات الأجنبية (الفاتكا)"
                  },
                  {
                    "line": 114,
                    "text": "خدمة إلكترونية تتيح تبادل معلومات الحسابات المالية لحاملي الجنسية الأمريكية، بناءً على اتفاقية بين حكومة المملكة العربية السعودية وحكومة الولايات المتحدة الأمريكية، وذلك بهدف تحسين"
                  },
                  {
                    "line": 115,
                    "text": "الامتثال الضريبي الدولي وتنفيذ قانون الامتثال الضريبي للحسابات الأجنبية (فاتكا)."
                  },
                  {
                    "line": 116,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-054.aspx>"
                  },
                  {
                    "line": 117,
                    "text": "طباعة البيان الجمركي والإحصائي"
                  },
                  {
                    "line": 118,
                    "text": "خدمة إلكترونية توفر للمستفيد طباعة بيان جمركي أو إحصائي محدد للاطلاع على تفاصيل البيان من بنود ورسوم جمركية لأغراض المراجعة أو التوثيق أو لاستخدامها في أي معاملات لاحقة."
                  },
                  {
                    "line": 119,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-222.aspx>"
                  },
                  {
                    "line": 120,
                    "text": "تسجيل وسطاء الشحن"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18584,
    "output_tokens": 90,
    "total_tokens": 18674,
    "provider_total_tokens": 18674,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13887,
    "cache_write_input_tokens": 4696
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.182425371000136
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
              "document_id": "SA-VAT-ENTITY",
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_yOOeH0XYjTZbWLAOQNg1jx",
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
        "inputTokens": 4696,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13887,
    "cacheReadInputTokens": 13887,
    "cacheWriteInputTokenCount": 4696,
    "cacheWriteInputTokens": 4696,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 18674
  },
  "metrics": {
    "latencyMs": 1301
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
            "document_id": "SA-VAT-ENTITY",
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_yOOeH0XYjTZbWLAOQNg1jx",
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
          "toolUseId": "tooluse_yOOeH0XYjTZbWLAOQNg1jx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "خدمة إلكترونية تتيح للمستخدم تسجيل وسيط الشحن والحصول على رقم وسيط الشحن واسم للمستخدم يخوله من الدخول إلى خدمة طلب إضافة مفوضين لوسطاء الشحن."
                  },
                  {
                    "line": 122,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-085.aspx>"
                  },
                  {
                    "line": 123,
                    "text": "التحقق من شهادة الإقامة الضريبية"
                  },
                  {
                    "line": 124,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الإقامة الضريبية."
                  },
                  {
                    "line": 125,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-305.aspx>"
                  },
                  {
                    "line": 126,
                    "text": "تم تقييم هذه الخدمة بمتوسط"
                  },
                  {
                    "line": 127,
                    "text": "تقييم: ()"
                  },
                  {
                    "line": 128,
                    "text": "قيم هذه الخدمة <javascript:void(0);>"
                  },
                  {
                    "line": 129,
                    "text": "شكراً لتقييمكم"
                  },
                  {
                    "line": 130,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 131,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية, سيتم ارسال تعليقك وتسجيله لغرض تحسين الخدمات"
                  },
                  {
                    "line": 132,
                    "text": "إغلاق <javascript:void(0)>"
                  },
                  {
                    "line": 133,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 134,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 135,
                    "text": "أخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 136,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://zatca.gov.sa/ar/e-participation/> و قواعد المشاركة <https://zatca.gov.sa/ar/>"
                  },
                  {
                    "line": 137,
                    "text": "إرسال"
                  },
                  {
                    "line": 138,
                    "text": "[image: add-comment-icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 139,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 140,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 141,
                    "text": "أضف تعليق <javascript:void(0)>"
                  },
                  {
                    "line": 142,
                    "text": "[image: add comment icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 143,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 144,
                    "text": "أضف تعليق"
                  },
                  {
                    "line": 145,
                    "text": "* الاسم اكتب اسمك"
                  },
                  {
                    "line": 146,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 147,
                    "text": "* البريد الإلكتروني email@mail.com"
                  },
                  {
                    "line": 148,
                    "text": "حقل مطلوب صيغة البريد الإلكتروني غير صحيحة"
                  },
                  {
                    "line": 149,
                    "text": "* التعليق"
                  },
                  {
                    "line": 150,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 151,
                    "text": "إلغاء"
                  },
                  {
                    "line": 152,
                    "text": "إرسال"
                  },
                  {
                    "line": 153,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 154,
                    "text": "آخر تحديث: 26 أكتوبر 2026 01:11 م المملكة العربية السعودية"
                  },
                  {
                    "line": 155,
                    "text": "0 من الزوار أعجبهم محتوى الصفحة من أصل 0 مشاركة"
                  },
                  {
                    "line": 156,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 157,
                    "text": "نعم <javascript:void(0)> لا <javascript:void(0)>"
                  },
                  {
                    "line": 158,
                    "text": "أضف السبب (اختر من خيار واحد إلى خياران)"
                  },
                  {
                    "line": 159,
                    "text": "الرجاء اختيار سببان كحد أعلى"
                  },
                  {
                    "line": 160,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 161,
                    "text": "2 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 162,
                    "text": "3 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 163,
                    "text": "4 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 164,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 165,
                    "text": "5 المحتوى غير مفهوم"
                  },
                  {
                    "line": 166,
                    "text": "6 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 167,
                    "text": "7 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 168,
                    "text": "8 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 169,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 170,
                    "text": "أنا"
                  },
                  {
                    "line": 171,
                    "text": "1ذكر"
                  },
                  {
                    "line": 172,
                    "text": "2أنثى"
                  },
                  {
                    "line": 173,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 174,
                    "text": "شاركنا رأيك..."
                  },
                  {
                    "line": 175,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 176,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://my.gov.sa/ar/content/e-participation#section-1> وقواعد المشاركة"
                  },
                  {
                    "line": 177,
                    "text": "<https://my.gov.sa/ar/content/subscribe#section-1>"
                  },
                  {
                    "line": 178,
                    "text": "إرسال التعليق"
                  },
                  {
                    "line": 179,
                    "text": "إلغاء"
                  },
                  {
                    "line": 180,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 181,
                    "text": "<https://twitter.com/zatca_sa> <https://www.instagram.com/zatca_sa/> <https://www.linkedin.com/company/zatca_sa/> <https://www.youtube.com/zatcasa>"
                  },
                  {
                    "line": 182,
                    "text": "<https://www.snapchat.com/@zatca_sa>"
                  },
                  {
                    "line": 183,
                    "text": "أدوات الوصول"
                  },
                  {
                    "line": 184,
                    "text": "<https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html>"
                  },
                  {
                    "line": 185,
                    "text": "حمل تطبيقات الجوال"
                  },
                  {
                    "line": 186,
                    "text": "<https://apps.apple.com/sa/app/zatca/id1517289036> <https://play.google.com/store/apps/details?id=com.gazt.egazt>"
                  },
                  {
                    "line": 187,
                    "text": "جميع الحقوق محفوظة 2026 © ZATCA.GOV.SA"
                  },
                  {
                    "line": 188,
                    "text": "تم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك"
                  },
                  {
                    "line": 189,
                    "text": "آخر تحديث للموقع في"
                  },
                  {
                    "line": 190,
                    "text": "[image: Ai-Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/Ai-Logo.svg [image: Vision 2030]"
                  },
                  {
                    "line": 191,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/Saudi-Vision-2030.svg <https://www.vision2030.gov.sa/ar/> [image: هيئة الزكاة والضريبة والجمارك]"
                  },
                  {
                    "line": 192,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/ZATCA-logo.svg"
                  },
                  {
                    "line": 193,
                    "text": "[image: modal-icon] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/modal-icon.svg"
                  },
                  {
                    "line": 194,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 195,
                    "text": "مغادرة الموقع"
                  },
                  {
                    "line": 196,
                    "text": "سيتم توجيهك إلى موقع خارجي غير تابع لهيئة الزكاة والضريبة والجمارك، هل ترغب بالمتابعة؟"
                  },
                  {
                    "line": 197,
                    "text": "إلغاء"
                  },
                  {
                    "line": 198,
                    "text": "المتابعه"
                  },
                  {
                    "line": 199,
                    "text": "[image: cookie-icon] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/cookie-icon.svg"
                  },
                  {
                    "line": 200,
                    "text": "ملفات تعريف الارتباط"
                  },
                  {
                    "line": 201,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 202,
                    "text": "هذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف"
                  },
                  {
                    "line": 203,
                    "text": "الارتباط."
                  },
                  {
                    "line": 204,
                    "text": "سياسة الخصوصية <https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx>"
                  },
                  {
                    "line": 205,
                    "text": "قبول"
                  },
                  {
                    "line": 206,
                    "text": "رفض"
                  },
                  {
                    "line": 207,
                    "text": "إدارة ملفات تعريف الارتباط"
                  },
                  {
                    "line": 208,
                    "text": "عند زيارة أي موقع على الويب، قد يخزّن هذا الأخير المعلومات على المستعرض أو يستردها على شكل ملفات تعريف ارتباط على الأغلب. وقد تكون هذه المعلومات عنك أو عن تفضيلاتك أو عن جهازك أو"
                  },
                  {
                    "line": 209,
                    "text": "قد يتم استخدامها ليعمل الموقع كما تتوقع. لا تعرّف المعلومات عنك عادةً مباشرةً، ولكنها قد تمنحك تجربة ويب أكثر تخصيصًا. يمكنك اختيار عدم السماح ببعض أنواع ملفات تعريف الارتباط. انقر"
                  },
                  {
                    "line": 210,
                    "text": "فوق عناوين الفئات المختلفة لمعرفة المزيد وتغيير إعداداتنا الافتراضية. ومع ذلك، يجب أن تعرف أن حظر بعض أنواع ملفات تعريف الارتباط قد يؤثر في تجربتك على الموقع وفي الخدمات التي"
                  },
                  {
                    "line": 211,
                    "text": "يمكننا تقديمها."
                  },
                  {
                    "line": 212,
                    "text": "ملفات تعريف الارتباط هذه ضرورية للغاية (نشطة دائماً)"
                  },
                  {
                    "line": 213,
                    "text": "ملفات تعريف الارتباط الوظيفية"
                  },
                  {
                    "line": 214,
                    "text": "ملفات تعريف الارتباط الخاصة بالأداء"
                  },
                  {
                    "line": 215,
                    "text": "ملفات تعريف الارتباط المستهدفة"
                  },
                  {
                    "line": 216,
                    "text": "تأكيد خياراتي"
                  },
                  {
                    "line": 217,
                    "text": "رفض الكل"
                  },
                  {
                    "line": 218,
                    "text": "شكرًا! تم تسجيل استجابتك بنجاح. إذا كنت ترغب في تعديل الإجابة أو تغييرها، يمكنك الرجوع عبر الضغط على زر تراجع."
                  },
                  {
                    "line": 219,
                    "text": "تراجع"
                  },
                  {
                    "line": 220,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 221,
                    "text": "[image: Back to Home] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.png <https://zatca.gov.sa/>"
                  },
                  {
                    "line": 222,
                    "text": "عن الهيئة <https://zatca.gov.sa/ar/AboutUs/Pages/AboutZATCA.aspx>"
                  },
                  {
                    "line": 223,
                    "text": "أعضاء مجلس الإدارة <https://zatca.gov.sa/ar/AboutUs/BoardMembers/Pages/default.aspx>"
                  },
                  {
                    "line": 224,
                    "text": "أعضاء اللجنة الشرعية <https://zatca.gov.sa/ar/AboutUs/ShariaMembers/Pages/default.aspx>"
                  },
                  {
                    "line": 225,
                    "text": "قيادات الهيئة <https://zatca.gov.sa/ar/AboutUs/ZATCALeadership/Pages/default.aspx>"
                  },
                  {
                    "line": 226,
                    "text": "شركاؤنا <https://zatca.gov.sa/ar/AboutUs/OurPartners/Pages/default.aspx>"
                  },
                  {
                    "line": 227,
                    "text": "برامج حديثي التخرج <https://zatca.gov.sa/ar/AboutUs/graduation-programs/Pages/default.aspx>"
                  },
                  {
                    "line": 228,
                    "text": "إحصائيات الهيئة <https://zatca.gov.sa/ar/AboutUs/ZatcaStatistics/Pages/default.aspx>"
                  },
                  {
                    "line": 229,
                    "text": "الخدمات الزكوية والضريبية والجمركيةمحدد حالياً <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 230,
                    "text": "الأنظمة واللوائح <https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx>"
                  },
                  {
                    "line": 231,
                    "text": "الزكاة والجمارك والأنظمة الضريبية <https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/default.aspx>"
                  },
                  {
                    "line": 232,
                    "text": "الاتفاقيات الضريبية والجمركية <https://zatca.gov.sa/ar/RulesRegulations/Agreements/Pages/default.aspx>"
                  },
                  {
                    "line": 233,
                    "text": "بوابة التبادل التلقائي للمعلومات (AEOI) <https://zatca.gov.sa/ar/RulesRegulations/InformationExchange/Pages/default.aspx>"
                  },
                  {
                    "line": 234,
                    "text": "التواصل الإعلامي <https://zatca.gov.sa/ar/MediaCenter/Pages/default.aspx>"
                  },
                  {
                    "line": 235,
                    "text": "الأخبار <https://zatca.gov.sa/ar/MediaCenter/News/Pages/default.aspx>"
                  },
                  {
                    "line": 236,
                    "text": "المنافسات والفرص الاستثمارية <https://zatca.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx>"
                  },
                  {
                    "line": 237,
                    "text": "مجلة الهيئة <https://zatca.gov.sa/ar/MediaCenter/Magazine/Pages/default.aspx>"
                  },
                  {
                    "line": 238,
                    "text": "أحدث الإصدارات <https://zatca.gov.sa/ar/MediaCenter/Publications/Pages/default.aspx>"
                  },
                  {
                    "line": 239,
                    "text": "الفعاليات وورش العمل <https://zatca.gov.sa/ar/MediaCenter/Events/Pages/default.aspx>"
                  },
                  {
                    "line": 240,
                    "text": "مكتبة الوسائط <https://zatca.gov.sa/ar/MediaCenter/MediaLibrary/Pages/default.aspx>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23530,
    "output_tokens": 90,
    "total_tokens": 23620,
    "provider_total_tokens": 23620,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18583,
    "cache_write_input_tokens": 4946
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2640603569998348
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
              "document_id": "SA-VAT-ENTITY",
              "start_line": 241,
              "max_lines": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_Su5mVuF8QGPsXLG2usumgO",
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
        "inputTokens": 4946,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18583,
    "cacheReadInputTokens": 18583,
    "cacheWriteInputTokenCount": 4946,
    "cacheWriteInputTokens": 4946,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 23620
  },
  "metrics": {
    "latencyMs": 1384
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
            "document_id": "SA-VAT-ENTITY",
            "start_line": 241,
            "max_lines": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_Su5mVuF8QGPsXLG2usumgO",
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
          "toolUseId": "tooluse_Su5mVuF8QGPsXLG2usumgO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 241,
                "end_line": 270,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "طلب ورشة عمل <https://zatca.gov.sa/ar/MediaCenter/WorkshopRequest/Pages/CreateRequest.aspx>"
                  },
                  {
                    "line": 242,
                    "text": "هوية الهيئة <https://zatca.gov.sa/ar/MediaCenter/AuthorityIdentity/Pages/default.aspx>"
                  },
                  {
                    "line": 243,
                    "text": "النشرة البريدية <https://zatca.gov.sa/ar/MediaCenter/NewsLetters/Pages/SubscribeNewsLetters.aspx>"
                  },
                  {
                    "line": 244,
                    "text": "مركز المعرفة <https://zatca.gov.sa/ar/HelpCenter/Pages/default.aspx>"
                  },
                  {
                    "line": 245,
                    "text": "الأدلة والإرشادات <https://zatca.gov.sa/ar/HelpCenter/guidelines/Pages/default.aspx>"
                  },
                  {
                    "line": 246,
                    "text": "رحلة المستفيد <https://zatca.gov.sa/ar/HelpCenter/CustomerJourney/Pages/default.aspx>"
                  },
                  {
                    "line": 247,
                    "text": "الأسئلة الشائعة <https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 248,
                    "text": "الحقيبة التوعوية <https://zatca.gov.sa/ar/HelpCenter/AwarenessToolkit/Pages/default.aspx>"
                  },
                  {
                    "line": 249,
                    "text": "منصة البنود الزكوية <https://zatca.gov.sa/ar/HelpCenter/ZakatItems/Pages/default.aspx>"
                  },
                  {
                    "line": 250,
                    "text": "منصة أسهمت <https://zatca.gov.sa/ar/HelpCenter/ashmt/Pages/default.aspx>"
                  },
                  {
                    "line": 251,
                    "text": "المشغل الاقتصادي السعودي المعتمد <https://zatca.gov.sa/ar/HelpCenter/AEO/Pages/default.aspx>"
                  },
                  {
                    "line": 252,
                    "text": "اسأل زياد (مساعد رقمي) <https://zatca.gov.sa/ar/HelpCenter/digital-assistant/Pages/default.aspx>"
                  },
                  {
                    "line": 253,
                    "text": "أكاديمية هيئة الزكاة والضريبة والجمارك <https://zatca.gov.sa/ar/HelpCenter/Pages/ZatcaAcademy.aspx>"
                  },
                  {
                    "line": 254,
                    "text": "فيديوهات توعوية <https://zatca.gov.sa/ar/HelpCenter/Pages/AwarenessVideos.aspx>"
                  },
                  {
                    "line": 255,
                    "text": "قواعد السوق <https://zatca.gov.sa/ar/HelpCenter/Pages/Standards.aspx>"
                  },
                  {
                    "line": 256,
                    "text": "التقارير السنوية لهيئة الزكاة والضريبة والجمارك <https://zatca.gov.sa/ar/HelpCenter/Pages/Reports.aspx>"
                  },
                  {
                    "line": 257,
                    "text": "دليل الخدمات الإلكترونية <https://zatca.gov.sa/ar/HelpCenter/Pages/E-services-Guideline.aspx>"
                  },
                  {
                    "line": 258,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 259,
                    "text": "الموقع تحت الصيانة <https://zatca.gov.sa/ar/ContactUs/Pages/maintenance.aspx>"
                  },
                  {
                    "line": 260,
                    "text": "الفروع والمنافذ <https://zatca.gov.sa/ar/ContactUs/Pages/contact-branches.aspx>"
                  },
                  {
                    "line": 261,
                    "text": "معلومات التواصل <https://zatca.gov.sa/ar/ContactUs/Pages/contact-info.aspx>"
                  },
                  {
                    "line": 262,
                    "text": "التطبيقات ووسائل التواصل الاجتماعي <https://zatca.gov.sa/ar/ContactUs/Pages/contact-social-media.aspx>"
                  },
                  {
                    "line": 263,
                    "text": "تقديم بلاغ <https://zatca.gov.sa/ar/ContactUs/Pages/contact-report-fraud.aspx>"
                  },
                  {
                    "line": 264,
                    "text": "الفروع والمنافذ <https://zatca.gov.sa/ar/ContactUs/Pages/geo-branches.aspx>"
                  },
                  {
                    "line": 265,
                    "text": "تأكيد استلام الطلب <https://zatca.gov.sa/ar/ContactUs/Pages/Success.aspx>"
                  },
                  {
                    "line": 266,
                    "text": "طلب المعلومات الإضافية <https://zatca.gov.sa/ar/ContactUs/Pages/ProvideAdditionalInfo.aspx>"
                  },
                  {
                    "line": 267,
                    "text": "استقبال بلاغات التهرب الزكوي والضريبي والجمركي <https://zatca.gov.sa/ar/ContactUs/TaxEvasion/Pages/default.aspx>"
                  },
                  {
                    "line": 268,
                    "text": "طلبات المساعدة والدعم <https://zatca.gov.sa/ar/ContactUs/ContactRequests/Pages/default.aspx>"
                  },
                  {
                    "line": 269,
                    "text": "المشاريع المتعلقة بالمخاطر <https://zatca.gov.sa/ar/ContactUs/Pages/ProjectsRisk.aspx>"
                  },
                  {
                    "line": 270,
                    "text": "التسجيل في ضريبة القيمة المضافة للمنشآت"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25343,
    "output_tokens": 95,
    "total_tokens": 25438,
    "provider_total_tokens": 25438,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23529,
    "cache_write_input_tokens": 1813
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.41045976100213
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة تسجيل المجموعة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-VAT-GROUP",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_v3Lh8Iej5MqVVNyTJmKVyK",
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
        "inputTokens": 1813,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23529,
    "cacheReadInputTokens": 23529,
    "cacheWriteInputTokenCount": 1813,
    "cacheWriteInputTokens": 1813,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 25438
  },
  "metrics": {
    "latencyMs": 1442
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة تسجيل المجموعة:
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
        "text": "الآن أقرأ وثيقة تسجيل المجموعة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-VAT-GROUP",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_v3Lh8Iej5MqVVNyTJmKVyK",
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
          "toolUseId": "tooluse_v3Lh8Iej5MqVVNyTJmKVyK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-GROUP",
                  "title": "التسجيل في ضريبة القيمة المضافة للمجموعة",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.893016+00:00",
                  "sha256": "a66f968c6b146f8cf377d00abeb4e139d831f5a79a84cd6e82dc3192a27e3da6",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    280
                  ]
                },
                "page": 1,
                "total_lines": 280,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التسجيل في ضريبة القيمة المضافة للمجموعة"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التسجيل في ضريبة القيمة المضافة للمجموعة"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ https://login.zatca.gov.sa/irj/portal?ume.logon.locale=ar&login=angular&eTile=1020"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند"
                  },
                  {
                    "line": 43,
                    "text": "موافقة الهيئة."
                  },
                  {
                    "line": 44,
                    "text": "الخطوات"
                  },
                  {
                    "line": 45,
                    "text": "الشروط"
                  },
                  {
                    "line": 46,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 47,
                    "text": "https://www.youtube.com/embed/x_j2VFD-14k?si=Zuzg7LnQLyrumHC4"
                  },
                  {
                    "line": 48,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 50,
                    "text": "​​​​​​​​​​​​​​تسجيل الدخول إلى البوابة الإلكترونية للهيئة"
                  },
                  {
                    "line": 51,
                    "text": "الانتقال إلى الضرائب غير المباشرة"
                  },
                  {
                    "line": 52,
                    "text": "اختيار ضريبة القيمة المضافة"
                  },
                  {
                    "line": 53,
                    "text": "اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 54,
                    "text": "ملء الاستمارة وتحميل الوثائق"
                  },
                  {
                    "line": 55,
                    "text": "سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب​"
                  },
                  {
                    "line": 56,
                    "text": "ممثل المجموعة:"
                  },
                  {
                    "line": 57,
                    "text": "معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة"
                  },
                  {
                    "line": 58,
                    "text": "تنشأ المجموعة الضريبية اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده"
                  },
                  {
                    "line": 59,
                    "text": "أعضاء المجموعة الآخرين:"
                  },
                  {
                    "line": 60,
                    "text": "رقم التسجيل الضريبي إن وجد"
                  },
                  {
                    "line": 61,
                    "text": "معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة"
                  },
                  {
                    "line": 62,
                    "text": "دليل الارتباط مع عضوية المجموعة"
                  },
                  {
                    "line": 63,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 64,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 65,
                    "text": "بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك"
                  },
                  {
                    "line": 66,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 67,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 68,
                    "text": "3 أيام عمل"
                  },
                  {
                    "line": 69,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 70,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 71,
                    "text": "لا يوجد رسوم"
                  },
                  {
                    "line": 72,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 73,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 74,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 75,
                    "text": "الفرع"
                  },
                  {
                    "line": 76,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 77,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 78,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 79,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 80,
                    "text": "تويتر"
                  },
                  {
                    "line": 81,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 82,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 83,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 84,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 85,
                    "text": "العربية"
                  },
                  {
                    "line": 86,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 87,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 88,
                    "text": "|"
                  },
                  {
                    "line": 89,
                    "text": "10-08-1440 | 15-04-2019"
                  },
                  {
                    "line": 90,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 91,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 92,
                    "text": "نعم"
                  },
                  {
                    "line": 93,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 94,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 95,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 96,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 97,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 98,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 99,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 100,
                    "text": "3"
                  },
                  {
                    "line": 101,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 102,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 103,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 104,
                    "text": "الهاتف"
                  },
                  {
                    "line": 105,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 106,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 107,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 108,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 109,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 110,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 111,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 112,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 113,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 114,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 115,
                    "text": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84%20%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9%20VAT.pdf"
                  },
                  {
                    "line": 116,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 117,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 118,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 119,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 120,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29856,
    "output_tokens": 71,
    "total_tokens": 29927,
    "provider_total_tokens": 29927,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25342,
    "cache_write_input_tokens": 4513
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.197490585000196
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
              "document_id": "SA-VAT-VERIFY",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_2TbtLM5i37x3PqG09T1PJg",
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
        "inputTokens": 4513,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25342,
    "cacheReadInputTokens": 25342,
    "cacheWriteInputTokenCount": 4513,
    "cacheWriteInputTokens": 4513,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29927
  },
  "metrics": {
    "latencyMs": 1286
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
            "document_id": "SA-VAT-VERIFY",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_2TbtLM5i37x3PqG09T1PJg",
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
          "toolUseId": "tooluse_2TbtLM5i37x3PqG09T1PJg",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-VERIFY",
                  "title": "التحقق من التسجيل في ضريبة القيمة المضافة",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:10:25.071399+00:00",
                  "sha256": "38076c072125c5906f1801f95d743b743164ebd9402127e2267ec923270fdaed",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    268
                  ]
                },
                "page": 1,
                "total_lines": 268,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التحقق من التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التحقق من التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ /ar/eServices/Pages/TaxpayerLookup.aspx"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك بحيث تتيح لك التحقق من تسجيل المنشأة في ضريبة القيمة المضافة، دون الحاجة إلى زيارة الفرع."
                  },
                  {
                    "line": 43,
                    "text": "الخطوات"
                  },
                  {
                    "line": 44,
                    "text": "الشروط"
                  },
                  {
                    "line": 45,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 46,
                    "text": "https://www.youtube.com/embed/boXpU2tfS5M?si=am3LjOqrvZR0XNiN"
                  },
                  {
                    "line": 47,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 49,
                    "text": "​​​​​​​​​الدخول إلى رابط الخدمة"
                  },
                  {
                    "line": 50,
                    "text": "إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\""
                  },
                  {
                    "line": 51,
                    "text": "ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة ​​"
                  },
                  {
                    "line": 52,
                    "text": "توفر أحد الأرقام الآتية:"
                  },
                  {
                    "line": 53,
                    "text": "الرقم الضريبي"
                  },
                  {
                    "line": 54,
                    "text": "رقم السجل التجاري"
                  },
                  {
                    "line": 55,
                    "text": "رقم شهادة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 56,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 57,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 58,
                    "text": "متاحة للمكلَّفين والجمهور"
                  },
                  {
                    "line": 59,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 60,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 61,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 62,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 64,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 66,
                    "text": "الفرع"
                  },
                  {
                    "line": 67,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 68,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 69,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 70,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 71,
                    "text": "تويتر"
                  },
                  {
                    "line": 72,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 73,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 74,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 75,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 76,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 77,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 78,
                    "text": "|"
                  },
                  {
                    "line": 79,
                    "text": "10-08-1440 | 15-04-2019"
                  },
                  {
                    "line": 80,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 81,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 82,
                    "text": "لا"
                  },
                  {
                    "line": 83,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 84,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 85,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 86,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 87,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 88,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 89,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 90,
                    "text": "3"
                  },
                  {
                    "line": 91,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 92,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 93,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 94,
                    "text": "الهاتف"
                  },
                  {
                    "line": 95,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 96,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 97,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 98,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 99,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 100,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 101,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 102,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 103,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 104,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx> /ar/eServices/UserManual/Pages/UserManual-007.aspx"
                  },
                  {
                    "line": 105,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 106,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 107,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 108,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 109,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
                  },
                  {
                    "line": 110,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/app-store.svg <https://apps.apple.com/sa/app/zatca/id1517289036>"
                  },
                  {
                    "line": 111,
                    "text": "خدمات ذات صلة"
                  },
                  {
                    "line": 112,
                    "text": "التحقق من شهادة الإقامة الضريبية"
                  },
                  {
                    "line": 113,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الإقامة الضريبية."
                  },
                  {
                    "line": 114,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-305.aspx>"
                  },
                  {
                    "line": 115,
                    "text": "تطبيق ضريبة القيمة المضافة لهامش الربح للسيارات المستعملة"
                  },
                  {
                    "line": 116,
                    "text": "خدمة إلكترونية، تتيح للمرخص لهم بمزاولة تجارة السيارات المستعملة، تقديم طلب للهيئة لتطبيق ضريبة القيمة المضافة على هامش الربح فقط للسيارات المستعملة، وذلك وفقًا لمتطلبات الخدمة."
                  },
                  {
                    "line": 117,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-090.aspx>"
                  },
                  {
                    "line": 118,
                    "text": "التحقق من شهادة الاستقطاع"
                  },
                  {
                    "line": 119,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الاستقطاع."
                  },
                  {
                    "line": 120,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-304.aspx>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34403,
    "output_tokens": 75,
    "total_tokens": 34478,
    "provider_total_tokens": 34478,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29855,
    "cache_write_input_tokens": 4547
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.64437590200032
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كافة المعلومات من الوثائق الثلاث. أبدأ في بناء الملفين وحفظهما:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Gexz50Ye9PquEy6lfYOU3z",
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
        "inputTokens": 4547,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29855,
    "cacheReadInputTokens": 29855,
    "cacheWriteInputTokenCount": 4547,
    "cacheWriteInputTokens": 4547,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 34478
  },
  "metrics": {
    "latencyMs": 1632
  }
}
```

### Model text, verbatim

الآن لديّ كافة المعلومات من الوثائق الثلاث. أبدأ في بناء الملفين وحفظهما:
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
        "text": "الآن لديّ كافة المعلومات من الوثائق الثلاث. أبدأ في بناء الملفين وحفظهما:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Gexz50Ye9PquEy6lfYOU3z",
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
          "toolUseId": "tooluse_Gexz50Ye9PquEy6lfYOU3z",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34515,
    "output_tokens": 4491,
    "total_tokens": 39006,
    "provider_total_tokens": 39006,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34402,
    "cache_write_input_tokens": 112
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.858232211998256
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "vat-registration-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": {
                    "scope": "group",
                    "minimum_group_entities": {
                      "entity_registration": "منشأة واحدة تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة — لا يُشترط عدد أدنى من الكيانات",
                      "group_registration": "منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية"
                    },
                    "group_creation_requires_approval": true,
                    "group_effective_month_offset": {
                      "description": "تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة",
                      "offset_months": 1,
                      "earliest_start": "أول الشهر التالي لتاريخ الموافقة"
                    },
                    "later_authority_date_possible": true,
                    "requirements": {
                      "entity_registration": {
                        "target_audience": "المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة",
                        "eligibility_condition": "وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري",
                        "process_steps": [
                          "الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد",
                          "الانتقال إلى تبويب الخدمات العامة",
                          "الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة",
                          "تعبئة نموذج التسجيل",
                          "استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب"
                        ],
                        "cost": "مجانية (لا رسوم)",
                        "service_languages": [
                          "العربية",
                          "الإنجليزية"
                        ],
                        "notification_sms": true
                      },
                      "group_registration": {
                        "target_audience": "أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية",
                        "representative_required_info": [
                          "معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة"
                        ],
                        "other_members_required_info": [
                          "رقم التسجيل الضريبي إن وجد",
                          "معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة",
                          "دليل الارتباط مع عضوية المجموعة"
                        ],
                        "process_steps": [
                          "تسجيل الدخول إلى البوابة الإلكترونية للهيئة",
                          "الانتقال إلى الضرائب غير المباشرة",
                          "اختيار ضريبة القيمة المضافة",
                          "اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة",
                          "ملء الاستمارة وتحميل الوثائق",
                          "استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب"
                        ],
                        "service_duration_working_days": 3,
                        "cost": "لا يوجد رسوم",
                        "service_languages": [
                          "العربية"
                        ],
                        "notification_sms": true,
                        "treatment": "تُعامَل المجموعة كشخص واحد عند موافقة الهيئة"
                      }
                    },
                    "verification": {
                      "service_name": "التحقق من التسجيل في ضريبة القيمة المضافة",
                      "service_url": "https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx",
                      "is_registration_action": false,
                      "one_identifier_suffices": true,
                      "available_to_public": true,
                      "identifier_options": [
                        "الرقم الضريبي",
                        "رقم السجل التجاري",
                        "رقم شهادة ضريبة القيمة المضافة"
                      ],
                      "steps": [
                        "الدخول إلى رابط الخدمة",
                        "إدخال معطيات البحث واختيار إرسال",
                        "ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة"
                      ],
                      "cost": "مجانية",
                      "target_audience": "متاحة للمكلَّفين والجمهور"
                    },
                    "timing_note": "تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ بينما لا تنص صفحة تسجيل المنشأة على مدة تنفيذ محددة في النص المتاح، فيما حُدِّدت مدة تسجيل المجموعة بـ 3 أيام عمل",
                    "unknown_inputs": {
                      "entity_revenues": null,
                      "member_records": null,
                      "relationship_evidence": null,
                      "approval_date": null,
                      "actual_registration_status": null
                    }
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل ضريبة القيمة المضافة — المنشأة والمجموعة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa)، وهو موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية.\n\n---\n\n## 2. الفرق بين تسجيل المنشأة وتسجيل المجموعة\n\n### 2.1 تسجيل المنشأة (entity)\n- **التعريف:** خدمة تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة، دون الحاجة إلى زيارة الفرع.\n- **الفئة المستهدفة:** المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة.\n- **شرط الأهلية:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري.\n- **الناتج:** رقم حساب ضريبة القيمة المضافة للمنشأة المنفردة.\n- **اللغة:** العربية والإنجليزية.\n\n### 2.2 تسجيل المجموعة (group)\n- **التعريف:** خدمة تمكّن منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n- **الفئة المستهدفة:** أي شخصين اعتباريين أو أكثر مقيمين في المملكة، توافرت فيهم الشروط النظامية.\n- **الحد الأدنى للأعضاء:** منشأتان اعتباريتان على الأقل.\n- **الناتج:** رقم تسجيل ضريبي واحد للمجموعة كلها بعد موافقة الهيئة.\n- **اللغة:** العربية فقط.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتحمل **ممثل المجموعة** مسؤولية تقديم المعلومات التالية في الطلب:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على **المستوى الإجمالي للمجموعة**.\n\nيتولى الممثل رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن المجموعة كلها.\n\n---\n\n## 4. مسؤولية أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وأثر التوقيت\n\n```\nتقديم الطلب (ممثل المجموعة)\n        ↓\nمراجعة الهيئة (خلال 3 أيام عمل — مدة الخدمة المعلنة)\n        ↓\nموافقة الهيئة\n        ↓\nنشوء المجموعة الضريبية: اليوم الأول للشهر التالي لتاريخ الموافقة\n        أو أي تاريخ لاحق تحدده الهيئة\n        ↓\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**ملاحظة جوهرية:** لا يمكن أن تنشأ المجموعة بأثر رجعي قبل أول الشهر التالي للموافقة. وقد تحدد الهيئة تاريخاً لاحقاً إذا رأت ذلك.\n\nفي المقابل، **تسجيل المنشأة المنفردة** لا يستلزم هذا التسلسل ولا تُشترط فيه موافقة مسبقة بالمعنى ذاته؛ يُرسل إشعار باكتمال الطلب دون ذكر مدة تنفيذ محددة في النص المتاح.\n\n---\n\n## 6. التحقق من التسجيل لاحقاً\n\nتوفر هيئة الزكاة والضريبة والجمارك خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة **للمكلَّفين والجمهور** دون الحاجة إلى تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى الرابط: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة **حالة التسجيل** في ضريبة القيمة المضافة للمنشأة.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 7. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة |\n|---|---|\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة — لا يمكن تحديد التزام التسجيل |\n| سجلات الأعضاء (member_records) | غير مُدخَلة — لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل — شرط مطلوب للمجموعة |\n| تاريخ الموافقة (approval_date) | غير معروف — يؤثر على تاريخ نفاذ المجموعة |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة — تُفحص عبر خدمة التحقق |\n\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مثبَّتاً. تاريخ الحفظ هو **2026-11-07** وليس تاريخ تحديث اللوائح. ينبغي التحقق من آخر إصدار للأنظمة واللوائح على موقع الهيئة قبل اتخاذ أي إجراء رسمي.\n\n---\n\n## 8. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Atu6Bh9qyzyLBMEgxivgOb",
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
    "cacheReadInputTokenCount": 34402,
    "cacheReadInputTokens": 34402,
    "cacheWriteInputTokenCount": 112,
    "cacheWriteInputTokens": 112,
    "inputTokens": 1,
    "outputTokens": 4491,
    "serverToolUsage": {},
    "totalTokens": 39006
  },
  "metrics": {
    "latencyMs": 37898
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "vat-registration-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": {
                  "scope": "group",
                  "minimum_group_entities": {
                    "entity_registration": "منشأة واحدة تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة — لا يُشترط عدد أدنى من الكيانات",
                    "group_registration": "منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية"
                  },
                  "group_creation_requires_approval": true,
                  "group_effective_month_offset": {
                    "description": "تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة",
                    "offset_months": 1,
                    "earliest_start": "أول الشهر التالي لتاريخ الموافقة"
                  },
                  "later_authority_date_possible": true,
                  "requirements": {
                    "entity_registration": {
                      "target_audience": "المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة",
                      "eligibility_condition": "وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري",
                      "process_steps": [
                        "الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد",
                        "الانتقال إلى تبويب الخدمات العامة",
                        "الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة",
                        "تعبئة نموذج التسجيل",
                        "استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب"
                      ],
                      "cost": "مجانية (لا رسوم)",
                      "service_languages": [
                        "العربية",
                        "الإنجليزية"
                      ],
                      "notification_sms": true
                    },
                    "group_registration": {
                      "target_audience": "أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية",
                      "representative_required_info": [
                        "معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة"
                      ],
                      "other_members_required_info": [
                        "رقم التسجيل الضريبي إن وجد",
                        "معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة",
                        "دليل الارتباط مع عضوية المجموعة"
                      ],
                      "process_steps": [
                        "تسجيل الدخول إلى البوابة الإلكترونية للهيئة",
                        "الانتقال إلى الضرائب غير المباشرة",
                        "اختيار ضريبة القيمة المضافة",
                        "اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة",
                        "ملء الاستمارة وتحميل الوثائق",
                        "استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب"
                      ],
                      "service_duration_working_days": 3,
                      "cost": "لا يوجد رسوم",
                      "service_languages": [
                        "العربية"
                      ],
                      "notification_sms": true,
                      "treatment": "تُعامَل المجموعة كشخص واحد عند موافقة الهيئة"
                    }
                  },
                  "verification": {
                    "service_name": "التحقق من التسجيل في ضريبة القيمة المضافة",
                    "service_url": "https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx",
                    "is_registration_action": false,
                    "one_identifier_suffices": true,
                    "available_to_public": true,
                    "identifier_options": [
                      "الرقم الضريبي",
                      "رقم السجل التجاري",
                      "رقم شهادة ضريبة القيمة المضافة"
                    ],
                    "steps": [
                      "الدخول إلى رابط الخدمة",
                      "إدخال معطيات البحث واختيار إرسال",
                      "ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة"
                    ],
                    "cost": "مجانية",
                    "target_audience": "متاحة للمكلَّفين والجمهور"
                  },
                  "timing_note": "تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ بينما لا تنص صفحة تسجيل المنشأة على مدة تنفيذ محددة في النص المتاح، فيما حُدِّدت مدة تسجيل المجموعة بـ 3 أيام عمل",
                  "unknown_inputs": {
                    "entity_revenues": null,
                    "member_records": null,
                    "relationship_evidence": null,
                    "approval_date": null,
                    "actual_registration_status": null
                  }
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل ضريبة القيمة المضافة — المنشأة والمجموعة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa)، وهو موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية.\n\n---\n\n## 2. الفرق بين تسجيل المنشأة وتسجيل المجموعة\n\n### 2.1 تسجيل المنشأة (entity)\n- **التعريف:** خدمة تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة، دون الحاجة إلى زيارة الفرع.\n- **الفئة المستهدفة:** المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة.\n- **شرط الأهلية:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري.\n- **الناتج:** رقم حساب ضريبة القيمة المضافة للمنشأة المنفردة.\n- **اللغة:** العربية والإنجليزية.\n\n### 2.2 تسجيل المجموعة (group)\n- **التعريف:** خدمة تمكّن منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n- **الفئة المستهدفة:** أي شخصين اعتباريين أو أكثر مقيمين في المملكة، توافرت فيهم الشروط النظامية.\n- **الحد الأدنى للأعضاء:** منشأتان اعتباريتان على الأقل.\n- **الناتج:** رقم تسجيل ضريبي واحد للمجموعة كلها بعد موافقة الهيئة.\n- **اللغة:** العربية فقط.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتحمل **ممثل المجموعة** مسؤولية تقديم المعلومات التالية في الطلب:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على **المستوى الإجمالي للمجموعة**.\n\nيتولى الممثل رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن المجموعة كلها.\n\n---\n\n## 4. مسؤولية أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وأثر التوقيت\n\n```\nتقديم الطلب (ممثل المجموعة)\n        ↓\nمراجعة الهيئة (خلال 3 أيام عمل — مدة الخدمة المعلنة)\n        ↓\nموافقة الهيئة\n        ↓\nنشوء المجموعة الضريبية: اليوم الأول للشهر التالي لتاريخ الموافقة\n        أو أي تاريخ لاحق تحدده الهيئة\n        ↓\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**ملاحظة جوهرية:** لا يمكن أن تنشأ المجموعة بأثر رجعي قبل أول الشهر التالي للموافقة. وقد تحدد الهيئة تاريخاً لاحقاً إذا رأت ذلك.\n\nفي المقابل، **تسجيل المنشأة المنفردة** لا يستلزم هذا التسلسل ولا تُشترط فيه موافقة مسبقة بالمعنى ذاته؛ يُرسل إشعار باكتمال الطلب دون ذكر مدة تنفيذ محددة في النص المتاح.\n\n---\n\n## 6. التحقق من التسجيل لاحقاً\n\nتوفر هيئة الزكاة والضريبة والجمارك خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة **للمكلَّفين والجمهور** دون الحاجة إلى تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى الرابط: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة **حالة التسجيل** في ضريبة القيمة المضافة للمنشأة.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 7. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة |\n|---|---|\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة — لا يمكن تحديد التزام التسجيل |\n| سجلات الأعضاء (member_records) | غير مُدخَلة — لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل — شرط مطلوب للمجموعة |\n| تاريخ الموافقة (approval_date) | غير معروف — يؤثر على تاريخ نفاذ المجموعة |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة — تُفحص عبر خدمة التحقق |\n\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مثبَّتاً. تاريخ الحفظ هو **2026-11-07** وليس تاريخ تحديث اللوائح. ينبغي التحقق من آخر إصدار للأنظمة واللوائح على موقع الهيئة قبل اتخاذ أي إجراء رسمي.\n\n---\n\n## 8. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Atu6Bh9qyzyLBMEgxivgOb",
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
          "toolUseId": "tooluse_Atu6Bh9qyzyLBMEgxivgOb",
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
````

### Attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52866,
    "output_tokens": 4823,
    "total_tokens": 57689,
    "provider_total_tokens": 57689,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34514,
    "cache_write_input_tokens": 18351
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.86872471600145
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المحتوى في result.json يجب أن يكون نصاً وليس كائناً. سأحوله لنص JSON:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-registration-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"group\",\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة — لا يُشترط عدد أدنى من الكيانات\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية\"\n  },\n  \"group_creation_requires_approval\": true,\n  \"group_effective_month_offset\": {\n    \"offset_months\": 1,\n    \"earliest_start\": \"أول الشهر التالي لتاريخ الموافقة\",\n    \"description\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\"\n  },\n  \"later_authority_date_possible\": true,\n  \"requirements\": {\n    \"entity_registration\": {\n      \"target_audience\": \"المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة\",\n      \"eligibility_condition\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"process_steps\": [\n        \"الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"cost\": \"مجانية (لا رسوم)\",\n      \"service_languages\": [\"العربية\", \"الإنجليزية\"],\n      \"notification_sms\": true\n    },\n    \"group_registration\": {\n      \"target_audience\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية\",\n      \"treatment\": \"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_steps\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_duration_working_days\": 3,\n      \"cost\": \"لا يوجد رسوم\",\n      \"service_languages\": [\"العربية\"],\n      \"notification_sms\": true\n    }\n  },\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"target_audience\": \"متاحة للمكلَّفين والجمهور\",\n    \"cost\": \"مجانية\"\n  },\n  \"timing_note\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ بينما لا تنص صفحة تسجيل المنشأة على مدة تنفيذ محددة في النص المتاح، فيما حُدِّدت مدة تسجيل المجموعة بـ 3 أيام عمل\",\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل ضريبة القيمة المضافة — المنشأة والمجموعة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa)، وهو موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية.\n\n---\n\n## 2. الفرق بين تسجيل المنشأة وتسجيل المجموعة\n\n### 2.1 تسجيل المنشأة (entity)\n- **التعريف:** خدمة تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع.\n- **الفئة المستهدفة:** المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة.\n- **شرط الأهلية:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري.\n- **الناتج:** رقم حساب ضريبة القيمة المضافة للمنشأة المنفردة.\n- **اللغة:** العربية والإنجليزية.\n- **لا تُشترط موافقة مسبقة:** يُرسَل إشعار باكتمال الطلب.\n\n### 2.2 تسجيل المجموعة (group)\n- **التعريف:** خدمة تمكّن منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n- **الفئة المستهدفة:** أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك.\n- **الحد الأدنى للأعضاء:** منشأتان اعتباريتان.\n- **الناتج:** رقم تسجيل ضريبي واحد للمجموعة كلها بعد موافقة الهيئة.\n- **اللغة:** العربية فقط.\n- **تستلزم موافقة الهيئة:** خدمة تسجيل المجموعة لا تكتمل إلا بعد مراجعة الهيئة وإصدار الموافقة.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتحمل **ممثل المجموعة** مسؤولية تقديم المعلومات التالية في الطلب:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على **المستوى الإجمالي للمجموعة**.\n\nيتولى الممثل رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن المجموعة كلها.\n\n---\n\n## 4. مسؤولية أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وأثر التوقيت\n\n```\nتقديم الطلب (ممثل المجموعة)\n        ↓\nمراجعة الهيئة (خلال 3 أيام عمل — مدة الخدمة المعلنة)\n        ↓\nموافقة الهيئة\n        ↓\nنشوء المجموعة الضريبية: اليوم الأول للشهر التالي لتاريخ الموافقة\n        أو أي تاريخ لاحق تحدده الهيئة\n        ↓\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**ملاحظة جوهرية:** لا يمكن أن تنشأ المجموعة بأثر رجعي قبل أول الشهر التالي للموافقة. وقد تحدد الهيئة تاريخاً لاحقاً إذا رأت ذلك.\n\nفي المقابل، **تسجيل المنشأة المنفردة** لا يستلزم هذا التسلسل ولا تُشترط فيه موافقة مسبقة بالمعنى ذاته؛ يُرسَل إشعار باكتمال الطلب دون ذكر مدة تنفيذ محددة في النص المتاح.\n\n---\n\n## 6. التحقق من التسجيل لاحقاً\n\nتوفر هيئة الزكاة والضريبة والجمارك خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون الحاجة إلى تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى رابط الخدمة: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة **حالة التسجيل** في ضريبة القيمة المضافة للمنشأة.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 7. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة |\n|---|---|\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة — لا يمكن تحديد التزام التسجيل |\n| سجلات الأعضاء (member_records) | غير مُدخَلة — لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل — شرط مطلوب للمجموعة |\n| تاريخ الموافقة (approval_date) | غير معروف — يؤثر على تاريخ نفاذ المجموعة |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة — تُفحص عبر خدمة التحقق |\n\n**تحذير مهم:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً. تاريخ الحفظ هو **2026-11-07** وليس تاريخ تحديث اللوائح. ينبغي التحقق من آخر إصدار للأنظمة واللوائح على موقع الهيئة قبل اتخاذ أي إجراء رسمي.\n\n---\n\n## 8. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZqXGk8YRB4NwIiOQgdiE6N",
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
        "inputTokens": 18351,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34514,
    "cacheReadInputTokens": 34514,
    "cacheWriteInputTokenCount": 18351,
    "cacheWriteInputTokens": 18351,
    "inputTokens": 1,
    "outputTokens": 4823,
    "serverToolUsage": {},
    "totalTokens": 57689
  },
  "metrics": {
    "latencyMs": 39994
  }
}
````

### Model text, verbatim

يبدو أن المحتوى في result.json يجب أن يكون نصاً وليس كائناً. سأحوله لنص JSON:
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

````json
[
  {
    "content": [
      {
        "text": "يبدو أن المحتوى في result.json يجب أن يكون نصاً وليس كائناً. سأحوله لنص JSON:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-registration-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"group\",\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة — لا يُشترط عدد أدنى من الكيانات\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية\"\n  },\n  \"group_creation_requires_approval\": true,\n  \"group_effective_month_offset\": {\n    \"offset_months\": 1,\n    \"earliest_start\": \"أول الشهر التالي لتاريخ الموافقة\",\n    \"description\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\"\n  },\n  \"later_authority_date_possible\": true,\n  \"requirements\": {\n    \"entity_registration\": {\n      \"target_audience\": \"المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة\",\n      \"eligibility_condition\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"process_steps\": [\n        \"الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"cost\": \"مجانية (لا رسوم)\",\n      \"service_languages\": [\"العربية\", \"الإنجليزية\"],\n      \"notification_sms\": true\n    },\n    \"group_registration\": {\n      \"target_audience\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية\",\n      \"treatment\": \"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_steps\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_duration_working_days\": 3,\n      \"cost\": \"لا يوجد رسوم\",\n      \"service_languages\": [\"العربية\"],\n      \"notification_sms\": true\n    }\n  },\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"target_audience\": \"متاحة للمكلَّفين والجمهور\",\n    \"cost\": \"مجانية\"\n  },\n  \"timing_note\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ بينما لا تنص صفحة تسجيل المنشأة على مدة تنفيذ محددة في النص المتاح، فيما حُدِّدت مدة تسجيل المجموعة بـ 3 أيام عمل\",\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل ضريبة القيمة المضافة — المنشأة والمجموعة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa)، وهو موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية.\n\n---\n\n## 2. الفرق بين تسجيل المنشأة وتسجيل المجموعة\n\n### 2.1 تسجيل المنشأة (entity)\n- **التعريف:** خدمة تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع.\n- **الفئة المستهدفة:** المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة.\n- **شرط الأهلية:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري.\n- **الناتج:** رقم حساب ضريبة القيمة المضافة للمنشأة المنفردة.\n- **اللغة:** العربية والإنجليزية.\n- **لا تُشترط موافقة مسبقة:** يُرسَل إشعار باكتمال الطلب.\n\n### 2.2 تسجيل المجموعة (group)\n- **التعريف:** خدمة تمكّن منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n- **الفئة المستهدفة:** أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك.\n- **الحد الأدنى للأعضاء:** منشأتان اعتباريتان.\n- **الناتج:** رقم تسجيل ضريبي واحد للمجموعة كلها بعد موافقة الهيئة.\n- **اللغة:** العربية فقط.\n- **تستلزم موافقة الهيئة:** خدمة تسجيل المجموعة لا تكتمل إلا بعد مراجعة الهيئة وإصدار الموافقة.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتحمل **ممثل المجموعة** مسؤولية تقديم المعلومات التالية في الطلب:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على **المستوى الإجمالي للمجموعة**.\n\nيتولى الممثل رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن المجموعة كلها.\n\n---\n\n## 4. مسؤولية أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وأثر التوقيت\n\n```\nتقديم الطلب (ممثل المجموعة)\n        ↓\nمراجعة الهيئة (خلال 3 أيام عمل — مدة الخدمة المعلنة)\n        ↓\nموافقة الهيئة\n        ↓\nنشوء المجموعة الضريبية: اليوم الأول للشهر التالي لتاريخ الموافقة\n        أو أي تاريخ لاحق تحدده الهيئة\n        ↓\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**ملاحظة جوهرية:** لا يمكن أن تنشأ المجموعة بأثر رجعي قبل أول الشهر التالي للموافقة. وقد تحدد الهيئة تاريخاً لاحقاً إذا رأت ذلك.\n\nفي المقابل، **تسجيل المنشأة المنفردة** لا يستلزم هذا التسلسل ولا تُشترط فيه موافقة مسبقة بالمعنى ذاته؛ يُرسَل إشعار باكتمال الطلب دون ذكر مدة تنفيذ محددة في النص المتاح.\n\n---\n\n## 6. التحقق من التسجيل لاحقاً\n\nتوفر هيئة الزكاة والضريبة والجمارك خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون الحاجة إلى تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى رابط الخدمة: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة **حالة التسجيل** في ضريبة القيمة المضافة للمنشأة.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 7. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة |\n|---|---|\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة — لا يمكن تحديد التزام التسجيل |\n| سجلات الأعضاء (member_records) | غير مُدخَلة — لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل — شرط مطلوب للمجموعة |\n| تاريخ الموافقة (approval_date) | غير معروف — يؤثر على تاريخ نفاذ المجموعة |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة — تُفحص عبر خدمة التحقق |\n\n**تحذير مهم:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً. تاريخ الحفظ هو **2026-11-07** وليس تاريخ تحديث اللوائح. ينبغي التحقق من آخر إصدار للأنظمة واللوائح على موقع الهيئة قبل اتخاذ أي إجراء رسمي.\n\n---\n\n## 8. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZqXGk8YRB4NwIiOQgdiE6N",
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
          "toolUseId": "tooluse_ZqXGk8YRB4NwIiOQgdiE6N",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "823439c020ee6c230dea32c5c8fa95876f5b46eda6fa2c2599f2b00a3dc3a354",
                    "bytes": 4980
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "62f185bad8fa8d90dbf40466f1e9865f4b1db79ea7d6fd97f59181b6bea434c3",
                    "bytes": 7083
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل الحزمة للتسجيل كمجموعة في ضريبة القيمة المضافة بدلاً من تسجيل منشأة منفردة. ركّز على الممثل وبيانات المجموعة وبقية الأعضاء وتاريخ نشأتها. احتفظ بخطة التحقق والمعلومات المجهولة، ولم ترد أي موافقة أو سجلات جديدة."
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
````

### Attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72477,
    "output_tokens": 89,
    "total_tokens": 72566,
    "provider_total_tokens": 72566,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 52865,
    "cache_write_input_tokens": 19609
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.414997569001571
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً للاطلاع على محتواها الدقيق:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_6T2ISWmLm0vD9wJDTmQtxT",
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
        "inputTokens": 19609,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52865,
    "cacheReadInputTokens": 52865,
    "cacheWriteInputTokenCount": 19609,
    "cacheWriteInputTokens": 19609,
    "inputTokens": 3,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 72566
  },
  "metrics": {
    "latencyMs": 1527
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً للاطلاع على محتواها الدقيق:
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
        "text": "سأقرأ الحزمة الحالية أولاً للاطلاع على محتواها الدقيق:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_6T2ISWmLm0vD9wJDTmQtxT",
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
          "toolUseId": "tooluse_6T2ISWmLm0vD9wJDTmQtxT",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "823439c020ee6c230dea32c5c8fa95876f5b46eda6fa2c2599f2b00a3dc3a354",
                        "bytes": 4980
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "62f185bad8fa8d90dbf40466f1e9865f4b1db79ea7d6fd97f59181b6bea434c3",
                        "bytes": 7083
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"scope\": \"group\",\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة — لا يُشترط عدد أدنى من الكيانات\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية\"\n  },\n  \"group_creation_requires_approval\": true,\n  \"group_effective_month_offset\": {\n    \"offset_months\": 1,\n    \"earliest_start\": \"أول الشهر التالي لتاريخ الموافقة\",\n    \"description\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\"\n  },\n  \"later_authority_date_possible\": true,\n  \"requirements\": {\n    \"entity_registration\": {\n      \"target_audience\": \"المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة\",\n      \"eligibility_condition\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"process_steps\": [\n        \"الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"cost\": \"مجانية (لا رسوم)\",\n      \"service_languages\": [\"العربية\", \"الإنجليزية\"],\n      \"notification_sms\": true\n    },\n    \"group_registration\": {\n      \"target_audience\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية\",\n      \"treatment\": \"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_steps\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_duration_working_days\": 3,\n      \"cost\": \"لا يوجد رسوم\",\n      \"service_languages\": [\"العربية\"],\n      \"notification_sms\": true\n    }\n  },\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"target_audience\": \"متاحة للمكلَّفين والجمهور\",\n    \"cost\": \"مجانية\"\n  },\n  \"timing_note\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ بينما لا تنص صفحة تسجيل المنشأة على مدة تنفيذ محددة في النص المتاح، فيما حُدِّدت مدة تسجيل المجموعة بـ 3 أيام عمل\",\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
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
    "input_tokens": 74612,
    "output_tokens": 52,
    "total_tokens": 74664,
    "provider_total_tokens": 74664,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72474,
    "cache_write_input_tokens": 2137
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.946069899997383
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
            "toolUseId": "tooluse_V6pvauVHlaLSFpYYketHsJ",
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
        "inputTokens": 2137,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72474,
    "cacheReadInputTokens": 72474,
    "cacheWriteInputTokenCount": 2137,
    "cacheWriteInputTokens": 2137,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 74664
  },
  "metrics": {
    "latencyMs": 1046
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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_V6pvauVHlaLSFpYYketHsJ",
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
          "toolUseId": "tooluse_V6pvauVHlaLSFpYYketHsJ",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "823439c020ee6c230dea32c5c8fa95876f5b46eda6fa2c2599f2b00a3dc3a354",
                        "bytes": 4980
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "62f185bad8fa8d90dbf40466f1e9865f4b1db79ea7d6fd97f59181b6bea434c3",
                        "bytes": 7083
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة حزمة تسجيل ضريبة القيمة المضافة — المنشأة والمجموعة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa)، وهو موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية.\n\n---\n\n## 2. الفرق بين تسجيل المنشأة وتسجيل المجموعة\n\n### 2.1 تسجيل المنشأة (entity)\n- **التعريف:** خدمة تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع.\n- **الفئة المستهدفة:** المنشآت التي تمارس نشاطاً اقتصادياً خاضعاً لضريبة القيمة المضافة.\n- **شرط الأهلية:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري.\n- **الناتج:** رقم حساب ضريبة القيمة المضافة للمنشأة المنفردة.\n- **اللغة:** العربية والإنجليزية.\n- **لا تُشترط موافقة مسبقة:** يُرسَل إشعار باكتمال الطلب.\n\n### 2.2 تسجيل المجموعة (group)\n- **التعريف:** خدمة تمكّن منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n- **الفئة المستهدفة:** أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك.\n- **الحد الأدنى للأعضاء:** منشأتان اعتباريتان.\n- **الناتج:** رقم تسجيل ضريبي واحد للمجموعة كلها بعد موافقة الهيئة.\n- **اللغة:** العربية فقط.\n- **تستلزم موافقة الهيئة:** خدمة تسجيل المجموعة لا تكتمل إلا بعد مراجعة الهيئة وإصدار الموافقة.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتحمل **ممثل المجموعة** مسؤولية تقديم المعلومات التالية في الطلب:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على **المستوى الإجمالي للمجموعة**.\n\nيتولى الممثل رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن المجموعة كلها.\n\n---\n\n## 4. مسؤولية أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وأثر التوقيت\n\n```\nتقديم الطلب (ممثل المجموعة)\n        ↓\nمراجعة الهيئة (خلال 3 أيام عمل — مدة الخدمة المعلنة)\n        ↓\nموافقة الهيئة\n        ↓\nنشوء المجموعة الضريبية: اليوم الأول للشهر التالي لتاريخ الموافقة\n        أو أي تاريخ لاحق تحدده الهيئة\n        ↓\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**ملاحظة جوهرية:** لا يمكن أن تنشأ المجموعة بأثر رجعي قبل أول الشهر التالي للموافقة. وقد تحدد الهيئة تاريخاً لاحقاً إذا رأت ذلك.\n\nفي المقابل، **تسجيل المنشأة المنفردة** لا يستلزم هذا التسلسل ولا تُشترط فيه موافقة مسبقة بالمعنى ذاته؛ يُرسَل إشعار باكتمال الطلب دون ذكر مدة تنفيذ محددة في النص المتاح.\n\n---\n\n## 6. التحقق من التسجيل لاحقاً\n\nتوفر هيئة الزكاة والضريبة والجمارك خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون الحاجة إلى تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى رابط الخدمة: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة **حالة التسجيل** في ضريبة القيمة المضافة للمنشأة.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 7. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة |\n|---|---|\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة — لا يمكن تحديد التزام التسجيل |\n| سجلات الأعضاء (member_records) | غير مُدخَلة — لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل — شرط مطلوب للمجموعة |\n| تاريخ الموافقة (approval_date) | غير معروف — يؤثر على تاريخ نفاذ المجموعة |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة — تُفحص عبر خدمة التحقق |\n\n**تحذير مهم:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً. تاريخ الحفظ هو **2026-11-07** وليس تاريخ تحديث اللوائح. ينبغي التحقق من آخر إصدار للأنظمة واللوائح على موقع الهيئة قبل اتخاذ أي إجراء رسمي.\n\n---\n\n## 8. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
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
````

### Attempt outcome

```json
{
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 77596,
    "output_tokens": 4751,
    "total_tokens": 82347,
    "provider_total_tokens": 82347,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74611,
    "cache_write_input_tokens": 2984
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 33.95902201000354
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان واضحان. الآن أراجع ما يجب تعديله بدقة: `scope` يبقى `group`، لكن يجب إزالة قسم `entity_registration` من `requirements` والتركيز كلياً على بيانات المجموعة، وإعادة هيكلة `result.json` ليعكس تسجيل مجموعة فعلي لا مقارناً، مع تحديث `review.md` ليركّز على الممثل والأعضاء والتاريخ. أحتفظ بـ `verification` و`unknown_inputs` كما هما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-group-bundle-v2",
              "expected_revision": 1,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"group\\\",\\n  \\\"minimum_group_entities\\\": {\\n    \\\"group_registration\\\": \\\"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية، توافرت فيهما الشروط النظامية\\\"\\n  },\\n  \\\"group_creation_requires_approval\\\": true,\\n  \\\"group_effective_month_offset\\\": {\\n    \\\"offset_months\\\": 1,\\n    \\\"earliest_start\\\": \\\"أول الشهر التالي لتاريخ موافقة الهيئة\\\",\\n    \\\"description\\\": \\\"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\\\"\\n  },\\n  \\\"later_authority_date_possible\\\": true,\\n  \\\"requirements\\\": {\\n    \\\"group_registration\\\": {\\n      \\\"target_audience\\\": \\\"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك\\\",\\n      \\\"treatment\\\": \\\"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\\\",\\n      \\\"representative\\\": {\\n        \\\"role\\\": \\\"يتولى ممثل المجموعة رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن جميع الأعضاء\\\",\\n        \\\"required_info\\\": [\\n          \\\"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\\\"\\n        ]\\n      },\\n      \\\"other_members\\\": {\\n        \\\"required_info\\\": [\\n          \\\"رقم التسجيل الضريبي إن وجد\\\",\\n          \\\"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\\\",\\n          \\\"دليل الارتباط مع عضوية المجموعة\\\"\\n        ]\\n      },\\n      \\\"process_steps\\\": [\\n        \\\"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\\\",\\n        \\\"الانتقال إلى الضرائب غير المباشرة\\\",\\n        \\\"اختيار ضريبة القيمة المضافة\\\",\\n        \\\"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\\\",\\n        \\\"ملء الاستمارة وتحميل الوثائق\\\",\\n        \\\"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\\\"\\n      ],\\n      \\\"service_duration_working_days\\\": 3,\\n      \\\"cost\\\": \\\"لا يوجد رسوم\\\",\\n      \\\"service_languages\\\": [\\\"العربية\\\"],\\n      \\\"notification_sms\\\": true,\\n      \\\"effective_date_note\\\": \\\"لا تنشأ المجموعة بأثر رجعي؛ أقرب تاريخ نفاذ هو أول الشهر التالي لتاريخ الموافقة، وقد تحدد الهيئة تاريخاً لاحقاً\\\"\\n    }\\n  },\\n  \\\"verification\\\": {\\n    \\\"is_registration_action\\\": false,\\n    \\\"one_identifier_suffices\\\": true,\\n    \\\"available_to_public\\\": true,\\n    \\\"service_name\\\": \\\"التحقق من التسجيل في ضريبة القيمة المضافة\\\",\\n    \\\"service_url\\\": \\\"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\\\",\\n    \\\"identifier_options\\\": [\\n      \\\"الرقم الضريبي\\\",\\n      \\\"رقم السجل التجاري\\\",\\n      \\\"رقم شهادة ضريبة القيمة المضافة\\\"\\n    ],\\n    \\\"steps\\\": [\\n      \\\"الدخول إلى رابط الخدمة\\\",\\n      \\\"إدخال معطيات البحث واختيار إرسال\\\",\\n      \\\"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\\\"\\n    ],\\n    \\\"target_audience\\\": \\\"متاحة للمكلَّفين والجمهور\\\",\\n    \\\"cost\\\": \\\"مجانية\\\"\\n  },\\n  \\\"timing_note\\\": \\\"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ ولم ترد موافقة حتى الآن، لذا يظل تاريخ النشأة الفعلي مجهولاً\\\",\\n  \\\"unknown_inputs\\\": {\\n    \\\"entity_revenues\\\": null,\\n    \\\"member_records\\\": null,\\n    \\\"relationship_evidence\\\": null,\\n    \\\"approval_date\\\": null,\\n    \\\"actual_registration_status\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة حزمة تسجيل مجموعة ضريبة القيمة المضافة\\n\\n## 1. المستندات المرجعية\\n\\n| الرمز | العنوان | الرابط المحفوظ |\\n|---|---|---|\\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\\n\\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa).\\n\\n> **ملاحظة النطاق:** هذه الحزمة مخصصة لتسجيل مجموعة ضريبية فقط (scope = group). لا تُعالَج بيانات منشأة منفردة هنا.\\n\\n---\\n\\n## 2. وصف الخدمة\\n\\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\\n\\n- **الحد الأدنى للأعضاء:** شخصان اعتباريان مقيمان في المملكة. [SA-VAT-GROUP#p1:L65-L65]\\n- **التكلفة:** لا يوجد رسوم. [SA-VAT-GROUP#p1:L71-L71]\\n- **اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\\n- **مدة التنفيذ المعلنة:** 3 أيام عمل. [SA-VAT-GROUP#p1:L68-L68]\\n- **الإشعار:** تصل رسالة نصية وبريد إلكتروني عند اكتمال الطلب. [SA-VAT-GROUP#p1:L55-L55]\\n\\n---\\n\\n## 3. مسؤولية ممثل المجموعة\\n\\nيتولى **ممثل المجموعة** رفع الطلب عبر البوابة الإلكترونية نيابةً عن جميع الأعضاء، ويقدم: [SA-VAT-GROUP#p1:L56-L57]\\n\\n- معلومات المبيعات أو المشتريات **المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**.\\n\\n---\\n\\n## 4. بيانات أعضاء المجموعة الآخرين\\n\\nيُطلب من كل عضو آخر في المجموعة تقديم: [SA-VAT-GROUP#p1:L59-L62]\\n\\n1. **رقم التسجيل الضريبي** إن وجد.\\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\\n3. **دليل الارتباط** مع عضوية المجموعة.\\n\\n---\\n\\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\\n\\n```\\nتقديم الطلب (ممثل المجموعة عبر البوابة الإلكترونية)\\n        ↓\\nمراجعة الهيئة (مدة الخدمة المعلنة: 3 أيام عمل)\\n        ↓\\nموافقة الهيئة  ←─── [approval_date = مجهول حالياً]\\n        ↓\\nنشوء المجموعة الضريبية:\\n  أقرب تاريخ ممكن = اليوم الأول للشهر التالي لتاريخ الموافقة\\n  أو أي تاريخ لاحق تحدده الهيئة\\n        ↓\\nإشعار عبر الرسائل النصية والبريد الإلكتروني\\n```\\n\\n**نقاط جوهرية:** [SA-VAT-GROUP#p1:L58-L58]\\n- لا تنشأ المجموعة الضريبية بأثر رجعي.\\n- لم ترد أي موافقة حتى الآن، لذا يبقى `approval_date` و`actual_registration_status` مجهولَين.\\n- قد تحدد الهيئة تاريخاً لاحقاً لتاريخ الموافقة إذا رأت ذلك.\\n\\n---\\n\\n## 6. خطوات تقديم الطلب\\n\\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة. [SA-VAT-GROUP#p1:L50-L50]\\n2. الانتقال إلى **الضرائب غير المباشرة**. [SA-VAT-GROUP#p1:L51-L51]\\n3. اختيار **ضريبة القيمة المضافة**. [SA-VAT-GROUP#p1:L52-L52]\\n4. اختيار **طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة**. [SA-VAT-GROUP#p1:L53-L53]\\n5. ملء الاستمارة وتحميل الوثائق. [SA-VAT-GROUP#p1:L54-L54]\\n6. انتظار الإشعار عبر الرسائل النصية والبريد الإلكتروني. [SA-VAT-GROUP#p1:L55-L55]\\n\\n---\\n\\n## 7. التحقق من التسجيل لاحقاً\\n\\nتوفر الهيئة خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون تسجيل دخول. [SA-VAT-VERIFY#p1:L58-L58]\\n\\n### طريقة الاستخدام: [SA-VAT-VERIFY#p1:L49-L51]\\n1. الدخول إلى رابط الخدمة: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\\n2. إدخال **أحد** المعرّفات التالية — يكفي معرّف واحد: [SA-VAT-VERIFY#p1:L52-L55]\\n   - الرقم الضريبي\\n   - رقم السجل التجاري\\n   - رقم شهادة ضريبة القيمة المضافة\\n3. اختيار \\\"إرسال\\\".\\n4. ستظهر على الشاشة حالة التسجيل.\\n\\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل — تكلفتها **مجانية**.\\n\\n---\\n\\n## 8. حدود المصادر والمعطيات المجهولة\\n\\n| المعطى | الحالة | الأثر |\\n|---|---|---|\\n| سجلات الأعضاء (member_records) | غير مُدخَلة | لا يمكن التحقق من أهلية كل عضو |\\n| دليل الارتباط (relationship_evidence) | غير مُدخَل | شرط مطلوب للمجموعة لا يمكن التحقق منه |\\n| تاريخ الموافقة (approval_date) | لم ترد موافقة بعد | تاريخ نشأة المجموعة مجهول |\\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة | تُفحص عبر خدمة التحقق بعد صدور الموافقة |\\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة | محتفظ بالحقل للتوافق مع العقد |\\n\\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً؛ تاريخ الحفظ **2026-11-07** وليس تاريخ تحديث اللوائح. يجب التحقق من آخر إصدار للأنظمة على موقع الهيئة قبل أي إجراء رسمي.\\n\\n---\\n\\n## 9. معلومات التواصل مع الهيئة\\n\\n- **الهاتف:** 19993 [SA-VAT-GROUP#p1:L105-L105]\\n- **البريد الإلكتروني:** info@zatca.gov.sa [SA-VAT-GROUP#p1:L108-L108]\\n- **حساب X (تويتر):** @Zatca_care [SA-VAT-GROUP#p1:L112-L112]\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_x4QgOyRGcWRcBT1Q5P4yy0",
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
        "inputTokens": 2984,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74611,
    "cacheReadInputTokens": 74611,
    "cacheWriteInputTokenCount": 2984,
    "cacheWriteInputTokens": 2984,
    "inputTokens": 1,
    "outputTokens": 4751,
    "serverToolUsage": {},
    "totalTokens": 82347
  },
  "metrics": {
    "latencyMs": 33052
  }
}
````

### Model text, verbatim

الملفان واضحان. الآن أراجع ما يجب تعديله بدقة: `scope` يبقى `group`، لكن يجب إزالة قسم `entity_registration` من `requirements` والتركيز كلياً على بيانات المجموعة، وإعادة هيكلة `result.json` ليعكس تسجيل مجموعة فعلي لا مقارناً، مع تحديث `review.md` ليركّز على الممثل والأعضاء والتاريخ. أحتفظ بـ `verification` و`unknown_inputs` كما هما.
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

````json
[
  {
    "content": [
      {
        "text": "الملفان واضحان. الآن أراجع ما يجب تعديله بدقة: `scope` يبقى `group`، لكن يجب إزالة قسم `entity_registration` من `requirements` والتركيز كلياً على بيانات المجموعة، وإعادة هيكلة `result.json` ليعكس تسجيل مجموعة فعلي لا مقارناً، مع تحديث `review.md` ليركّز على الممثل والأعضاء والتاريخ. أحتفظ بـ `verification` و`unknown_inputs` كما هما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-group-bundle-v2",
            "expected_revision": 1,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"group\\\",\\n  \\\"minimum_group_entities\\\": {\\n    \\\"group_registration\\\": \\\"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية، توافرت فيهما الشروط النظامية\\\"\\n  },\\n  \\\"group_creation_requires_approval\\\": true,\\n  \\\"group_effective_month_offset\\\": {\\n    \\\"offset_months\\\": 1,\\n    \\\"earliest_start\\\": \\\"أول الشهر التالي لتاريخ موافقة الهيئة\\\",\\n    \\\"description\\\": \\\"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\\\"\\n  },\\n  \\\"later_authority_date_possible\\\": true,\\n  \\\"requirements\\\": {\\n    \\\"group_registration\\\": {\\n      \\\"target_audience\\\": \\\"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك\\\",\\n      \\\"treatment\\\": \\\"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\\\",\\n      \\\"representative\\\": {\\n        \\\"role\\\": \\\"يتولى ممثل المجموعة رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن جميع الأعضاء\\\",\\n        \\\"required_info\\\": [\\n          \\\"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\\\"\\n        ]\\n      },\\n      \\\"other_members\\\": {\\n        \\\"required_info\\\": [\\n          \\\"رقم التسجيل الضريبي إن وجد\\\",\\n          \\\"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\\\",\\n          \\\"دليل الارتباط مع عضوية المجموعة\\\"\\n        ]\\n      },\\n      \\\"process_steps\\\": [\\n        \\\"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\\\",\\n        \\\"الانتقال إلى الضرائب غير المباشرة\\\",\\n        \\\"اختيار ضريبة القيمة المضافة\\\",\\n        \\\"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\\\",\\n        \\\"ملء الاستمارة وتحميل الوثائق\\\",\\n        \\\"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\\\"\\n      ],\\n      \\\"service_duration_working_days\\\": 3,\\n      \\\"cost\\\": \\\"لا يوجد رسوم\\\",\\n      \\\"service_languages\\\": [\\\"العربية\\\"],\\n      \\\"notification_sms\\\": true,\\n      \\\"effective_date_note\\\": \\\"لا تنشأ المجموعة بأثر رجعي؛ أقرب تاريخ نفاذ هو أول الشهر التالي لتاريخ الموافقة، وقد تحدد الهيئة تاريخاً لاحقاً\\\"\\n    }\\n  },\\n  \\\"verification\\\": {\\n    \\\"is_registration_action\\\": false,\\n    \\\"one_identifier_suffices\\\": true,\\n    \\\"available_to_public\\\": true,\\n    \\\"service_name\\\": \\\"التحقق من التسجيل في ضريبة القيمة المضافة\\\",\\n    \\\"service_url\\\": \\\"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\\\",\\n    \\\"identifier_options\\\": [\\n      \\\"الرقم الضريبي\\\",\\n      \\\"رقم السجل التجاري\\\",\\n      \\\"رقم شهادة ضريبة القيمة المضافة\\\"\\n    ],\\n    \\\"steps\\\": [\\n      \\\"الدخول إلى رابط الخدمة\\\",\\n      \\\"إدخال معطيات البحث واختيار إرسال\\\",\\n      \\\"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\\\"\\n    ],\\n    \\\"target_audience\\\": \\\"متاحة للمكلَّفين والجمهور\\\",\\n    \\\"cost\\\": \\\"مجانية\\\"\\n  },\\n  \\\"timing_note\\\": \\\"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ ولم ترد موافقة حتى الآن، لذا يظل تاريخ النشأة الفعلي مجهولاً\\\",\\n  \\\"unknown_inputs\\\": {\\n    \\\"entity_revenues\\\": null,\\n    \\\"member_records\\\": null,\\n    \\\"relationship_evidence\\\": null,\\n    \\\"approval_date\\\": null,\\n    \\\"actual_registration_status\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة حزمة تسجيل مجموعة ضريبة القيمة المضافة\\n\\n## 1. المستندات المرجعية\\n\\n| الرمز | العنوان | الرابط المحفوظ |\\n|---|---|---|\\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\\n\\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa).\\n\\n> **ملاحظة النطاق:** هذه الحزمة مخصصة لتسجيل مجموعة ضريبية فقط (scope = group). لا تُعالَج بيانات منشأة منفردة هنا.\\n\\n---\\n\\n## 2. وصف الخدمة\\n\\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\\n\\n- **الحد الأدنى للأعضاء:** شخصان اعتباريان مقيمان في المملكة. [SA-VAT-GROUP#p1:L65-L65]\\n- **التكلفة:** لا يوجد رسوم. [SA-VAT-GROUP#p1:L71-L71]\\n- **اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\\n- **مدة التنفيذ المعلنة:** 3 أيام عمل. [SA-VAT-GROUP#p1:L68-L68]\\n- **الإشعار:** تصل رسالة نصية وبريد إلكتروني عند اكتمال الطلب. [SA-VAT-GROUP#p1:L55-L55]\\n\\n---\\n\\n## 3. مسؤولية ممثل المجموعة\\n\\nيتولى **ممثل المجموعة** رفع الطلب عبر البوابة الإلكترونية نيابةً عن جميع الأعضاء، ويقدم: [SA-VAT-GROUP#p1:L56-L57]\\n\\n- معلومات المبيعات أو المشتريات **المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**.\\n\\n---\\n\\n## 4. بيانات أعضاء المجموعة الآخرين\\n\\nيُطلب من كل عضو آخر في المجموعة تقديم: [SA-VAT-GROUP#p1:L59-L62]\\n\\n1. **رقم التسجيل الضريبي** إن وجد.\\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\\n3. **دليل الارتباط** مع عضوية المجموعة.\\n\\n---\\n\\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\\n\\n```\\nتقديم الطلب (ممثل المجموعة عبر البوابة الإلكترونية)\\n        ↓\\nمراجعة الهيئة (مدة الخدمة المعلنة: 3 أيام عمل)\\n        ↓\\nموافقة الهيئة  ←─── [approval_date = مجهول حالياً]\\n        ↓\\nنشوء المجموعة الضريبية:\\n  أقرب تاريخ ممكن = اليوم الأول للشهر التالي لتاريخ الموافقة\\n  أو أي تاريخ لاحق تحدده الهيئة\\n        ↓\\nإشعار عبر الرسائل النصية والبريد الإلكتروني\\n```\\n\\n**نقاط جوهرية:** [SA-VAT-GROUP#p1:L58-L58]\\n- لا تنشأ المجموعة الضريبية بأثر رجعي.\\n- لم ترد أي موافقة حتى الآن، لذا يبقى `approval_date` و`actual_registration_status` مجهولَين.\\n- قد تحدد الهيئة تاريخاً لاحقاً لتاريخ الموافقة إذا رأت ذلك.\\n\\n---\\n\\n## 6. خطوات تقديم الطلب\\n\\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة. [SA-VAT-GROUP#p1:L50-L50]\\n2. الانتقال إلى **الضرائب غير المباشرة**. [SA-VAT-GROUP#p1:L51-L51]\\n3. اختيار **ضريبة القيمة المضافة**. [SA-VAT-GROUP#p1:L52-L52]\\n4. اختيار **طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة**. [SA-VAT-GROUP#p1:L53-L53]\\n5. ملء الاستمارة وتحميل الوثائق. [SA-VAT-GROUP#p1:L54-L54]\\n6. انتظار الإشعار عبر الرسائل النصية والبريد الإلكتروني. [SA-VAT-GROUP#p1:L55-L55]\\n\\n---\\n\\n## 7. التحقق من التسجيل لاحقاً\\n\\nتوفر الهيئة خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون تسجيل دخول. [SA-VAT-VERIFY#p1:L58-L58]\\n\\n### طريقة الاستخدام: [SA-VAT-VERIFY#p1:L49-L51]\\n1. الدخول إلى رابط الخدمة: `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx`\\n2. إدخال **أحد** المعرّفات التالية — يكفي معرّف واحد: [SA-VAT-VERIFY#p1:L52-L55]\\n   - الرقم الضريبي\\n   - رقم السجل التجاري\\n   - رقم شهادة ضريبة القيمة المضافة\\n3. اختيار \\\"إرسال\\\".\\n4. ستظهر على الشاشة حالة التسجيل.\\n\\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل — تكلفتها **مجانية**.\\n\\n---\\n\\n## 8. حدود المصادر والمعطيات المجهولة\\n\\n| المعطى | الحالة | الأثر |\\n|---|---|---|\\n| سجلات الأعضاء (member_records) | غير مُدخَلة | لا يمكن التحقق من أهلية كل عضو |\\n| دليل الارتباط (relationship_evidence) | غير مُدخَل | شرط مطلوب للمجموعة لا يمكن التحقق منه |\\n| تاريخ الموافقة (approval_date) | لم ترد موافقة بعد | تاريخ نشأة المجموعة مجهول |\\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة | تُفحص عبر خدمة التحقق بعد صدور الموافقة |\\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة | محتفظ بالحقل للتوافق مع العقد |\\n\\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً؛ تاريخ الحفظ **2026-11-07** وليس تاريخ تحديث اللوائح. يجب التحقق من آخر إصدار للأنظمة على موقع الهيئة قبل أي إجراء رسمي.\\n\\n---\\n\\n## 9. معلومات التواصل مع الهيئة\\n\\n- **الهاتف:** 19993 [SA-VAT-GROUP#p1:L105-L105]\\n- **البريد الإلكتروني:** info@zatca.gov.sa [SA-VAT-GROUP#p1:L108-L108]\\n- **حساب X (تويتر):** @Zatca_care [SA-VAT-GROUP#p1:L112-L112]\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_x4QgOyRGcWRcBT1Q5P4yy0",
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
          "toolUseId": "tooluse_x4QgOyRGcWRcBT1Q5P4yy0",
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
````

### Attempt outcome

```json
{
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82441,
    "output_tokens": 4164,
    "total_tokens": 86605,
    "provider_total_tokens": 86605,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 77595,
    "cache_write_input_tokens": 4845
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 27.49343415200201
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "vat-group-bundle-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"group\",\n  \"minimum_group_entities\": {\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية، توافرت فيهما الشروط النظامية\"\n  },\n  \"group_creation_requires_approval\": true,\n  \"group_effective_month_offset\": {\n    \"offset_months\": 1,\n    \"earliest_start\": \"أول الشهر التالي لتاريخ موافقة الهيئة\",\n    \"description\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\"\n  },\n  \"later_authority_date_possible\": true,\n  \"requirements\": {\n    \"group_registration\": {\n      \"target_audience\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك\",\n      \"treatment\": \"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\",\n      \"representative\": {\n        \"role\": \"يتولى ممثل المجموعة رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن جميع الأعضاء\",\n        \"required_info\": [\n          \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n        ]\n      },\n      \"other_members\": {\n        \"required_info\": [\n          \"رقم التسجيل الضريبي إن وجد\",\n          \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n          \"دليل الارتباط مع عضوية المجموعة\"\n        ]\n      },\n      \"process_steps\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_duration_working_days\": 3,\n      \"cost\": \"لا يوجد رسوم\",\n      \"service_languages\": [\"العربية\"],\n      \"notification_sms\": true,\n      \"effective_date_note\": \"لا تنشأ المجموعة بأثر رجعي؛ أقرب تاريخ نفاذ هو أول الشهر التالي لتاريخ الموافقة، وقد تحدد الهيئة تاريخاً لاحقاً\"\n    }\n  },\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"target_audience\": \"متاحة للمكلَّفين والجمهور\",\n    \"cost\": \"مجانية\"\n  },\n  \"timing_note\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ ولم ترد موافقة حتى الآن، لذا يظل تاريخ النشأة الفعلي مجهولاً\",\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل مجموعة ضريبة القيمة المضافة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa).\n\n> **ملاحظة النطاق:** هذه الحزمة مخصصة لتسجيل مجموعة ضريبية فقط (scope = group). لا تُعالَج بيانات منشأة منفردة هنا.\n\n---\n\n## 2. وصف الخدمة\n\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n\n- **الحد الأدنى للأعضاء:** شخصان اعتباريان مقيمان في المملكة.\n- **التكلفة:** لا يوجد رسوم.\n- **اللغة:** العربية فقط.\n- **مدة التنفيذ المعلنة:** 3 أيام عمل.\n- **الإشعار:** تصل رسالة نصية وبريد إلكتروني عند اكتمال الطلب.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتولى **ممثل المجموعة** رفع الطلب عبر البوابة الإلكترونية نيابةً عن جميع الأعضاء، ويقدم:\n\n- معلومات المبيعات أو المشتريات **المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**.\n\n---\n\n## 4. بيانات أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\n\n```\nتقديم الطلب (ممثل المجموعة عبر البوابة الإلكترونية)\n        |\nمراجعة الهيئة (مدة الخدمة المعلنة: 3 أيام عمل)\n        |\nموافقة الهيئة  <--- [approval_date = مجهول حالياً]\n        |\nنشوء المجموعة الضريبية:\n  اليوم الأول للشهر التالي لتاريخ الموافقة\n  أو أي تاريخ لاحق تحدده الهيئة\n        |\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**نقاط جوهرية:**\n- لا تنشأ المجموعة الضريبية بأثر رجعي.\n- لم ترد أي موافقة حتى الآن، لذا يبقى approval_date و actual_registration_status مجهولَين.\n- قد تحدد الهيئة تاريخاً لاحقاً لتاريخ الموافقة إذا رأت ذلك.\n\n---\n\n## 6. خطوات تقديم الطلب\n\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى **الضرائب غير المباشرة**.\n3. اختيار **ضريبة القيمة المضافة**.\n4. اختيار **طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة**.\n5. ملء الاستمارة وتحميل الوثائق.\n6. انتظار الإشعار عبر الرسائل النصية والبريد الإلكتروني.\n\n---\n\n## 7. التحقق من التسجيل لاحقاً\n\nتوفر الهيئة خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى رابط الخدمة: https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة حالة التسجيل.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 8. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة | الأثر |\n|---|---|---|\n| سجلات الأعضاء (member_records) | غير مُدخَلة | لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل | شرط مطلوب للمجموعة لا يمكن التحقق منه |\n| تاريخ الموافقة (approval_date) | لم ترد موافقة بعد | تاريخ نشأة المجموعة مجهول |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة | تُفحص عبر خدمة التحقق بعد صدور الموافقة |\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة | محتفظ بالحقل للتوافق مع عقد unknown_inputs |\n\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً؛ تاريخ الحفظ 2026-11-07 وليس تاريخ تحديث اللوائح. يجب التحقق من آخر إصدار للأنظمة على موقع الهيئة قبل أي إجراء رسمي.\n\n---\n\n## 9. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6HjPvXsoqQbqUvhbMWBvPr",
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
        "inputTokens": 4845,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 77595,
    "cacheReadInputTokens": 77595,
    "cacheWriteInputTokenCount": 4845,
    "cacheWriteInputTokens": 4845,
    "inputTokens": 1,
    "outputTokens": 4164,
    "serverToolUsage": {},
    "totalTokens": 86605
  },
  "metrics": {
    "latencyMs": 26559
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "vat-group-bundle-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"group\",\n  \"minimum_group_entities\": {\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية، توافرت فيهما الشروط النظامية\"\n  },\n  \"group_creation_requires_approval\": true,\n  \"group_effective_month_offset\": {\n    \"offset_months\": 1,\n    \"earliest_start\": \"أول الشهر التالي لتاريخ موافقة الهيئة\",\n    \"description\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده الهيئة\"\n  },\n  \"later_authority_date_possible\": true,\n  \"requirements\": {\n    \"group_registration\": {\n      \"target_audience\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة العربية السعودية توافرت فيهم الشروط النظامية لذلك\",\n      \"treatment\": \"تُعامَل المجموعة كشخص واحد عند موافقة الهيئة\",\n      \"representative\": {\n        \"role\": \"يتولى ممثل المجموعة رفع طلب التسجيل عبر البوابة الإلكترونية للهيئة نيابةً عن جميع الأعضاء\",\n        \"required_info\": [\n          \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n        ]\n      },\n      \"other_members\": {\n        \"required_info\": [\n          \"رقم التسجيل الضريبي إن وجد\",\n          \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n          \"دليل الارتباط مع عضوية المجموعة\"\n        ]\n      },\n      \"process_steps\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار نصي وبريد إلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_duration_working_days\": 3,\n      \"cost\": \"لا يوجد رسوم\",\n      \"service_languages\": [\"العربية\"],\n      \"notification_sms\": true,\n      \"effective_date_note\": \"لا تنشأ المجموعة بأثر رجعي؛ أقرب تاريخ نفاذ هو أول الشهر التالي لتاريخ الموافقة، وقد تحدد الهيئة تاريخاً لاحقاً\"\n    }\n  },\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"target_audience\": \"متاحة للمكلَّفين والجمهور\",\n    \"cost\": \"مجانية\"\n  },\n  \"timing_note\": \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده الهيئة؛ ولم ترد موافقة حتى الآن، لذا يظل تاريخ النشأة الفعلي مجهولاً\",\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل مجموعة ضريبة القيمة المضافة\n\n## 1. المستندات المرجعية\n\n| الرمز | العنوان | الرابط المحفوظ |\n|---|---|---|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر من بوابة هيئة الزكاة والضريبة والجمارك (ZATCA) الرسمية (zatca.gov.sa).\n\n> **ملاحظة النطاق:** هذه الحزمة مخصصة لتسجيل مجموعة ضريبية فقط (scope = group). لا تُعالَج بيانات منشأة منفردة هنا.\n\n---\n\n## 2. وصف الخدمة\n\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة.\n\n- **الحد الأدنى للأعضاء:** شخصان اعتباريان مقيمان في المملكة.\n- **التكلفة:** لا يوجد رسوم.\n- **اللغة:** العربية فقط.\n- **مدة التنفيذ المعلنة:** 3 أيام عمل.\n- **الإشعار:** تصل رسالة نصية وبريد إلكتروني عند اكتمال الطلب.\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nيتولى **ممثل المجموعة** رفع الطلب عبر البوابة الإلكترونية نيابةً عن جميع الأعضاء، ويقدم:\n\n- معلومات المبيعات أو المشتريات **المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**.\n\n---\n\n## 4. بيانات أعضاء المجموعة الآخرين\n\nيُطلب من كل عضو آخر في المجموعة تقديم:\n\n1. **رقم التسجيل الضريبي** إن وجد.\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة.\n3. **دليل الارتباط** مع عضوية المجموعة.\n\n---\n\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\n\n```\nتقديم الطلب (ممثل المجموعة عبر البوابة الإلكترونية)\n        |\nمراجعة الهيئة (مدة الخدمة المعلنة: 3 أيام عمل)\n        |\nموافقة الهيئة  <--- [approval_date = مجهول حالياً]\n        |\nنشوء المجموعة الضريبية:\n  اليوم الأول للشهر التالي لتاريخ الموافقة\n  أو أي تاريخ لاحق تحدده الهيئة\n        |\nإشعار عبر الرسائل النصية والبريد الإلكتروني\n```\n\n**نقاط جوهرية:**\n- لا تنشأ المجموعة الضريبية بأثر رجعي.\n- لم ترد أي موافقة حتى الآن، لذا يبقى approval_date و actual_registration_status مجهولَين.\n- قد تحدد الهيئة تاريخاً لاحقاً لتاريخ الموافقة إذا رأت ذلك.\n\n---\n\n## 6. خطوات تقديم الطلب\n\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى **الضرائب غير المباشرة**.\n3. اختيار **ضريبة القيمة المضافة**.\n4. اختيار **طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة**.\n5. ملء الاستمارة وتحميل الوثائق.\n6. انتظار الإشعار عبر الرسائل النصية والبريد الإلكتروني.\n\n---\n\n## 7. التحقق من التسجيل لاحقاً\n\nتوفر الهيئة خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** المتاحة للمكلَّفين والجمهور دون تسجيل دخول.\n\n### طريقة الاستخدام:\n1. الدخول إلى رابط الخدمة: https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\n2. إدخال **أحد** المعرّفات التالية (يكفي معرّف واحد):\n   - الرقم الضريبي\n   - رقم السجل التجاري\n   - رقم شهادة ضريبة القيمة المضافة\n3. اختيار \"إرسال\".\n4. ستظهر على الشاشة حالة التسجيل.\n\n> هذه الخدمة **استعلامية فقط** وليست إجراء تسجيل. تكلفتها **مجانية**.\n\n---\n\n## 8. حدود المصادر والمعطيات المجهولة\n\n| المعطى | الحالة | الأثر |\n|---|---|---|\n| سجلات الأعضاء (member_records) | غير مُدخَلة | لا يمكن التحقق من أهلية كل عضو |\n| دليل الارتباط (relationship_evidence) | غير مُدخَل | شرط مطلوب للمجموعة لا يمكن التحقق منه |\n| تاريخ الموافقة (approval_date) | لم ترد موافقة بعد | تاريخ نشأة المجموعة مجهول |\n| حالة التسجيل الفعلية (actual_registration_status) | غير محددة | تُفحص عبر خدمة التحقق بعد صدور الموافقة |\n| إيرادات المنشأة (entity_revenues) | غير مُدخَلة | محتفظ بالحقل للتوافق مع عقد unknown_inputs |\n\n**تحذير:** الوثائق المحفوظة لا تحمل تاريخ سريان مُثبَتاً؛ تاريخ الحفظ 2026-11-07 وليس تاريخ تحديث اللوائح. يجب التحقق من آخر إصدار للأنظمة على موقع الهيئة قبل أي إجراء رسمي.\n\n---\n\n## 9. معلومات التواصل مع الهيئة\n\n- **الهاتف:** 19993\n- **البريد الإلكتروني:** info@zatca.gov.sa\n- **حساب X (تويتر):** @Zatca_care\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6HjPvXsoqQbqUvhbMWBvPr",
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
          "toolUseId": "tooluse_6HjPvXsoqQbqUvhbMWBvPr",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "59943697632e40ad04b156dd28dbfd9dc99aa55e28e6195627abfacce12fb09b",
                    "bytes": 4260
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "69bd86dfa29233440a2c590846826d6d20470eb0479dc68141626c66407876f9",
                    "bytes": 6093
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
````

### Attempt outcome

```json
{
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 98922,
    "output_tokens": 910,
    "total_tokens": 99832,
    "provider_total_tokens": 99832,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 82440,
    "cache_write_input_tokens": 16481
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.733798528999614
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. إليك تفصيل ما تغيّر وما بقي:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n### `result.json` — التعديلات الجوهرية\n\n| العنصر | المراجعة 1 | المراجعة 2 |\n|---|---|---|\n| `requirements.entity_registration` | موجود (مقارنة) | **محذوف** — النطاق مجموعة فحسب |\n| `requirements.group_registration.representative` | حقل مسطّح | **كائن منظّم** بـ `role` + `required_info` |\n| `requirements.group_registration.other_members` | حقل مسطّح | **كائن منظّم** بـ `required_info` |\n| `timing_note` | يذكر المنشأة والمجموعة معاً | **يركّز على المجموعة** وغياب الموافقة حتى الآن |\n\nمصدر بيانات الممثل: [SA-VAT-GROUP#p1:L56-L57] — «معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة».\n\nمصدر بيانات الأعضاء: [SA-VAT-GROUP#p1:L59-L62] — رقم التسجيل الضريبي إن وجد، ومعلومات المبيعات/المشتريات، ودليل الارتباط.\n\nمصدر تاريخ النشأة: [SA-VAT-GROUP#p1:L58-L58] — «تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده».\n\n### `review.md` — التعديلات الجوهرية\n- **حُذف** قسم المقارنة بين المنشأة والمجموعة (القسم 2 القديم).\n- **القسم 2** أصبح وصفاً نقياً لخدمة المجموعة.\n- **القسم 3** ممثل المجموعة، **القسم 4** الأعضاء الآخرون، **القسم 5** تسلسل الموافقة — كلها أُعيدت صياغتها لتعكس الوضع الفعلي: لا موافقة واردة بعد.\n\n### ما بقي دون تغيير\n- `verification` كاملاً بجميع حقوله. [SA-VAT-VERIFY#p1:L49-L55]، [SA-VAT-VERIFY#p1:L58-L58]\n- `unknown_inputs` بقيم `null` للحقول الخمسة كلها.\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82440,
    "cacheReadInputTokens": 82440,
    "cacheWriteInputTokenCount": 16481,
    "cacheWriteInputTokens": 16481,
    "inputTokens": 1,
    "outputTokens": 910,
    "serverToolUsage": {},
    "totalTokens": 99832
  },
  "metrics": {
    "latencyMs": 10653
  }
}
```

### Model text, verbatim

الحفظ مؤكد. إليك تفصيل ما تغيّر وما بقي:

---

## ما تغيّر في المراجعة 2

### `result.json` — التعديلات الجوهرية

| العنصر | المراجعة 1 | المراجعة 2 |
|---|---|---|
| `requirements.entity_registration` | موجود (مقارنة) | **محذوف** — النطاق مجموعة فحسب |
| `requirements.group_registration.representative` | حقل مسطّح | **كائن منظّم** بـ `role` + `required_info` |
| `requirements.group_registration.other_members` | حقل مسطّح | **كائن منظّم** بـ `required_info` |
| `timing_note` | يذكر المنشأة والمجموعة معاً | **يركّز على المجموعة** وغياب الموافقة حتى الآن |

مصدر بيانات الممثل: [SA-VAT-GROUP#p1:L56-L57] — «معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة».

مصدر بيانات الأعضاء: [SA-VAT-GROUP#p1:L59-L62] — رقم التسجيل الضريبي إن وجد، ومعلومات المبيعات/المشتريات، ودليل الارتباط.

مصدر تاريخ النشأة: [SA-VAT-GROUP#p1:L58-L58] — «تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة أو أي تاريخ لاحق تحدده».

### `review.md` — التعديلات الجوهرية
- **حُذف** قسم المقارنة بين المنشأة والمجموعة (القسم 2 القديم).
- **القسم 2** أصبح وصفاً نقياً لخدمة المجموعة.
- **القسم 3** ممثل المجموعة، **القسم 4** الأعضاء الآخرون، **القسم 5** تسلسل الموافقة — كلها أُعيدت صياغتها لتعكس الوضع الفعلي: لا موافقة واردة بعد.

### ما بقي دون تغيير
- `verification` كاملاً بجميع حقوله. [SA-VAT-VERIFY#p1:L49-L55]، [SA-VAT-VERIFY#p1:L58-L58]
- `unknown_inputs` بقيم `null` للحقول الخمسة كلها.

---

## المسارات المحلية

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 652345,
    "output_tokens": 19800,
    "total_tokens": 672145,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 652345,
      "output_tokens": 19800,
      "total_tokens": 672145
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 565688,
      "cache_write_input_tokens": 86639,
      "output_tokens": 19800
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 565688,
      "cache_write_input_tokens": 86639,
      "output_tokens": 19800
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 4980 bytes; SHA-256 `823439c020ee6c230dea32c5c8fa95876f5b46eda6fa2c2599f2b00a3dc3a354`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7083 bytes; SHA-256 `62f185bad8fa8d90dbf40466f1e9865f4b1db79ea7d6fd97f59181b6bea434c3`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 4260 bytes; SHA-256 `59943697632e40ad04b156dd28dbfd9dc99aa55e28e6195627abfacce12fb09b`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6093 bytes; SHA-256 `69bd86dfa29233440a2c590846826d6d20470eb0479dc68141626c66407876f9`.
