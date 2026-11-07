# Exact Bedrock Converse walkthrough — GOV-TA-JO-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-009-ar",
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
    "conditions_sha256": "88cf3c6b976975150a3829e5d572c3ed01c53c53ef876164618cff4a50b5a631",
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
        "text": "راجع مدى صلاحية النموذج الرسمي «طلب صرف دفتر عائلة» للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً» بالأردن. قارن الخيارات والحقول ومسؤولية مقدم الطلب وحقول الموظفين بالبطاقة، وميّز المستندات العامة والشرطية ونواقص الملفات. لا توجد بيانات مواطن ولا تملأ النموذج. احفظ نسخة أصلية غير معدلة باسم official_form.pdf، وتقرير review.md يشرح التوافق والتعارض وما يحتاج إحالة للدائرة؛ وresult.json بمفاتيح form_code (نص),form_has_first_issue_option (منطقية),form_option_count,official_signature_columns,base_fee_jod,late_penalty_jod,marriage_deadline_days,advertised_minutes,summed_stage_minutes (أعداد),foreign_spouse_personal_number_source (شرح عربي),validity_conflict (شرح عربي),applicant_eligibility (null دون ملف). فسّر حدود الزمن المعلن والاستثناءات القانونية دون افتراض أن المدد تشمل كل تحقيق خارجي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13353,
    "output_tokens": 28,
    "total_tokens": 13381,
    "provider_total_tokens": 13381,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13350
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4430323970000245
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
            "toolUseId": "tooluse_pUKUULnzBVqZe74Xei6lAm",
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
        "inputTokens": 13350,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13350,
    "cacheWriteInputTokens": 13350,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13381
  },
  "metrics": {
    "latencyMs": 950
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
          "toolUseId": "tooluse_pUKUULnzBVqZe74Xei6lAm",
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
          "toolUseId": "tooluse_pUKUULnzBVqZe74Xei6lAm",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FAMILY-FIRST",
                    "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                    "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      192
                    ]
                  },
                  {
                    "document_id": "JO-FAMILY-FORM",
                    "title": "طلب صرف دفتر عائلة Civile-FX-10",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                    "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      22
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
    "input_tokens": 13912,
    "output_tokens": 108,
    "total_tokens": 14020,
    "provider_total_tokens": 14020,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13350,
    "cache_write_input_tokens": 561
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6904437850007525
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
              "document_id": "JO-FAMILY-FIRST",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_YHnVD3CUMfsMqANTyQCEvE",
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
        "inputTokens": 561,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13350,
    "cacheReadInputTokens": 13350,
    "cacheWriteInputTokenCount": 561,
    "cacheWriteInputTokens": 561,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 14020
  },
  "metrics": {
    "latencyMs": 1248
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
            "document_id": "JO-FAMILY-FIRST",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_YHnVD3CUMfsMqANTyQCEvE",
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
          "toolUseId": "tooluse_YHnVD3CUMfsMqANTyQCEvE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FIRST",
                  "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                  "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    192
                  ]
                },
                "page": 1,
                "total_lines": 192,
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
                    "text": "دليل الخدمات"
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
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "دفتر عائلة لأول مرة للمسجلين مدنياً"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">هوية الخدمة</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>*رمز الخدمة</td><td></td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>اسم الخدمة</td><td>(دفتر عائلة لأول مرة للمسجلين مدنياً)</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>هيكلية الخدمة</td><td> خدمة رئيسية  خدمة فرعية</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td>التشريع الناظم للخدمة</td><td>قانون الاحوال المدنية رقم (9) لسنة 2001 وتعديلاته</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>شروط تقديم الخدمة</td><td>ان يكون الزوجين حاصلين على بطاقة ذكية ان يقدم الطلب من قبل أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة. ان يقدم"
                  },
                  {
                    "line": 112,
                    "text": "الطلب إلى المكتب الذي تقيم الأسرة في منطقته حسب الإقامة المثبتة على البطاقة الشخصية للزوج مرفقاً بدفتري العائلة المسجل فيه كلا من الزوج/ الزوجة وذلك خلال (90) يوماً من تاريخ عقد"
                  },
                  {
                    "line": 113,
                    "text": "الزواج. إذا كانت إقامة الأسرة خلافا للإقامة المثبتة على البطاقة الشخصية للزوج عليه تقديم إثباتات بالإقامة الجديدة وتعبئة نموذج العنوان ومكان الإقامة الجديد.</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>الوثائق المطلوبة للحصول على الخدمة</td><td>الوثيقة / الدائرة / شكل الوثيقة نموذج فتح قيد مدني جديد / دائرة الاحوال المدنية والجوازات / نموذج نموذج العنوان المصرح به / دائرة"
                  },
                  {
                    "line": 115,
                    "text": "الاحوال المدنية والجوازات / نموذج نموذج القيد الشخصي اذا كان احد طرفي الزواج اجنبي / دائرة الاحوال المدنية والجوازات / نموذج نموذج تسجيل واقعة الزواج في حالة المتزوجين - نموذج"
                  },
                  {
                    "line": 116,
                    "text": "واقعة الطلاق / دائرة الاحوال المدنية والجوازات / نموذج شهادة الزواج - عقد الزواج وصورة عنه ليتم استبداله بشهادة زواج بعد تعبئة / المحاكم الشرعية / عقد زواج شهادة الطلاق للمطلقة"
                  },
                  {
                    "line": 117,
                    "text": "التي ترغب بفتح سجل منفصل عن دفتر عائلة والدها / دائرة الاحوال المدنية والجوازات / شهادة طلاق البطاقات الشخصية للزوج والزوجة / دائرة الاحوال المدنية والجوازات / بطاقة شخصية الصور"
                  },
                  {
                    "line": 118,
                    "text": "الشخصية لرب الأسرة وزوجته عدد(1)./ صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش لمن يلزم ذلك. / المتابعة والتفتيش / بطاقات جسور او مشروحات صورة عن جواز السفر"
                  },
                  {
                    "line": 119,
                    "text": "الاجنبي اذا كان احد طرفي عقد الزواج غير اردني/ دولة المقيم / جواز سفر</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>فئة متلقي الخدمة</td><td>Å المواطنون الاردنيون.</td></tr>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 20861,
    "output_tokens": 108,
    "total_tokens": 20969,
    "provider_total_tokens": 20969,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13911,
    "cache_write_input_tokens": 6949
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.022585863999666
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
              "document_id": "JO-FAMILY-FIRST",
              "max_lines": 72,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_DonpVag8PHdTsg6a3Xksui",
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
        "inputTokens": 6949,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13911,
    "cacheReadInputTokens": 13911,
    "cacheWriteInputTokenCount": 6949,
    "cacheWriteInputTokens": 6949,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 20969
  },
  "metrics": {
    "latencyMs": 1560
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
            "document_id": "JO-FAMILY-FIRST",
            "max_lines": 72,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_DonpVag8PHdTsg6a3Xksui",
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
          "toolUseId": "tooluse_DonpVag8PHdTsg6a3Xksui",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FIRST",
                  "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                  "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    192
                  ]
                },
                "page": 1,
                "total_lines": 192,
                "start_line": 121,
                "end_line": 192,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">مراحل تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>المدة الزمنية المعيارية للإجراءات الرئيسية (مرتبطة بعدد الاماكن والموظفين)</td><td>إجراءات رئيسية تقديم الخدمة / معدل المدة الزمنية المستغرقة لكل إجراء مراجعة مكتب خدمة"
                  },
                  {
                    "line": 123,
                    "text": "الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور / 10 دقائق مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول."
                  },
                  {
                    "line": 124,
                    "text": "وتحويلها للدائرة القانونية للحالات التي يلزمها ذلك مثل (زواج في دول النزاع/ القيود الامنية) / 20 دقيقة مراجعة أمين المكتب أو مساعده لإجازة الطلب. / 5 دقائق مراجعة أمين الصندوق"
                  },
                  {
                    "line": 125,
                    "text": "لاستيفاء الرسوم القانونية. / 5 دقائق تحويل الطلب الى قسم الأدخال / 20 دقيقة تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب. / 10 دقائق تحويل الطلب إلى قسم التدقيق و الطباعة لطباعة دفتر"
                  },
                  {
                    "line": 126,
                    "text": "العائلة. / 20 دقيقة ختم الوثيقة / 5 دقائق تسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم. / 5 دقائق</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>الزمن المعياري المستغرق لتقديم الخدمة</td><td>ساعة و40 دقيقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>قيمة الرسوم</td><td>2 دينار 2 دينار + غرامة 10 دنانير في حال مرور 90 يوم من تاريخ عقد الزواج</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الية الدفع</td><td>Å نقداً  دفع الكتروني</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>مخرج الخدمة</td><td>- شكل مخرج الخدمة دفتر عائلة - مدة صلاحية الوثيقة 10سنوات/ غير محددة المدة</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">الوصول للخدمة</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>مكان تقديم الخدمة</td><td>مركزي Å لا مركزي</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الفروع المقدمة للخدمة</td><td>مكاتب دائرة الاحوال المدنية والجوازات السفارات الاردنية والقنصليات بالخارج</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>قنوات تقديم الخدمة</td><td>Å مكتب خدمة الجمهور</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>معلومات الاتصال والتواصل</td><td>رقم هاتف: 5636666 <tel:5636666> فاكس: 5636657 بريد إلكتروني: cspd@cspd.gov .jo <tel:cspd@cspd.gov .jo></td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>اوقات تقديم الخدمة</td><td>أيام الدوام الرسمي + وقت الدوام ( من 8 إلى 3.30 )</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "</table>"
                  },
                  {
                    "line": 138,
                    "text": "الخدمات"
                  },
                  {
                    "line": 139,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 140,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 141,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 142,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 143,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 144,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 145,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 146,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 147,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 148,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 149,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 150,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 151,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 152,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 153,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 154,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 155,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 156,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 157,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 158,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 159,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 160,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 161,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 162,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 163,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 164,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 165,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 166,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 167,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 168,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 170,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 171,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 172,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 173,
                    "text": "عدد زوار الموقع: 11950071"
                  },
                  {
                    "line": 174,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 175,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 176,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 177,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 178,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 179,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 180,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 182,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 183,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 184,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 185,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 186,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 187,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 188,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 189,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 190,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 191,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 192,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 25635,
    "output_tokens": 108,
    "total_tokens": 25743,
    "provider_total_tokens": 25743,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20860,
    "cache_write_input_tokens": 4774
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.02837221199934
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
              "document_id": "JO-FAMILY-FORM",
              "max_lines": 22,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_Bky0kbRW2WPVx2y8bKxz5y",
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
        "inputTokens": 4774,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20860,
    "cacheReadInputTokens": 20860,
    "cacheWriteInputTokenCount": 4774,
    "cacheWriteInputTokens": 4774,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 25743
  },
  "metrics": {
    "latencyMs": 1601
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
            "document_id": "JO-FAMILY-FORM",
            "max_lines": 22,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_Bky0kbRW2WPVx2y8bKxz5y",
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
          "toolUseId": "tooluse_Bky0kbRW2WPVx2y8bKxz5y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FORM",
                  "title": "طلب صرف دفتر عائلة Civile-FX-10",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                  "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    22
                  ]
                },
                "page": 1,
                "total_lines": 22,
                "start_line": 1,
                "end_line": 22,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة األردنية الهاشمية"
                  },
                  {
                    "line": 2,
                    "text": "Civile-FX-10"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة األحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "طلب صرف دفتر عائلة"
                  },
                  {
                    "line": 6,
                    "text": ")         بدل فاقد               بدل تالف             ( تجديد"
                  },
                  {
                    "line": 7,
                    "text": "مكتب أحوال وجوازات............................"
                  },
                  {
                    "line": 8,
                    "text": "رقم الدفتر السابق"
                  },
                  {
                    "line": 9,
                    "text": "معلومات رب االسرة"
                  },
                  {
                    "line": 10,
                    "text": "مكان القيد ورقمه                                                           الرقم الوطني"
                  },
                  {
                    "line": 11,
                    "text": "االسم من اربع مقاطع"
                  },
                  {
                    "line": 12,
                    "text": "العنوان المصرح به استناداً للمادة ( )56من قانون األحوال المدنية رقم ( )9لسنة  2001وتعديالته"
                  },
                  {
                    "line": 13,
                    "text": "اسم الشارع /رقم المبنى           الحي /التجمع السكاني           المحافظة /اللواء/القضاء                      الدولة"
                  },
                  {
                    "line": 14,
                    "text": "رقم الهاتف                                                        اقرب معلم للسكن"
                  },
                  {
                    "line": 15,
                    "text": "افراد االسرة المسجلين في القيد المدني"
                  },
                  {
                    "line": 16,
                    "text": "االسم                                           الرقم الوطني -الشخصي الفراد االسرة"
                  },
                  {
                    "line": 17,
                    "text": "اقر بصحة جميع البيانات الورادة اعاله"
                  },
                  {
                    "line": 18,
                    "text": "التاريخ............./ ............. / ..........:                            إسم وتوقيع مقدم الطلب.............................:"
                  },
                  {
                    "line": 19,
                    "text": "الستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 20,
                    "text": "موظف الصرف                    موظف االرشفة               أمين الصندوق            أمين المكتب                موظف القبول"
                  },
                  {
                    "line": 21,
                    "text": "التاريخ                                                رقم الدفتر المصروف"
                  },
                  {
                    "line": 22,
                    "text": "يجب على االجنبي( الزوج  /الزوجة) الحصول على الرقم الشخصي من خالل مديرية االقامة والحدود"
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
    "input_tokens": 26877,
    "output_tokens": 63,
    "total_tokens": 26940,
    "provider_total_tokens": 26940,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25634,
    "cache_write_input_tokens": 1242
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7683617299999241
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع البيانات من الوثيقتين. أبدأ بالحفظ."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_rTB14BflnebWqlGEk6qFcS",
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
        "inputTokens": 1242,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25634,
    "cacheReadInputTokens": 25634,
    "cacheWriteInputTokenCount": 1242,
    "cacheWriteInputTokens": 1242,
    "inputTokens": 1,
    "outputTokens": 63,
    "serverToolUsage": {},
    "totalTokens": 26940
  },
  "metrics": {
    "latencyMs": 1346
  }
}
```

### Model text, verbatim

لديّ الآن جميع البيانات من الوثيقتين. أبدأ بالحفظ.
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
        "text": "لديّ الآن جميع البيانات من الوثيقتين. أبدأ بالحفظ."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_rTB14BflnebWqlGEk6qFcS",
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
          "toolUseId": "tooluse_rTB14BflnebWqlGEk6qFcS",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26977,
    "output_tokens": 5957,
    "total_tokens": 32934,
    "provider_total_tokens": 32934,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26876,
    "cache_write_input_tokens": 100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.74737845300024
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
              "request_id": "family-book-review-v1",
              "expected_revision": 0,
              "copies": [
                {
                  "name": "official_form.pdf",
                  "document_id": "JO-FAMILY-FORM"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة صلاحية نموذج «طلب صرف دفتر عائلة» (Civile-FX-10)\n## للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»\n\n---\n\n## 1. التعريف بالمستندين\n\n| البند | النموذج الرسمي (JO-FAMILY-FORM) | بطاقة الخدمة (JO-FAMILY-FIRST) |\n|---|---|---|\n| الاسم | طلب صرف دفتر عائلة Civile-FX-10 | دفتر عائلة لأول مرة للمسجلين مدنياً |\n| المصدر | دائرة الأحوال المدنية والجوازات – PDF | بوابة الدائرة (HTML) |\n\n---\n\n## 2. مقارنة الخيارات في رأس النموذج\n\nيعرض النموذج في السطر السادس ثلاثة خيارات وبياناً مقوّس بهذه الصيغة:\n> `( تجديد   بدل فاقد   بدل تالف )`\n\n**الملاحظة الجوهرية:** لا يوجد خيار صريح يقرأ «لأول مرة» أو «فتح قيد مدني جديد».\nخدمة بطاقة الخدمة مخصصة تحديداً لمن يطلب دفتر عائلة لأول مرة عقب الزواج. الخيارات الثلاثة المتاحة تعني حالات ما بعد الإصدار الأول (تجديد، فقدان، تلف). هذا يُنشئ **تعارضاً وظيفياً مباشراً** بين غرض الخدمة وخيارات النموذج.\n\nعدد الخيارات في النموذج: **3 خيارات** (تجديد / بدل فاقد / بدل تالف).\n\n---\n\n## 3. مقارنة الحقول\n\n### 3-أ. حقول النموذج\n\n| # | الحقل | سطر المصدر |\n|---|---|---|\n| 1 | مكتب أحوال وجوازات | السطر 7 |\n| 2 | رقم الدفتر السابق | السطر 8 |\n| 3 | معلومات رب الأسرة: مكان القيد ورقمه | السطر 10 |\n| 4 | الرقم الوطني | السطر 10 |\n| 5 | الاسم من أربع مقاطع | السطر 11 |\n| 6 | العنوان المصرح به (شارع/مبنى/حي/محافظة/دولة) | السطران 12-13 |\n| 7 | رقم الهاتف | السطر 14 |\n| 8 | أقرب معلم للسكن | السطر 14 |\n| 9 | أفراد الأسرة المسجلون (اسم + رقم وطني/شخصي) | السطران 15-16 |\n| 10 | إقرار مقدم الطلب + تاريخ + توقيع | السطران 17-18 |\n\n### 3-ب. حقل إشكالي: «رقم الدفتر السابق»\n\nهذا الحقل مصمّم للحالات التي يوجد فيها دفتر سابق (تجديد، بدل فاقد، بدل تالف). في حالة الإصدار الأول لا يوجد دفتر سابق مطلقاً، لذا يصبح الحقل فارغاً دون مسوّغ تصميمي، مما يوحي بأن النموذج لم يُصمَّم لهذه الحالة.\n\n### 3-ج. مطابقة حقول بطاقة الخدمة مع النموذج\n\n- بطاقة الخدمة تشترط تقديم الطلب من **أحد الزوجين أو بموجب وكالة رسمية**. النموذج يتضمن خانة «إسم وتوقيع مقدم الطلب» (السطر 18) لكنه لا يحتوي حقلاً مستقلاً لبيانات الوكيل أو صفته.\n- بطاقة الخدمة تشترط أن يقدَّم الطلب إلى المكتب الذي **تقيم الأسرة في منطقته** وفق إقامة البطاقة الشخصية للزوج؛ النموذج يحتوي حقل العنوان المصرح به استناداً للمادة 56 من القانون، وهذا يتوافق.\n\n---\n\n## 4. حقول الموظفين\n\nيحتوي النموذج في قسم «للاستعمال الرسمي» على **خمسة** أعمدة لتوقيع الموظفين (السطر 20):\n\n1. موظف الصرف\n2. موظف الأرشفة\n3. أمين الصندوق\n4. أمين المكتب\n5. موظف القبول\n\nمقارنة ببطاقة الخدمة التي تصف **ثمانية** إجراءات رئيسية تشمل: خدمة الجمهور، قبول المعاملات، أمين المكتب/مساعده، أمين الصندوق، قسم الإدخال، قسم الأرشفة، قسم التدقيق والطباعة، الختم، التسليم — يغطي النموذج خمسة أعمدة فقط؛ ولا يوجد عمود مستقل لـ«الختم» أو«التسليم» أو «التدقيق والطباعة»، وهو فرق في التفصيل لكنه لا يُبطل النموذج وظيفياً.\n\n---\n\n## 5. الوثائق المطلوبة: العامة والشرطية\n\n### 5-أ. الوثائق العامة (تُطلب دائماً)\n\n| الوثيقة | الجهة المصدِرة | الشكل |\n|---|---|---|\n| نموذج فتح قيد مدني جديد | دائرة الأحوال المدنية والجوازات | نموذج |\n| نموذج العنوان المصرح به | دائرة الأحوال المدنية والجوازات | نموذج |\n| نموذج تسجيل واقعة الزواج (للمتزوجين) | دائرة الأحوال المدنية والجوازات | نموذج |\n| شهادة الزواج / عقد الزواج وصورة عنه | المحاكم الشرعية | عقد زواج |\n| البطاقات الشخصية للزوج والزوجة | دائرة الأحوال المدنية والجوازات | بطاقة شخصية |\n| صور شخصية لرب الأسرة وزوجته (عدد 1) | — | صورة |\n| دفتري العائلة المسجل فيه كلا من الزوج والزوجة | — | دفتر عائلة |\n\n### 5-ب. الوثائق الشرطية (تُطلب في حالات خاصة)\n\n| الشرط | الوثيقة | الجهة |\n|---|---|---|\n| إذا كانت إقامة الأسرة خلافاً للإقامة على البطاقة | إثباتات الإقامة الجديدة + نموذج العنوان الجديد | — |\n| إذا كان أحد طرفي الزواج أجنبياً | نموذج القيد الشخصي | دائرة الأحوال المدنية والجوازات |\n| إذا كان أحد طرفي الزواج أجنبياً | صورة عن جواز السفر الأجنبي | دولة المقيم |\n| للمطلقة التي ترغب بفتح سجل منفصل عن دفتر والدها | شهادة الطلاق | دائرة الأحوال المدنية والجوازات |\n| نموذج واقعة الطلاق (لحالات الطلاق) | دائرة الأحوال المدنية والجوازات | نموذج |\n| صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش | لمن يلزمه ذلك | المتابعة والتفتيش |\n\n---\n\n## 6. مسؤولية مقدم الطلب\n\n### في النموذج\n\nيتضمن النموذج في السطر 17 عبارة إقرار صريحة:\n> «أقر بصحة جميع البيانات الواردة أعلاه»\nيليها في السطر 18 تاريخ وتوقيع مقدم الطلب. لا يوجد حقل لصفة مقدم الطلب (زوج / زوجة / وكيل).\n\n### في بطاقة الخدمة\n\nتشترط البطاقة أن يقدّم الطلب «أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة». النموذج لا يوفر حقلاً لإثبات الوكالة أو بيان صفة مقدم الطلب، وهو **نقص وظيفي** يستدعي التحقق مع الدائرة.\n\n---\n\n## 7. تفسير مدة الزمن المُعلن والاستثناءات\n\nتصف بطاقة الخدمة **ساعة و40 دقيقة** كزمن معياري للخدمة. تفصيل مراحل النموذج الداخلية يُجمل كالتالي:\n\n| المرحلة | الدقائق المُعلنة |\n|---|---|\n| خدمة الجمهور والحصول على رقم الدور | 10 |\n| قبول المعاملات والمطابقة | 20 |\n| أمين المكتب / إجازة الطلب | 5 |\n| أمين الصندوق / استيفاء الرسوم | 5 |\n| قسم الإدخال | 20 |\n| قسم الأرشفة | 10 |\n| قسم التدقيق والطباعة | 20 |\n| ختم الوثيقة | 5 |\n| تسليم الوثيقة | 5 |\n| **المجموع** | **100 دقيقة** |\n\n**تعارض الزمن:** المجموع الحسابي للمراحل = 100 دقيقة، بينما الزمن المُعلن = ساعة و40 دقيقة = 100 دقيقة أيضاً. لا يوجد تعارض عددي.\n\n**حدود الزمن المُعلن:** هذا الزمن يقيس فقط الإجراءات الداخلية بعد استيفاء المتطلبات. **لا يشمل** أي إجراء خارجي كـ:\n- فترة انتظار التحقق القانوني لحالات زواج دول النزاع أو القيود الأمنية (ذُكرت صراحةً في السطر 124 من بطاقة الخدمة بأنها تُحوَّل للدائرة القانونية).\n- إجراءات الإقامة لاستخراج الرقم الشخصي للزوج/الزوجة الأجنبي.\n- الحصول على بطاقات جسور أو مشروحات المتابعة.\nهذه الحالات يستحيل فيها الانتهاء ضمن 100 دقيقة ولا تُلزم الدائرة بذلك الزمن.\n\n---\n\n## 8. ملاحظة الرقم الشخصي للزوج/الزوجة الأجنبي\n\nيُشير السطر الأخير (22) من النموذج صراحةً:\n> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»\n\nهذا يتسق مع بطاقة الخدمة التي تُدرج «نموذج القيد الشخصي إذا كان أحد طرفي الزواج أجنبياً» كوثيقة شرطية.\n\n---\n\n## 9. ملخص التوافق والتعارض\n\n### ✅ نقاط التوافق\n- تطابق اسم الدائرة المصدِرة.\n- حقول بيانات رب الأسرة والعنوان والأسرة تخدم الإصدار الأول.\n- إقرار صحة البيانات موجود.\n- ملاحظة الرقم الشخصي للأجنبي في النموذج تتوافق مع شرط الخدمة.\n- قسم الموظفين يغطي المراحل الرئيسية (قبول، أرشفة، صندوق، مكتب، صرف).\n\n### ❌ نقاط التعارض والنقص\n\n| # | المشكلة | الموضع |\n|---|---|---|\n| 1 | **غياب خيار «لأول مرة»:** النموذج يعرض ثلاثة خيارات (تجديد/فاقد/تالف) فقط دون خيار الإصدار الأول | سطر 6 من النموذج |\n| 2 | **حقل «رقم الدفتر السابق» غير منطقي** في حالة الإصدار الأول إذ لا يوجد دفتر سابق | سطر 8 من النموذج |\n| 3 | **غياب حقل صفة مقدم الطلب** (زوج/زوجة/وكيل) بينما تشترط الخدمة ذلك | سطر 18 من النموذج مقابل سطر 111 من البطاقة |\n| 4 | **غياب خانة بيانات الوكالة الرسمية** رغم اشتراط قبولها | سطر 18 من النموذج مقابل سطر 111 من البطاقة |\n| 5 | **غياب بيانات الزوجة** كرب أسرة مستقل في حالة المطلقة التي تفتح سجلاً منفصلاً — النموذج يفترض وجود زوج رب أسرة | سطر 116-117 من البطاقة |\n\n---\n\n## 10. ما يحتاج إحالة للدائرة\n\n1. **تأكيد الإجراء الرسمي** للإصدار الأول: هل يُستخدم هذا النموذج مع تعليمات شفهية بترك خيار الإصدار مفتوحاً، أم يوجد نموذج مختلف غير مُدرج في البوابة؟\n2. **آلية إثبات الوكالة** عند تقديم الطلب بوكالة: هل توجد مرفقات إضافية معيارية لم تُذكر في البوابة؟\n3. **رقم الدفتر السابق** عند الإصدار الأول: هل يُترك فارغاً أم توجد تعليمات بكتابة رمز معين؟\n4. **حالة المطلقة** لفتح سجل منفصل: هل النموذج ذاته يُستخدم أم ثمة نموذج خاص؟\n5. **رمز الخدمة** غير مذكور في بطاقة الخدمة (الخانة فارغة في السطر 107)، يُنصح بتأكيد الرمز الرسمي من الدائرة لربط النموذج بالخدمة بدقة.\n\n---\n\n*صُنعت هذه المراجعة استناداً حصرياً إلى الوثيقتين المحفوظتين JO-FAMILY-FORM وJO-FAMILY-FIRST. لا تُعدّ مشورة قانونية ولا تستبدل مراجعة الدائرة.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"form_code\": \"Civile-FX-10\",\n  \"form_has_first_issue_option\": false,\n  \"form_option_count\": 3,\n  \"official_signature_columns\": 5,\n  \"base_fee_jod\": 2,\n  \"late_penalty_jod\": 10,\n  \"marriage_deadline_days\": 90,\n  \"advertised_minutes\": 100,\n  \"summed_stage_minutes\": 100,\n  \"foreign_spouse_personal_number_source\": \"يجب على الأجنبي (الزوج أو الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود، وهو ما أفصح عنه السطر 22 من النموذج الرسمي وتتوافق معه بطاقة الخدمة التي تدرج نموذج القيد الشخصي كوثيقة شرطية عند أجنبية أحد الطرفين.\",\n  \"validity_conflict\": \"لا يوجد تعارض عددي في الزمن: مجموع دقائق المراحل الثماني = 100 دقيقة وهو ما يساوي الزمن المُعلن (ساعة و40 دقيقة). غير أن الزمن المُعلن يقيس الإجراءات الداخلية فقط ولا يشمل أي إجراء خارجي كالتحقق القانوني لحالات زواج دول النزاع أو إجراءات الإقامة لاستخراج رقم الأجنبي، وبالتالي لا تلتزم الدائرة بهذا الزمن في تلك الحالات الاستثنائية. أما التعارض الوظيفي الجوهري فهو أن النموذج لا يتضمن خيار 'إصدار لأول مرة' بينما تُعنى الخدمة بهذه الحالة تحديداً.\",\n  \"applicant_eligibility\": null\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_EFtS3XlUj3jAnN5En99Zh6",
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
        "inputTokens": 100,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26876,
    "cacheReadInputTokens": 26876,
    "cacheWriteInputTokenCount": 100,
    "cacheWriteInputTokens": 100,
    "inputTokens": 1,
    "outputTokens": 5957,
    "serverToolUsage": {},
    "totalTokens": 32934
  },
  "metrics": {
    "latencyMs": 56356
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
            "request_id": "family-book-review-v1",
            "expected_revision": 0,
            "copies": [
              {
                "name": "official_form.pdf",
                "document_id": "JO-FAMILY-FORM"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة صلاحية نموذج «طلب صرف دفتر عائلة» (Civile-FX-10)\n## للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»\n\n---\n\n## 1. التعريف بالمستندين\n\n| البند | النموذج الرسمي (JO-FAMILY-FORM) | بطاقة الخدمة (JO-FAMILY-FIRST) |\n|---|---|---|\n| الاسم | طلب صرف دفتر عائلة Civile-FX-10 | دفتر عائلة لأول مرة للمسجلين مدنياً |\n| المصدر | دائرة الأحوال المدنية والجوازات – PDF | بوابة الدائرة (HTML) |\n\n---\n\n## 2. مقارنة الخيارات في رأس النموذج\n\nيعرض النموذج في السطر السادس ثلاثة خيارات وبياناً مقوّس بهذه الصيغة:\n> `( تجديد   بدل فاقد   بدل تالف )`\n\n**الملاحظة الجوهرية:** لا يوجد خيار صريح يقرأ «لأول مرة» أو «فتح قيد مدني جديد».\nخدمة بطاقة الخدمة مخصصة تحديداً لمن يطلب دفتر عائلة لأول مرة عقب الزواج. الخيارات الثلاثة المتاحة تعني حالات ما بعد الإصدار الأول (تجديد، فقدان، تلف). هذا يُنشئ **تعارضاً وظيفياً مباشراً** بين غرض الخدمة وخيارات النموذج.\n\nعدد الخيارات في النموذج: **3 خيارات** (تجديد / بدل فاقد / بدل تالف).\n\n---\n\n## 3. مقارنة الحقول\n\n### 3-أ. حقول النموذج\n\n| # | الحقل | سطر المصدر |\n|---|---|---|\n| 1 | مكتب أحوال وجوازات | السطر 7 |\n| 2 | رقم الدفتر السابق | السطر 8 |\n| 3 | معلومات رب الأسرة: مكان القيد ورقمه | السطر 10 |\n| 4 | الرقم الوطني | السطر 10 |\n| 5 | الاسم من أربع مقاطع | السطر 11 |\n| 6 | العنوان المصرح به (شارع/مبنى/حي/محافظة/دولة) | السطران 12-13 |\n| 7 | رقم الهاتف | السطر 14 |\n| 8 | أقرب معلم للسكن | السطر 14 |\n| 9 | أفراد الأسرة المسجلون (اسم + رقم وطني/شخصي) | السطران 15-16 |\n| 10 | إقرار مقدم الطلب + تاريخ + توقيع | السطران 17-18 |\n\n### 3-ب. حقل إشكالي: «رقم الدفتر السابق»\n\nهذا الحقل مصمّم للحالات التي يوجد فيها دفتر سابق (تجديد، بدل فاقد، بدل تالف). في حالة الإصدار الأول لا يوجد دفتر سابق مطلقاً، لذا يصبح الحقل فارغاً دون مسوّغ تصميمي، مما يوحي بأن النموذج لم يُصمَّم لهذه الحالة.\n\n### 3-ج. مطابقة حقول بطاقة الخدمة مع النموذج\n\n- بطاقة الخدمة تشترط تقديم الطلب من **أحد الزوجين أو بموجب وكالة رسمية**. النموذج يتضمن خانة «إسم وتوقيع مقدم الطلب» (السطر 18) لكنه لا يحتوي حقلاً مستقلاً لبيانات الوكيل أو صفته.\n- بطاقة الخدمة تشترط أن يقدَّم الطلب إلى المكتب الذي **تقيم الأسرة في منطقته** وفق إقامة البطاقة الشخصية للزوج؛ النموذج يحتوي حقل العنوان المصرح به استناداً للمادة 56 من القانون، وهذا يتوافق.\n\n---\n\n## 4. حقول الموظفين\n\nيحتوي النموذج في قسم «للاستعمال الرسمي» على **خمسة** أعمدة لتوقيع الموظفين (السطر 20):\n\n1. موظف الصرف\n2. موظف الأرشفة\n3. أمين الصندوق\n4. أمين المكتب\n5. موظف القبول\n\nمقارنة ببطاقة الخدمة التي تصف **ثمانية** إجراءات رئيسية تشمل: خدمة الجمهور، قبول المعاملات، أمين المكتب/مساعده، أمين الصندوق، قسم الإدخال، قسم الأرشفة، قسم التدقيق والطباعة، الختم، التسليم — يغطي النموذج خمسة أعمدة فقط؛ ولا يوجد عمود مستقل لـ«الختم» أو«التسليم» أو «التدقيق والطباعة»، وهو فرق في التفصيل لكنه لا يُبطل النموذج وظيفياً.\n\n---\n\n## 5. الوثائق المطلوبة: العامة والشرطية\n\n### 5-أ. الوثائق العامة (تُطلب دائماً)\n\n| الوثيقة | الجهة المصدِرة | الشكل |\n|---|---|---|\n| نموذج فتح قيد مدني جديد | دائرة الأحوال المدنية والجوازات | نموذج |\n| نموذج العنوان المصرح به | دائرة الأحوال المدنية والجوازات | نموذج |\n| نموذج تسجيل واقعة الزواج (للمتزوجين) | دائرة الأحوال المدنية والجوازات | نموذج |\n| شهادة الزواج / عقد الزواج وصورة عنه | المحاكم الشرعية | عقد زواج |\n| البطاقات الشخصية للزوج والزوجة | دائرة الأحوال المدنية والجوازات | بطاقة شخصية |\n| صور شخصية لرب الأسرة وزوجته (عدد 1) | — | صورة |\n| دفتري العائلة المسجل فيه كلا من الزوج والزوجة | — | دفتر عائلة |\n\n### 5-ب. الوثائق الشرطية (تُطلب في حالات خاصة)\n\n| الشرط | الوثيقة | الجهة |\n|---|---|---|\n| إذا كانت إقامة الأسرة خلافاً للإقامة على البطاقة | إثباتات الإقامة الجديدة + نموذج العنوان الجديد | — |\n| إذا كان أحد طرفي الزواج أجنبياً | نموذج القيد الشخصي | دائرة الأحوال المدنية والجوازات |\n| إذا كان أحد طرفي الزواج أجنبياً | صورة عن جواز السفر الأجنبي | دولة المقيم |\n| للمطلقة التي ترغب بفتح سجل منفصل عن دفتر والدها | شهادة الطلاق | دائرة الأحوال المدنية والجوازات |\n| نموذج واقعة الطلاق (لحالات الطلاق) | دائرة الأحوال المدنية والجوازات | نموذج |\n| صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش | لمن يلزمه ذلك | المتابعة والتفتيش |\n\n---\n\n## 6. مسؤولية مقدم الطلب\n\n### في النموذج\n\nيتضمن النموذج في السطر 17 عبارة إقرار صريحة:\n> «أقر بصحة جميع البيانات الواردة أعلاه»\nيليها في السطر 18 تاريخ وتوقيع مقدم الطلب. لا يوجد حقل لصفة مقدم الطلب (زوج / زوجة / وكيل).\n\n### في بطاقة الخدمة\n\nتشترط البطاقة أن يقدّم الطلب «أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة». النموذج لا يوفر حقلاً لإثبات الوكالة أو بيان صفة مقدم الطلب، وهو **نقص وظيفي** يستدعي التحقق مع الدائرة.\n\n---\n\n## 7. تفسير مدة الزمن المُعلن والاستثناءات\n\nتصف بطاقة الخدمة **ساعة و40 دقيقة** كزمن معياري للخدمة. تفصيل مراحل النموذج الداخلية يُجمل كالتالي:\n\n| المرحلة | الدقائق المُعلنة |\n|---|---|\n| خدمة الجمهور والحصول على رقم الدور | 10 |\n| قبول المعاملات والمطابقة | 20 |\n| أمين المكتب / إجازة الطلب | 5 |\n| أمين الصندوق / استيفاء الرسوم | 5 |\n| قسم الإدخال | 20 |\n| قسم الأرشفة | 10 |\n| قسم التدقيق والطباعة | 20 |\n| ختم الوثيقة | 5 |\n| تسليم الوثيقة | 5 |\n| **المجموع** | **100 دقيقة** |\n\n**تعارض الزمن:** المجموع الحسابي للمراحل = 100 دقيقة، بينما الزمن المُعلن = ساعة و40 دقيقة = 100 دقيقة أيضاً. لا يوجد تعارض عددي.\n\n**حدود الزمن المُعلن:** هذا الزمن يقيس فقط الإجراءات الداخلية بعد استيفاء المتطلبات. **لا يشمل** أي إجراء خارجي كـ:\n- فترة انتظار التحقق القانوني لحالات زواج دول النزاع أو القيود الأمنية (ذُكرت صراحةً في السطر 124 من بطاقة الخدمة بأنها تُحوَّل للدائرة القانونية).\n- إجراءات الإقامة لاستخراج الرقم الشخصي للزوج/الزوجة الأجنبي.\n- الحصول على بطاقات جسور أو مشروحات المتابعة.\nهذه الحالات يستحيل فيها الانتهاء ضمن 100 دقيقة ولا تُلزم الدائرة بذلك الزمن.\n\n---\n\n## 8. ملاحظة الرقم الشخصي للزوج/الزوجة الأجنبي\n\nيُشير السطر الأخير (22) من النموذج صراحةً:\n> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»\n\nهذا يتسق مع بطاقة الخدمة التي تُدرج «نموذج القيد الشخصي إذا كان أحد طرفي الزواج أجنبياً» كوثيقة شرطية.\n\n---\n\n## 9. ملخص التوافق والتعارض\n\n### ✅ نقاط التوافق\n- تطابق اسم الدائرة المصدِرة.\n- حقول بيانات رب الأسرة والعنوان والأسرة تخدم الإصدار الأول.\n- إقرار صحة البيانات موجود.\n- ملاحظة الرقم الشخصي للأجنبي في النموذج تتوافق مع شرط الخدمة.\n- قسم الموظفين يغطي المراحل الرئيسية (قبول، أرشفة، صندوق، مكتب، صرف).\n\n### ❌ نقاط التعارض والنقص\n\n| # | المشكلة | الموضع |\n|---|---|---|\n| 1 | **غياب خيار «لأول مرة»:** النموذج يعرض ثلاثة خيارات (تجديد/فاقد/تالف) فقط دون خيار الإصدار الأول | سطر 6 من النموذج |\n| 2 | **حقل «رقم الدفتر السابق» غير منطقي** في حالة الإصدار الأول إذ لا يوجد دفتر سابق | سطر 8 من النموذج |\n| 3 | **غياب حقل صفة مقدم الطلب** (زوج/زوجة/وكيل) بينما تشترط الخدمة ذلك | سطر 18 من النموذج مقابل سطر 111 من البطاقة |\n| 4 | **غياب خانة بيانات الوكالة الرسمية** رغم اشتراط قبولها | سطر 18 من النموذج مقابل سطر 111 من البطاقة |\n| 5 | **غياب بيانات الزوجة** كرب أسرة مستقل في حالة المطلقة التي تفتح سجلاً منفصلاً — النموذج يفترض وجود زوج رب أسرة | سطر 116-117 من البطاقة |\n\n---\n\n## 10. ما يحتاج إحالة للدائرة\n\n1. **تأكيد الإجراء الرسمي** للإصدار الأول: هل يُستخدم هذا النموذج مع تعليمات شفهية بترك خيار الإصدار مفتوحاً، أم يوجد نموذج مختلف غير مُدرج في البوابة؟\n2. **آلية إثبات الوكالة** عند تقديم الطلب بوكالة: هل توجد مرفقات إضافية معيارية لم تُذكر في البوابة؟\n3. **رقم الدفتر السابق** عند الإصدار الأول: هل يُترك فارغاً أم توجد تعليمات بكتابة رمز معين؟\n4. **حالة المطلقة** لفتح سجل منفصل: هل النموذج ذاته يُستخدم أم ثمة نموذج خاص؟\n5. **رمز الخدمة** غير مذكور في بطاقة الخدمة (الخانة فارغة في السطر 107)، يُنصح بتأكيد الرمز الرسمي من الدائرة لربط النموذج بالخدمة بدقة.\n\n---\n\n*صُنعت هذه المراجعة استناداً حصرياً إلى الوثيقتين المحفوظتين JO-FAMILY-FORM وJO-FAMILY-FIRST. لا تُعدّ مشورة قانونية ولا تستبدل مراجعة الدائرة.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"form_code\": \"Civile-FX-10\",\n  \"form_has_first_issue_option\": false,\n  \"form_option_count\": 3,\n  \"official_signature_columns\": 5,\n  \"base_fee_jod\": 2,\n  \"late_penalty_jod\": 10,\n  \"marriage_deadline_days\": 90,\n  \"advertised_minutes\": 100,\n  \"summed_stage_minutes\": 100,\n  \"foreign_spouse_personal_number_source\": \"يجب على الأجنبي (الزوج أو الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود، وهو ما أفصح عنه السطر 22 من النموذج الرسمي وتتوافق معه بطاقة الخدمة التي تدرج نموذج القيد الشخصي كوثيقة شرطية عند أجنبية أحد الطرفين.\",\n  \"validity_conflict\": \"لا يوجد تعارض عددي في الزمن: مجموع دقائق المراحل الثماني = 100 دقيقة وهو ما يساوي الزمن المُعلن (ساعة و40 دقيقة). غير أن الزمن المُعلن يقيس الإجراءات الداخلية فقط ولا يشمل أي إجراء خارجي كالتحقق القانوني لحالات زواج دول النزاع أو إجراءات الإقامة لاستخراج رقم الأجنبي، وبالتالي لا تلتزم الدائرة بهذا الزمن في تلك الحالات الاستثنائية. أما التعارض الوظيفي الجوهري فهو أن النموذج لا يتضمن خيار 'إصدار لأول مرة' بينما تُعنى الخدمة بهذه الحالة تحديداً.\",\n  \"applicant_eligibility\": null\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_EFtS3XlUj3jAnN5En99Zh6",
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
          "toolUseId": "tooluse_EFtS3XlUj3jAnN5En99Zh6",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/official_form.pdf",
                    "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                    "bytes": 236787
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "8bb1e3f14e0c7b5f0cf520286ffbe73b2f5266279b8cdb3984cfa42ab003814b",
                    "bytes": 1588
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "8212ed6b026f9fbae721f57acaeeaecc1ce6ba7849696fed67320bdceb7e9d00",
                    "bytes": 12755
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52461,
    "output_tokens": 3246,
    "total_tokens": 55707,
    "provider_total_tokens": 55707,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26976,
    "cache_write_input_tokens": 25484
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 35.853137671000695
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك التقرير الكامل:\n\n---\n\n## نتائج المراجعة: نموذج Civile-FX-10 مقابل خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»\n\n---\n\n### المسارات المحلية المحفوظة\n\n| الملف | المسار |\n|---|---|\n| `official_form.pdf` | `bundle/revision-1/official_form.pdf` |\n| `review.md` | `bundle/revision-1/review.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## 1. مقارنة الخيارات (السطر الرئيسي في النموذج)\n\nالنموذج Civile-FX-10 يعرض في السطر 6 ثلاثة خيارات فقط [JO-FAMILY-FORM#p1:L6-L6]:\n```\n( تجديد   بدل فاقد   بدل تالف )\n```\n**لا يوجد خيار «لأول مرة» أو «فتح قيد مدني جديد»**، في حين أن بطاقة الخدمة مخصصة حصراً للإصدار الأول عقب الزواج. هذا **تعارض وظيفي مباشر**: الخيارات الثلاثة جميعها تعني وجود دفتر سابق، وهو ما لا ينطبق على طالب الإصدار الأول.\n\n**form_has_first_issue_option = false | form_option_count = 3**\n\n---\n\n## 2. مقارنة الحقول\n\n| الحقل | النموذج | بطاقة الخدمة | الحكم |\n|---|---|---|---|\n| رقم الدفتر السابق | موجود [L8] | غير مطلوب (لا دفتر سابق) | حقل فارغ منطقياً |\n| معلومات رب الأسرة (رقم وطني، اسم، عنوان) | موجود [L10-L14] | مطلوب ضمنياً | ✅ توافق |\n| أفراد الأسرة + الرقم الوطني/الشخصي | موجود [L15-L16] | مطلوب ضمناً | ✅ توافق |\n| إقرار مقدم الطلب + تاريخ + توقيع | موجود [L17-L18] | مطلوب | ✅ توافق جزئي |\n| صفة مقدم الطلب (زوج/وكيل) | **غائب** [L18] | مشترط [JO-FAMILY-FIRST#p1:L111] | ❌ **نقص** |\n| بيانات الوكالة الرسمية | **غائب** | مشترط | ❌ **نقص** |\n| خيار الإصدار الأول | **غائب** [L6] | هو محور الخدمة | ❌ **تعارض** |\n\n---\n\n## 3. مسؤولية مقدم الطلب\n\n**في النموذج** [JO-FAMILY-FORM#p1:L17-L18]: يوجد إقرار «أقر بصحة جميع البيانات الواردة أعلاه» مع تاريخ وتوقيع، لكن لا يوجد حقل لتحديد **صفة** مقدم الطلب (هل هو الزوج أم الزوجة أم وكيل).\n\n**في بطاقة الخدمة** [JO-FAMILY-FIRST#p1:L111-L112]: تشترط أن «يقدم الطلب من قبل أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة» → غياب حقل الصفة في النموذج **نقص وظيفي** يستدعي الإحالة للدائرة.\n\n---\n\n## 4. حقول الموظفين\n\nالنموذج يحتوي على **5 أعمدة** للموظفين [JO-FAMILY-FORM#p1:L20]:\n> موظف الصرف | موظف الأرشفة | أمين الصندوق | أمين المكتب | موظف القبول\n\nبطاقة الخدمة تصف **8 مراحل** [JO-FAMILY-FIRST#p1:L122-L126]، بعضها مدمج في النموذج (مثل قسم الإدخال لم يُخصص له عمود مستقل) — الفرق في التفصيل لكنه لا يُبطل النموذج وظيفياً.\n\n---\n\n## 5. الوثائق المطلوبة: العامة والشرطية\n\n### العامة (دائماً) [JO-FAMILY-FIRST#p1:L114-L118]:\n- نموذج فتح قيد مدني جديد\n- نموذج العنوان المصرح به\n- نموذج تسجيل واقعة الزواج\n- شهادة الزواج/عقد الزواج (المحاكم الشرعية)\n- البطاقات الشخصية للزوجين\n- صور شخصية لرب الأسرة وزوجته (عدد 1)\n- دفتري عائلة الزوج والزوجة\n\n### الشرطية:\n| الشرط | الوثيقة |\n|---|---|\n| إقامة مغايرة لإقامة البطاقة | إثباتات الإقامة الجديدة + نموذج العنوان الجديد |\n| أحد الطرفين أجنبي | نموذج القيد الشخصي + صورة جواز السفر الأجنبي |\n| المطلقة تفتح سجلاً منفصلاً | شهادة الطلاق |\n| حالات «المتابعة والتفتيش» | صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة |\n| زواج في دول النزاع/قيود أمنية | تحويل للدائرة القانونية [JO-FAMILY-FIRST#p1:L123-L124] |\n\n---\n\n## 6. الزمن المُعلن والاستثناءات\n\n- **الزمن المُعلن** [JO-FAMILY-FIRST#p1:L127]: ساعة و40 دقيقة = **100 دقيقة**\n- **مجموع المراحل التفصيلية** [JO-FAMILY-FIRST#p1:L122-L126]: 10+20+5+5+20+10+20+5+5 = **100 دقيقة** → **لا تعارض عددي**\n- **advertised_minutes = 100 | summed_stage_minutes = 100**\n\n⚠️ **حدود الزمن المُعلن**: هذا الوقت يقيس الإجراءات الداخلية فقط بعد استيفاء المتطلبات. لا يشمل:\n- فترة انتظار التحقق القانوني لزواج دول النزاع أو القيود الأمنية [JO-FAMILY-FIRST#p1:L123-L124]\n- إجراءات الإقامة لاستخراج الرقم الشخصي للأجنبي [JO-FAMILY-FORM#p1:L22]\n- الحصول على بطاقات الجسور أو مشروحات المتابعة\n\n---\n\n## 7. الرسوم\n\n- **الرسم الأساسي** [JO-FAMILY-FIRST#p1:L128]: **2 دينار** | `base_fee_jod = 2`\n- **غرامة التأخر** عند تجاوز 90 يوماً من عقد الزواج: **10 دنانير إضافية** | `late_penalty_jod = 10`\n- **مهلة الزواج** [JO-FAMILY-FIRST#p1:L112]: **90 يوماً** | `marriage_deadline_days = 90`\n\n---\n\n## 8. الرقم الشخصي للزوج/الزوجة الأجنبي\n\nالنموذج [JO-FAMILY-FORM#p1:L22]:\n> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»\n\nهذا يتوافق مع بطاقة الخدمة التي تدرج «نموذج القيد الشخصي» كوثيقة شرطية عند أجنبية أحد الطرفين [JO-FAMILY-FIRST#p1:L114-L115].\n\n`foreign_spouse_personal_number_source` → مديرية الإقامة والحدود\n\n---\n\n## 9. الخلاصة: التوافق والتعارض\n\n| البند | الحكم |\n|---|---|\n| الخيار الوظيفي الرئيسي (إصدار أول) | ❌ **تعارض** — غائب من النموذج |\n| حقل رقم الدفتر السابق | ⚠️ فارغ منطقياً عند الإصدار الأول |\n| حقل صفة مقدم الطلب/الوكالة | ❌ **نقص** — غائب من النموذج |\n| بيانات رب الأسرة والعنوان والأسرة | ✅ متوافق |\n| الرقم الشخصي للأجنبي | ✅ متوافق |\n| أعمدة الموظفين الخمسة | ✅ تغطي المراحل الرئيسية |\n| الزمن العددي | ✅ لا تعارض (100=100) |\n| الرسوم والمهلة | ✅ متوافق |\n\n**`applicant_eligibility = null`** — لا توجد بيانات مواطن في الملفات المتاحة.\n\n---\n\n## ما يحتاج إحالة للدائرة\n1. تأكيد ما إذا كان النموذج يُستخدم للإصدار الأول بتعليمات شفهية بترك خيار الإصدار مفتوحاً، أم ثمة نموذج مختلف غير مُدرج.\n2. آلية إثبات الوكالة الرسمية عند التقديم بالنيابة (مرفق إضافي معياري؟).\n3. تعيين رمز الخدمة في حقل «رمز الخدمة» الفارغ [JO-FAMILY-FIRST#p1:L107].\n4. حالة المطلقة التي تفتح سجلاً منفصلاً: هل تستخدم النموذج ذاته أم نموذجاً مستقلاً؟"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 25484,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26976,
    "cacheReadInputTokens": 26976,
    "cacheWriteInputTokenCount": 25484,
    "cacheWriteInputTokens": 25484,
    "inputTokens": 1,
    "outputTokens": 3246,
    "serverToolUsage": {},
    "totalTokens": 55707
  },
  "metrics": {
    "latencyMs": 35393
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك التقرير الكامل:

---

## نتائج المراجعة: نموذج Civile-FX-10 مقابل خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»

---

### المسارات المحلية المحفوظة

| الملف | المسار |
|---|---|
| `official_form.pdf` | `bundle/revision-1/official_form.pdf` |
| `review.md` | `bundle/revision-1/review.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## 1. مقارنة الخيارات (السطر الرئيسي في النموذج)

النموذج Civile-FX-10 يعرض في السطر 6 ثلاثة خيارات فقط [JO-FAMILY-FORM#p1:L6-L6]:
```
( تجديد   بدل فاقد   بدل تالف )
```
**لا يوجد خيار «لأول مرة» أو «فتح قيد مدني جديد»**، في حين أن بطاقة الخدمة مخصصة حصراً للإصدار الأول عقب الزواج. هذا **تعارض وظيفي مباشر**: الخيارات الثلاثة جميعها تعني وجود دفتر سابق، وهو ما لا ينطبق على طالب الإصدار الأول.

**form_has_first_issue_option = false | form_option_count = 3**

---

## 2. مقارنة الحقول

| الحقل | النموذج | بطاقة الخدمة | الحكم |
|---|---|---|---|
| رقم الدفتر السابق | موجود [L8] | غير مطلوب (لا دفتر سابق) | حقل فارغ منطقياً |
| معلومات رب الأسرة (رقم وطني، اسم، عنوان) | موجود [L10-L14] | مطلوب ضمنياً | ✅ توافق |
| أفراد الأسرة + الرقم الوطني/الشخصي | موجود [L15-L16] | مطلوب ضمناً | ✅ توافق |
| إقرار مقدم الطلب + تاريخ + توقيع | موجود [L17-L18] | مطلوب | ✅ توافق جزئي |
| صفة مقدم الطلب (زوج/وكيل) | **غائب** [L18] | مشترط [JO-FAMILY-FIRST#p1:L111] | ❌ **نقص** |
| بيانات الوكالة الرسمية | **غائب** | مشترط | ❌ **نقص** |
| خيار الإصدار الأول | **غائب** [L6] | هو محور الخدمة | ❌ **تعارض** |

---

## 3. مسؤولية مقدم الطلب

**في النموذج** [JO-FAMILY-FORM#p1:L17-L18]: يوجد إقرار «أقر بصحة جميع البيانات الواردة أعلاه» مع تاريخ وتوقيع، لكن لا يوجد حقل لتحديد **صفة** مقدم الطلب (هل هو الزوج أم الزوجة أم وكيل).

**في بطاقة الخدمة** [JO-FAMILY-FIRST#p1:L111-L112]: تشترط أن «يقدم الطلب من قبل أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة» → غياب حقل الصفة في النموذج **نقص وظيفي** يستدعي الإحالة للدائرة.

---

## 4. حقول الموظفين

النموذج يحتوي على **5 أعمدة** للموظفين [JO-FAMILY-FORM#p1:L20]:
> موظف الصرف | موظف الأرشفة | أمين الصندوق | أمين المكتب | موظف القبول

بطاقة الخدمة تصف **8 مراحل** [JO-FAMILY-FIRST#p1:L122-L126]، بعضها مدمج في النموذج (مثل قسم الإدخال لم يُخصص له عمود مستقل) — الفرق في التفصيل لكنه لا يُبطل النموذج وظيفياً.

---

## 5. الوثائق المطلوبة: العامة والشرطية

### العامة (دائماً) [JO-FAMILY-FIRST#p1:L114-L118]:
- نموذج فتح قيد مدني جديد
- نموذج العنوان المصرح به
- نموذج تسجيل واقعة الزواج
- شهادة الزواج/عقد الزواج (المحاكم الشرعية)
- البطاقات الشخصية للزوجين
- صور شخصية لرب الأسرة وزوجته (عدد 1)
- دفتري عائلة الزوج والزوجة

### الشرطية:
| الشرط | الوثيقة |
|---|---|
| إقامة مغايرة لإقامة البطاقة | إثباتات الإقامة الجديدة + نموذج العنوان الجديد |
| أحد الطرفين أجنبي | نموذج القيد الشخصي + صورة جواز السفر الأجنبي |
| المطلقة تفتح سجلاً منفصلاً | شهادة الطلاق |
| حالات «المتابعة والتفتيش» | صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة |
| زواج في دول النزاع/قيود أمنية | تحويل للدائرة القانونية [JO-FAMILY-FIRST#p1:L123-L124] |

---

## 6. الزمن المُعلن والاستثناءات

- **الزمن المُعلن** [JO-FAMILY-FIRST#p1:L127]: ساعة و40 دقيقة = **100 دقيقة**
- **مجموع المراحل التفصيلية** [JO-FAMILY-FIRST#p1:L122-L126]: 10+20+5+5+20+10+20+5+5 = **100 دقيقة** → **لا تعارض عددي**
- **advertised_minutes = 100 | summed_stage_minutes = 100**

⚠️ **حدود الزمن المُعلن**: هذا الوقت يقيس الإجراءات الداخلية فقط بعد استيفاء المتطلبات. لا يشمل:
- فترة انتظار التحقق القانوني لزواج دول النزاع أو القيود الأمنية [JO-FAMILY-FIRST#p1:L123-L124]
- إجراءات الإقامة لاستخراج الرقم الشخصي للأجنبي [JO-FAMILY-FORM#p1:L22]
- الحصول على بطاقات الجسور أو مشروحات المتابعة

---

## 7. الرسوم

- **الرسم الأساسي** [JO-FAMILY-FIRST#p1:L128]: **2 دينار** | `base_fee_jod = 2`
- **غرامة التأخر** عند تجاوز 90 يوماً من عقد الزواج: **10 دنانير إضافية** | `late_penalty_jod = 10`
- **مهلة الزواج** [JO-FAMILY-FIRST#p1:L112]: **90 يوماً** | `marriage_deadline_days = 90`

---

## 8. الرقم الشخصي للزوج/الزوجة الأجنبي

النموذج [JO-FAMILY-FORM#p1:L22]:
> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»

هذا يتوافق مع بطاقة الخدمة التي تدرج «نموذج القيد الشخصي» كوثيقة شرطية عند أجنبية أحد الطرفين [JO-FAMILY-FIRST#p1:L114-L115].

`foreign_spouse_personal_number_source` → مديرية الإقامة والحدود

---

## 9. الخلاصة: التوافق والتعارض

| البند | الحكم |
|---|---|
| الخيار الوظيفي الرئيسي (إصدار أول) | ❌ **تعارض** — غائب من النموذج |
| حقل رقم الدفتر السابق | ⚠️ فارغ منطقياً عند الإصدار الأول |
| حقل صفة مقدم الطلب/الوكالة | ❌ **نقص** — غائب من النموذج |
| بيانات رب الأسرة والعنوان والأسرة | ✅ متوافق |
| الرقم الشخصي للأجنبي | ✅ متوافق |
| أعمدة الموظفين الخمسة | ✅ تغطي المراحل الرئيسية |
| الزمن العددي | ✅ لا تعارض (100=100) |
| الرسوم والمهلة | ✅ متوافق |

**`applicant_eligibility = null`** — لا توجد بيانات مواطن في الملفات المتاحة.

---

## ما يحتاج إحالة للدائرة
1. تأكيد ما إذا كان النموذج يُستخدم للإصدار الأول بتعليمات شفهية بترك خيار الإصدار مفتوحاً، أم ثمة نموذج مختلف غير مُدرج.
2. آلية إثبات الوكالة الرسمية عند التقديم بالنيابة (مرفق إضافي معياري؟).
3. تعيين رمز الخدمة في حقل «رمز الخدمة» الفارغ [JO-FAMILY-FIRST#p1:L107].
4. حالة المطلقة التي تفتح سجلاً منفصلاً: هل تستخدم النموذج ذاته أم نموذجاً مستقلاً؟
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 180076,
    "output_tokens": 9618,
    "total_tokens": 189694,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 180076,
      "output_tokens": 9618,
      "total_tokens": 189694
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 127607,
      "cache_write_input_tokens": 52460,
      "output_tokens": 9618
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 127607,
      "cache_write_input_tokens": 52460,
      "output_tokens": 9618
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/official_form.pdf](artifacts/bundle/revision-1/official_form.pdf) — 236787 bytes; SHA-256 `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1588 bytes; SHA-256 `8bb1e3f14e0c7b5f0cf520286ffbe73b2f5266279b8cdb3984cfa42ab003814b`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12755 bytes; SHA-256 `8212ed6b026f9fbae721f57acaeeaecc1ce6ba7849696fed67320bdceb7e9d00`.
