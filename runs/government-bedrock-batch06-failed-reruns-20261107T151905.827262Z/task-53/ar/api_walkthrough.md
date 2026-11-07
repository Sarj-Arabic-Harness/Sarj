# Exact Bedrock Converse walkthrough — GOV-TA-AE-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-009-ar",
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
    "conditions_sha256": "bd62736d4df67dc1c1450628e1ef7d6c2b5a2b9509393bc6b86e7a15f429e05f",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "قارن بطاقة خدمة شهادات الموطن الضريبي والأنشطة التجارية مع دليل TPGTR1 المتاح، وأنشئ سجل قرار ورسوم يميز بين شهادة الموطن والأنشطة، وبين فئات مقدمي الطلب والنسخة الإلكترونية والورقية والنموذج الدولي. لا يوجد ملف إقامة أو شركة بعينها. احفظ calculations.csv بأعمدة category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed؛ الصفوف trc_registered,trc_unregistered_natural,trc_unregistered_legal,commercial_activity، وجميع القيم بالدرهم. احفظ result.json بمفاتيح fees,clocks,eligibility_routes,precedence,unknown_inputs. fees يحتوي prepaid_before_submission,refundable_if_rejected,tax_group_discount_supported قيماً منطقية. clocks يحتوي complete_application_workdays,paper_after_payment_workdays,international_form_workdays,international_form_noncompletion_workdays,combined_paper_and_form_workdays أعداداً، مع شرح نقطة بداية كل مدة. precedence سجل للفروق وكيف حسمتها المصادر نفسها. unknown_inputs يحتوي applicant_type,tax_registration,residence_evidence,treaty,actual_due_date بقيم null. وثّق في review.md لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13422,
    "output_tokens": 28,
    "total_tokens": 13450,
    "provider_total_tokens": 13450,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13419
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5574185520000015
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
            "toolUseId": "tooluse_A8BzT4asIaFxOfcZ6lFGcf",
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
        "inputTokens": 13419,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13419,
    "cacheWriteInputTokens": 13419,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13450
  },
  "metrics": {
    "latencyMs": 1000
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
          "toolUseId": "tooluse_A8BzT4asIaFxOfcZ6lFGcf",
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
          "toolUseId": "tooluse_A8BzT4asIaFxOfcZ6lFGcf",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-FTA-CERTIFICATES",
                    "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                    "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                    "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      583
                    ]
                  },
                  {
                    "document_id": "AE-FTA-TRC-GUIDE",
                    "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                    "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                    "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 59,
                    "page_line_counts": [
                      4,
                      35,
                      22,
                      23,
                      25,
                      26,
                      14,
                      30,
                      32,
                      26,
                      25,
                      28,
                      27,
                      28,
                      30,
                      28,
                      29,
                      29,
                      30,
                      30,
                      33,
                      26,
                      28,
                      31,
                      28,
                      31,
                      31,
                      11,
                      29,
                      28,
                      32,
                      27,
                      22,
                      28,
                      27,
                      25,
                      27,
                      27,
                      28,
                      29,
                      18,
                      29,
                      31,
                      30,
                      31,
                      29,
                      24,
                      26,
                      25,
                      27,
                      32,
                      32,
                      27,
                      8,
                      28,
                      19,
                      49,
                      30,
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
    "input_tokens": 14002,
    "output_tokens": 108,
    "total_tokens": 14110,
    "provider_total_tokens": 14110,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13419,
    "cache_write_input_tokens": 582
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7779852249999522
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
              "document_id": "AE-FTA-CERTIFICATES",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_6ydK2pz56Vw84TafyAdEDC",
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
        "inputTokens": 582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13419,
    "cacheReadInputTokens": 13419,
    "cacheWriteInputTokenCount": 582,
    "cacheWriteInputTokens": 582,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 14110
  },
  "metrics": {
    "latencyMs": 1289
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
            "document_id": "AE-FTA-CERTIFICATES",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_6ydK2pz56Vw84TafyAdEDC",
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
          "toolUseId": "tooluse_6ydK2pz56Vw84TafyAdEDC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "خدمات الهيئة متاحة فقط عبر الهوية الرقمية! سجل في الهوية الرقمية هنا <https://selfcare.uaepass.ae>"
                  },
                  {
                    "line": 2,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 3,
                    "text": "[image: نظام النجوم العالمي لتصنيف الخدمات] https://tax.gov.ae/en/images/header/4Stars.webp Gold star Logo <javascript:openDialog('dialog_goldstarModal',this);>"
                  },
                  {
                    "line": 4,
                    "text": "[image: حكومة الإمارات] https://tax.gov.ae/ar/images/header/logo-UAE-new-2026.webp"
                  },
                  {
                    "line": 5,
                    "text": "الصفحة الرئيسية <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 6,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 7,
                    "text": "show Submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 8,
                    "text": "Column 0"
                  },
                  {
                    "line": 9,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx>"
                  },
                  {
                    "line": 10,
                    "text": "رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx>"
                  },
                  {
                    "line": 11,
                    "text": "استراتيجيتنا 2023 - 2026 <https://tax.gov.ae/ar/about.fta/fta.strategy.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "لماذا تفرض الضرائب؟ <https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx>"
                  },
                  {
                    "line": 14,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 15,
                    "text": "برنامج \"تصفير البيروقراطية \" <https://tax.gov.ae/ar/about.fta/zgb.aspx>"
                  },
                  {
                    "line": 16,
                    "text": "المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 18,
                    "text": "show Submenu for \"الضرائب\""
                  },
                  {
                    "line": 19,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 20,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 21,
                    "text": "ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx>"
                  },
                  {
                    "line": 22,
                    "text": "موضوعات ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/vat.topics.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "لاسترداد ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/refunds.aspx>"
                  },
                  {
                    "line": 24,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/Vat/guides.references.aspx>"
                  },
                  {
                    "line": 25,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/Vat/elearning.aspx>"
                  },
                  {
                    "line": 26,
                    "text": "الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx>"
                  },
                  {
                    "line": 27,
                    "text": "موضوعات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.topics.aspx>"
                  },
                  {
                    "line": 28,
                    "text": "سيناريوهات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excisetax.scenarios.aspx>"
                  },
                  {
                    "line": 29,
                    "text": "لاسترداد الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.refunds.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/excise.tax/guides.listing.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/excise.tax/excise.elearning.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 33,
                    "text": "موضوعات ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.topics.aspx>"
                  },
                  {
                    "line": 34,
                    "text": "الورش الافتراضية لضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/events.aspx>"
                  },
                  {
                    "line": 35,
                    "text": "ورش عمل ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/Workshops.aspx>"
                  },
                  {
                    "line": 36,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/taxes/corporate.tax/faqs.aspx>"
                  },
                  {
                    "line": 37,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.guides.references.aspx>"
                  },
                  {
                    "line": 38,
                    "text": "الأنشطة الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 39,
                    "text": "show Submenu for \"الأنشطة الاقتصادية الواقعية\""
                  },
                  {
                    "line": 40,
                    "text": "Column 0"
                  },
                  {
                    "line": 41,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx>"
                  },
                  {
                    "line": 42,
                    "text": "الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 43,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 44,
                    "text": "show Submenu for \"الدعم الضريبي\""
                  },
                  {
                    "line": 45,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 46,
                    "text": "شركات التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx>"
                  },
                  {
                    "line": 47,
                    "text": "مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx>"
                  },
                  {
                    "line": 48,
                    "text": "برنامج الوكيل الضريبي الإماراتي <https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx>"
                  },
                  {
                    "line": 49,
                    "text": "الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask>"
                  },
                  {
                    "line": 50,
                    "text": "مجموعة الأعمال الاستشارية <https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 51,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx>"
                  },
                  {
                    "line": 52,
                    "text": "كيف تصبح وكيل ضريبي؟ <https://tax.gov.ae/ar/tax.support/tax.agents/how.to.become.a.tax.agent.aspx>"
                  },
                  {
                    "line": 53,
                    "text": "الوكلاء الضريبيون المسجلون <https://tax.gov.ae/ar/tax.support/tax.agents/registered.tax.agents.aspx>"
                  },
                  {
                    "line": 54,
                    "text": "تجديد التسجيل كوكيل ضريبي <https://tax.gov.ae/ar/tax.support/tax.agents/tax.agent.renewal.aspx>"
                  },
                  {
                    "line": 55,
                    "text": "مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx>"
                  },
                  {
                    "line": 56,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 57,
                    "text": "show Submenu for \"الخدمات \""
                  },
                  {
                    "line": 58,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 59,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration>"
                  },
                  {
                    "line": 60,
                    "text": "استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds>"
                  },
                  {
                    "line": 61,
                    "text": "خدمة المتعاملين <https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service>"
                  },
                  {
                    "line": 62,
                    "text": "خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx>"
                  },
                  {
                    "line": 63,
                    "text": "إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 64,
                    "text": "Column 1 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 65,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 66,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 67,
                    "text": "show Submenu for \"البيانات المفتوحة\""
                  },
                  {
                    "line": 68,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 69,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx>"
                  },
                  {
                    "line": 70,
                    "text": "البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx>"
                  },
                  {
                    "line": 71,
                    "text": "الميزانية الاتحادية (2026-2015) <https://mof.gov.ae/federal-budgets-ar-2021-2015-2/>"
                  },
                  {
                    "line": 72,
                    "text": "خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx>"
                  },
                  {
                    "line": 73,
                    "text": "عرض ثلاثي الأبعاد البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.3d.aspx>"
                  },
                  {
                    "line": 74,
                    "text": "سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx>"
                  },
                  {
                    "line": 75,
                    "text": "بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 76,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 77,
                    "text": "show Submenu for \"التشريعات\""
                  },
                  {
                    "line": 78,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 79,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 80,
                    "text": "أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 81,
                    "text": "تسجيل الدخول <https://tax.gov.ae/ar/user/login.aspx>"
                  },
                  {
                    "line": 82,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 83,
                    "text": "search in site"
                  },
                  {
                    "line": 84,
                    "text": "بحث"
                  },
                  {
                    "line": 85,
                    "text": "استمع لهذه الصفحة <javascript:void(0);>"
                  },
                  {
                    "line": 86,
                    "text": "استمع لهذه الصفحة"
                  },
                  {
                    "line": 87,
                    "text": "سهولة الوصول <javascript:OpenAccessibility();>"
                  },
                  {
                    "line": 88,
                    "text": "سهولة الوصول"
                  },
                  {
                    "line": 89,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 90,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 91,
                    "text": "ابحث في الموقع Search <javascript:void(0);> Search <javascript:__doPostBack('ctl00$ctrlHeader$ctlDLSMenu$headernavRightMenu$lbSearch_desktop','')>"
                  },
                  {
                    "line": 92,
                    "text": "الصفحة الرئيسية (current) <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 93,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 94,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx> رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx> استراتيجيتنا 2023 - 2026"
                  },
                  {
                    "line": 95,
                    "text": "<https://tax.gov.ae/ar/about.fta/fta.strategy.aspx> جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx> لماذا تفرض الضرائب؟"
                  },
                  {
                    "line": 96,
                    "text": "<https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx> ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx> برنامج \"تصفير البيروقراطية \""
                  },
                  {
                    "line": 97,
                    "text": "<https://tax.gov.ae/ar/about.fta/zgb.aspx> المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 98,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 99,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx> ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx> الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx> ضريبة"
                  },
                  {
                    "line": 100,
                    "text": "الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 101,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 102,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx> الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 103,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 104,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx> مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx> شركات"
                  },
                  {
                    "line": 105,
                    "text": "التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx> مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx> برنامج الوكيل الضريبي الإماراتي"
                  },
                  {
                    "line": 106,
                    "text": "<https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx> الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask> مجموعة الأعمال الاستشارية"
                  },
                  {
                    "line": 107,
                    "text": "<https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 109,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration> استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds> خدمة المتعاملين"
                  },
                  {
                    "line": 110,
                    "text": "<https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service> خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx> إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 111,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 112,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 113,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx> البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx> الميزانية الاتحادية (2026-2015)"
                  },
                  {
                    "line": 114,
                    "text": "<https://mof.gov.ae/federal-budgets-ar-2021-2015-2/> خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx> عرض ثلاثي الأبعاد البيانات المفتوحة"
                  },
                  {
                    "line": 115,
                    "text": "<https://tax.gov.ae/ar/open.data/opendata.3d.aspx> سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx> بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 116,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 117,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx> أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 118,
                    "text": "الخدمات الإلكترونية <https://eservices.tax.gov.ae/en-us>"
                  },
                  {
                    "line": 119,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp Logo <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 120,
                    "text": "[image: نظام النجوم العالمي لتصنيف الخدمات] https://tax.gov.ae/en/images/header/4Stars.webp Gold star Logo <javascript:openDialog('dialog_goldstarModal',this);>"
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
    "input_tokens": 19798,
    "output_tokens": 108,
    "total_tokens": 19906,
    "provider_total_tokens": 19906,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14001,
    "cache_write_input_tokens": 5796
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.871264927000027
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_gYhyjeM763KWr5gqwl17KO",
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
        "inputTokens": 5796,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14001,
    "cacheReadInputTokens": 14001,
    "cacheWriteInputTokenCount": 5796,
    "cacheWriteInputTokens": 5796,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 19906
  },
  "metrics": {
    "latencyMs": 1432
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_gYhyjeM763KWr5gqwl17KO",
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
          "toolUseId": "tooluse_gYhyjeM763KWr5gqwl17KO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "[image: حكومة الإمارات] https://tax.gov.ae/ar/images/header/logo-UAE-new-2026.webp"
                  },
                  {
                    "line": 122,
                    "text": "Toggle main menu"
                  },
                  {
                    "line": 123,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 124,
                    "text": "search in site"
                  },
                  {
                    "line": 125,
                    "text": "Close main menu"
                  },
                  {
                    "line": 126,
                    "text": "ابحث في الموقع Search <javascript:void(0);> Search <javascript:__doPostBack('ctl00$ctrlHeader$ctlDLSMenuMobile$lbSearch_mobile','')>"
                  },
                  {
                    "line": 127,
                    "text": "الصفحة الرئيسية <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 128,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 129,
                    "text": "show Submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 130,
                    "text": "Column 0"
                  },
                  {
                    "line": 131,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx>"
                  },
                  {
                    "line": 132,
                    "text": "رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx>"
                  },
                  {
                    "line": 133,
                    "text": "استراتيجيتنا 2023 - 2026 <https://tax.gov.ae/ar/about.fta/fta.strategy.aspx>"
                  },
                  {
                    "line": 134,
                    "text": "جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx>"
                  },
                  {
                    "line": 135,
                    "text": "لماذا تفرض الضرائب؟ <https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx>"
                  },
                  {
                    "line": 136,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 137,
                    "text": "برنامج \"تصفير البيروقراطية \" <https://tax.gov.ae/ar/about.fta/zgb.aspx>"
                  },
                  {
                    "line": 138,
                    "text": "المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 139,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 140,
                    "text": "show Submenu for \"الضرائب\""
                  },
                  {
                    "line": 141,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 142,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 143,
                    "text": "ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx>"
                  },
                  {
                    "line": 144,
                    "text": "موضوعات ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/vat.topics.aspx>"
                  },
                  {
                    "line": 145,
                    "text": "لاسترداد ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/refunds.aspx>"
                  },
                  {
                    "line": 146,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/Vat/guides.references.aspx>"
                  },
                  {
                    "line": 147,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/Vat/elearning.aspx>"
                  },
                  {
                    "line": 148,
                    "text": "الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx>"
                  },
                  {
                    "line": 149,
                    "text": "موضوعات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.topics.aspx>"
                  },
                  {
                    "line": 150,
                    "text": "سيناريوهات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excisetax.scenarios.aspx>"
                  },
                  {
                    "line": 151,
                    "text": "لاسترداد الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.refunds.aspx>"
                  },
                  {
                    "line": 152,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/excise.tax/guides.listing.aspx>"
                  },
                  {
                    "line": 153,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/excise.tax/excise.elearning.aspx>"
                  },
                  {
                    "line": 154,
                    "text": "ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 155,
                    "text": "موضوعات ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.topics.aspx>"
                  },
                  {
                    "line": 156,
                    "text": "الورش الافتراضية لضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/events.aspx>"
                  },
                  {
                    "line": 157,
                    "text": "ورش عمل ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/Workshops.aspx>"
                  },
                  {
                    "line": 158,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/taxes/corporate.tax/faqs.aspx>"
                  },
                  {
                    "line": 159,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.guides.references.aspx>"
                  },
                  {
                    "line": 160,
                    "text": "الأنشطة الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 161,
                    "text": "show Submenu for \"الأنشطة الاقتصادية الواقعية\""
                  },
                  {
                    "line": 162,
                    "text": "Column 0"
                  },
                  {
                    "line": 163,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx>"
                  },
                  {
                    "line": 164,
                    "text": "الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 165,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 166,
                    "text": "show Submenu for \"الدعم الضريبي\""
                  },
                  {
                    "line": 167,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 168,
                    "text": "شركات التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx>"
                  },
                  {
                    "line": 169,
                    "text": "مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx>"
                  },
                  {
                    "line": 170,
                    "text": "برنامج الوكيل الضريبي الإماراتي <https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx>"
                  },
                  {
                    "line": 171,
                    "text": "الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask>"
                  },
                  {
                    "line": 172,
                    "text": "مجموعة الأعمال الاستشارية <https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 173,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx>"
                  },
                  {
                    "line": 174,
                    "text": "كيف تصبح وكيل ضريبي؟ <https://tax.gov.ae/ar/tax.support/tax.agents/how.to.become.a.tax.agent.aspx>"
                  },
                  {
                    "line": 175,
                    "text": "الوكلاء الضريبيون المسجلون <https://tax.gov.ae/ar/tax.support/tax.agents/registered.tax.agents.aspx>"
                  },
                  {
                    "line": 176,
                    "text": "تجديد التسجيل كوكيل ضريبي <https://tax.gov.ae/ar/tax.support/tax.agents/tax.agent.renewal.aspx>"
                  },
                  {
                    "line": 177,
                    "text": "مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx>"
                  },
                  {
                    "line": 178,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 179,
                    "text": "show Submenu for \"الخدمات \""
                  },
                  {
                    "line": 180,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 181,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration>"
                  },
                  {
                    "line": 182,
                    "text": "استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds>"
                  },
                  {
                    "line": 183,
                    "text": "خدمة المتعاملين <https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service>"
                  },
                  {
                    "line": 184,
                    "text": "خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx>"
                  },
                  {
                    "line": 185,
                    "text": "إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 186,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 187,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 188,
                    "text": "show Submenu for \"البيانات المفتوحة\""
                  },
                  {
                    "line": 189,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 190,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx>"
                  },
                  {
                    "line": 191,
                    "text": "البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx>"
                  },
                  {
                    "line": 192,
                    "text": "الميزانية الاتحادية (2026-2015) <https://mof.gov.ae/federal-budgets-ar-2021-2015-2/>"
                  },
                  {
                    "line": 193,
                    "text": "خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx>"
                  },
                  {
                    "line": 194,
                    "text": "عرض ثلاثي الأبعاد البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.3d.aspx>"
                  },
                  {
                    "line": 195,
                    "text": "سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx>"
                  },
                  {
                    "line": 196,
                    "text": "بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 197,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 198,
                    "text": "show Submenu for \"التشريعات\""
                  },
                  {
                    "line": 199,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 200,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 201,
                    "text": "أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 202,
                    "text": "تسجيل الدخول <https://tax.gov.ae/ar/user/login.aspx>"
                  },
                  {
                    "line": 203,
                    "text": "استمع لهذه الصفحة <javascript:void(0);>"
                  },
                  {
                    "line": 204,
                    "text": "سهولة الوصول <javascript:OpenAccessibility();>"
                  },
                  {
                    "line": 205,
                    "text": "تغيير اللغة <javascript:openDialog('dialog_langSwitchModal',this);>"
                  },
                  {
                    "line": 206,
                    "text": "روابط سريعة <javascript:void(0);>"
                  },
                  {
                    "line": 207,
                    "text": "Listen"
                  },
                  {
                    "line": 208,
                    "text": "<https://app-as.readspeaker.com/cgi-bin/rsent?customerid=12549&lang=ar_ar&readclass=mainContent,footer-1,footer-2&url=https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx?>"
                  },
                  {
                    "line": 209,
                    "text": "أغلق <javascript:void(0);>"
                  },
                  {
                    "line": 210,
                    "text": "روابط سريعة"
                  },
                  {
                    "line": 211,
                    "text": "0 إشعارات الطوارئ <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#emergencyModal>"
                  },
                  {
                    "line": 212,
                    "text": "إشعارات الطوارئ"
                  },
                  {
                    "line": 213,
                    "text": "2 إخطارات هامة"
                  },
                  {
                    "line": 214,
                    "text": "إخطارات هامة"
                  },
                  {
                    "line": 215,
                    "text": "إتصل بنا <https://tax.gov.ae/ar/contact.us.aspx>"
                  },
                  {
                    "line": 216,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 217,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 218,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 219,
                    "text": "رقيب رقيب <https://tax.gov.ae/ar/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 220,
                    "text": "رقيب"
                  },
                  {
                    "line": 221,
                    "text": "الصفحات الأكثر زيارة <javascript:void(null)>"
                  },
                  {
                    "line": 222,
                    "text": "<javascript:void(0);>"
                  },
                  {
                    "line": 223,
                    "text": "الصفحات الأكثر زيارة"
                  },
                  {
                    "line": 224,
                    "text": "بطاقات الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 225,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 226,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/vat/guides.references.aspx>"
                  },
                  {
                    "line": 227,
                    "text": "منصة إمارات تاكس متاحة الآن <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 228,
                    "text": "استرداد ضريبة القيمة المضافة عن بناء مساكن جديدة من قبل مواطني الدولة <https://tax.gov.ae/ar/services/vat.refund.for.uae.nationals.homebuilders.aspx>"
                  },
                  {
                    "line": 229,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae//ar/taxes/corporate.tax.aspx?asasasa>"
                  },
                  {
                    "line": 230,
                    "text": "أخبار الضرائب <https://tax.gov.ae/ar/media.centre/news.aspx>"
                  },
                  {
                    "line": 231,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 232,
                    "text": "تقديم الإقرار الضريبي والدفع <https://tax.gov.ae//ar/ects/process.key.message/submit.and.pay.tax.return.aspx>"
                  },
                  {
                    "line": 233,
                    "text": "تسجيل ضريبة القيمة المضافة <https://tax.gov.ae/ar/services/vat.registration.aspx>"
                  },
                  {
                    "line": 234,
                    "text": "روابط أخرى"
                  },
                  {
                    "line": 235,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 236,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 237,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 238,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 239,
                    "text": "رقيب رقيب <https://tax.gov.ae/ar/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 240,
                    "text": "رقيب"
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
    "input_tokens": 24657,
    "output_tokens": 108,
    "total_tokens": 24765,
    "provider_total_tokens": 24765,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19797,
    "cache_write_input_tokens": 4859
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0540329309999947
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_sFy4k0EA5KnlrXHOYOlpAR",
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
        "inputTokens": 4859,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19797,
    "cacheReadInputTokens": 19797,
    "cacheWriteInputTokenCount": 4859,
    "cacheWriteInputTokens": 4859,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 24765
  },
  "metrics": {
    "latencyMs": 1635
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_sFy4k0EA5KnlrXHOYOlpAR",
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
          "toolUseId": "tooluse_sFy4k0EA5KnlrXHOYOlpAR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "حالة الطلب حالة الطلب <https://tax.gov.ae/ar/statuscheck.aspx>"
                  },
                  {
                    "line": 242,
                    "text": "حالة الطلب"
                  },
                  {
                    "line": 243,
                    "text": "Home Builders Home Builders <https://tax.gov.ae/ar/taxes/Vat/refunds/uae.nationals.building.new.residences.aspx>"
                  },
                  {
                    "line": 244,
                    "text": "Home Builders"
                  },
                  {
                    "line": 245,
                    "text": "أهلية التسجيل أهلية التسجيل <https://tax.gov.ae/ar/eligibility.questionnaire.aspx>"
                  },
                  {
                    "line": 246,
                    "text": "أهلية التسجيل"
                  },
                  {
                    "line": 247,
                    "text": "Close modal"
                  },
                  {
                    "line": 248,
                    "text": "أرسل إلى صديق"
                  },
                  {
                    "line": 249,
                    "text": "الحقول التي تحمل علامة النجمة (*) إلزامية."
                  },
                  {
                    "line": 250,
                    "text": "إسمك *"
                  },
                  {
                    "line": 251,
                    "text": "أدخل إسمك"
                  },
                  {
                    "line": 252,
                    "text": "بريدك الإلكتروني *"
                  },
                  {
                    "line": 253,
                    "text": "أدخل بريدك الإلكتروني"
                  },
                  {
                    "line": 254,
                    "text": "إسم الصديق *"
                  },
                  {
                    "line": 255,
                    "text": "أدخل إسم صديقك"
                  },
                  {
                    "line": 256,
                    "text": "البريد الإلكتروني للصديق *"
                  },
                  {
                    "line": 257,
                    "text": "أدخل البريد الالكتروني لصديقك"
                  },
                  {
                    "line": 258,
                    "text": "إغلاق"
                  },
                  {
                    "line": 259,
                    "text": "إرسال <javascript:__doPostBack('ctl00$ctrlHeader$lnkbSendEmail','')>"
                  },
                  {
                    "line": 260,
                    "text": "Final Confirmation Title"
                  },
                  {
                    "line": 261,
                    "text": "Final Confirmation msggg"
                  },
                  {
                    "line": 262,
                    "text": "إغلاق"
                  },
                  {
                    "line": 263,
                    "text": "Close modal"
                  },
                  {
                    "line": 264,
                    "text": "إخطارات هامة"
                  },
                  {
                    "line": 265,
                    "text": "إظهار الكل <https://tax.gov.ae/ar/announcements.aspx>"
                  },
                  {
                    "line": 266,
                    "text": "<table>"
                  },
                  {
                    "line": 267,
                    "text": "<tr><th>تاريخ</th><th>عنوان</th></tr>"
                  },
                  {
                    "line": 268,
                    "text": "<tr><td>16-11-2026</td><td>الموعد النهائي لتقديم إقرارات الضريبة الانتقائية</td></tr>"
                  },
                  {
                    "line": 269,
                    "text": "<tr><td>30-11-2026</td><td>الموعد النهائي لتقديم إقرارات ضريبة القيمة المضافة</td></tr>"
                  },
                  {
                    "line": 270,
                    "text": "</table>"
                  },
                  {
                    "line": 271,
                    "text": "<javascript:void(0);>"
                  },
                  {
                    "line": 272,
                    "text": "إشعارات الطوارئ"
                  },
                  {
                    "line": 273,
                    "text": "إظهار الكل <https://tax.gov.ae/ar/emergency.notifications.aspx>"
                  },
                  {
                    "line": 274,
                    "text": "Close modal"
                  },
                  {
                    "line": 275,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 276,
                    "text": "المبلغ قبل ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 277,
                    "text": "المبلغ قبل ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 278,
                    "text": "المبلغ بعد ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 279,
                    "text": "المبلغ بعد ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 280,
                    "text": "ضريبة القيمة المضافة 5% (درهم) ضريبة القيمة المضافة 5% (درهم)"
                  },
                  {
                    "line": 281,
                    "text": "Close modal"
                  },
                  {
                    "line": 282,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 283,
                    "text": "رقم التسجيل الضريبي"
                  },
                  {
                    "line": 284,
                    "text": "رقم التعريف الضريبي"
                  },
                  {
                    "line": 285,
                    "text": "رقم المعاملة المرجعي"
                  },
                  {
                    "line": 286,
                    "text": "الرجاء إدخال قيمة طولها 15 حرفًا"
                  },
                  {
                    "line": 287,
                    "text": "إرسال <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctrlHeader$lnkbTRNSubmit\", \"\", true, \"verifyTRN\", \"\", false, true))>"
                  },
                  {
                    "line": 288,
                    "text": "الصفحة غير صالحة. الرمز الذي أدخلته غير صالح."
                  },
                  {
                    "line": 289,
                    "text": "[image] https://tax.gov.ae/Telerik.Web.UI.WebResource.axd?type=rca&isc=true&guid=d6a1993d-d97c-4660-8631-697ceec1923a"
                  },
                  {
                    "line": 290,
                    "text": "أدخل الرمز كما هو مبين في الصورة"
                  },
                  {
                    "line": 291,
                    "text": "رقم التعريف الضريبي*"
                  },
                  {
                    "line": 292,
                    "text": "الرجاء إدخال قيمة طولها 10 حرفًا"
                  },
                  {
                    "line": 293,
                    "text": "إرسال <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctrlHeader$lnkbTINSubmit\", \"\", true, \"verifyTIN\", \"\", false, true))>"
                  },
                  {
                    "line": 294,
                    "text": "الصفحة غير صالحة. الرمز الذي أدخلته غير صالح."
                  },
                  {
                    "line": 295,
                    "text": "[image] https://tax.gov.ae/Telerik.Web.UI.WebResource.axd?type=rca&isc=true&guid=423f312c-9826-4f00-8e5f-193512583eac"
                  },
                  {
                    "line": 296,
                    "text": "أدخل الرمز كما هو مبين في الصورة"
                  },
                  {
                    "line": 297,
                    "text": "Close modal"
                  },
                  {
                    "line": 298,
                    "text": "TRN/TIN verification result"
                  },
                  {
                    "line": 299,
                    "text": "Close modal"
                  },
                  {
                    "line": 300,
                    "text": "تقييم السعادة"
                  },
                  {
                    "line": 301,
                    "text": "[image: راضي جداً] https://tax.gov.ae/en/images/icons/icon_happy_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate3','')>"
                  },
                  {
                    "line": 302,
                    "text": "[image: محايد] https://tax.gov.ae/en/images/icons/icon_normal_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate2','')>"
                  },
                  {
                    "line": 303,
                    "text": "[image: غير راضي] https://tax.gov.ae/en/images/icons/icon_sad_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate1','')>"
                  },
                  {
                    "line": 304,
                    "text": "TRNverifyResults <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#trnVerifyResultsModal>"
                  },
                  {
                    "line": 305,
                    "text": "RateTRNResults <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#rateTRNResultsModal>"
                  },
                  {
                    "line": 306,
                    "text": "أغلق Close modal"
                  },
                  {
                    "line": 307,
                    "text": "أغلق Close modal"
                  },
                  {
                    "line": 308,
                    "text": "سهولة التصفح"
                  },
                  {
                    "line": 309,
                    "text": "حجم النص"
                  },
                  {
                    "line": 310,
                    "text": "-A"
                  },
                  {
                    "line": 311,
                    "text": "A"
                  },
                  {
                    "line": 312,
                    "text": "A+"
                  },
                  {
                    "line": 313,
                    "text": "استمع إلى الصفحة [image] https://tax.gov.ae/ar/images/common/audio-book.png <javascript:void(0);>"
                  },
                  {
                    "line": 314,
                    "text": "القراءة الليلية Enable"
                  },
                  {
                    "line": 315,
                    "text": "النقيض النقيض"
                  },
                  {
                    "line": 316,
                    "text": "ثيمات اللون"
                  },
                  {
                    "line": 317,
                    "text": "أزرق"
                  },
                  {
                    "line": 318,
                    "text": "ذهبي"
                  },
                  {
                    "line": 319,
                    "text": "(الرئيسية)"
                  },
                  {
                    "line": 320,
                    "text": "أخضر"
                  },
                  {
                    "line": 321,
                    "text": "أحمر"
                  },
                  {
                    "line": 322,
                    "text": "رمادي"
                  },
                  {
                    "line": 323,
                    "text": "إعادة تعيين <javascript:void(0);>"
                  },
                  {
                    "line": 324,
                    "text": "Close modal"
                  },
                  {
                    "line": 325,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 326,
                    "text": "English <https://tax.gov.ae/en/services/issuance.of.tax.certificates.aspx> العربية <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx>"
                  },
                  {
                    "line": 327,
                    "text": "Close modal"
                  },
                  {
                    "line": 328,
                    "text": "Gold Star Rating"
                  },
                  {
                    "line": 329,
                    "text": "[image: Gold Star Rating] https://tax.gov.ae//en/Images/header/4Stars.webp"
                  },
                  {
                    "line": 330,
                    "text": "حصلت هيئة الضرائب الاتحادية على جائزة التقييم بـ 4 نجوم بواسطة نظام النجوم العالمي للخدمات."
                  },
                  {
                    "line": 331,
                    "text": "تعلم المزيد <https://gsr.ae/ar>"
                  },
                  {
                    "line": 332,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 333,
                    "text": "استعراض رحلة تطوير خدمة استرداد الضريبة للمواطنين عن بناء مساكنهم الجديدة كنموذج لبرنامج تصفير البيروقراطية"
                  },
                  {
                    "line": 334,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/reviewing.the.development.of.the.vat.refund.service.for.uae.nationals.building.new.residences.as.a.model.for.the.zero.bureaucracy.programme.aspx>"
                  },
                  {
                    "line": 335,
                    "text": "\"الاتحادية للضرائب\" تستعرض تجربتها للتوسع في الأنظمة الضريبية الذكية خلال منتدى الإدارات الضريبية لمبادرة \"الحزام والطريق\""
                  },
                  {
                    "line": 336,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.highlights.experience.in.expanding.smart.tax.systems.at.belt.and.road.initiative.tax.administration.cooperation.forum.aspx>"
                  },
                  {
                    "line": 337,
                    "text": "\"الاتحادية للضرائب\" تدعو الخاضعين لنظام الفوترة الإلكترونية للالتزام بالمواعيد القانونية المُحدَّدة تجنبًا للتعرُّض للغرامات الإدارية"
                  },
                  {
                    "line": 338,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.calls.on.persons.subject.to.einvoicing.to.comply.wit.the.prescribed.legal.deadlines.and.avoid.administrative.penalties.aspx>"
                  },
                  {
                    "line": 339,
                    "text": "امتداداً لجهود الهيئة الهادفة إلى ترسيخ ثقافة الحوار المجتمعي البناء وتعزيز الوعي الضريبي"
                  },
                  {
                    "line": 340,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/building.on.the.authoritys.efforts.to.foster.a.culture.of.constructive.community.dialogue.and.enhance.tax.awareness.aspx>"
                  },
                  {
                    "line": 341,
                    "text": "\"الاتحادية للضرائب\" تطلق المنصَّة الرقمية لرد الضريبة للسياح بتقنيات الذكاء الاصطناعي الأولى من نوعها عالميًا"
                  },
                  {
                    "line": 342,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.launches.worlds.firstofitskind.aipowered.digital.platform.for.tourist.tax.refunds.aspx>"
                  },
                  {
                    "line": 343,
                    "text": "\"الاتحادية للضرائب\" تصدر دليلاً جديداً بشأن نطاق التطبيق والتسجيل للضريبة التكميلية على الشركات متعددة الجنسيات"
                  },
                  {
                    "line": 344,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.issues.new.guide.on.scope.and.registration.for.topup.tax.on.multinational.enterprises.aspx>"
                  },
                  {
                    "line": 345,
                    "text": "الهيئة الاتحادية للضرائب تشارك في اجتماع خبراء الضرائب ورؤساء الإدارات الضريبية لمجموعة بريكس 2026 في نيودلهي"
                  },
                  {
                    "line": 346,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.participates.in.brics.tax.experts.and.tax.heads.meeting.2026in.new.delhi.aspx>"
                  },
                  {
                    "line": 347,
                    "text": "الرئيسية <https://tax.gov.ae/ar/default.aspx>الخدمات <https://tax.gov.ae/ar/services.aspx>إصدار شهادات الموطن الضريبي والأنشطة التجارية"
                  },
                  {
                    "line": 348,
                    "text": "إصدار شهادات الموطن الضريبي والأنشطة التجارية"
                  },
                  {
                    "line": 349,
                    "text": "آخر تحديث للصفحة: الخميس, أكتوبر 22, 2026"
                  },
                  {
                    "line": 350,
                    "text": "ابدأ الخدمة <https://eservices.tax.gov.ae/#/Logon?sCode=396-02-025-000>"
                  },
                  {
                    "line": 351,
                    "text": "النوع"
                  },
                  {
                    "line": 352,
                    "text": "خدمة المتعاملين"
                  },
                  {
                    "line": 353,
                    "text": "صنف الخدمة"
                  },
                  {
                    "line": 354,
                    "text": "من الحكومة إلى قطاع الأعمال, من الحكومة إلى الحكومة, من الحكومة إلى الأفراد"
                  },
                  {
                    "line": 355,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 356,
                    "text": "إلزامية إنشاء حساب"
                  },
                  {
                    "line": 357,
                    "text": "إلزامي - إنشاء ملف شخصي عبر بوابة إمارات تاكس"
                  },
                  {
                    "line": 358,
                    "text": "فئات المتعاملين"
                  },
                  {
                    "line": 359,
                    "text": "جميع الأشخاص المقيمين الخاضعين للضريبة في دولة الإمارات العربية المتحدة بموجب القانون المحلي، أو المقيمين الضريبيين في دولة الإمارات العربية المتحدة بموجب اتفاقية تجنب الازدواج"
                  },
                  {
                    "line": 360,
                    "text": "الضريبي (\"DTA\")."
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
    "input_tokens": 29123,
    "output_tokens": 108,
    "total_tokens": 29231,
    "provider_total_tokens": 29231,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24656,
    "cache_write_input_tokens": 4466
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0421109399999864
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 120,
              "page": 1,
              "start_line": 361
            },
            "name": "read_document",
            "toolUseId": "tooluse_zwkoh6Yb6auncOgOj3zs9A",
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
        "inputTokens": 4466,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24656,
    "cacheReadInputTokens": 24656,
    "cacheWriteInputTokenCount": 4466,
    "cacheWriteInputTokens": 4466,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 29231
  },
  "metrics": {
    "latencyMs": 1619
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 120,
            "page": 1,
            "start_line": 361
          },
          "name": "read_document",
          "toolUseId": "tooluse_zwkoh6Yb6auncOgOj3zs9A",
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
          "toolUseId": "tooluse_zwkoh6Yb6auncOgOj3zs9A",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 361,
                "end_line": 480,
                "next_line": 481,
                "lines": [
                  {
                    "line": 361,
                    "text": "المنشورات ذات الصلة"
                  },
                  {
                    "line": 362,
                    "text": "دليل مستخدم دافعي الضرائب (8073 KB) <https://tax.gov.ae//Datafolder/Files/Pdf/2025/Tax-Residency-Certificate-Frontend-User-Manual-AR-V3.pdf> المقيم الضريبي وشهادة الموطن الضريبي |"
                  },
                  {
                    "line": 363,
                    "text": "TPGTR 1 (873 KB) <https://tax.gov.ae//Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf>"
                  },
                  {
                    "line": 364,
                    "text": "أهداف التنمية المستدامة"
                  },
                  {
                    "line": 365,
                    "text": "[image: هدف التنمية المستدامة 8 العمل اللائق ونمو الاقتصاد] https://tax.gov.ae/ar/images/Service_goals/08.png [image: هدف التنمية المستدامة 16 السلام والعدل والمؤسسات القوية]"
                  },
                  {
                    "line": 366,
                    "text": "https://tax.gov.ae/ar/images/Service_goals/16.png"
                  },
                  {
                    "line": 367,
                    "text": "تقييم بطاقة الخدمة"
                  },
                  {
                    "line": 368,
                    "text": "[image: راضي جداً] https://tax.gov.ae/en/images/icons/rate/icon_happy_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate3','')>"
                  },
                  {
                    "line": 369,
                    "text": "[image: محايد] https://tax.gov.ae/en/images/icons/rate/icon_normal_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate2','')>"
                  },
                  {
                    "line": 370,
                    "text": "[image: غير راضي] https://tax.gov.ae/en/images/icons/rate/icon_sad_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate1','')>"
                  },
                  {
                    "line": 371,
                    "text": "10 دقائق"
                  },
                  {
                    "line": 372,
                    "text": "الوقت المتوقّع لتقديم الطلب"
                  },
                  {
                    "line": 373,
                    "text": "[image: إصدار شهادات الموطن الضريبي والأنشطة التجارية - رمز الاستجابة السريعة]"
                  },
                  {
                    "line": 374,
                    "text": "https://TAX.GOV.AE/qr.ashx?s=https%3a%2f%2ftax.gov.ae%2f%2far%2fservices%2fissuance.of.tax.certificates.aspx"
                  },
                  {
                    "line": 375,
                    "text": "وصف الخدمة"
                  },
                  {
                    "line": 376,
                    "text": "من خلال هذه الخدمة، تقوم الهيئة الاتحادية للضرائب بمراجعة الطلب، وفي حال الموافقة عليه، تصدر ما يلي"
                  },
                  {
                    "line": 377,
                    "text": "شهادات الموطن الضريبي لتمكين المتقدمين، باعتبارهم مقيمين ضريبيين في دولة الإمارات العربية المتحدة، من الاستفادة من الأحكام المنصوص عليها في اتفاقيات تجنب الازدواج الضريبي التي"
                  },
                  {
                    "line": 378,
                    "text": "وقعتها دولة الإمارات العربية المتحدة مع الولايات القضائية الأخرى، والتي بموجبها تكون اتفاقية الازدواج الضريبي سارية المفعول."
                  },
                  {
                    "line": 379,
                    "text": "شهادات الموطن الضريبي لأغراض أخرى غير تطبيق اتفاقية تجنب الازدواج الضريبي."
                  },
                  {
                    "line": 380,
                    "text": "نموذجاّ دولياّ مختوماّ من الهيئة الاتحادية للضرائب، لتأكيد حالة الإقامة الضريبية في شهادة الإقامة الضريبية ذات الصلة، من خلال تقديم نموذج الجهة القضائية الأخرى."
                  },
                  {
                    "line": 381,
                    "text": "شهادات الأنشطة التجارية"
                  },
                  {
                    "line": 382,
                    "text": "يمكنكم الضغط على الرابط التالي للانتقال إلى الدليل التفاعلي."
                  },
                  {
                    "line": 383,
                    "text": "اضغط هنا <https://tax.gov.ae/emaratax/trc-manual.html>"
                  },
                  {
                    "line": 384,
                    "text": "قنوات وساعات عمل تقديم الخدمة"
                  },
                  {
                    "line": 385,
                    "text": "المنصة الخاصة بشهادات الموطن الضريبي"
                  },
                  {
                    "line": 386,
                    "text": "https://trc.tax.gov.ae/TRC_Th <https://trc.tax.gov.ae/ar/Account/Login>"
                  },
                  {
                    "line": 387,
                    "text": "24 ساعة في اليوم، 7 أيام في الأسبوع"
                  },
                  {
                    "line": 388,
                    "text": "تفاصيل رسوم الخدمة"
                  },
                  {
                    "line": 389,
                    "text": "يخضع إصدار شهادة الموطن الضريبي لرسوم محدده بموجب قرار مجلس الوزراء رقم 65 لسنة 2020 بشأن رسوم الخدمات التي تقدمها الهيئة الاتحادية للضرائب وتعديلاته."
                  },
                  {
                    "line": 390,
                    "text": "الرسوم المطبقة هي كما يلي، ولا يجوز استردادها في حالة رفض الطلب:"
                  },
                  {
                    "line": 391,
                    "text": "رسوم تقديم الخدمة هي (50) خمسون درهمًا إماراتيًا."
                  },
                  {
                    "line": 392,
                    "text": "اعتمادًا على نوع الطلب المقدم من قبل مقدم الطلب:"
                  },
                  {
                    "line": 393,
                    "text": "<table>"
                  },
                  {
                    "line": 394,
                    "text": "<tr><td>رسوم إضافية لكل طلب للحصول على نسخة مطبوعة من الشهادة</td><td>(250) درهم</td></tr>"
                  },
                  {
                    "line": 395,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الأنشطة التجارية الإلكترونية</td><td>(500) درهم</td></tr>"
                  },
                  {
                    "line": 396,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للمسجل لدى الهيئة (المسجلين الضريبيين الذين لديهم رقم تسجيل ضريبي للشركات).</td><td>(500) درهم</td></tr>"
                  },
                  {
                    "line": 397,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للشخص الطبيعي غير المسجل لدى الهيئة (الأشخاص الطبيعيين الذين ليس لديهم رقم تسجيل ضريبي"
                  },
                  {
                    "line": 398,
                    "text": "للشركات).</td><td>(1,000) درهم</td></tr>"
                  },
                  {
                    "line": 399,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للشخص الاعتباري غير المسجل لدى الهيئة (الأشخاص الاعتباريين الذين ليس لديهم رقم تسجيل ضريبي"
                  },
                  {
                    "line": 400,
                    "text": "للشركات).</td><td>(1,750) درهم</td></tr>"
                  },
                  {
                    "line": 401,
                    "text": "</table>"
                  },
                  {
                    "line": 402,
                    "text": "إخلاء المسؤولية: يتوجب على الأشخاص الراغبين في التقدم بطلب إصدار شهادة الموطن الضريبي إلى الهيئة الاتحادية للضرائب سداد الرسوم المستحقة كاملةً مقابل الخدمة وذلك قبل إتمام عملية"
                  },
                  {
                    "line": 403,
                    "text": "تقديم الطلب."
                  },
                  {
                    "line": 404,
                    "text": "ملاحظة: مجموعة ضريبة الشركات ليست كيانًا مُسجلًا أو مُنشأً أو مُعترفًا به بأي شكل آخر، وبالتالي لا يُمكن اعتبارها مُقيمًا ضريبيًا في دولة الإمارات العربية المتحدة (ولا تُطبق أي"
                  },
                  {
                    "line": 405,
                    "text": "رسوم مُخفضة عند استخدام بيانات مجموعة ضريبة الشركات). يُمكن لأعضاء مجموعة ضريبة الشركات التقدم بطلب فردي لإصدار شهادة إقامة ضريبية، رهنًا باستيفاء المتطلبات والشروط."
                  },
                  {
                    "line": 406,
                    "text": "الوقت المتوقّع لتقديم الطلب"
                  },
                  {
                    "line": 407,
                    "text": "10 دقائق"
                  },
                  {
                    "line": 408,
                    "text": "الوقت المتوقّع لإتمام الطلب من قبل الهيئة"
                  },
                  {
                    "line": 409,
                    "text": "شهادات الموطن الضريبي والأنشطة التجارية:"
                  },
                  {
                    "line": 410,
                    "text": "• (10) عشر أيام عمل من تاريخ استلام الطلب المكتمل."
                  },
                  {
                    "line": 411,
                    "text": "• في حال طلب المتقدم نسخة ورقية من الشهادة: (5) خمسة أيام عمل من تاريخ استكمال دفع رسوم الشهادة."
                  },
                  {
                    "line": 412,
                    "text": "• في حال كان لدى المتقدم نموذج دولي خاص يتطلب تصديق الهيئة الاتحادية للضرائب: (10) عشر أيام عمل من تاريخ استلام النموذج المكتمل ودفع رسوم الشهادة."
                  },
                  {
                    "line": 413,
                    "text": "* يمكن لمقدم الطلب تقديم نسخة ممسوحة ضوئيًا من النموذج الدولي إلى جانب طلب شهادة الموطن الضريبي أو إرسال النموذج (نسخة ورقية) عن طريق خدمة البريد السريع إلى الهيئة الاتحادية"
                  },
                  {
                    "line": 414,
                    "text": "للضرائب."
                  },
                  {
                    "line": 415,
                    "text": "• إذا لم يتم تقديم النموذج الدولي أو لم يتم سداد رسوم الطلب في غضون (30) ثلاثين يوم عمل، لن يتم معالجة طلب ختم النموذج الدولي. وفي مثل هذه الحالات، سيُطلب من مقدم الطلب إعادة تقديم"
                  },
                  {
                    "line": 416,
                    "text": "طلب جديد مع النموذج الدولي ذي الصلة والدفع."
                  },
                  {
                    "line": 417,
                    "text": "• في حال طلب المتعامل نسخة ورقية ونموذجًا دوليًا معًا، سيتم معالجة النسخة الورقية فقط بعد تقديم النموذج الدولي إلى الهيئة الاتحادية للضرائب. وعليه، سيتم إنجاز الطلب خلال (10) عشرة"
                  },
                  {
                    "line": 418,
                    "text": "أيام عمل تبدأ من تاريخ تقديم النموذج الدولي إلى الهيئة."
                  },
                  {
                    "line": 419,
                    "text": "• وبدلاَ من ذلك، يمكن للمتعامل اختيار إلغاء النموذج الدولي وطلب النسخة الورقية فقط. وفي هذه الحالة، يجب تقديم طلب رسمي إلى الهيئة الاتحادية للضرائب عبر مركز الاتصال أو البريد"
                  },
                  {
                    "line": 420,
                    "text": "الإلكتروني أو القنوات الرسمية، مع تضمين الرقم المرجعي لشهادة الإقامة الضريبية وطلب واضح للاكتفاء باستلام النسخة الورقية فقط."
                  },
                  {
                    "line": 421,
                    "text": "المستندات المطلوبة والنماذج"
                  },
                  {
                    "line": 422,
                    "text": "إخلاء المسؤولية: في حالة وجود أي اختلافات، تُعد المتطلبات الواردة في بطاقة الخدمة المحدثة (أغسطس 2026) هي المرجع المعتمد إلى حين يتم تحديث دليل الإجراءات المنشور TPGTR1."
                  },
                  {
                    "line": 423,
                    "text": "يرجى الرجوع إلى دليل الإجراءات المنشور"
                  },
                  {
                    "line": 424,
                    "text": "المقيم الضريبي وشهادة الموطن الضريبي | TPGTR 1 <https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf>"
                  },
                  {
                    "line": 425,
                    "text": "المستندات اللازمة للتقدم بطلب شهادة الموطن الضريبي لأغراض أخرى غير تطبيق اتفاقية تجنب الازدواج الضريبي"
                  },
                  {
                    "line": 426,
                    "text": "شخص طبيعي:"
                  },
                  {
                    "line": 427,
                    "text": "الحالة 1 – 183 يومًا أو أكثر:"
                  },
                  {
                    "line": 428,
                    "text": "- الهوية الإماراتية أو جواز السفر مع تقرير دخول وخروج من الهيئة الاتحادية للهوية والجنسية أو جهة حكومية مختصة محلية"
                  },
                  {
                    "line": 429,
                    "text": "الحالة 2 – من 90 إلى 182 يومًا:"
                  },
                  {
                    "line": 430,
                    "text": "- الهوية الإماراتية وجواز السفر مع تقرير رسمي للدخول والخروج،"
                  },
                  {
                    "line": 431,
                    "text": "- إثبات التوظيف / العمل في دولة الإمارات أو وجود محل إقامة دائم في الدولة."
                  },
                  {
                    "line": 432,
                    "text": "الحالة 3 – محل الإقامة الرئيسي ومركز المصالح:"
                  },
                  {
                    "line": 433,
                    "text": "- الهوية الإماراتية وجواز السفر مع تقرير رسمي للدخول والخروج،"
                  },
                  {
                    "line": 434,
                    "text": "- إثبات المصالح المالية والشخصية في دولة الإمارات،"
                  },
                  {
                    "line": 435,
                    "text": "- إثبات محل الإقامة المعتاد أو الرئيسي في الدولة،"
                  },
                  {
                    "line": 436,
                    "text": "- وإثبات مصدر الدخل، إن وجد."
                  },
                  {
                    "line": 437,
                    "text": "شخص اعتباري:"
                  },
                  {
                    "line": 438,
                    "text": "- رخصة سارية وعقد إيجار"
                  },
                  {
                    "line": 439,
                    "text": "- شهادة التأسيس"
                  },
                  {
                    "line": 440,
                    "text": "- رقم التسجيل الضريبي لضريبة الشركات في دولة الإمارات (إن وجد)"
                  },
                  {
                    "line": 441,
                    "text": "- عقد التأسيس"
                  },
                  {
                    "line": 442,
                    "text": "- الهوية الإماراتية وجواز السفر المفوّض بالتوقيع مع إثبات التفويض"
                  },
                  {
                    "line": 443,
                    "text": "- وإثبات الإدارة والسيطرة الفعلية في دولة الإمارات، حيثما ينطبق."
                  },
                  {
                    "line": 444,
                    "text": "المستندات اللازمة للتقدم بطلب شهادة الموطن الضريبي لأغراض اتفاقية تجنب ازدواج ضريبي"
                  },
                  {
                    "line": 445,
                    "text": "شخص طبيعي:"
                  },
                  {
                    "line": 446,
                    "text": "- الهوية الإماراتية أو جواز السفر مع تقرير رسمي للدخول والخروج؛"
                  },
                  {
                    "line": 447,
                    "text": "- إثبات الدخل أو الراتب في دولة الإمارات، إن وجد. كما يجب على مقدم الطلب تقديم أي مستندات إضافية مطلوبة وفقًا لاتفاقية تجنب الازدواج الضريبي ذات الصلة. وفي حال أشارت الاتفاقية إلى"
                  },
                  {
                    "line": 448,
                    "text": "قواعد الإقامة الضريبية في دولة الإمارات، فيجب أيضًا استيفاء متطلبات الإقامة الضريبية المعمول بها في الدولة."
                  },
                  {
                    "line": 449,
                    "text": "شخص اعتباري:"
                  },
                  {
                    "line": 450,
                    "text": "- رخصة سارية وعقد إيجار،"
                  },
                  {
                    "line": 451,
                    "text": "- رقم التسجيل الضريبي لضريبة الشركات في دولة الإمارات (إن وجد)،"
                  },
                  {
                    "line": 452,
                    "text": "- شهادة التأسيس،"
                  },
                  {
                    "line": 453,
                    "text": "- عقد التأسيس المصدّق،"
                  },
                  {
                    "line": 454,
                    "text": "- الهوية الإماراتية وجواز السفر للمفوّض بالتوقيع مع إثبات التفويض،"
                  },
                  {
                    "line": 455,
                    "text": "- وإثبات الإدارة والسيطرة الفعلية في دولة الإمارات، حيثما ينطبق."
                  },
                  {
                    "line": 456,
                    "text": "شهادات الأنشطة التجارية:"
                  },
                  {
                    "line": 457,
                    "text": "- رقم تسجيل ضريبة القيمة المضافة (يجب أن يكون لدى مقدم الطلب رقم تسجيل ضريبي نشط)"
                  },
                  {
                    "line": 458,
                    "text": "- خطاب طلب صادر عن مقدم الطلب للحصول على شهادة الأنشطة التجارية"
                  },
                  {
                    "line": 459,
                    "text": "ملاحظة 1: قد تختلف الأهلية والمستندات الإضافية المطلوبة حسب أحكام الإقامة الواردة في اتفاقية تجنب الازدواج الضريبي ذات الصلة."
                  },
                  {
                    "line": 460,
                    "text": "ملاحظة 2: في حالة طلب الشهادة بموجب الاتفاقية (شخص طبيعي)، يُعد جواز السفر إلزاميًا لإصدار شهادة الاتفاقية."
                  },
                  {
                    "line": 461,
                    "text": "لوحة معلومات المعاهدات الدولية: https://mof.gov.ae/ar/open-data/international-treaties-dashboard/ <https://mof.gov.ae/ar/open-data/international-treaties-dashboard/>"
                  },
                  {
                    "line": 462,
                    "text": "صفحة التحقق من الشهادة: https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification"
                  },
                  {
                    "line": 463,
                    "text": "<https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification>"
                  },
                  {
                    "line": 464,
                    "text": "الإجراءات والخطوات"
                  },
                  {
                    "line": 465,
                    "text": "الخطوة 1: الدخول نظام إمارات تاكس <https://trc.tax.gov.ae/ar/Account/Login>"
                  },
                  {
                    "line": 466,
                    "text": "الخطوة 2: إنشاء حساب."
                  },
                  {
                    "line": 467,
                    "text": "يمكنك استخدام حساب حالي على إمارات تاكس، أو إنشاء حساب جديد، أو ربط الحساب القديم المرتبط ببوابة شهادة الموطن الضريبي السابقة."
                  },
                  {
                    "line": 468,
                    "text": "الخطوة 3: بعد تسجيل الدخول، اختر \"خدمات أخرى\" ثم حدد \"شهادة الموطن الضريبي\"."
                  },
                  {
                    "line": 469,
                    "text": "الخطوة 4: حدد \"شهادة الموطن الضريبي\"."
                  },
                  {
                    "line": 470,
                    "text": "الخطوة 5: إذا كان متاحًا/قابلًا للتطبيق، حدد رقم التسجيل الضريبي (\"TRN\") لضريبة الشركات الخاص بمقدم الطلب."
                  },
                  {
                    "line": 471,
                    "text": "إذا لم يكن لمقدم الطلب رقم تسجيل ضريبي للشركات، فاختر الخيار الأخير \"لا يوجد رقم تسجيل ضريبي\". ومع ذلك، إذا كنت تتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض اتفاقية تنجب"
                  },
                  {
                    "line": 472,
                    "text": "الازدواج الضريبي، فقد تشترط الدولة المتعاقدة الأخرى أن تكون مسجلاً في ضريبة الشركات في دولة الإمارات العربية المتحدة."
                  },
                  {
                    "line": 473,
                    "text": "إن توفير رقم التسجيل الضريبي لضريبة الشركات يؤدي إلى خفض رسوم الطلب، كما يتيح لمقدم الطلب تعبئة تفاصيل الطلب تلقائيًا"
                  },
                  {
                    "line": 474,
                    "text": "الخطوة 6: حدد نوع شهادة الموطن الضريبي المطلوبة."
                  },
                  {
                    "line": 475,
                    "text": "سيكون ذلك إما لأغراض اتفاقية الازدواج الضريبي أو غير ذلك. بالنسبة للمتقدمين بطلب شهادة بموجب اتفاقية تجنب الازدواج الضريبي يجب اختيار الدولة الأخرى المعنية أولًا"
                  },
                  {
                    "line": 476,
                    "text": "الخطوة 7: أكمل الحقول المتبقية وقم بتحميل المستندات الداعمة."
                  },
                  {
                    "line": 477,
                    "text": "وسيتضمن ذلك القدرة على طلب الشهادات المطبوعة وطلب من الهيئة الاتحادية للضرائب التصديق على نموذج دولي."
                  },
                  {
                    "line": 478,
                    "text": "الخطوة 8: دفع رسوم الطلب الكاملة ورسوم المراجعة."
                  },
                  {
                    "line": 479,
                    "text": "الخطوة 9: تقديم الطلب."
                  },
                  {
                    "line": 480,
                    "text": "الخطوة 10: تحميل الشهادة."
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
    "input_tokens": 36295,
    "output_tokens": 108,
    "total_tokens": 36403,
    "provider_total_tokens": 36403,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29122,
    "cache_write_input_tokens": 7172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.069208903999993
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 103,
              "page": 1,
              "start_line": 481
            },
            "name": "read_document",
            "toolUseId": "tooluse_RunxWPXYrUmy2LSEh0cv0C",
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
        "inputTokens": 7172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29122,
    "cacheReadInputTokens": 29122,
    "cacheWriteInputTokenCount": 7172,
    "cacheWriteInputTokens": 7172,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 36403
  },
  "metrics": {
    "latencyMs": 1618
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 103,
            "page": 1,
            "start_line": 481
          },
          "name": "read_document",
          "toolUseId": "tooluse_RunxWPXYrUmy2LSEh0cv0C",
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
          "toolUseId": "tooluse_RunxWPXYrUmy2LSEh0cv0C",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 481,
                "end_line": 583,
                "next_line": null,
                "lines": [
                  {
                    "line": 481,
                    "text": "بمجرد الموافقة على الطلب، سيتم عرض أيقونة التحميل للطلب المحدد من منصة شهادة الموطن الضريبي، حيث يمكن لمقدم الطلب الضغط على تحميل شهادة الموطن الضريبي الرقمية."
                  },
                  {
                    "line": 482,
                    "text": "سيتم أيضًا إرسال شهادة الموطن الضريبي إلى البريد الإلكتروني المسجل."
                  },
                  {
                    "line": 483,
                    "text": "في حالة تم طلب شهادة مطبوعة، سيتم تسليمها عن طريق البريد."
                  },
                  {
                    "line": 484,
                    "text": "أسئلة متكررة"
                  },
                  {
                    "line": 485,
                    "text": "1. كيف يتم الحصول على شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 486,
                    "text": "بمجرد الموافقة على الطلب، يمكن تحميل شهادة الموطن الضريبي من إمارات تاكس عبر منصة أو صفحة خدمة شهادة الموطن الضريبي."
                  },
                  {
                    "line": 487,
                    "text": "2. ما هي الفترة التي تغطيها شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 488,
                    "text": "تغطي شهادة الموطن الضريبي فترة ضريبية أو أي فترة أخرى مدتها 12 شهرًا يختارها مقدم الطلب. إذا تم اختيار فترة ضريبية، فلا يمكن أن تكون إلا الفترة الضريبية الحالية أو فترة ضريبية"
                  },
                  {
                    "line": 489,
                    "text": "سابقة."
                  },
                  {
                    "line": 490,
                    "text": "ومع ذلك، لا يمكن الحصول على شهادة الموطن الضريبي لفترة مستقبلية (أي لفترة ضريبية أو فترة (12) اثني عشر شهرًا لم تبدأ بعد)، أو لفترة تتجاوز (12) اثني عشر شهرًا."
                  },
                  {
                    "line": 491,
                    "text": "3. كيف يمكنني الحصول على نموذج دولي مختوم / مصدق عليه؟"
                  },
                  {
                    "line": 492,
                    "text": "يمكن للهيئة الاتحادية للضرائب، بناءً على الطلب، ختم النماذج المقدمة من هيئات قضائية أخرى. يتم تضمين تكلفة ذلك في رسوم معالجة شهادة الموطن الضريبي."
                  },
                  {
                    "line": 493,
                    "text": "يجب تعبئة النموذج الدولي بشكل صحيح (ولا يمكن للهيئة الاتحادية للضرائب تعبئته نيابة عن مقدم الطلب والتوقيع عليه بشكل صحيح (وختمه بالنسبة للشخص الاعتباري المتقدم) من قبل مقدم الطلب"
                  },
                  {
                    "line": 494,
                    "text": "قبل تقديمه إلى الهيئة الاتحادية للضرائب. يجب أن يغطي أيضًا نفس فترة (12) اثني عشر شهرًا والبلد مثل شهادة الموطن الضريبي ذات الصلة لمقدم الطلب. في حالات الشخص الاعتباري، يلزم أيضًا"
                  },
                  {
                    "line": 495,
                    "text": "ختم من قبل المفوض بالتوقيع."
                  },
                  {
                    "line": 496,
                    "text": "يمكن إرفاق نموذج دولي إلكترونياً أو نسخة ممسوحة ضوئيًا مع الطلب عبر بوابة شهادة الموطن الضريبي وسيتم إعادته من خلال الطلب مع التوقيع المطلوب."
                  },
                  {
                    "line": 497,
                    "text": "إذا تم طلب نموذج دولي مطبوع، فيجب على مقدم الطلب إرسال النموذج عبر خدمة البريد إلى الهيئة الاتحادية للضرائب. وبمجرد ختم النموذج الدولي، سيتم إرساله بالبريد إلى مقدم الطلب، بشرط"
                  },
                  {
                    "line": 498,
                    "text": "تحمّل مقدم الطلب الرسوم. وبدلاً من ذلك، يمكن لمقدم الطلب استلامه شخصيًا من مكتب الهيئة الاتحادية للضرائب ذي الصلة."
                  },
                  {
                    "line": 499,
                    "text": "4. لماذا يمكن للهيئة الاتحادية للضرائب رفض طلب ختم / إثبات النموذج في حال كان الدولي؟"
                  },
                  {
                    "line": 500,
                    "text": "لم يتم طلب ختم النموذج الدولي ضمن الطلب المقدم."
                  },
                  {
                    "line": 501,
                    "text": "لم يتم تعبئة النموذج الدولي بشكل صحيح، أو لم يتم استكماله بالكامل أو لم يتم توقيعه (وختمه) بشكل صحيح من قبل مقدم الطلب."
                  },
                  {
                    "line": 502,
                    "text": "لم تستلم الهيئة الاتحادية للضرائب النموذج الدولي."
                  },
                  {
                    "line": 503,
                    "text": "الفترة في النموذج لا تتطابق مع الفترة المحددة في طلب شهادة الموطن الضريبي ذات الصلة."
                  },
                  {
                    "line": 504,
                    "text": "الدولة المذكورة في النموذج الدولي لا تتطابق مع الدولة المذكورة في طلب شهادة الموطن الضريبي."
                  },
                  {
                    "line": 505,
                    "text": "5. كيف يحصل المتقدم على شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 506,
                    "text": "في حال قيام مقدم الطلب بدفع الرسوم وموافقة الهيئة الاتحادية للضرائب على الطلب، سيتم إرسال شهادة الموطن الضريبي الرقمي إلى البريد الإلكتروني المسجل، كما يمكن تحميلها أيضاً من منصة"
                  },
                  {
                    "line": 507,
                    "text": "شهادة الموطن الضريبي على إمارات تاكس."
                  },
                  {
                    "line": 508,
                    "text": "إذا طلب مقدم الطلب شهادة مطبوعة، فسيتم تسليمها عن طريق البريد. وتطبق رسوم إضافية (250 درهمًا إماراتيًا) لكل نسخة مطبوعة."
                  },
                  {
                    "line": 509,
                    "text": "سيتم استخدام العنوان المقدم في الطلب لتسليم النسخة المطبوعة. إذا كان عنوان التسليم مختلفاً، فيجب تقديم ذلك عند استكمال نموذج الطلب. يتوفر التوصيل فقط إلى عناوين داخل دولة الإمارات"
                  },
                  {
                    "line": 510,
                    "text": "العربية المتحدة."
                  },
                  {
                    "line": 511,
                    "text": "6. هل يمكنني التقدم بطلب للحصول على شهادة الموطن الضريبي لفترة 12 شهرًا لم تنته بعد؟"
                  },
                  {
                    "line": 512,
                    "text": "نعم، ولكن يختلف المعيار حسب مقدم الطلب:"
                  },
                  {
                    "line": 513,
                    "text": "الشخص الاعتباري: بعد (3) ثلاثة أشهر من بدء الفترة."
                  },
                  {
                    "line": 514,
                    "text": "الشخص الطبيعي: بمجرد استيفاء معايير الموطن الضريبي."
                  },
                  {
                    "line": 515,
                    "text": "الكيانات الحكومية والكيانات الخاضعة لسيطرة الحكومة: بعد (1) يوم واحد من بدأ الفترة."
                  },
                  {
                    "line": 516,
                    "text": "7. ما هو أقرب موعد يمكنني فيه التقدم بطلب للحصول على شهادة الموطن الضريبي لشركة حديثة التأسيس أو منشأة حديثاً"
                  },
                  {
                    "line": 517,
                    "text": "يجب أن تكون الشركة قد تأسست لمدة 12 شهرًا قبل أن تكون مؤهلة للتقدم بطلب الحصول على شهادة الموطن الضريبي."
                  },
                  {
                    "line": 518,
                    "text": "8. ما هي فترة صلاحية شهادة الأنشطة التجارية؟"
                  },
                  {
                    "line": 519,
                    "text": "تسري الشهدة مدة عام واحد من التاريخ الذي يحدده مقدم الطلب"
                  },
                  {
                    "line": 520,
                    "text": "9. أين يمكنني العثور على قائمة المعاهدات المتعلقة باتفاقيات تجنب الازدواج الضريبي؟"
                  },
                  {
                    "line": 521,
                    "text": "يمكنك الاطلاع على قائمة المعاهدات وتفاصيلها والوثائق ذات الصلة على موقع وزارة المالية الإلكتروني، في الصفحة التالية: لوحة معلومات المعاهدات الدولية"
                  },
                  {
                    "line": 522,
                    "text": "<https://mof.gov.ae/ar/open-data/international-treaties-dashboard/>."
                  },
                  {
                    "line": 523,
                    "text": "10. كيف يمكنني التحقق من صحة شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 524,
                    "text": "للتحقق من شهادة الموطن الضريبي يرجى زيارة صفحة صفحة التحقق من الشهادة <https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification>."
                  },
                  {
                    "line": 525,
                    "text": "أو مسح الباركود الموجود على الشهادة للوصول للصفحة ذاتها والتحقق من الشهادة."
                  },
                  {
                    "line": 526,
                    "text": "الشروط والأحكام"
                  },
                  {
                    "line": 527,
                    "text": "يجب أن يكون مقدم الطلب شخص اعتبارياً ويتقدم بطلب للحصول على شهادة الموطن الضريبي قد تم تأسيسه بالفعل لمدة 12 شهرًا على الأقل."
                  },
                  {
                    "line": 528,
                    "text": "سيتم إصدار شهادة الموطن الضريبي لأغراض اتفاقية الازدواج الضريبي بناءً على القرار الوزاري رقم 247 لسنة 2023 بشأن إصدار شهادة الموطن الضريبي لأغراض الاتفاقيات الدولية."
                  },
                  {
                    "line": 529,
                    "text": "يجب على مقدم الطلب، إذا كان شخصًا اعتباريًا ويتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض غير متعلقة بتطبيق اتفاقية الازدواج الضريبي، استيفاء المعايير المنصوص عليها في قرار"
                  },
                  {
                    "line": 530,
                    "text": "مجلس الوزراء رقم (85) لسنة 2022 للفترة ذات الصلة البالغة 12 شهرًا."
                  },
                  {
                    "line": 531,
                    "text": "يجب على مقدم الطلب، إذا كان شخصًا طبيعيًا ويتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض غير متعلقة بتطبيق اتفاقية الازدواج الضريبي، استيفاء المعايير المنصوص عليها في قرار مجلس"
                  },
                  {
                    "line": 532,
                    "text": "الوزراء رقم (85) لسنة 2022 للفترة ذات الصلة البالغة 12 شهرًا، وذلك مع مراعاة القرار الوزاري رقم (27) لسنة 2023 بشأن تنفيذ بعض أحكام قرار مجلس الوزراء رقم (85) لسنة 2022 بشأن تحديد"
                  },
                  {
                    "line": 533,
                    "text": "الموطن الضريبي."
                  },
                  {
                    "line": 534,
                    "text": "لا تُعد فروع الشركات الأجنبية والشركات الخارجية (Offshore companies) مؤهلة، إذ لا تُعتبر مؤسسة داخل دولة الإمارات العربية المتحدة."
                  },
                  {
                    "line": 535,
                    "text": "لا تغطي شهادة الموطن الضريبي أي فترة تلي تاريخ بدء السنة المالية المختار؛ وينطبق ذلك على الشهادات المخصصة لأغراض الاتفاقيات الضريبية وتلك المخصصة للأغراض المحلية على حد سواء."
                  },
                  {
                    "line": 536,
                    "text": "للحصول على شهادة الأنشطة التجارية، يجب أن يكون الشخص الاعتباري مسجلاً لغايات ضريبة القيمة المضافة (وأن يكون لديه رقم تسجيل ضريبي نشط)."
                  },
                  {
                    "line": 537,
                    "text": "عودة <javascript:goback();>"
                  },
                  {
                    "line": 538,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 539,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 540,
                    "text": "نعم"
                  },
                  {
                    "line": 541,
                    "text": "لا"
                  },
                  {
                    "line": 542,
                    "text": "آخر تحديث للصفحة : الخميس, أكتوبر 22,2026"
                  },
                  {
                    "line": 543,
                    "text": "عدد الزيارات : 71454 زيارة"
                  },
                  {
                    "line": 544,
                    "text": "روابط مفيدة"
                  },
                  {
                    "line": 545,
                    "text": "الفوترة الإلكترونية <https://tax.gov.ae/ar/content/uae.einvoicing.aspx>"
                  },
                  {
                    "line": 546,
                    "text": "موفق <https://tax.gov.ae/ar/muwafaq.aspx>"
                  },
                  {
                    "line": 547,
                    "text": "رقيب <https://tax.gov.ae/en/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 548,
                    "text": "المركز الاعلامي <https://tax.gov.ae/ar/media.centre.aspx>"
                  },
                  {
                    "line": 549,
                    "text": "أخبار <https://tax.gov.ae/ar/media.centre/news.aspx>"
                  },
                  {
                    "line": 550,
                    "text": "المشاركة الرقمية <https://tax.gov.ae/ar/eparticipation.aspx>"
                  },
                  {
                    "line": 551,
                    "text": "تشريعات الإمارات العربية المتحدة <https://uaelegislation.gov.ae/ar>"
                  },
                  {
                    "line": 552,
                    "text": "شركات التحصيل المعتمدة <https://tax.gov.ae/ar/content/accredited.collection.agencies.aspx>"
                  },
                  {
                    "line": 553,
                    "text": "عن الهيئة"
                  },
                  {
                    "line": 554,
                    "text": "الوظائف <https://tax.gov.ae/ar/careers.aspx>"
                  },
                  {
                    "line": 555,
                    "text": "التطبيقات الذكية <https://tax.gov.ae/ar/about.fta/smart.applications.aspx>"
                  },
                  {
                    "line": 556,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 557,
                    "text": "لبيه <https://tax.gov.ae/ar/about.fta/labaih.aspx>"
                  },
                  {
                    "line": 558,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 559,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 560,
                    "text": "سياسة الشكاوى <https://tax.gov.ae/ar/content/complaints.policy.aspx>"
                  },
                  {
                    "line": 561,
                    "text": "خريطة الموقع <https://tax.gov.ae/ar/ftasitemap.aspx>"
                  },
                  {
                    "line": 562,
                    "text": "حل النزاعات الضريبية <https://tax.gov.ae/ar/tax.dispute.resolution.aspx>"
                  },
                  {
                    "line": 563,
                    "text": "قائمة المصطلحات <https://tax.gov.ae/ar/content/glossary.aspx>"
                  },
                  {
                    "line": 564,
                    "text": "مركز المعرفة <https://tax.gov.ae/ar/about.fta/knowledge.Center.Page.aspx>"
                  },
                  {
                    "line": 565,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 566,
                    "text": "سياسة الوصول <https://tax.gov.ae/ar/content/accessibility.policy.aspx>"
                  },
                  {
                    "line": 567,
                    "text": "إتصل بنا <https://tax.gov.ae/ar/contact.us.aspx>"
                  },
                  {
                    "line": 568,
                    "text": "عن الموقع"
                  },
                  {
                    "line": 569,
                    "text": "بيان النفاذية الرقمية <https://tax.gov.ae/ar/content/accessibility.policy.aspx>"
                  },
                  {
                    "line": 570,
                    "text": "إخلاء مسؤولية <https://tax.gov.ae/ar/content/disclaimer.aspx>"
                  },
                  {
                    "line": 571,
                    "text": "سياسة الخصوصية <https://tax.gov.ae/ar/content/privacy.policy.aspx>"
                  },
                  {
                    "line": 572,
                    "text": "الشروط والأحكام <https://tax.gov.ae/ar/content/terms.conditions.aspx>"
                  },
                  {
                    "line": 573,
                    "text": "[image: Tawasul] https://tax.gov.ae/datafolder/Images/2026/tawasul.png <https://171.ae/ar>"
                  },
                  {
                    "line": 574,
                    "text": "171 04-7771777"
                  },
                  {
                    "line": 575,
                    "text": "رقم المجاني: 80082923 <tel:80082923>"
                  },
                  {
                    "line": 576,
                    "text": "حقوق الطبع والنشر © 2026 هيئة الضرائب الاتحادية جميع الحقوق محفوظة تاريخ آخر تحديث: نوفمبر 06 2026 الساعة‎ 16:31 - مجموع الزوار 46244272"
                  },
                  {
                    "line": 577,
                    "text": "تابعونا على:"
                  },
                  {
                    "line": 578,
                    "text": "<https://www.youtube.com/channel/UCgBXwwAIAHrHjK-XwWJU1VA/videos>"
                  },
                  {
                    "line": 579,
                    "text": "<https://twitter.com/uaetax>"
                  },
                  {
                    "line": 580,
                    "text": "<https://www.linkedin.com/company/federal-tax-authority>"
                  },
                  {
                    "line": 581,
                    "text": "<https://www.instagram.com/uaetax/>"
                  },
                  {
                    "line": 582,
                    "text": "<https://www.facebook.com/Theuaetaxes/>"
                  },
                  {
                    "line": 583,
                    "text": "AI -Search <https://ask.u.ae/ar/>"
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
    "input_tokens": 42301,
    "output_tokens": 134,
    "total_tokens": 42435,
    "provider_total_tokens": 42435,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36294,
    "cache_write_input_tokens": 6006
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7975117809999688
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن سأقرأ دليل TPGTR1 للحصول على التفاصيل التقنية."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-FTA-TRC-GUIDE",
              "page": 1,
              "max_lines": 35
            },
            "name": "read_document",
            "toolUseId": "tooluse_s3WMShOX3psI0p9OqF47eQ",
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
        "inputTokens": 6006,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36294,
    "cacheReadInputTokens": 36294,
    "cacheWriteInputTokenCount": 6006,
    "cacheWriteInputTokens": 6006,
    "inputTokens": 1,
    "outputTokens": 134,
    "serverToolUsage": {},
    "totalTokens": 42435
  },
  "metrics": {
    "latencyMs": 2322
  }
}
```

### Model text, verbatim

ممتاز. الآن سأقرأ دليل TPGTR1 للحصول على التفاصيل التقنية.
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
        "text": "ممتاز. الآن سأقرأ دليل TPGTR1 للحصول على التفاصيل التقنية."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-FTA-TRC-GUIDE",
            "page": 1,
            "max_lines": 35
          },
          "name": "read_document",
          "toolUseId": "tooluse_s3WMShOX3psI0p9OqF47eQ",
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
          "toolUseId": "tooluse_s3WMShOX3psI0p9OqF47eQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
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
                    "text": "المقيم الضريبي وشهادة الموطن"
                  },
                  {
                    "line": 2,
                    "text": "الضريبي"
                  },
                  {
                    "line": 3,
                    "text": "دليل اإلجراءات الضريبية | TPGTR1"
                  },
                  {
                    "line": 4,
                    "text": "أكتوبر 2024"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 43035,
    "output_tokens": 92,
    "total_tokens": 43127,
    "provider_total_tokens": 43127,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42300,
    "cache_write_input_tokens": 734
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5961264420000134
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 35,
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_ofoMlRJIIbeJmppwZtF7pj",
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
        "inputTokens": 734,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42300,
    "cacheReadInputTokens": 42300,
    "cacheWriteInputTokenCount": 734,
    "cacheWriteInputTokens": 734,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 43127
  },
  "metrics": {
    "latencyMs": 1175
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 35,
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_ofoMlRJIIbeJmppwZtF7pj",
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
          "toolUseId": "tooluse_ofoMlRJIIbeJmppwZtF7pj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 2,
                "total_lines": 35,
                "start_line": 1,
                "end_line": 35,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة المحتويات"
                  },
                  {
                    "line": 2,
                    "text": "1 ............................................................................................................              قائمة المصطلحات        .1"
                  },
                  {
                    "line": 3,
                    "text": "5 ............................................................................................................                          المقدّمة   .2"
                  },
                  {
                    "line": 4,
                    "text": "2.1لمحة عا ّمة 5 ...................................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "2.2الهدف من هذا الدليل5 .........................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "َ 2.3م ْن الذي تجب عليه قراءة هذا الدليل؟ 5 ......................................................................................."
                  },
                  {
                    "line": 7,
                    "text": "2.4كيفية استخدام هذا الدليل 5 ......................................................................................................"
                  },
                  {
                    "line": 8,
                    "text": "2.5المراجع التشريعية 6 ............................................................................................................"
                  },
                  {
                    "line": 9,
                    "text": "2.6حالة الدليل 7 ...................................................................................................................."
                  },
                  {
                    "line": 10,
                    "text": "مفهوم اإلقامة الضريبية 8 ...........................................................................................................               .3"
                  },
                  {
                    "line": 11,
                    "text": "9 ..............................................................................          الشخص المقيم بموجب قانون ضريبة الشركات                   .4"
                  },
                  {
                    "line": 12,
                    "text": "4.1الشخص المقيم الذي يكون شخصا ً اعتباريا ً9 .................................................................................."
                  },
                  {
                    "line": 13,
                    "text": "4.1.1الشخص االعتباري الذي تم تأسيسه أو إنشاؤه في الدولة10 ...................................................................."
                  },
                  {
                    "line": 14,
                    "text": "4.1.2المناطق الحرة12 ......................................................................................................................."
                  },
                  {
                    "line": 15,
                    "text": "4.1.3األشخاص المعفيون 12 ................................................................................................................"
                  },
                  {
                    "line": 16,
                    "text": "4.1.4اإلدارة والتحكم الفعّال 12 ............................................................................................................."
                  },
                  {
                    "line": 17,
                    "text": "4.1.5معايير تحديد الشخص الذي يتخذ القرارات اإلدارية والتجارية األساسية 14 ................................................"
                  },
                  {
                    "line": 18,
                    "text": "4.1.6المكان الذي يتم فيه اتخاذ القرارات اإلدارية والتجارية الرئيسية17 ..........................................................."
                  },
                  {
                    "line": 19,
                    "text": "4.1.7الدخل الخاضع لضريبة الشركات 22 ..............................................................................................."
                  },
                  {
                    "line": 20,
                    "text": "4.1.8الدخل الذي يتلقاه شخص مقيم اعتباري من مصادر أجنبية 22 ................................................................."
                  },
                  {
                    "line": 21,
                    "text": "4.2الشخص المقيم الذي يكون شخصا ً طبيعيا ً 24 ................................................................................."
                  },
                  {
                    "line": 22,
                    "text": "26 ................................................................            اإلقامة الضريبية بموجب القانون المحلي لدولة اإلمارات                .5"
                  },
                  {
                    "line": 23,
                    "text": "5.1الشخص االعتباري الذي يكون مقيما ً ضريبيا ً بموجب القانون المحلي لدولة اإلمارات 26 .................................."
                  },
                  {
                    "line": 24,
                    "text": "5.1.1الشخص االعتباري الذي تم تأسيسه أو تشكيله أو االعتراف به في الدولة 26 ..............................................."
                  },
                  {
                    "line": 25,
                    "text": "5.1.2األشخاص االعتباريين الذين يُعدوا مقيمين ضريبيا ً بموجب قوانين ضريبية أخرى في الدولة 27 ....................."
                  },
                  {
                    "line": 26,
                    "text": "5.1.3اإلقامة الضريبية للشركات األجنبية التي لديها فروع في دولة اإلمارات 28 ..............................................."
                  },
                  {
                    "line": 27,
                    "text": "5.1.4اإلقامة الضريبية لألشخاص المعفيين 28 ........................................................................................."
                  },
                  {
                    "line": 28,
                    "text": "5.2الشخص الطبيعي الذي يكون مقيما ً ضريبيا َ بموجب القانون المحلي للدولة 29 .............................................."
                  },
                  {
                    "line": 29,
                    "text": "5.2.1اختبار تواجد الشخص فعليا ً لمدة  183يوم أو أكثر31 ........................................................................"
                  },
                  {
                    "line": 30,
                    "text": "5.2.2اختبار تواجد الشخص فعليا ً لمدة  90يوم أو أكثر 32 .........................................................................."
                  },
                  {
                    "line": 31,
                    "text": "5.2.3الظروف االستثنائية التي تؤدي إلى التواجد الفعلي 35 ........................................................................."
                  },
                  {
                    "line": 32,
                    "text": "5.2.4اختبار مكان اإلقامة المعتاد أو األساسي ومركز المصالح المالية والشخصية 36 ........................................."
                  },
                  {
                    "line": 33,
                    "text": "39 ............................ ................................           اإلقامة الضريبية بموجب اتفاقيات تجنب االزدواج الضريبي                   .6"
                  },
                  {
                    "line": 34,
                    "text": "األشخاص االعتباريون الذين يت ّم اعتبارهم مقيمين ضريبيا ً بموجب اتفاقيات تجنب االزدواج الضريبي 39 .............                              6.1"
                  },
                  {
                    "line": 35,
                    "text": "1                                                            دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 45227,
    "output_tokens": 109,
    "total_tokens": 45336,
    "provider_total_tokens": 45336,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43034,
    "cache_write_input_tokens": 2192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9163380269999948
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
              "query": "رسوم شهادة الموطن الضريبي درهم",
              "document_id": "AE-FTA-TRC-GUIDE",
              "limit": 10
            },
            "name": "search_documents",
            "toolUseId": "tooluse_9v3Gng3Uf7Py8xUIKLHW6A",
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
        "inputTokens": 2192,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43034,
    "cacheReadInputTokens": 43034,
    "cacheWriteInputTokenCount": 2192,
    "cacheWriteInputTokens": 2192,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 45336
  },
  "metrics": {
    "latencyMs": 1422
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
            "query": "رسوم شهادة الموطن الضريبي درهم",
            "document_id": "AE-FTA-TRC-GUIDE",
            "limit": 10
          },
          "name": "search_documents",
          "toolUseId": "tooluse_9v3Gng3Uf7Py8xUIKLHW6A",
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
          "toolUseId": "tooluse_9v3Gng3Uf7Py8xUIKLHW6A",
          "content": [
            {
              "json": {
                "query": "رسوم شهادة الموطن الضريبي درهم",
                "normalized_terms": [
                  "رسوم",
                  "شهادة",
                  "الموطن",
                  "الضريبي",
                  "درهم"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                      },
                      {
                        "line": 18,
                        "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                      },
                      {
                        "line": 19,
                        "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                      },
                      {
                        "line": 20,
                        "text": "مطبوعة من الشهادة."
                      },
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      },
                      {
                        "line": 25,
                        "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                      },
                      {
                        "line": 26,
                        "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                      },
                      {
                        "line": 27,
                        "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 54,
                    "total_lines": 8,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 1,
                        "text": "1,000درهم    مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص طبيعي غير"
                      },
                      {
                        "line": 2,
                        "text": "مسجل لدى الهيئة (أشخاص طبيعيون ليس لديهم رقم تسجيل ضريبي لضريبة"
                      },
                      {
                        "line": 3,
                        "text": "الشركات)."
                      },
                      {
                        "line": 4,
                        "text": "1,750درهم   مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص اعتباري غير"
                      },
                      {
                        "line": 5,
                        "text": "مسجل لدى الهيئة (أشخاص اعتباريون ليس لديهم رقم تسجيل ضريبي لضريبة"
                      },
                      {
                        "line": 6,
                        "text": "الشركات)."
                      },
                      {
                        "line": 7,
                        "text": "تضاف رسوم إضافية قدرها  250درهم لكل طلب لشهادة مطبوعة."
                      },
                      {
                        "line": 8,
                        "text": "51                      دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 54,
                    "total_lines": 8,
                    "start_line": 5,
                    "end_line": 8,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 5,
                        "text": "مسجل لدى الهيئة (أشخاص اعتباريون ليس لديهم رقم تسجيل ضريبي لضريبة"
                      },
                      {
                        "line": 6,
                        "text": "الشركات)."
                      },
                      {
                        "line": 7,
                        "text": "تضاف رسوم إضافية قدرها  250درهم لكل طلب لشهادة مطبوعة."
                      },
                      {
                        "line": 8,
                        "text": "51                      دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48723,
    "output_tokens": 92,
    "total_tokens": 48815,
    "provider_total_tokens": 48815,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45226,
    "cache_write_input_tokens": 3496
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7104229990000022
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 28,
              "page": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_V6pPINbeNRpNBxHRfzcm0b",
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
        "inputTokens": 3496,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45226,
    "cacheReadInputTokens": 45226,
    "cacheWriteInputTokenCount": 3496,
    "cacheWriteInputTokens": 3496,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 48815
  },
  "metrics": {
    "latencyMs": 1285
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 28,
            "page": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_V6pPINbeNRpNBxHRfzcm0b",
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
          "toolUseId": "tooluse_V6pPINbeNRpNBxHRfzcm0b",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 55,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".8ختم النماذج الدولية"
                  },
                  {
                    "line": 2,
                    "text": "تفرض بعض الدول على األشخاص الذين يتقدمون بطلب لالستفادة من مزايا بموجب اتفاقية تجنب االزدواج الضريبي أن"
                  },
                  {
                    "line": 3,
                    "text": "يقدموا وثيقة معتمدة أو موقّعة إلثبات أنهم مقيمون ضريبيا ً في دولة معينة توجد اتفاقية تجنب ازدواج ضريبي نافذة مبرمة"
                  },
                  {
                    "line": 4,
                    "text": "معها .وبشكل عام ،يجب على الدول قبول شهادة الموطن الضريبي الصادرة عن الهيئة لشخص كدليل على ّ"
                  },
                  {
                    "line": 5,
                    "text": "أن اإلقامة"
                  },
                  {
                    "line": 6,
                    "text": "الضريبية لهذا الشخص في الدولة .مع ذلك ،تقوم بعض الدول بتوفير نماذج شهادة الموطن الضريبي الخاصة بها ويطلبون"
                  },
                  {
                    "line": 7,
                    "text": "ختمها من السلطة الضريبية في الدولة التي يدّعي الشخص أنه مقيم ضريبي فيها."
                  },
                  {
                    "line": 8,
                    "text": "يمكن للهيئة ،عند الطلب ،ختم النماذج المقدمة من الدول األخرى .ويجب تعبئة النموذج وتوقيعه وختمه على النحو الواجب"
                  },
                  {
                    "line": 9,
                    "text": "من قبل مق ّدم الطلب ،كما يجب أن يغطي ذات فترة الـ ( )12االثني عشر شهراً وأن يحدد ذات الدولة المذكورة في شهادة"
                  },
                  {
                    "line": 10,
                    "text": "الموطن الضريبي الخاصة بمق ّدم الطلب .وفي حاالت الشخص االعتباري ،يجب أيضا ً ختم النموذج من قبل المفوض بالتوقيع."
                  },
                  {
                    "line": 11,
                    "text": "يجب أن يكون النموذج األصلي ال ُمقدم من الدول األخرى محررا ً باللغة اإلنجليزية أو باللغة العربية .وإذا لم يكن كذلك ،يجب"
                  },
                  {
                    "line": 12,
                    "text": "ترجمة النموذج إلى اللغة اإلنجليزية أو اللغة العربية ،ويجب اعتماد هذه الترجمة وفق القانون المنظم للترجمة في الدولة89."
                  },
                  {
                    "line": 13,
                    "text": "ومن أجل توقيع وختم النموذج ،يتعيّن على مق ّدم الطلب إرسال النموذج من خالل خدمة البريد إلى الهيئة .يتم تضمين تكلفة"
                  },
                  {
                    "line": 14,
                    "text": "خدمة ختم النموذج الدولي في رسوم طلب إصدار شهادة الموطن الضريبي .مع ذلك ،يتحمل مق ّدم الطلب رسوم إرسال"
                  },
                  {
                    "line": 15,
                    "text": "وإرجاع المستندات."
                  },
                  {
                    "line": 16,
                    "text": "وإذا لم يقم مق ّدم الطلب بشراء خدمة إرجاع المستندات من البريد ،سيتعيّن عليه استالم المستندات والنموذج شخصيا ً من"
                  },
                  {
                    "line": 17,
                    "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                  },
                  {
                    "line": 18,
                    "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                  },
                  {
                    "line": 19,
                    "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                  },
                  {
                    "line": 20,
                    "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                  },
                  {
                    "line": 21,
                    "text": "الطلب ،أو اإلخطار بأن المستندات جاهزة لالستالم."
                  },
                  {
                    "line": 22,
                    "text": "ولمقدمي الطلب أيضا ً خيار تقديم أي نماذج محددة عبر اإلنترنت كنسخة ممسوحة ضوئيا ً لتمهر بختم الهيئة ،بشرط االعتراف"
                  },
                  {
                    "line": 23,
                    "text": "بها وقبولها من الدولة األخرى."
                  },
                  {
                    "line": 24,
                    "text": "ويُمكن إرفاق النموذج ال ُمحدد مع الطلب من خالل بوابة شهادة الموطن الضريبي ،وسيتم إرجاعه من خالل الطلب مع التوقيع"
                  },
                  {
                    "line": 25,
                    "text": "المطلوب .ويجب على دافع الضريبة تعبئة النموذج الذي يجب أن يتطابق مع الطلب الموجود على النظام من حيث السنة"
                  },
                  {
                    "line": 26,
                    "text": "المالية للشهادة."
                  },
                  {
                    "line": 27,
                    "text": "89المادة ( )5من قرار مجلس الوزراء رقم ( )74لسنة .2023"
                  },
                  {
                    "line": 28,
                    "text": "52                                             دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 51171,
    "output_tokens": 92,
    "total_tokens": 51263,
    "provider_total_tokens": 51263,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48722,
    "cache_write_input_tokens": 2448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9619084329999623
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 49,
              "page": 57
            },
            "name": "read_document",
            "toolUseId": "tooluse_P5nWWnZR1acbKVOSAXol3o",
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
        "inputTokens": 2448,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48722,
    "cacheReadInputTokens": 48722,
    "cacheWriteInputTokenCount": 2448,
    "cacheWriteInputTokens": 2448,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 51263
  },
  "metrics": {
    "latencyMs": 1502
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 49,
            "page": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_P5nWWnZR1acbKVOSAXol3o",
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
          "toolUseId": "tooluse_P5nWWnZR1acbKVOSAXol3o",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 57,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق  :2معايير اإلقامة وفق التشريعات المختلفة                                            .10"
                  },
                  {
                    "line": 2,
                    "text": "اتفاقيات تجنب االزدواج                 قرار مجلس الوزراء رقم"
                  },
                  {
                    "line": 3,
                    "text": "قانون ضريبة الشركات"
                  },
                  {
                    "line": 4,
                    "text": "الضريبي                             ) (85لسنة 2022"
                  },
                  {
                    "line": 5,
                    "text": "اإلقامة الضريبية                        المقيم الضريبي                                  الشخص المقيم              الشخص"
                  },
                  {
                    "line": 6,
                    "text": "الطبيعي"
                  },
                  {
                    "line": 7,
                    "text": "عند استيفاء الشرط (أ) أو (ب) لكل اتفاقية من اتفاقيات تجنب                       عند استيفاء الشرطين اآلتيين:"
                  },
                  {
                    "line": 8,
                    "text": "االزدواج الضريبي قواعدها                                           أو (ج):   • أن يمارس األعمال أو نشاط"
                  },
                  {
                    "line": 9,
                    "text": "لإلقامة        المنظمة      الخاصة                                                 األعمال في الدولة ،و"
                  },
                  {
                    "line": 10,
                    "text": "الضريبية ويجب النظر فيها على                                    الشرط (أ)"
                  },
                  {
                    "line": 11,
                    "text": "أن تجاوز عائدات هذه                      •"
                  },
                  {
                    "line": 12,
                    "text": "التواجد الفعلي في الدولة لمدة أساس كل حالة على حدة."
                  },
                  {
                    "line": 13,
                    "text": "األعمال أو نشاط األعمال"
                  },
                  {
                    "line": 14,
                    "text": "183يوما ً أو أكثر خالل فترة"
                  },
                  {
                    "line": 15,
                    "text": "ً                                     مبلغ  1,000,000درهم"
                  },
                  {
                    "line": 16,
                    "text": "الــ ( )12اإلثني عشر شهرا تتضمن المعايير بشكل عام أن"
                  },
                  {
                    "line": 17,
                    "text": "في سنة ميالدية."
                  },
                  {
                    "line": 18,
                    "text": "يكون مسؤوالً عن الضريبة أو                          المتتالية ذات الصلة."
                  },
                  {
                    "line": 19,
                    "text": "حامال للجنسية أو المواطنة ذات ً"
                  },
                  {
                    "line": 20,
                    "text": "الصلة ،أو يكون متواجداً فعليا ً في                           الشرط (ب)"
                  },
                  {
                    "line": 21,
                    "text": "التواجد الفعلي في الدولة لمدة الدولة المعنية أو يكون مستقراً أو"
                  },
                  {
                    "line": 22,
                    "text": "90يوما ً أو أكثر خالل فترة الـ مقيما ً فيها."
                  },
                  {
                    "line": 23,
                    "text": "( )12اإلثني عشر شهرا ً"
                  },
                  {
                    "line": 24,
                    "text": "في حال كانت المعايير في اتفاقية                   المتتالية ذات الصلة و:"
                  },
                  {
                    "line": 25,
                    "text": "oأن يحمل جنسية الدولة أو تجنب االزدواج الضريبي تشير"
                  },
                  {
                    "line": 26,
                    "text": "حاصل على تصريح إقامة إلى أن يكون الشخص مقيما ً"
                  },
                  {
                    "line": 27,
                    "text": "سارية في الدولة أو يحمل بموجب قوانين دولة اإلمارات"
                  },
                  {
                    "line": 28,
                    "text": "جنسية أي من الدول العربية المتحدة ،فيجب أن تتبع"
                  },
                  {
                    "line": 29,
                    "text": "األعضاء في مجلس المعايير قرار مجلس الوزراء رقم"
                  },
                  {
                    "line": 30,
                    "text": "التعاون لدول الخليج ( )85لسنة .2022"
                  },
                  {
                    "line": 31,
                    "text": "العربية."
                  },
                  {
                    "line": 32,
                    "text": "oلديه مكان إقامة دائم في إذا كان الشخص مقيما ً في كلتا"
                  },
                  {
                    "line": 33,
                    "text": "الدولة أو يمارس وظيفة أو الدولتين بموجب اتفاقية تجنب"
                  },
                  {
                    "line": 34,
                    "text": "االزدواج الضريبي ،ت ُحدد اإلقامة                   أعمال في الدولة."
                  },
                  {
                    "line": 35,
                    "text": "الضريبية بعد النظر في القواعد"
                  },
                  {
                    "line": 36,
                    "text": "الشرط (ج)"
                  },
                  {
                    "line": 37,
                    "text": "الترجيحية."
                  },
                  {
                    "line": 38,
                    "text": "أن يكون مكان اإلقامة المعتاد"
                  },
                  {
                    "line": 39,
                    "text": "أو األساسي ومركز المصالح"
                  },
                  {
                    "line": 40,
                    "text": "91تنظر القواعد الترجيحية عادةً فيما"
                  },
                  {
                    "line": 41,
                    "text": "المالية والشخصية في الدولة."
                  },
                  {
                    "line": 42,
                    "text": "يأتي وبهذا الترتيب:"
                  },
                  {
                    "line": 43,
                    "text": ".1مكان المسكن الدائم"
                  },
                  {
                    "line": 44,
                    "text": ".2مكان مركز المصالح الحيوية"
                  },
                  {
                    "line": 45,
                    "text": ".3مكان اإلقامة المعتاد"
                  },
                  {
                    "line": 46,
                    "text": ".4دولة الجنسية"
                  },
                  {
                    "line": 47,
                    "text": ".5إجراء االتفاق المتبادل"
                  },
                  {
                    "line": 48,
                    "text": "91البند ( )1من المادة ( )4من قرار مجلس الوزراء رقم ( )85لسنة .2022"
                  },
                  {
                    "line": 49,
                    "text": "54                                                   دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 53390,
    "output_tokens": 92,
    "total_tokens": 53482,
    "provider_total_tokens": 53482,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51170,
    "cache_write_input_tokens": 2219
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8056556239999964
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 30,
              "page": 52
            },
            "name": "read_document",
            "toolUseId": "tooluse_YZvFK4M8kSsqspVMFGMEVk",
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
        "inputTokens": 2219,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51170,
    "cacheReadInputTokens": 51170,
    "cacheWriteInputTokenCount": 2219,
    "cacheWriteInputTokens": 2219,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 53482
  },
  "metrics": {
    "latencyMs": 1353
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 30,
            "page": 52
          },
          "name": "read_document",
          "toolUseId": "tooluse_YZvFK4M8kSsqspVMFGMEVk",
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
          "toolUseId": "tooluse_YZvFK4M8kSsqspVMFGMEVk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 52,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 30,
                "next_line": 31,
                "lines": [
                  {
                    "line": 1,
                    "text": "المستندات المطلوبة                    نوع مقدم الطلب"
                  },
                  {
                    "line": 2,
                    "text": "ج .شهادة التأسيس."
                  },
                  {
                    "line": 3,
                    "text": "د .نسخة مصدقة من عقد التأسيس."
                  },
                  {
                    "line": 4,
                    "text": "ه .المفوض بالتوقيع (االسم والهوية اإلماراتية وجواز السفر) وإثبات تفويضه (عقد"
                  },
                  {
                    "line": 5,
                    "text": "التأسيس أو الوكالة القانونية)."
                  },
                  {
                    "line": 6,
                    "text": "و .إثبات ّ"
                  },
                  {
                    "line": 7,
                    "text": "أن الشخص االعتباري تت ّم إدارته والتحكم فيه بشكل ف ّعال في الدولة (إن وجد)"
                  },
                  {
                    "line": 8,
                    "text": "– يجب أن يكون هذا اإلثبات بيانا ً خطيا ً يوضح أسباب اعتقاد مق ّدم الطلب أنه تت ّم"
                  },
                  {
                    "line": 9,
                    "text": "إدارته والتحكم فيه بشكل فعّال في الدولة مرفقا ً به جميع المستندات الداعمة."
                  },
                  {
                    "line": 10,
                    "text": "88"
                  },
                  {
                    "line": 11,
                    "text": "7.5.2المستندات الالزمة للتقدم بطلب شهادة الموطن الضريبي ألغراض اتفاقية تجنب ازدواج ضريبي"
                  },
                  {
                    "line": 12,
                    "text": "المستندات المطلوبة                   نوع مقدم الطلب"
                  },
                  {
                    "line": 13,
                    "text": "أي من اآلتي:         أ."
                  },
                  {
                    "line": 14,
                    "text": "شخص طبيعي"
                  },
                  {
                    "line": 15,
                    "text": "هوية إماراتية وتأشيرة إقامة.        -"
                  },
                  {
                    "line": 16,
                    "text": "نسخة من جواز السفر وتقرير دخول وخروج من الهيئة االتحادية للهوية والجنسية                -"
                  },
                  {
                    "line": 17,
                    "text": "أو جهة حكومية مختصة محلية."
                  },
                  {
                    "line": 18,
                    "text": "ب .إثبات مكان اإلقامة ،إن وجد"
                  },
                  {
                    "line": 19,
                    "text": "ج .مصدر الدخل /شهادة الراتب"
                  },
                  {
                    "line": 20,
                    "text": "في حال كانت متطلبات اإلقامة ألغراض اتفاقية تجنب االزدواج الضريبي تشير إلى أنّك"
                  },
                  {
                    "line": 21,
                    "text": "مقيم في الدولة ،يتعين عليك تقديم المستندات ذات الصلة الموضحة في الجدول السابق (أي"
                  },
                  {
                    "line": 22,
                    "text": "المستندات الالزمة للتقدم بطلب شهادة الموطن الضريبي ألغراض أخرى غير تطبيق اتفاقية"
                  },
                  {
                    "line": 23,
                    "text": "تجنب ازدواج ضريبي)."
                  },
                  {
                    "line": 24,
                    "text": "ترخيص (مثل الرخصة التجارية) وعقد إيجار.                أ."
                  },
                  {
                    "line": 25,
                    "text": "شخص اعتباري"
                  },
                  {
                    "line": 26,
                    "text": "ب .رقم تسجيل ضريبي لضريبية الشركات في الدولة ،إن وجد."
                  },
                  {
                    "line": 27,
                    "text": "ج .شهادة التأسيس."
                  },
                  {
                    "line": 28,
                    "text": "د .نسخة مصدقة من عقد التأسيس."
                  },
                  {
                    "line": 29,
                    "text": "ه .المفوض بالتوقيع (االسم والهوية اإلماراتية وجواز السفر) وإثبات تفويضه (عقد"
                  },
                  {
                    "line": 30,
                    "text": "التأسيس أو التوكيل)."
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 55106,
    "output_tokens": 92,
    "total_tokens": 55198,
    "provider_total_tokens": 55198,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53389,
    "cache_write_input_tokens": 1716
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6397940960000028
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 27,
              "page": 53
            },
            "name": "read_document",
            "toolUseId": "tooluse_LR1ScSVnRr6E8bhiNM6GtI",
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
        "inputTokens": 1716,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53389,
    "cacheReadInputTokens": 53389,
    "cacheWriteInputTokenCount": 1716,
    "cacheWriteInputTokens": 1716,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 55198
  },
  "metrics": {
    "latencyMs": 1203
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 27,
            "page": 53
          },
          "name": "read_document",
          "toolUseId": "tooluse_LR1ScSVnRr6E8bhiNM6GtI",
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
          "toolUseId": "tooluse_LR1ScSVnRr6E8bhiNM6GtI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 53,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المستندات المطلوبة           نوع مقدم الطلب"
                  },
                  {
                    "line": 2,
                    "text": "و .إثبات ّ"
                  },
                  {
                    "line": 3,
                    "text": "أن الشخص االعتباري تت ّم إدارته والتحكم فيه بشكل فعّال في الدولة (إن وجد) –"
                  },
                  {
                    "line": 4,
                    "text": "يكون هذا اإلثبات بيانا ً خط ً"
                  },
                  {
                    "line": 5,
                    "text": "ي يوضح أسباب اعتقاد مق ّدم الطلب أنّه تت ّم إدارته والتحكم"
                  },
                  {
                    "line": 6,
                    "text": "فيه بشكل فعّال في الدولة مرفقا ً به جميع المستندات الداعمة."
                  },
                  {
                    "line": 7,
                    "text": "7.6ر ّد الهيئة على الطلب"
                  },
                  {
                    "line": 8,
                    "text": "بمجرد تقديم الطلب ،تقوم الهيئة بمراجعة الطلب وفي حال وافقت عليه تقوم بإصدار شهادة الموطن الضريبي حتى يقوم"
                  },
                  {
                    "line": 9,
                    "text": "مقدمو الطلبات بتنزيلها .يمكن للمستخدمين أن يطلبوا نسخا ً مطبوعة من شهاداتهم نظير رسوم إضافية."
                  },
                  {
                    "line": 10,
                    "text": "وتسري شهادة الموطن الضريبي على الفترة التي اختارها مق ّدم الطلب فقطّ ."
                  },
                  {
                    "line": 11,
                    "text": "لكن للهيئة سلطة سحب شهادة الموطن الضريبي"
                  },
                  {
                    "line": 12,
                    "text": "في حال وصل إلى علمها وجود معلومات غير صحيحة أو حدوث تغير في الحقائق تحول دون أن يكون مق ّدم الطلب مقيما ً"
                  },
                  {
                    "line": 13,
                    "text": "ضريبيا ً."
                  },
                  {
                    "line": 14,
                    "text": "بشكل عام ،يستغرق رد الهيئة على الطلب  10أيام عمل من تاريخ استالم الطلب كامالً .ويكون الرد على شكل موافقة أو"
                  },
                  {
                    "line": 15,
                    "text": "رفض أو طلب معلومات إضافية .في حال طلب معلومات إضافية ،يكون لدى مق ّدم الطلب  30يوم عمل للرد ،مع خيار طلب"
                  },
                  {
                    "line": 16,
                    "text": "تمديد من خالل إعادة التقديم .والهدف من ذلك هو إتاحة الوقت الكافي لمق ّدم الطلب للحصول على جميع المستندات والمعلومات"
                  },
                  {
                    "line": 17,
                    "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                  },
                  {
                    "line": 18,
                    "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                  },
                  {
                    "line": 19,
                    "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                  },
                  {
                    "line": 20,
                    "text": "مطبوعة من الشهادة."
                  },
                  {
                    "line": 21,
                    "text": "7.7الرسوم"
                  },
                  {
                    "line": 22,
                    "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                  },
                  {
                    "line": 23,
                    "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                  },
                  {
                    "line": 24,
                    "text": "معالجة الطلب كما يأتي:"
                  },
                  {
                    "line": 25,
                    "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                  },
                  {
                    "line": 26,
                    "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                  },
                  {
                    "line": 27,
                    "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 57130,
    "output_tokens": 90,
    "total_tokens": 57220,
    "provider_total_tokens": 57220,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55105,
    "cache_write_input_tokens": 2024
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8407125919999885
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "شهادة الأنشطة التجارية رسوم"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_CpfOIIs0a0nXgPoYstE71t",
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
        "inputTokens": 2024,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55105,
    "cacheReadInputTokens": 55105,
    "cacheWriteInputTokenCount": 2024,
    "cacheWriteInputTokens": 2024,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 57220
  },
  "metrics": {
    "latencyMs": 1361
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "شهادة الأنشطة التجارية رسوم"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_CpfOIIs0a0nXgPoYstE71t",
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
          "toolUseId": "tooluse_CpfOIIs0a0nXgPoYstE71t",
          "content": [
            {
              "json": {
                "query": "شهادة الأنشطة التجارية رسوم",
                "normalized_terms": [
                  "شهادة",
                  "الانشطة",
                  "التجارية",
                  "رسوم"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 57309,
    "output_tokens": 82,
    "total_tokens": 57391,
    "provider_total_tokens": 57391,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57129,
    "cache_write_input_tokens": 179
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.619804748999968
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "الأنشطة التجارية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_0uyCU3KHG2WeGo10oMbLzT",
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
        "inputTokens": 179,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57129,
    "cacheReadInputTokens": 57129,
    "cacheWriteInputTokenCount": 179,
    "cacheWriteInputTokens": 179,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 57391
  },
  "metrics": {
    "latencyMs": 1091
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "الأنشطة التجارية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_0uyCU3KHG2WeGo10oMbLzT",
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
          "toolUseId": "tooluse_0uyCU3KHG2WeGo10oMbLzT",
          "content": [
            {
              "json": {
                "query": "الأنشطة التجارية",
                "normalized_terms": [
                  "الانشطة",
                  "التجارية"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 57462,
    "output_tokens": 86,
    "total_tokens": 57548,
    "provider_total_tokens": 57548,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57308,
    "cache_write_input_tokens": 153
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7398659190000103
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "مجموعة ضريبة الشركات"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_TGs6dEHQDfak8HikQM0XDJ",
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
        "inputTokens": 153,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57308,
    "cacheReadInputTokens": 57308,
    "cacheWriteInputTokenCount": 153,
    "cacheWriteInputTokens": 153,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 57548
  },
  "metrics": {
    "latencyMs": 1253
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "مجموعة ضريبة الشركات"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_TGs6dEHQDfak8HikQM0XDJ",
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
          "toolUseId": "tooluse_TGs6dEHQDfak8HikQM0XDJ",
          "content": [
            {
              "json": {
                "query": "مجموعة ضريبة الشركات",
                "normalized_terms": [
                  "مجموعة",
                  "ضريبة",
                  "الشركات"
                ],
                "offset": 0,
                "total_matches": 3,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 5,
                    "total_lines": 25,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "الضريبة  :كل ضريبة اتحادية تفرض بموجب القانون الضريبي تناط إدارتها وتحصيلها وتنفيذها بالهيئة."
                      },
                      {
                        "line": 18,
                        "text": "الطرف المرتبط :أي شخص مرتبط بالخاضع للضريبة كما هو ُمحدد في البند ( )1من المادة ( )35من قانون ضريبة"
                      },
                      {
                        "line": 19,
                        "text": "الشركات."
                      },
                      {
                        "line": 20,
                        "text": "الفترة الضريبية :الفترة التي يجب تقديم اإلقرار الضريبي عنها."
                      },
                      {
                        "line": 21,
                        "text": "القانون الضريبي :أي قانون اتحادي تفرض بموجبه الضريبة."
                      },
                      {
                        "line": 22,
                        "text": "القوائم المالية :مجموعة كاملة من القوائم كما هي محددة وفقا ً للمعايير المحاسبية ال ُمطبقة من قبل الخاضع للضريبة،"
                      },
                      {
                        "line": 23,
                        "text": "وتشمل دون الحصر بيان الدخل وبيان الدخل الشامل اآلخر والميزانية العمومية وبيان التغيرات في حقوق الملكية وبيان"
                      },
                      {
                        "line": 24,
                        "text": "التدفقات النقدي."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 14,
                    "total_lines": 28,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "بحد ذاته .وبدالً من ذلك ،يكون فرع الشركة األجنبية الموجود في الدولة بمثابة منشأة دائمة لها في الدولة ،وبالتالي تعتبر"
                      },
                      {
                        "line": 18,
                        "text": "الشركة األجنبية شخصا ً غير مقيم ألغراض ضريبة الشركات11."
                      },
                      {
                        "line": 19,
                        "text": "مثال  :3فرع شركة أجنبية موجود في الدولة"
                      },
                      {
                        "line": 20,
                        "text": "الشركة (ج) هي شركة تم تأسيسها في الدولة (ج) .تسجل الشركة فرعا ً في كل من العين وأبو ظبي ألغراض تسهيل"
                      },
                      {
                        "line": 21,
                        "text": "ترتيبات االقتراض لشركات أخرى في المجموعة ذاتها."
                      },
                      {
                        "line": 22,
                        "text": "ليس لدى الشركة (ج) أي ارتباط آخر في الدولة وال تعتبر شخصا ً مقيما َ بموجب قانون ضريبة الشركات ألنه ال تتم"
                      },
                      {
                        "line": 23,
                        "text": "إدارتها والتحكم فيها بشكل فعّال في الدولة .وبدالً من ذلك ،ونظرا ً لوجود فرعا ً لها في أبو ظبي والعين وعلى افتراض"
                      },
                      {
                        "line": 24,
                        "text": "استيفاء الشروط الالزمة ،يكون لدى الشركة (ج) منشأة دائمة في الدولة وتعتبر شخصا ً غير مقيم ألغراض ضريبة"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 14,
                    "total_lines": 28,
                    "start_line": 21,
                    "end_line": 28,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "ترتيبات االقتراض لشركات أخرى في المجموعة ذاتها."
                      },
                      {
                        "line": 22,
                        "text": "ليس لدى الشركة (ج) أي ارتباط آخر في الدولة وال تعتبر شخصا ً مقيما َ بموجب قانون ضريبة الشركات ألنه ال تتم"
                      },
                      {
                        "line": 23,
                        "text": "إدارتها والتحكم فيها بشكل فعّال في الدولة .وبدالً من ذلك ،ونظرا ً لوجود فرعا ً لها في أبو ظبي والعين وعلى افتراض"
                      },
                      {
                        "line": 24,
                        "text": "استيفاء الشروط الالزمة ،يكون لدى الشركة (ج) منشأة دائمة في الدولة وتعتبر شخصا ً غير مقيم ألغراض ضريبة"
                      },
                      {
                        "line": 25,
                        "text": "الشركات."
                      },
                      {
                        "line": 26,
                        "text": "10البند ( )5من المادة ( )11من قانون ضريبة الشركات."
                      },
                      {
                        "line": 27,
                        "text": "11الفقرة (أ) من البند ( )4من المادة ( )11من قانون ضريبة الشركات."
                      },
                      {
                        "line": 28,
                        "text": "11                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60485,
    "output_tokens": 86,
    "total_tokens": 60571,
    "provider_total_tokens": 60571,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57461,
    "cache_write_input_tokens": 3023
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8788206520000017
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "أيام عمل طلب مكتمل"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_mAk14XrEixLs3D0ya1wbpE",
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
        "inputTokens": 3023,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57461,
    "cacheReadInputTokens": 57461,
    "cacheWriteInputTokenCount": 3023,
    "cacheWriteInputTokens": 3023,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 60571
  },
  "metrics": {
    "latencyMs": 1360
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "أيام عمل طلب مكتمل"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_mAk14XrEixLs3D0ya1wbpE",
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
          "toolUseId": "tooluse_mAk14XrEixLs3D0ya1wbpE",
          "content": [
            {
              "json": {
                "query": "أيام عمل طلب مكتمل",
                "normalized_terms": [
                  "ايام",
                  "عمل",
                  "طلب",
                  "مكتمل"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 55,
                    "total_lines": 28,
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
                      {
                        "line": 13,
                        "text": "ومن أجل توقيع وختم النموذج ،يتعيّن على مق ّدم الطلب إرسال النموذج من خالل خدمة البريد إلى الهيئة .يتم تضمين تكلفة"
                      },
                      {
                        "line": 14,
                        "text": "خدمة ختم النموذج الدولي في رسوم طلب إصدار شهادة الموطن الضريبي .مع ذلك ،يتحمل مق ّدم الطلب رسوم إرسال"
                      },
                      {
                        "line": 15,
                        "text": "وإرجاع المستندات."
                      },
                      {
                        "line": 16,
                        "text": "وإذا لم يقم مق ّدم الطلب بشراء خدمة إرجاع المستندات من البريد ،سيتعيّن عليه استالم المستندات والنموذج شخصيا ً من"
                      },
                      {
                        "line": 17,
                        "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                      },
                      {
                        "line": 18,
                        "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                      },
                      {
                        "line": 19,
                        "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                      },
                      {
                        "line": 20,
                        "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 55,
                    "total_lines": 28,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                      },
                      {
                        "line": 18,
                        "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                      },
                      {
                        "line": 19,
                        "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                      },
                      {
                        "line": 20,
                        "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                      },
                      {
                        "line": 21,
                        "text": "الطلب ،أو اإلخطار بأن المستندات جاهزة لالستالم."
                      },
                      {
                        "line": 22,
                        "text": "ولمقدمي الطلب أيضا ً خيار تقديم أي نماذج محددة عبر اإلنترنت كنسخة ممسوحة ضوئيا ً لتمهر بختم الهيئة ،بشرط االعتراف"
                      },
                      {
                        "line": 23,
                        "text": "بها وقبولها من الدولة األخرى."
                      },
                      {
                        "line": 24,
                        "text": "ويُمكن إرفاق النموذج ال ُمحدد مع الطلب من خالل بوابة شهادة الموطن الضريبي ،وسيتم إرجاعه من خالل الطلب مع التوقيع"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62816,
    "output_tokens": 88,
    "total_tokens": 62904,
    "provider_total_tokens": 62904,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60484,
    "cache_write_input_tokens": 2331
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8396743090000314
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "مسبقا قبل تقديم الطلب"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_I2Guh2RiNw2yWhXGoMsx4s",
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
        "inputTokens": 2331,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60484,
    "cacheReadInputTokens": 60484,
    "cacheWriteInputTokenCount": 2331,
    "cacheWriteInputTokens": 2331,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 62904
  },
  "metrics": {
    "latencyMs": 1363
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "مسبقا قبل تقديم الطلب"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_I2Guh2RiNw2yWhXGoMsx4s",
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
          "toolUseId": "tooluse_I2Guh2RiNw2yWhXGoMsx4s",
          "content": [
            {
              "json": {
                "query": "مسبقا قبل تقديم الطلب",
                "normalized_terms": [
                  "مسبقا",
                  "قبل",
                  "تقديم",
                  "الطلب"
                ],
                "offset": 0,
                "total_matches": 1,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 55,
                    "total_lines": 28,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                      },
                      {
                        "line": 18,
                        "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                      },
                      {
                        "line": 19,
                        "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                      },
                      {
                        "line": 20,
                        "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                      },
                      {
                        "line": 21,
                        "text": "الطلب ،أو اإلخطار بأن المستندات جاهزة لالستالم."
                      },
                      {
                        "line": 22,
                        "text": "ولمقدمي الطلب أيضا ً خيار تقديم أي نماذج محددة عبر اإلنترنت كنسخة ممسوحة ضوئيا ً لتمهر بختم الهيئة ،بشرط االعتراف"
                      },
                      {
                        "line": 23,
                        "text": "بها وقبولها من الدولة األخرى."
                      },
                      {
                        "line": 24,
                        "text": "ويُمكن إرفاق النموذج ال ُمحدد مع الطلب من خالل بوابة شهادة الموطن الضريبي ،وسيتم إرجاعه من خالل الطلب مع التوقيع"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64063,
    "output_tokens": 85,
    "total_tokens": 64148,
    "provider_total_tokens": 64148,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62815,
    "cache_write_input_tokens": 1247
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8322174219999852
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "لا يمكن استردادها رفض"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_Keqxm8jO7GUgha6y9VQROp",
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
        "inputTokens": 1247,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62815,
    "cacheReadInputTokens": 62815,
    "cacheWriteInputTokenCount": 1247,
    "cacheWriteInputTokens": 1247,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 64148
  },
  "metrics": {
    "latencyMs": 1281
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "لا يمكن استردادها رفض"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_Keqxm8jO7GUgha6y9VQROp",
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
          "toolUseId": "tooluse_Keqxm8jO7GUgha6y9VQROp",
          "content": [
            {
              "json": {
                "query": "لا يمكن استردادها رفض",
                "normalized_terms": [
                  "لا",
                  "يمكن",
                  "استردادها",
                  "رفض"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 64228,
    "output_tokens": 78,
    "total_tokens": 64306,
    "provider_total_tokens": 64306,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64062,
    "cache_write_input_tokens": 165
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7105840929999658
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "غير مستردة"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_GR2bjZaUFjP5FqQrN4bc4b",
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
        "inputTokens": 165,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 64062,
    "cacheReadInputTokens": 64062,
    "cacheWriteInputTokenCount": 165,
    "cacheWriteInputTokens": 165,
    "inputTokens": 1,
    "outputTokens": 78,
    "serverToolUsage": {},
    "totalTokens": 64306
  },
  "metrics": {
    "latencyMs": 1177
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "غير مستردة"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_GR2bjZaUFjP5FqQrN4bc4b",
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
          "toolUseId": "tooluse_GR2bjZaUFjP5FqQrN4bc4b",
          "content": [
            {
              "json": {
                "query": "غير مستردة",
                "normalized_terms": [
                  "غير",
                  "مستردة"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                      },
                      {
                        "line": 18,
                        "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                      },
                      {
                        "line": 19,
                        "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                      },
                      {
                        "line": 20,
                        "text": "مطبوعة من الشهادة."
                      },
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      },
                      {
                        "line": 25,
                        "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                      },
                      {
                        "line": 26,
                        "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                      },
                      {
                        "line": 27,
                        "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 66140,
    "output_tokens": 437,
    "total_tokens": 66577,
    "provider_total_tokens": 66577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64227,
    "cache_write_input_tokens": 1912
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.87835914599998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات الكافية. لاحظت أن بطاقة الخدمة (AE-FTA-CERTIFICATES) تنص على أنه عند وجود تعارض تُعدّ بطاقة الخدمة (أغسطس 2026) هي المرجع المعتمد. سأحلل الآن جميع البيانات وأنشئ الملفات الأربعة.\n\n**تحليل الرسوم (بالدرهم):**\n- رسوم تقديم (application): 50 درهم لجميع الفئات\n- رسوم مراجعة (review):\n  - trc_registered (مسجل - لديه TRN ضريبة الشركات): 500\n  - trc_unregistered_natural (طبيعي غير مسجل): 1,000\n  - trc_unregistered_legal (اعتباري غير مسجل): 1,750\n  - commercial_activity (شهادة الأنشطة التجارية): 500\n- electronic_total = application + review\n- paper_extra = 250 (لجميع الفئات)\n- one_paper_total = electronic_total + 250"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 30,
              "page": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_xygW220PIbYD3FDCxeOUgP",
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
    "cacheReadInputTokenCount": 64227,
    "cacheReadInputTokens": 64227,
    "cacheWriteInputTokenCount": 1912,
    "cacheWriteInputTokens": 1912,
    "inputTokens": 1,
    "outputTokens": 437,
    "serverToolUsage": {},
    "totalTokens": 66577
  },
  "metrics": {
    "latencyMs": 5433
  }
}
```

### Model text, verbatim

الآن لدي كل المعلومات الكافية. لاحظت أن بطاقة الخدمة (AE-FTA-CERTIFICATES) تنص على أنه عند وجود تعارض تُعدّ بطاقة الخدمة (أغسطس 2026) هي المرجع المعتمد. سأحلل الآن جميع البيانات وأنشئ الملفات الأربعة.

**تحليل الرسوم (بالدرهم):**
- رسوم تقديم (application): 50 درهم لجميع الفئات
- رسوم مراجعة (review):
  - trc_registered (مسجل - لديه TRN ضريبة الشركات): 500
  - trc_unregistered_natural (طبيعي غير مسجل): 1,000
  - trc_unregistered_legal (اعتباري غير مسجل): 1,750
  - commercial_activity (شهادة الأنشطة التجارية): 500
- electronic_total = application + review
- paper_extra = 250 (لجميع الفئات)
- one_paper_total = electronic_total + 250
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
        "text": "الآن لدي كل المعلومات الكافية. لاحظت أن بطاقة الخدمة (AE-FTA-CERTIFICATES) تنص على أنه عند وجود تعارض تُعدّ بطاقة الخدمة (أغسطس 2026) هي المرجع المعتمد. سأحلل الآن جميع البيانات وأنشئ الملفات الأربعة.\n\n**تحليل الرسوم (بالدرهم):**\n- رسوم تقديم (application): 50 درهم لجميع الفئات\n- رسوم مراجعة (review):\n  - trc_registered (مسجل - لديه TRN ضريبة الشركات): 500\n  - trc_unregistered_natural (طبيعي غير مسجل): 1,000\n  - trc_unregistered_legal (اعتباري غير مسجل): 1,750\n  - commercial_activity (شهادة الأنشطة التجارية): 500\n- electronic_total = application + review\n- paper_extra = 250 (لجميع الفئات)\n- one_paper_total = electronic_total + 250"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 30,
            "page": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_xygW220PIbYD3FDCxeOUgP",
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
          "toolUseId": "tooluse_xygW220PIbYD3FDCxeOUgP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 56,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".9الملحق  :1نموذج شهادة الموطن الضريبي"
                  },
                  {
                    "line": 2,
                    "text": "فيما يأتي نموذج شهادة الموطن الضريبي ألغراض اتفاقية تجنب االزدواج الضريبي90:"
                  },
                  {
                    "line": 3,
                    "text": "شهادة الموطن الضريبي"
                  },
                  {
                    "line": 4,
                    "text": "رقم الطلب]...[ :"
                  },
                  {
                    "line": 5,
                    "text": "تاريخ الطلب]...[ :"
                  },
                  {
                    "line": 6,
                    "text": "اسم مق ّدم الطلب]...[ :"
                  },
                  {
                    "line": 7,
                    "text": "الجنسية (إن وجدت)]...[ :"
                  },
                  {
                    "line": 8,
                    "text": "رقم جواز السفر (إن وجد)]...[ :"
                  },
                  {
                    "line": 9,
                    "text": "رقم/أرقام تأشيرة اإلقامة (إن وجدت)]...[ :"
                  },
                  {
                    "line": 10,
                    "text": "رقم بطاقة الهوية اإلماراتية (إن وجد)]...[ :"
                  },
                  {
                    "line": 11,
                    "text": "رقم الرخصة التجارية وجهة الترخيص (إن وجد)]...[ :"
                  },
                  {
                    "line": 12,
                    "text": "رقم التسجيل الضريبي لغايات ضريبة الشركات (إن وجد)]...[ :"
                  },
                  {
                    "line": 13,
                    "text": "تشهد الهيئة االتحادية للضرائب بحسب علمها أن [اسم مق ّدم الطلب] مقيم في دولة اإلمارات العربية المتحدة وفق أحكام"
                  },
                  {
                    "line": 14,
                    "text": "[االسم الكامل التفاقية االزدواج الضريبي] المبرمة بين دولة اإلمارات العربية المتحدة و[اسم الدولة األخرى] بتاريخ"
                  },
                  {
                    "line": 15,
                    "text": "[تاريخ توقيع االتفاقية]."
                  },
                  {
                    "line": 16,
                    "text": "هذه الشهادة صالحة من [ ].../../..إلى [.].../../.."
                  },
                  {
                    "line": 17,
                    "text": "[توقيع وختم الهيئة االتحادية للضرائب]"
                  },
                  {
                    "line": 18,
                    "text": "90مرفق بالقرار الوزاري رقم ) (247لسنة .2023"
                  },
                  {
                    "line": 19,
                    "text": "53                                         دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 67821,
    "output_tokens": 65,
    "total_tokens": 67886,
    "provider_total_tokens": 67886,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66139,
    "cache_write_input_tokens": 1681
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7631708780000395
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع البيانات المطلوبة. سأبني الملفات الأربعة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Wv693lHXIEaAL5KexxyADY",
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
        "inputTokens": 1681,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66139,
    "cacheReadInputTokens": 66139,
    "cacheWriteInputTokenCount": 1681,
    "cacheWriteInputTokens": 1681,
    "inputTokens": 1,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 67886
  },
  "metrics": {
    "latencyMs": 1287
  }
}
```

### Model text, verbatim

لدي الآن جميع البيانات المطلوبة. سأبني الملفات الأربعة الآن.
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
        "text": "لدي الآن جميع البيانات المطلوبة. سأبني الملفات الأربعة الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Wv693lHXIEaAL5KexxyADY",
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
          "toolUseId": "tooluse_Wv693lHXIEaAL5KexxyADY",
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67923,
    "output_tokens": 5724,
    "total_tokens": 73647,
    "provider_total_tokens": 73647,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67820,
    "cache_write_input_tokens": 102
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.60802712499998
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
              "request_id": "trc-decision-record-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة الطلب المكتمل (بعد دفع رسوم التقديم والمراجعة). المصدر: TPGTR1 ص53 §7.6، وبطاقة الخدمة س.410\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم النسخة المطبوعة (250 درهماً). المصدر: TPGTR1 ص53 §7.6 س.18، وبطاقة الخدمة س.411\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة النموذج الدولي المكتمل مع سداد رسوم الشهادة ذات الصلة. المصدر: TPGTR1 ص55 §8 س.19، وبطاقة الخدمة س.412\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج الدولي أو لم تُسدَّد الرسوم خلال 30 يوم عمل من تاريخ الطلب، يُلغى طلب الختم ويُطلب إعادة التقديم. المصدر: بطاقة الخدمة س.415-416\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب نسخة ورقية ونموذج دولي معاً، يبدأ عداد الـ10 أيام من تاريخ تقديم النموذج الدولي للهيئة؛ لا تُعالج النسخة الورقية قبل ذلك. المصدر: بطاقة الخدمة س.417-418\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - مسجل لدى الهيئة (لديه TRN ضريبة الشركات)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"وجود رقم تسجيل ضريبي نشط لضريبة الشركات\\\",\\n        \\\"استيفاء معايير الإقامة الضريبية بموجب قانون ضريبة الشركات أو القانون المحلي أو اتفاقية DTA\\\",\\n        \\\"إذا كان شخصاً اعتبارياً: تأسس قبل 12 شهراً على الأقل\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الأجنبية\\\", \\\"الشركات الخارجية (Offshore)\\\", \\\"مجموعة ضريبة الشركات كيان مجموعة\\\"]\\n    },\\n    \\\"trc_unregistered_natural\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص طبيعي غير مسجل (لا TRN)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"استيفاء أحد معايير الإقامة: 183 يوماً أو أكثر (الشرط أ)، أو 90-182 يوماً مع شرط إضافي (الشرط ب)، أو مكان الإقامة المعتاد ومركز المصالح (الشرط ج)\\\",\\n        \\\"تقديم المستندات المطلوبة وفق نوع الطلب (DTA أو غير DTA)\\\"\\n      ],\\n      \\\"ineligible_entities\\\": []\\n    },\\n    \\\"trc_unregistered_legal\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص اعتباري غير مسجل (لا TRN)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"التأسيس أو الإنشاء أو الاعتراف القانوني داخل الدولة، أو الإدارة والتحكم الفعّال من الدولة\\\",\\n        \\\"تأسس قبل 12 شهراً على الأقل\\\",\\n        \\\"رخصة سارية وعقد إيجار وشهادة تأسيس وعقد تأسيس\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الأجنبية\\\", \\\"الشركات الخارجية (Offshore)\\\"]\\n    },\\n    \\\"commercial_activity\\\": {\\n      \\\"label\\\": \\\"شهادة الأنشطة التجارية\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبة القيمة المضافة نشط (TRN ضريبة القيمة المضافة)\\\",\\n        \\\"خطاب طلب رسمي صادر عن مقدم الطلب\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"الأشخاص غير المسجلين في ضريبة القيمة المضافة\\\"]\\n    }\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_note\\\": \\\"تنص بطاقة الخدمة المحدّثة (أغسطس 2026) صراحةً على أنها المرجع المعتمد عند أي اختلاف مع دليل TPGTR1 (أكتوبر 2024 / مايو 2025) إلى حين تحديثه. المصدر: بطاقة الخدمة س.422\\\",\\n    \\\"differences_found\\\": [\\n      {\\n        \\\"item\\\": \\\"رسوم التقديم (50 درهم) وصف استرداد\\\",\\n        \\\"service_card\\\": \\\"لا يجوز استردادها في حالة رفض الطلب (جملة عامة تشمل الرسوم كاملة - س.390)\\\",\\n        \\\"tpgtr1\\\": \\\"رسوم التقديم 50 درهم غير مستردة صراحةً (ص53 §7.7 س.23)؛ لا يُذكر الدليل صراحةً أن رسوم المراجعة غير مستردة بشكل منفصل\\\",\\n        \\\"resolution\\\": \\\"تُعدّ بطاقة الخدمة مرجعاً محدّثاً وصريحاً: جميع الرسوم المدفوعة غير مستردة عند الرفض\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"شهادة الأنشطة التجارية\\\",\\n        \\\"service_card\\\": \\\"مذكورة مع رسوم 500 درهم مراجعة (إضافةً إلى 50 درهم تقديم)، وتشترط TRN ضريبة القيمة المضافة نشط (س.395، 457)\\\",\\n        \\\"tpgtr1\\\": \\\"الدليل لا يتناول شهادات الأنشطة التجارية - يقتصر على شهادات الموطن الضريبي\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة هي المصدر الحصري لشهادة الأنشطة التجارية؛ لا تعارض بل غياب\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"مجموعة ضريبة الشركات\\\",\\n        \\\"service_card\\\": \\\"تنص صراحةً على أن المجموعة ليست كياناً مسجلاً ولا يمكنها الحصول على شهادة كمجموعة، ولا تُطبق رسوم مخفضة ببياناتها (س.404-405)\\\",\\n        \\\"tpgtr1\\\": \\\"لا يرد ذكر خاص لهذا الحكم\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تُوضّح حكماً لم يرد في الدليل؛ تُطبَّق بطاقة الخدمة\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"نسخة ورقية مع نموذج دولي (الدمج)\\\",\\n        \\\"service_card\\\": \\\"تنص على أن الورقية لا تُعالج إلا بعد تقديم النموذج الدولي، والإنجاز في 10 أيام من تاريخ تقديم النموذج (س.417-418)؛ أو إلغاء النموذج بطلب رسمي (س.419-420)\\\",\\n        \\\"tpgtr1\\\": \\\"لا يتناول سيناريو الدمج صراحةً بهذا التفصيل\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تُعدّ أحدث وأكثر تفصيلاً؛ الأولوية لها\\\"\\n      }\\n    ]\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# سجل المراجعة: لماذا لا تعني الرسوم أو المدد ضمانَ الأهلية أو التسليم\\n\\n## المصادر\\n- **بطاقة الخدمة** (AE-FTA-CERTIFICATES): إصدار شهادات الموطن الضريبي والأنشطة التجارية، آخر تحديث الخميس 22 أكتوبر 2026.\\n- **دليل TPGTR1** (AE-FTA-TRC-GUIDE): المقيم الضريبي وشهادة الموطن الضريبي، أكتوبر 2024 / مايو 2025.\\n\\n---\\n\\n## 1. الرسوم لا تُثبت الأهلية\\n\\nتُسدَّد رسوم تقديم الطلب (50 درهماً) **قبل إتمام التقديم** وقبل أن تُراجع الهيئة أي مستند من مستندات الأهلية [AE-FTA-CERTIFICATES#p1:L402-L403]. ونصّت البطاقة صراحةً على أن الرسوم **لا يجوز استردادها في حالة رفض الطلب** [AE-FTA-CERTIFICATES#p1:L390-L391]. وأكّد الدليل TPGTR1 أن رسوم التقديم (50 درهماً) غير مستردة [AE-FTA-TRC-GUIDE#p53:L22-L23]. ومعنى ذلك:\\n\\n- **سداد رسوم التقديم** لا يُنشئ حقاً بالموافقة؛ فقط يُتيح دراسة الطلب.\\n- **سداد رسوم المراجعة** (500 / 1000 / 1750 درهماً حسب الفئة) لا يعني أن الهيئة ستوافق؛ يجوز لها الرفض أو طلب معلومات إضافية [AE-FTA-TRC-GUIDE#p53:L14-L15].\\n- **قرار الأهلية** يعتمد على استيفاء معايير الإقامة الضريبية المنصوص عليها في قرار مجلس الوزراء رقم 85 لسنة 2022 وقانون ضريبة الشركات واتفاقيات تجنب الازدواج الضريبي المنطبقة [AE-FTA-CERTIFICATES#p1:L529-L533]، وليس على دفع الرسوم.\\n- لمجموعة ضريبة الشركات: حتى إذا استُخدمت بيانات المجموعة فإن الهيئة لا تعتبرها مقيماً ضريبياً ولا تُطبّق رسوماً مخفضة [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n---\\n\\n## 2. المدد الزمنية ليست ضماناً للتسليم\\n\\n### 2.1 مدة المراجعة (10 أيام عمل)\\nنصّ الدليل على أن الهيئة تستغرق **بشكل عام** 10 أيام عمل من تاريخ استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14-L15]. عبارة \\\"بشكل عام\\\" تُفيد أنها مدة تقديرية لا مدة حتمية. في حال طلب الهيئة معلومات إضافية يكون لدى مقدم الطلب 30 يوم عمل للرد [AE-FTA-TRC-GUIDE#p53:L15-L16]، وتنقطع مدة المراجعة طوال هذه الفترة فعلياً.\\n\\n### 2.2 النسخة الورقية (5 أيام عمل)\\nتبدأ مدة الـ5 أيام من تاريخ **إتمام سداد** رسوم النسخة المطبوعة، لا من تاريخ الموافقة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. والتسليم يتم بالبريد داخل الدولة فقط [AE-FTA-TRC-GUIDE#p53:L19-L20]؛ أي أن مدة الشحن منفصلة عن مدة المعالجة.\\n\\n### 2.3 النموذج الدولي (10 أيام عمل)\\nيبدأ العداد من تاريخ استلام النموذج المكتمل وسداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل مُلغي طلب الختم ويجب إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n### 2.4 حالة الدمج (ورقية + نموذج دولي)\\nعند الجمع بين الطلبين، لا تُعالج النسخة الورقية إلا بعد تقديم النموذج الدولي؛ والمدة 10 أيام تبدأ من تاريخ تقديم النموذج الدولي للهيئة [AE-FTA-CERTIFICATES#p1:L417-L418]. وهذا يعني أن مدة التسليم الفعلية قد تمتد بشكل كبير إذا تأخر تقديم النموذج الدولي.\\n\\n---\\n\\n## 3. عوامل خارج نطاق الرسوم والمدد\\n\\n| العامل | التأثير المحتمل |\\n|--------|----------------|\\n| اكتمال المستندات | طلب معلومات إضافية يوقف عداد الـ10 أيام |\\n| نوع الطلب (DTA أو غيره) | يحدد المستندات المطلوبة وقد يشترط الطرف الآخر تسجيل ضريبة شركات |\\n| سريان الرخصة وعقد الإيجار | شروط أهلية مستقلة عن الرسوم |\\n| البلد المطلوب في النموذج الدولي | يجب أن يطابق البلد في شهادة الموطن؛ التعارض سبب للرفض |\\n| الفترة الزمنية للشهادة | لا تُصدر لفترة مستقبلية لم تبدأ بعد [AE-FTA-CERTIFICATES#p1:L490] |\\n| سحب الشهادة | للهيئة صلاحية سحب الشهادة إذا تبيّن معلومات غير صحيحة [AE-FTA-TRC-GUIDE#p53:L11-L13] |\\n\\n---\\n\\n## 4. الأولوية بين المصدرين\\n\\nعند أي تعارض تُعدّ **بطاقة الخدمة المحدّثة (أغسطس 2026)** هي المرجع المعتمد، إلى حين تحديث الدليل TPGTR1. هذا نص صريح في بطاقة الخدمة ذاتها [AE-FTA-CERTIFICATES#p1:L422]. شهادة الأنشطة التجارية لا يتناولها الدليل TPGTR1 مطلقاً، فبطاقة الخدمة هي المصدر الوحيد لأحكامها.\\n\\n---\\n\\n## 5. ما لم يتسنَّ تحديده من المصادر المتاحة\\n\\nلم يُحدَّد أيٌّ من المدخلات التالية لأنها غير موجودة في معطيات الطلب الحالي:\\n- نوع مقدم الطلب (طبيعي / اعتباري / حكومي)\\n- حالة التسجيل الضريبي\\n- وثائق الإقامة الفعلية\\n- الاتفاقية الضريبية المنطبقة\\n- تاريخ الاستحقاق الفعلي للشهادة المطلوبة\\n\\nجميع هذه المتغيرات موجودة في `unknown_inputs` ضمن ملف `result.json` بقيم `null`.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vMxjBuoDb4dPMyMSFP6y9B",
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
        "inputTokens": 102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67820,
    "cacheReadInputTokens": 67820,
    "cacheWriteInputTokenCount": 102,
    "cacheWriteInputTokens": 102,
    "inputTokens": 1,
    "outputTokens": 5724,
    "serverToolUsage": {},
    "totalTokens": 73647
  },
  "metrics": {
    "latencyMs": 52151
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
            "request_id": "trc-decision-record-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة الطلب المكتمل (بعد دفع رسوم التقديم والمراجعة). المصدر: TPGTR1 ص53 §7.6، وبطاقة الخدمة س.410\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم النسخة المطبوعة (250 درهماً). المصدر: TPGTR1 ص53 §7.6 س.18، وبطاقة الخدمة س.411\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة النموذج الدولي المكتمل مع سداد رسوم الشهادة ذات الصلة. المصدر: TPGTR1 ص55 §8 س.19، وبطاقة الخدمة س.412\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج الدولي أو لم تُسدَّد الرسوم خلال 30 يوم عمل من تاريخ الطلب، يُلغى طلب الختم ويُطلب إعادة التقديم. المصدر: بطاقة الخدمة س.415-416\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب نسخة ورقية ونموذج دولي معاً، يبدأ عداد الـ10 أيام من تاريخ تقديم النموذج الدولي للهيئة؛ لا تُعالج النسخة الورقية قبل ذلك. المصدر: بطاقة الخدمة س.417-418\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - مسجل لدى الهيئة (لديه TRN ضريبة الشركات)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"وجود رقم تسجيل ضريبي نشط لضريبة الشركات\\\",\\n        \\\"استيفاء معايير الإقامة الضريبية بموجب قانون ضريبة الشركات أو القانون المحلي أو اتفاقية DTA\\\",\\n        \\\"إذا كان شخصاً اعتبارياً: تأسس قبل 12 شهراً على الأقل\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الأجنبية\\\", \\\"الشركات الخارجية (Offshore)\\\", \\\"مجموعة ضريبة الشركات كيان مجموعة\\\"]\\n    },\\n    \\\"trc_unregistered_natural\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص طبيعي غير مسجل (لا TRN)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"استيفاء أحد معايير الإقامة: 183 يوماً أو أكثر (الشرط أ)، أو 90-182 يوماً مع شرط إضافي (الشرط ب)، أو مكان الإقامة المعتاد ومركز المصالح (الشرط ج)\\\",\\n        \\\"تقديم المستندات المطلوبة وفق نوع الطلب (DTA أو غير DTA)\\\"\\n      ],\\n      \\\"ineligible_entities\\\": []\\n    },\\n    \\\"trc_unregistered_legal\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص اعتباري غير مسجل (لا TRN)\\\",\\n      \\\"preconditions\\\": [\\n        \\\"التأسيس أو الإنشاء أو الاعتراف القانوني داخل الدولة، أو الإدارة والتحكم الفعّال من الدولة\\\",\\n        \\\"تأسس قبل 12 شهراً على الأقل\\\",\\n        \\\"رخصة سارية وعقد إيجار وشهادة تأسيس وعقد تأسيس\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الأجنبية\\\", \\\"الشركات الخارجية (Offshore)\\\"]\\n    },\\n    \\\"commercial_activity\\\": {\\n      \\\"label\\\": \\\"شهادة الأنشطة التجارية\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبة القيمة المضافة نشط (TRN ضريبة القيمة المضافة)\\\",\\n        \\\"خطاب طلب رسمي صادر عن مقدم الطلب\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"الأشخاص غير المسجلين في ضريبة القيمة المضافة\\\"]\\n    }\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_note\\\": \\\"تنص بطاقة الخدمة المحدّثة (أغسطس 2026) صراحةً على أنها المرجع المعتمد عند أي اختلاف مع دليل TPGTR1 (أكتوبر 2024 / مايو 2025) إلى حين تحديثه. المصدر: بطاقة الخدمة س.422\\\",\\n    \\\"differences_found\\\": [\\n      {\\n        \\\"item\\\": \\\"رسوم التقديم (50 درهم) وصف استرداد\\\",\\n        \\\"service_card\\\": \\\"لا يجوز استردادها في حالة رفض الطلب (جملة عامة تشمل الرسوم كاملة - س.390)\\\",\\n        \\\"tpgtr1\\\": \\\"رسوم التقديم 50 درهم غير مستردة صراحةً (ص53 §7.7 س.23)؛ لا يُذكر الدليل صراحةً أن رسوم المراجعة غير مستردة بشكل منفصل\\\",\\n        \\\"resolution\\\": \\\"تُعدّ بطاقة الخدمة مرجعاً محدّثاً وصريحاً: جميع الرسوم المدفوعة غير مستردة عند الرفض\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"شهادة الأنشطة التجارية\\\",\\n        \\\"service_card\\\": \\\"مذكورة مع رسوم 500 درهم مراجعة (إضافةً إلى 50 درهم تقديم)، وتشترط TRN ضريبة القيمة المضافة نشط (س.395، 457)\\\",\\n        \\\"tpgtr1\\\": \\\"الدليل لا يتناول شهادات الأنشطة التجارية - يقتصر على شهادات الموطن الضريبي\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة هي المصدر الحصري لشهادة الأنشطة التجارية؛ لا تعارض بل غياب\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"مجموعة ضريبة الشركات\\\",\\n        \\\"service_card\\\": \\\"تنص صراحةً على أن المجموعة ليست كياناً مسجلاً ولا يمكنها الحصول على شهادة كمجموعة، ولا تُطبق رسوم مخفضة ببياناتها (س.404-405)\\\",\\n        \\\"tpgtr1\\\": \\\"لا يرد ذكر خاص لهذا الحكم\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تُوضّح حكماً لم يرد في الدليل؛ تُطبَّق بطاقة الخدمة\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"نسخة ورقية مع نموذج دولي (الدمج)\\\",\\n        \\\"service_card\\\": \\\"تنص على أن الورقية لا تُعالج إلا بعد تقديم النموذج الدولي، والإنجاز في 10 أيام من تاريخ تقديم النموذج (س.417-418)؛ أو إلغاء النموذج بطلب رسمي (س.419-420)\\\",\\n        \\\"tpgtr1\\\": \\\"لا يتناول سيناريو الدمج صراحةً بهذا التفصيل\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تُعدّ أحدث وأكثر تفصيلاً؛ الأولوية لها\\\"\\n      }\\n    ]\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# سجل المراجعة: لماذا لا تعني الرسوم أو المدد ضمانَ الأهلية أو التسليم\\n\\n## المصادر\\n- **بطاقة الخدمة** (AE-FTA-CERTIFICATES): إصدار شهادات الموطن الضريبي والأنشطة التجارية، آخر تحديث الخميس 22 أكتوبر 2026.\\n- **دليل TPGTR1** (AE-FTA-TRC-GUIDE): المقيم الضريبي وشهادة الموطن الضريبي، أكتوبر 2024 / مايو 2025.\\n\\n---\\n\\n## 1. الرسوم لا تُثبت الأهلية\\n\\nتُسدَّد رسوم تقديم الطلب (50 درهماً) **قبل إتمام التقديم** وقبل أن تُراجع الهيئة أي مستند من مستندات الأهلية [AE-FTA-CERTIFICATES#p1:L402-L403]. ونصّت البطاقة صراحةً على أن الرسوم **لا يجوز استردادها في حالة رفض الطلب** [AE-FTA-CERTIFICATES#p1:L390-L391]. وأكّد الدليل TPGTR1 أن رسوم التقديم (50 درهماً) غير مستردة [AE-FTA-TRC-GUIDE#p53:L22-L23]. ومعنى ذلك:\\n\\n- **سداد رسوم التقديم** لا يُنشئ حقاً بالموافقة؛ فقط يُتيح دراسة الطلب.\\n- **سداد رسوم المراجعة** (500 / 1000 / 1750 درهماً حسب الفئة) لا يعني أن الهيئة ستوافق؛ يجوز لها الرفض أو طلب معلومات إضافية [AE-FTA-TRC-GUIDE#p53:L14-L15].\\n- **قرار الأهلية** يعتمد على استيفاء معايير الإقامة الضريبية المنصوص عليها في قرار مجلس الوزراء رقم 85 لسنة 2022 وقانون ضريبة الشركات واتفاقيات تجنب الازدواج الضريبي المنطبقة [AE-FTA-CERTIFICATES#p1:L529-L533]، وليس على دفع الرسوم.\\n- لمجموعة ضريبة الشركات: حتى إذا استُخدمت بيانات المجموعة فإن الهيئة لا تعتبرها مقيماً ضريبياً ولا تُطبّق رسوماً مخفضة [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n---\\n\\n## 2. المدد الزمنية ليست ضماناً للتسليم\\n\\n### 2.1 مدة المراجعة (10 أيام عمل)\\nنصّ الدليل على أن الهيئة تستغرق **بشكل عام** 10 أيام عمل من تاريخ استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14-L15]. عبارة \\\"بشكل عام\\\" تُفيد أنها مدة تقديرية لا مدة حتمية. في حال طلب الهيئة معلومات إضافية يكون لدى مقدم الطلب 30 يوم عمل للرد [AE-FTA-TRC-GUIDE#p53:L15-L16]، وتنقطع مدة المراجعة طوال هذه الفترة فعلياً.\\n\\n### 2.2 النسخة الورقية (5 أيام عمل)\\nتبدأ مدة الـ5 أيام من تاريخ **إتمام سداد** رسوم النسخة المطبوعة، لا من تاريخ الموافقة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. والتسليم يتم بالبريد داخل الدولة فقط [AE-FTA-TRC-GUIDE#p53:L19-L20]؛ أي أن مدة الشحن منفصلة عن مدة المعالجة.\\n\\n### 2.3 النموذج الدولي (10 أيام عمل)\\nيبدأ العداد من تاريخ استلام النموذج المكتمل وسداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل مُلغي طلب الختم ويجب إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n### 2.4 حالة الدمج (ورقية + نموذج دولي)\\nعند الجمع بين الطلبين، لا تُعالج النسخة الورقية إلا بعد تقديم النموذج الدولي؛ والمدة 10 أيام تبدأ من تاريخ تقديم النموذج الدولي للهيئة [AE-FTA-CERTIFICATES#p1:L417-L418]. وهذا يعني أن مدة التسليم الفعلية قد تمتد بشكل كبير إذا تأخر تقديم النموذج الدولي.\\n\\n---\\n\\n## 3. عوامل خارج نطاق الرسوم والمدد\\n\\n| العامل | التأثير المحتمل |\\n|--------|----------------|\\n| اكتمال المستندات | طلب معلومات إضافية يوقف عداد الـ10 أيام |\\n| نوع الطلب (DTA أو غيره) | يحدد المستندات المطلوبة وقد يشترط الطرف الآخر تسجيل ضريبة شركات |\\n| سريان الرخصة وعقد الإيجار | شروط أهلية مستقلة عن الرسوم |\\n| البلد المطلوب في النموذج الدولي | يجب أن يطابق البلد في شهادة الموطن؛ التعارض سبب للرفض |\\n| الفترة الزمنية للشهادة | لا تُصدر لفترة مستقبلية لم تبدأ بعد [AE-FTA-CERTIFICATES#p1:L490] |\\n| سحب الشهادة | للهيئة صلاحية سحب الشهادة إذا تبيّن معلومات غير صحيحة [AE-FTA-TRC-GUIDE#p53:L11-L13] |\\n\\n---\\n\\n## 4. الأولوية بين المصدرين\\n\\nعند أي تعارض تُعدّ **بطاقة الخدمة المحدّثة (أغسطس 2026)** هي المرجع المعتمد، إلى حين تحديث الدليل TPGTR1. هذا نص صريح في بطاقة الخدمة ذاتها [AE-FTA-CERTIFICATES#p1:L422]. شهادة الأنشطة التجارية لا يتناولها الدليل TPGTR1 مطلقاً، فبطاقة الخدمة هي المصدر الوحيد لأحكامها.\\n\\n---\\n\\n## 5. ما لم يتسنَّ تحديده من المصادر المتاحة\\n\\nلم يُحدَّد أيٌّ من المدخلات التالية لأنها غير موجودة في معطيات الطلب الحالي:\\n- نوع مقدم الطلب (طبيعي / اعتباري / حكومي)\\n- حالة التسجيل الضريبي\\n- وثائق الإقامة الفعلية\\n- الاتفاقية الضريبية المنطبقة\\n- تاريخ الاستحقاق الفعلي للشهادة المطلوبة\\n\\nجميع هذه المتغيرات موجودة في `unknown_inputs` ضمن ملف `result.json` بقيم `null`.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vMxjBuoDb4dPMyMSFP6y9B",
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
          "toolUseId": "tooluse_vMxjBuoDb4dPMyMSFP6y9B",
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73741,
    "output_tokens": 5171,
    "total_tokens": 78912,
    "provider_total_tokens": 78912,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67922,
    "cache_write_input_tokens": 5818
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.01239426000001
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
              "request_id": "trc-decision-record-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة الطلب المكتمل. المصدر: TPGTR1 ص53 ف7.6؛ بطاقة الخدمة س.410\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم النسخة المطبوعة. المصدر: TPGTR1 ص53 ف7.6 س.18؛ بطاقة الخدمة س.411\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة النموذج الدولي المكتمل مع سداد الرسوم. المصدر: TPGTR1 ص55 ف8 س.19؛ بطاقة الخدمة س.412\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"اذا لم يقدم النموذج او تسدد الرسوم خلال 30 يوم عمل يلغى الطلب ويعاد التقديم. المصدر: بطاقة الخدمة س.415-416\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب ورقية ونموذج دولي معا يبدأ عداد 10 ايام من تاريخ تقديم النموذج الدولي للهيئة. المصدر: بطاقة الخدمة س.417-418\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - مسجل لدى الهيئة لديه TRN ضريبة الشركات\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبي نشط لضريبة الشركات\\\",\\n        \\\"استيفاء معايير الاقامة الضريبية بموجب قانون ضريبة الشركات او القانون المحلي او DTA\\\",\\n        \\\"اذا كان شخصا اعتباريا: تاسس قبل 12 شهرا على الاقل\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الاجنبية\\\", \\\"الشركات الخارجية Offshore\\\", \\\"مجموعة ضريبة الشركات ككيان مجموعة\\\"]\\n    },\\n    \\\"trc_unregistered_natural\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص طبيعي غير مسجل لا TRN\\\",\\n      \\\"preconditions\\\": [\\n        \\\"استيفاء احد معايير الاقامة: 183 يوما او اكثر، او 90-182 يوما مع شرط اضافي، او مكان الاقامة المعتاد ومركز المصالح\\\",\\n        \\\"تقديم المستندات المطلوبة وفق نوع الطلب DTA او غيره\\\"\\n      ],\\n      \\\"ineligible_entities\\\": []\\n    },\\n    \\\"trc_unregistered_legal\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص اعتباري غير مسجل لا TRN\\\",\\n      \\\"preconditions\\\": [\\n        \\\"التاسيس او الانشاء او الاعتراف القانوني داخل الدولة او الادارة والتحكم الفعال من الدولة\\\",\\n        \\\"تاسس قبل 12 شهرا على الاقل\\\",\\n        \\\"رخصة سارية وعقد ايجار وشهادة تاسيس وعقد تاسيس\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الاجنبية\\\", \\\"الشركات الخارجية Offshore\\\"]\\n    },\\n    \\\"commercial_activity\\\": {\\n      \\\"label\\\": \\\"شهادة الانشطة التجارية\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبة القيمة المضافة نشط TRN ضريبة القيمة المضافة\\\",\\n        \\\"خطاب طلب رسمي صادر عن مقدم الطلب\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"الاشخاص غير المسجلين في ضريبة القيمة المضافة\\\"]\\n    }\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_note\\\": \\\"بطاقة الخدمة المحدثة اغسطس 2026 هي المرجع المعتمد عند اي اختلاف مع TPGTR1 الى حين تحديثه. المصدر: بطاقة الخدمة س.422\\\",\\n    \\\"differences_found\\\": [\\n      {\\n        \\\"item\\\": \\\"عدم استرداد الرسوم عند الرفض\\\",\\n        \\\"service_card\\\": \\\"جملة عامة: لا يجوز استردادها في حالة رفض الطلب س.390\\\",\\n        \\\"tpgtr1\\\": \\\"رسوم التقديم 50 درهم غير مستردة صراحة ص53؛ لا يذكر الدليل رسوم المراجعة منفصلة بهذا الوضوح\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة اصرح واحدث: جميع الرسوم غير مستردة عند الرفض\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"شهادة الانشطة التجارية\\\",\\n        \\\"service_card\\\": \\\"مذكورة مع رسوم 500 درهم مراجعة وشرط TRN ضريبة القيمة المضافة النشط س.395 و457\\\",\\n        \\\"tpgtr1\\\": \\\"الدليل لا يتناول شهادات الانشطة التجارية اطلاقا\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة هي المصدر الحصري لهذا النوع؛ لا تعارض بل غياب في الدليل\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"مجموعة ضريبة الشركات\\\",\\n        \\\"service_card\\\": \\\"المجموعة ليست كيانا مسجلا ولا تستفيد من رسوم مخفضة ولا تحصل على شهادة كمجموعة س.404-405\\\",\\n        \\\"tpgtr1\\\": \\\"لا يرد هذا الحكم\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تطبق\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"دمج الورقية مع النموذج الدولي\\\",\\n        \\\"service_card\\\": \\\"الورقية لا تعالج الا بعد تقديم النموذج الدولي؛ 10 ايام تبدا من تقديم النموذج س.417-418\\\",\\n        \\\"tpgtr1\\\": \\\"لا يتناول هذا السيناريو المدمج صراحة\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة احدث واكثر تفصيلا؛ الاولوية لها\\\"\\n      }\\n    ]\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# سجل المراجعة: لماذا لا تعني الرسوم أو المدد ضمانَ الأهلية أو التسليم\\n\\n## المصادر\\n- **بطاقة الخدمة** (AE-FTA-CERTIFICATES): إصدار شهادات الموطن الضريبي والأنشطة التجارية، آخر تحديث 22 أكتوبر 2026.\\n- **دليل TPGTR1** (AE-FTA-TRC-GUIDE): المقيم الضريبي وشهادة الموطن الضريبي، أكتوبر 2024 / مايو 2025.\\n\\n---\\n\\n## 1. الرسوم لا تُثبت الأهلية\\n\\nتُسدَّد رسوم تقديم الطلب (50 درهماً) قبل إتمام التقديم وقبل أن تراجع الهيئة أي مستند من مستندات الأهلية [AE-FTA-CERTIFICATES#p1:L402-L403]. ونصّت البطاقة صراحةً على أن الرسوم لا يجوز استردادها في حالة رفض الطلب [AE-FTA-CERTIFICATES#p1:L390-L391]. وأكّد دليل TPGTR1 أن رسوم التقديم 50 درهم غير مستردة [AE-FTA-TRC-GUIDE#p53:L22-L23]. ومعنى ذلك:\\n\\n- سداد رسوم التقديم لا يُنشئ حقاً بالموافقة؛ فقط يُتيح دراسة الطلب.\\n- سداد رسوم المراجعة (500 أو 1000 أو 1750 درهماً حسب الفئة) لا يعني موافقة الهيئة؛ يجوز لها الرفض أو طلب معلومات إضافية [AE-FTA-TRC-GUIDE#p53:L14-L15].\\n- قرار الأهلية يعتمد على استيفاء معايير الإقامة الضريبية المنصوص عليها في قرار مجلس الوزراء رقم 85 لسنة 2022 وقانون ضريبة الشركات واتفاقيات تجنب الازدواج الضريبي المنطبقة [AE-FTA-CERTIFICATES#p1:L529-L533]، وليس على دفع الرسوم.\\n- لمجموعة ضريبة الشركات: حتى لو استُخدمت بيانات المجموعة فإن الهيئة لا تعتبرها مقيماً ضريبياً ولا تُطبّق رسوماً مخفضة [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n---\\n\\n## 2. المدد الزمنية ليست ضماناً للتسليم\\n\\n### 2.1 مدة المراجعة 10 أيام عمل\\nنصّ الدليل على أن الهيئة تستغرق بشكل عام 10 أيام عمل من تاريخ استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14-L15]. عبارة بشكل عام تُفيد أنها مدة تقديرية لا حتمية. في حال طلب الهيئة معلومات إضافية يكون لدى مقدم الطلب 30 يوم عمل للرد [AE-FTA-TRC-GUIDE#p53:L15-L16].\\n\\n### 2.2 النسخة الورقية 5 أيام عمل\\nتبدأ مدة الـ5 أيام من تاريخ إتمام سداد رسوم النسخة المطبوعة، لا من تاريخ الموافقة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. والتسليم بالبريد داخل الدولة فقط [AE-FTA-TRC-GUIDE#p53:L19-L20]؛ مدة الشحن منفصلة عن مدة المعالجة.\\n\\n### 2.3 النموذج الدولي 10 أيام عمل\\nيبدأ العداد من تاريخ استلام النموذج المكتمل وسداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل يُلغى طلب الختم ويجب إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n### 2.4 حالة الدمج ورقية مع نموذج دولي\\nعند الجمع بين الطلبين لا تُعالج النسخة الورقية إلا بعد تقديم النموذج الدولي؛ والمدة 10 أيام تبدأ من تاريخ تقديم النموذج الدولي للهيئة [AE-FTA-CERTIFICATES#p1:L417-L418]. مدة التسليم الفعلية تمتد بحسب توقيت تقديم النموذج.\\n\\n---\\n\\n## 3. عوامل خارج نطاق الرسوم والمدد\\n\\n| العامل | التأثير المحتمل |\\n|--------|----------------|\\n| اكتمال المستندات | طلب معلومات إضافية يوقف فعلياً عداد الـ10 أيام |\\n| نوع الطلب DTA أو غيره | يحدد المستندات المطلوبة وقد يشترط الطرف الآخر تسجيل ضريبة شركات |\\n| سريان الرخصة وعقد الإيجار | شروط أهلية مستقلة عن الرسوم |\\n| البلد في النموذج الدولي | يجب أن يطابق البلد في الشهادة؛ التعارض سبب للرفض |\\n| الفترة الزمنية للشهادة | لا تُصدر لفترة مستقبلية لم تبدأ بعد [AE-FTA-CERTIFICATES#p1:L490] |\\n| سحب الشهادة | للهيئة صلاحية سحب الشهادة إذا تبيّن معلومات غير صحيحة [AE-FTA-TRC-GUIDE#p53:L11-L13] |\\n\\n---\\n\\n## 4. الأولوية بين المصدرين\\n\\nعند أي تعارض تُعدّ بطاقة الخدمة المحدّثة أغسطس 2026 هي المرجع المعتمد، إلى حين تحديث دليل TPGTR1 [AE-FTA-CERTIFICATES#p1:L422]. شهادة الأنشطة التجارية لا يتناولها الدليل TPGTR1 مطلقاً، فبطاقة الخدمة هي المصدر الوحيد لأحكامها.\\n\\n---\\n\\n## 5. ما لم يتسنَّ تحديده من المصادر المتاحة\\n\\nلم يُحدَّد أيٌّ من المدخلات التالية لأنها غير موجودة في معطيات الطلب الحالي:\\n- نوع مقدم الطلب طبيعي أو اعتباري أو حكومي\\n- حالة التسجيل الضريبي\\n- وثائق الإقامة الفعلية\\n- الاتفاقية الضريبية المنطبقة\\n- تاريخ الاستحقاق الفعلي للشهادة المطلوبة\\n\\nجميع هذه المتغيرات موجودة في unknown_inputs ضمن ملف result.json بقيم null.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_oTupPZELLNRlj0tNn2kreD",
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
        "inputTokens": 5818,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67922,
    "cacheReadInputTokens": 67922,
    "cacheWriteInputTokenCount": 5818,
    "cacheWriteInputTokens": 5818,
    "inputTokens": 1,
    "outputTokens": 5171,
    "serverToolUsage": {},
    "totalTokens": 78912
  },
  "metrics": {
    "latencyMs": 39520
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
            "request_id": "trc-decision-record-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة الطلب المكتمل. المصدر: TPGTR1 ص53 ف7.6؛ بطاقة الخدمة س.410\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم النسخة المطبوعة. المصدر: TPGTR1 ص53 ف7.6 س.18؛ بطاقة الخدمة س.411\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام الهيئة النموذج الدولي المكتمل مع سداد الرسوم. المصدر: TPGTR1 ص55 ف8 س.19؛ بطاقة الخدمة س.412\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"اذا لم يقدم النموذج او تسدد الرسوم خلال 30 يوم عمل يلغى الطلب ويعاد التقديم. المصدر: بطاقة الخدمة س.415-416\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب ورقية ونموذج دولي معا يبدأ عداد 10 ايام من تاريخ تقديم النموذج الدولي للهيئة. المصدر: بطاقة الخدمة س.417-418\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - مسجل لدى الهيئة لديه TRN ضريبة الشركات\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبي نشط لضريبة الشركات\\\",\\n        \\\"استيفاء معايير الاقامة الضريبية بموجب قانون ضريبة الشركات او القانون المحلي او DTA\\\",\\n        \\\"اذا كان شخصا اعتباريا: تاسس قبل 12 شهرا على الاقل\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الاجنبية\\\", \\\"الشركات الخارجية Offshore\\\", \\\"مجموعة ضريبة الشركات ككيان مجموعة\\\"]\\n    },\\n    \\\"trc_unregistered_natural\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص طبيعي غير مسجل لا TRN\\\",\\n      \\\"preconditions\\\": [\\n        \\\"استيفاء احد معايير الاقامة: 183 يوما او اكثر، او 90-182 يوما مع شرط اضافي، او مكان الاقامة المعتاد ومركز المصالح\\\",\\n        \\\"تقديم المستندات المطلوبة وفق نوع الطلب DTA او غيره\\\"\\n      ],\\n      \\\"ineligible_entities\\\": []\\n    },\\n    \\\"trc_unregistered_legal\\\": {\\n      \\\"label\\\": \\\"شهادة الموطن الضريبي - شخص اعتباري غير مسجل لا TRN\\\",\\n      \\\"preconditions\\\": [\\n        \\\"التاسيس او الانشاء او الاعتراف القانوني داخل الدولة او الادارة والتحكم الفعال من الدولة\\\",\\n        \\\"تاسس قبل 12 شهرا على الاقل\\\",\\n        \\\"رخصة سارية وعقد ايجار وشهادة تاسيس وعقد تاسيس\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"فروع الشركات الاجنبية\\\", \\\"الشركات الخارجية Offshore\\\"]\\n    },\\n    \\\"commercial_activity\\\": {\\n      \\\"label\\\": \\\"شهادة الانشطة التجارية\\\",\\n      \\\"preconditions\\\": [\\n        \\\"رقم تسجيل ضريبة القيمة المضافة نشط TRN ضريبة القيمة المضافة\\\",\\n        \\\"خطاب طلب رسمي صادر عن مقدم الطلب\\\"\\n      ],\\n      \\\"ineligible_entities\\\": [\\\"الاشخاص غير المسجلين في ضريبة القيمة المضافة\\\"]\\n    }\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_note\\\": \\\"بطاقة الخدمة المحدثة اغسطس 2026 هي المرجع المعتمد عند اي اختلاف مع TPGTR1 الى حين تحديثه. المصدر: بطاقة الخدمة س.422\\\",\\n    \\\"differences_found\\\": [\\n      {\\n        \\\"item\\\": \\\"عدم استرداد الرسوم عند الرفض\\\",\\n        \\\"service_card\\\": \\\"جملة عامة: لا يجوز استردادها في حالة رفض الطلب س.390\\\",\\n        \\\"tpgtr1\\\": \\\"رسوم التقديم 50 درهم غير مستردة صراحة ص53؛ لا يذكر الدليل رسوم المراجعة منفصلة بهذا الوضوح\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة اصرح واحدث: جميع الرسوم غير مستردة عند الرفض\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"شهادة الانشطة التجارية\\\",\\n        \\\"service_card\\\": \\\"مذكورة مع رسوم 500 درهم مراجعة وشرط TRN ضريبة القيمة المضافة النشط س.395 و457\\\",\\n        \\\"tpgtr1\\\": \\\"الدليل لا يتناول شهادات الانشطة التجارية اطلاقا\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة هي المصدر الحصري لهذا النوع؛ لا تعارض بل غياب في الدليل\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"مجموعة ضريبة الشركات\\\",\\n        \\\"service_card\\\": \\\"المجموعة ليست كيانا مسجلا ولا تستفيد من رسوم مخفضة ولا تحصل على شهادة كمجموعة س.404-405\\\",\\n        \\\"tpgtr1\\\": \\\"لا يرد هذا الحكم\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة تطبق\\\"\\n      },\\n      {\\n        \\\"item\\\": \\\"دمج الورقية مع النموذج الدولي\\\",\\n        \\\"service_card\\\": \\\"الورقية لا تعالج الا بعد تقديم النموذج الدولي؛ 10 ايام تبدا من تقديم النموذج س.417-418\\\",\\n        \\\"tpgtr1\\\": \\\"لا يتناول هذا السيناريو المدمج صراحة\\\",\\n        \\\"resolution\\\": \\\"بطاقة الخدمة احدث واكثر تفصيلا؛ الاولوية لها\\\"\\n      }\\n    ]\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# سجل المراجعة: لماذا لا تعني الرسوم أو المدد ضمانَ الأهلية أو التسليم\\n\\n## المصادر\\n- **بطاقة الخدمة** (AE-FTA-CERTIFICATES): إصدار شهادات الموطن الضريبي والأنشطة التجارية، آخر تحديث 22 أكتوبر 2026.\\n- **دليل TPGTR1** (AE-FTA-TRC-GUIDE): المقيم الضريبي وشهادة الموطن الضريبي، أكتوبر 2024 / مايو 2025.\\n\\n---\\n\\n## 1. الرسوم لا تُثبت الأهلية\\n\\nتُسدَّد رسوم تقديم الطلب (50 درهماً) قبل إتمام التقديم وقبل أن تراجع الهيئة أي مستند من مستندات الأهلية [AE-FTA-CERTIFICATES#p1:L402-L403]. ونصّت البطاقة صراحةً على أن الرسوم لا يجوز استردادها في حالة رفض الطلب [AE-FTA-CERTIFICATES#p1:L390-L391]. وأكّد دليل TPGTR1 أن رسوم التقديم 50 درهم غير مستردة [AE-FTA-TRC-GUIDE#p53:L22-L23]. ومعنى ذلك:\\n\\n- سداد رسوم التقديم لا يُنشئ حقاً بالموافقة؛ فقط يُتيح دراسة الطلب.\\n- سداد رسوم المراجعة (500 أو 1000 أو 1750 درهماً حسب الفئة) لا يعني موافقة الهيئة؛ يجوز لها الرفض أو طلب معلومات إضافية [AE-FTA-TRC-GUIDE#p53:L14-L15].\\n- قرار الأهلية يعتمد على استيفاء معايير الإقامة الضريبية المنصوص عليها في قرار مجلس الوزراء رقم 85 لسنة 2022 وقانون ضريبة الشركات واتفاقيات تجنب الازدواج الضريبي المنطبقة [AE-FTA-CERTIFICATES#p1:L529-L533]، وليس على دفع الرسوم.\\n- لمجموعة ضريبة الشركات: حتى لو استُخدمت بيانات المجموعة فإن الهيئة لا تعتبرها مقيماً ضريبياً ولا تُطبّق رسوماً مخفضة [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n---\\n\\n## 2. المدد الزمنية ليست ضماناً للتسليم\\n\\n### 2.1 مدة المراجعة 10 أيام عمل\\nنصّ الدليل على أن الهيئة تستغرق بشكل عام 10 أيام عمل من تاريخ استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14-L15]. عبارة بشكل عام تُفيد أنها مدة تقديرية لا حتمية. في حال طلب الهيئة معلومات إضافية يكون لدى مقدم الطلب 30 يوم عمل للرد [AE-FTA-TRC-GUIDE#p53:L15-L16].\\n\\n### 2.2 النسخة الورقية 5 أيام عمل\\nتبدأ مدة الـ5 أيام من تاريخ إتمام سداد رسوم النسخة المطبوعة، لا من تاريخ الموافقة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. والتسليم بالبريد داخل الدولة فقط [AE-FTA-TRC-GUIDE#p53:L19-L20]؛ مدة الشحن منفصلة عن مدة المعالجة.\\n\\n### 2.3 النموذج الدولي 10 أيام عمل\\nيبدأ العداد من تاريخ استلام النموذج المكتمل وسداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل يُلغى طلب الختم ويجب إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n### 2.4 حالة الدمج ورقية مع نموذج دولي\\nعند الجمع بين الطلبين لا تُعالج النسخة الورقية إلا بعد تقديم النموذج الدولي؛ والمدة 10 أيام تبدأ من تاريخ تقديم النموذج الدولي للهيئة [AE-FTA-CERTIFICATES#p1:L417-L418]. مدة التسليم الفعلية تمتد بحسب توقيت تقديم النموذج.\\n\\n---\\n\\n## 3. عوامل خارج نطاق الرسوم والمدد\\n\\n| العامل | التأثير المحتمل |\\n|--------|----------------|\\n| اكتمال المستندات | طلب معلومات إضافية يوقف فعلياً عداد الـ10 أيام |\\n| نوع الطلب DTA أو غيره | يحدد المستندات المطلوبة وقد يشترط الطرف الآخر تسجيل ضريبة شركات |\\n| سريان الرخصة وعقد الإيجار | شروط أهلية مستقلة عن الرسوم |\\n| البلد في النموذج الدولي | يجب أن يطابق البلد في الشهادة؛ التعارض سبب للرفض |\\n| الفترة الزمنية للشهادة | لا تُصدر لفترة مستقبلية لم تبدأ بعد [AE-FTA-CERTIFICATES#p1:L490] |\\n| سحب الشهادة | للهيئة صلاحية سحب الشهادة إذا تبيّن معلومات غير صحيحة [AE-FTA-TRC-GUIDE#p53:L11-L13] |\\n\\n---\\n\\n## 4. الأولوية بين المصدرين\\n\\nعند أي تعارض تُعدّ بطاقة الخدمة المحدّثة أغسطس 2026 هي المرجع المعتمد، إلى حين تحديث دليل TPGTR1 [AE-FTA-CERTIFICATES#p1:L422]. شهادة الأنشطة التجارية لا يتناولها الدليل TPGTR1 مطلقاً، فبطاقة الخدمة هي المصدر الوحيد لأحكامها.\\n\\n---\\n\\n## 5. ما لم يتسنَّ تحديده من المصادر المتاحة\\n\\nلم يُحدَّد أيٌّ من المدخلات التالية لأنها غير موجودة في معطيات الطلب الحالي:\\n- نوع مقدم الطلب طبيعي أو اعتباري أو حكومي\\n- حالة التسجيل الضريبي\\n- وثائق الإقامة الفعلية\\n- الاتفاقية الضريبية المنطبقة\\n- تاريخ الاستحقاق الفعلي للشهادة المطلوبة\\n\\nجميع هذه المتغيرات موجودة في unknown_inputs ضمن ملف result.json بقيم null.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_oTupPZELLNRlj0tNn2kreD",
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
          "toolUseId": "tooluse_oTupPZELLNRlj0tNn2kreD",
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79006,
    "output_tokens": 2029,
    "total_tokens": 81035,
    "provider_total_tokens": 81035,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73740,
    "cache_write_input_tokens": 5265
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 22.082875979999983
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
              "request_id": "trc-record-v1",
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"label\\\":\\\"TRC registered CT-TRN holder\\\",\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"meets residency criteria\\\",\\\"legal person incorporated 12+ months\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\",\\\"CT group as entity\\\"]},\\\"trc_unregistered_natural\\\":{\\\"label\\\":\\\"TRC natural person no CT-TRN\\\",\\\"preconditions\\\":[\\\"183+ days OR 90-182 days with additional condition OR habitual residence and centre of interests\\\",\\\"required documents per DTA or non-DTA route\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"label\\\":\\\"TRC legal person no CT-TRN\\\",\\\"preconditions\\\":[\\\"incorporated or managed and controlled in UAE\\\",\\\"established 12+ months\\\",\\\"valid licence lease MOA AOA\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\"]},\\\"commercial_activity\\\":{\\\"label\\\":\\\"commercial activity certificate\\\",\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"formal request letter\\\"],\\\"ineligible\\\":[\\\"persons without active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 Oct 2024 on any conflict per service card line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability scope\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED application fee explicitly non-refundable p53 line 23; review fee not separately qualified\\\",\\\"resolution\\\":\\\"service card is more recent and explicit; all fees non-refundable\\\"},{\\\"item\\\":\\\"commercial activity certificate\\\",\\\"service_card\\\":\\\"covered lines 395 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card is sole source\\\"},{\\\"item\\\":\\\"CT group discount\\\",\\\"service_card\\\":\\\"no discount when CT group data used lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper plus international form\\\",\\\"service_card\\\":\\\"paper not processed until form submitted 10 days from form submission lines 417-418\\\",\\\"tpgtr1\\\":\\\"scenario not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Review: Why fees and timelines do not guarantee eligibility or delivery\\n\\nSources: AE-FTA-CERTIFICATES (service card, updated 22 Oct 2026) and AE-FTA-TRC-GUIDE (TPGTR1, Oct 2024/May 2025).\\n\\n## Fees do not establish eligibility\\n\\nThe 50 AED application fee is paid before submission and before the FTA reviews any eligibility document [AE-FTA-CERTIFICATES#p1:L402-L403]. The service card states these fees are non-refundable if the application is rejected [AE-FTA-CERTIFICATES#p1:L390-L391]. TPGTR1 confirms the 50 AED fee is non-refundable [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying the review fee (500/1000/1750 AED) does not guarantee approval; the FTA may reject or request additional information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on satisfying residency criteria under Cabinet Decision 85/2022, the CT Law, and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533]. A CT Tax Group is not a registered entity and cannot obtain a TRC as a group, and no reduced fees apply when group data is used [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n## Timelines are indicative, not guaranteed\\n\\n**10 working days (complete application):** The guide uses the phrase generally [AE-FTA-TRC-GUIDE#p53:L14] indicating an estimate. If additional information is requested, the applicant has 30 working days to respond [AE-FTA-TRC-GUIDE#p53:L15-L16], effectively pausing the clock.\\n\\n**5 working days (printed copy):** Starts from completion of payment for the printed copy, not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only [AE-FTA-TRC-GUIDE#p53:L19-L20]; postal transit time is separate.\\n\\n**10 working days (international form):** Starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 working days, stamp request is cancelled and must be resubmitted [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n**Combined paper + form:** Paper copy is not processed until the international form is submitted; 10-day clock starts from form submission date [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\n## Other eligibility factors independent of fees\\n\\n- Document completeness and currency (licence, lease, passport)\\n- DTA vs non-DTA route affects required documents\\n- Country and period in international form must match TRC exactly\\n- TRC cannot be issued for a future period not yet commenced [AE-FTA-CERTIFICATES#p1:L490]\\n- FTA may revoke an issued TRC if incorrect information emerges [AE-FTA-TRC-GUIDE#p53:L11-L13]\\n- Legal persons must be established for at least 12 months [AE-FTA-CERTIFICATES#p1:L527]\\n\\n## Source precedence\\n\\nThe updated service card (Aug 2026) is the authoritative reference over TPGTR1 in case of any discrepancy, per the service card itself [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all; the service card is the only source.\\n\\n## Unknown inputs\\n\\nApplicant type, tax registration status, residence evidence, applicable treaty, and actual due date are all null in the current request and are recorded as unknown_inputs in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_EN1wVA2Qe9BnbJ8HUZXMLA",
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
        "inputTokens": 5265,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 73740,
    "cacheReadInputTokens": 73740,
    "cacheWriteInputTokenCount": 5265,
    "cacheWriteInputTokens": 5265,
    "inputTokens": 1,
    "outputTokens": 2029,
    "serverToolUsage": {},
    "totalTokens": 81035
  },
  "metrics": {
    "latencyMs": 21504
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
            "expected_revision": 0,
            "request_id": "trc-record-v1",
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"label\\\":\\\"TRC registered CT-TRN holder\\\",\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"meets residency criteria\\\",\\\"legal person incorporated 12+ months\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\",\\\"CT group as entity\\\"]},\\\"trc_unregistered_natural\\\":{\\\"label\\\":\\\"TRC natural person no CT-TRN\\\",\\\"preconditions\\\":[\\\"183+ days OR 90-182 days with additional condition OR habitual residence and centre of interests\\\",\\\"required documents per DTA or non-DTA route\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"label\\\":\\\"TRC legal person no CT-TRN\\\",\\\"preconditions\\\":[\\\"incorporated or managed and controlled in UAE\\\",\\\"established 12+ months\\\",\\\"valid licence lease MOA AOA\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\"]},\\\"commercial_activity\\\":{\\\"label\\\":\\\"commercial activity certificate\\\",\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"formal request letter\\\"],\\\"ineligible\\\":[\\\"persons without active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 Oct 2024 on any conflict per service card line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability scope\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED application fee explicitly non-refundable p53 line 23; review fee not separately qualified\\\",\\\"resolution\\\":\\\"service card is more recent and explicit; all fees non-refundable\\\"},{\\\"item\\\":\\\"commercial activity certificate\\\",\\\"service_card\\\":\\\"covered lines 395 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card is sole source\\\"},{\\\"item\\\":\\\"CT group discount\\\",\\\"service_card\\\":\\\"no discount when CT group data used lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper plus international form\\\",\\\"service_card\\\":\\\"paper not processed until form submitted 10 days from form submission lines 417-418\\\",\\\"tpgtr1\\\":\\\"scenario not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Review: Why fees and timelines do not guarantee eligibility or delivery\\n\\nSources: AE-FTA-CERTIFICATES (service card, updated 22 Oct 2026) and AE-FTA-TRC-GUIDE (TPGTR1, Oct 2024/May 2025).\\n\\n## Fees do not establish eligibility\\n\\nThe 50 AED application fee is paid before submission and before the FTA reviews any eligibility document [AE-FTA-CERTIFICATES#p1:L402-L403]. The service card states these fees are non-refundable if the application is rejected [AE-FTA-CERTIFICATES#p1:L390-L391]. TPGTR1 confirms the 50 AED fee is non-refundable [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying the review fee (500/1000/1750 AED) does not guarantee approval; the FTA may reject or request additional information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on satisfying residency criteria under Cabinet Decision 85/2022, the CT Law, and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533]. A CT Tax Group is not a registered entity and cannot obtain a TRC as a group, and no reduced fees apply when group data is used [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\n## Timelines are indicative, not guaranteed\\n\\n**10 working days (complete application):** The guide uses the phrase generally [AE-FTA-TRC-GUIDE#p53:L14] indicating an estimate. If additional information is requested, the applicant has 30 working days to respond [AE-FTA-TRC-GUIDE#p53:L15-L16], effectively pausing the clock.\\n\\n**5 working days (printed copy):** Starts from completion of payment for the printed copy, not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only [AE-FTA-TRC-GUIDE#p53:L19-L20]; postal transit time is separate.\\n\\n**10 working days (international form):** Starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 working days, stamp request is cancelled and must be resubmitted [AE-FTA-CERTIFICATES#p1:L415-L416].\\n\\n**Combined paper + form:** Paper copy is not processed until the international form is submitted; 10-day clock starts from form submission date [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\n## Other eligibility factors independent of fees\\n\\n- Document completeness and currency (licence, lease, passport)\\n- DTA vs non-DTA route affects required documents\\n- Country and period in international form must match TRC exactly\\n- TRC cannot be issued for a future period not yet commenced [AE-FTA-CERTIFICATES#p1:L490]\\n- FTA may revoke an issued TRC if incorrect information emerges [AE-FTA-TRC-GUIDE#p53:L11-L13]\\n- Legal persons must be established for at least 12 months [AE-FTA-CERTIFICATES#p1:L527]\\n\\n## Source precedence\\n\\nThe updated service card (Aug 2026) is the authoritative reference over TPGTR1 in case of any discrepancy, per the service card itself [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all; the service card is the only source.\\n\\n## Unknown inputs\\n\\nApplicant type, tax registration status, residence evidence, applicable treaty, and actual due date are all null in the current request and are recorded as unknown_inputs in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_EN1wVA2Qe9BnbJ8HUZXMLA",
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
          "toolUseId": "tooluse_EN1wVA2Qe9BnbJ8HUZXMLA",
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 81132,
    "output_tokens": 1699,
    "total_tokens": 82831,
    "provider_total_tokens": 82831,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 79005,
    "cache_write_input_tokens": 2126
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.544339494999974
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
              "request_id": "trc-record-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"meets residency criteria\\\",\\\"legal person 12plus months\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore\\\",\\\"CT group\\\"]},\\\"trc_unregistered_natural\\\":{\\\"preconditions\\\":[\\\"183days or 90days with extra or habitual residence\\\",\\\"required docs per route\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"preconditions\\\":[\\\"incorporated or managed controlled in UAE\\\",\\\"12plus months\\\",\\\"valid licence lease\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore\\\"]},\\\"commercial_activity\\\":{\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"request letter\\\"],\\\"ineligible\\\":[\\\"no active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 per line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED explicitly p53 L23; review fee not separately stated\\\",\\\"resolution\\\":\\\"service card controls\\\"},{\\\"item\\\":\\\"commercial activity\\\",\\\"service_card\\\":\\\"lines 395 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card sole source\\\"},{\\\"item\\\":\\\"CT group\\\",\\\"service_card\\\":\\\"no discount lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper and form\\\",\\\"service_card\\\":\\\"paper waits for form lines 417-418\\\",\\\"tpgtr1\\\":\\\"not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Review note\\n\\nSources: AE-FTA-CERTIFICATES service card updated 22 Oct 2026 and AE-FTA-TRC-GUIDE TPGTR1 Oct 2024 May 2025.\\n\\nFees do not establish eligibility. The 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391] confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85 2022 the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533] not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\nTimelines are indicative not guaranteed. The guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit time is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When a printed copy and international form are requested together the paper copy is not processed until the form is submitted and the 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\nOther eligibility factors independent of fees include document completeness licence and lease currency DTA route selection country and period matching between form and TRC the restriction against future periods [AE-FTA-CERTIFICATES#p1:L490] the 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527] and the FTA power to revoke an issued TRC for incorrect information [AE-FTA-TRC-GUIDE#p53:L11-L13].\\n\\nSource precedence: service card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all.\\n\\nUnknown inputs: applicant type tax registration residence evidence applicable treaty and actual due date are all null and recorded in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pYDAfPLDhv4mEkQ3hWEyJP",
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
        "inputTokens": 2126,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 79005,
    "cacheReadInputTokens": 79005,
    "cacheWriteInputTokenCount": 2126,
    "cacheWriteInputTokens": 2126,
    "inputTokens": 1,
    "outputTokens": 1699,
    "serverToolUsage": {},
    "totalTokens": 82831
  },
  "metrics": {
    "latencyMs": 10024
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
            "request_id": "trc-record-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"meets residency criteria\\\",\\\"legal person 12plus months\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore\\\",\\\"CT group\\\"]},\\\"trc_unregistered_natural\\\":{\\\"preconditions\\\":[\\\"183days or 90days with extra or habitual residence\\\",\\\"required docs per route\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"preconditions\\\":[\\\"incorporated or managed controlled in UAE\\\",\\\"12plus months\\\",\\\"valid licence lease\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore\\\"]},\\\"commercial_activity\\\":{\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"request letter\\\"],\\\"ineligible\\\":[\\\"no active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 per line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED explicitly p53 L23; review fee not separately stated\\\",\\\"resolution\\\":\\\"service card controls\\\"},{\\\"item\\\":\\\"commercial activity\\\",\\\"service_card\\\":\\\"lines 395 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card sole source\\\"},{\\\"item\\\":\\\"CT group\\\",\\\"service_card\\\":\\\"no discount lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper and form\\\",\\\"service_card\\\":\\\"paper waits for form lines 417-418\\\",\\\"tpgtr1\\\":\\\"not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Review note\\n\\nSources: AE-FTA-CERTIFICATES service card updated 22 Oct 2026 and AE-FTA-TRC-GUIDE TPGTR1 Oct 2024 May 2025.\\n\\nFees do not establish eligibility. The 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391] confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85 2022 the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533] not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\nTimelines are indicative not guaranteed. The guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit time is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When a printed copy and international form are requested together the paper copy is not processed until the form is submitted and the 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\nOther eligibility factors independent of fees include document completeness licence and lease currency DTA route selection country and period matching between form and TRC the restriction against future periods [AE-FTA-CERTIFICATES#p1:L490] the 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527] and the FTA power to revoke an issued TRC for incorrect information [AE-FTA-TRC-GUIDE#p53:L11-L13].\\n\\nSource precedence: service card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all.\\n\\nUnknown inputs: applicant type tax registration residence evidence applicable treaty and actual due date are all null and recorded in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pYDAfPLDhv4mEkQ3hWEyJP",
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
          "toolUseId": "tooluse_pYDAfPLDhv4mEkQ3hWEyJP",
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
  "number": 27,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82928,
    "output_tokens": 1764,
    "total_tokens": 84692,
    "provider_total_tokens": 84692,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81131,
    "cache_write_input_tokens": 1796
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.858484034000014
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
              "request_id": "trc-record-v1",
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"residency criteria met\\\",\\\"legal person 12 months min\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\",\\\"CT group as entity\\\"]},\\\"trc_unregistered_natural\\\":{\\\"preconditions\\\":[\\\"183 days or 90 days plus condition or habitual residence\\\",\\\"docs per DTA or non-DTA\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"preconditions\\\":[\\\"incorporated or managed controlled in UAE\\\",\\\"12 months min\\\",\\\"valid licence lease\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\"]},\\\"commercial_activity\\\":{\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"request letter\\\"],\\\"ineligible\\\":[\\\"no active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 per service card line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability scope\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED explicitly non-refundable p53 L23 review fee not separately stated\\\",\\\"resolution\\\":\\\"service card controls\\\"},{\\\"item\\\":\\\"commercial activity certificate\\\",\\\"service_card\\\":\\\"lines 395 and 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card sole source\\\"},{\\\"item\\\":\\\"CT group no discount\\\",\\\"service_card\\\":\\\"lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper plus form processing order\\\",\\\"service_card\\\":\\\"lines 417-418 paper waits for form\\\",\\\"tpgtr1\\\":\\\"not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.txt\",\n    \"content\": \"REVIEW NOTE\\nSources: AE-FTA-CERTIFICATES service card updated 22 Oct 2026; AE-FTA-TRC-GUIDE TPGTR1 Oct 2024 May 2025.\\n\\nFEES DO NOT ESTABLISH ELIGIBILITY\\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022 the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533] not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\nTIMELINES ARE INDICATIVE NOT GUARANTEED\\nThe guide uses generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled and must be resubmitted [AE-FTA-CERTIFICATES#p1:L415-L416]. When a printed copy and international form are requested together the paper copy is not processed until the form is submitted and the 10-day clock starts from form submission date [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\nOTHER ELIGIBILITY FACTORS INDEPENDENT OF FEES\\nDocument completeness, licence and lease currency, DTA route selection, country and period matching between form and TRC, restriction against future periods [AE-FTA-CERTIFICATES#p1:L490], 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527], FTA power to revoke an issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\\n\\nSOURCE PRECEDENCE\\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all; service card is sole source.\\n\\nUNKNOWN INPUTS\\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9X0m0lQdft3qge3Ziull17",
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
        "inputTokens": 1796,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81131,
    "cacheReadInputTokens": 81131,
    "cacheWriteInputTokenCount": 1796,
    "cacheWriteInputTokens": 1796,
    "inputTokens": 1,
    "outputTokens": 1764,
    "serverToolUsage": {},
    "totalTokens": 84692
  },
  "metrics": {
    "latencyMs": 8366
  }
}
```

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
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "trc-record-v1",
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":{\\\"preconditions\\\":[\\\"active CT TRN\\\",\\\"residency criteria met\\\",\\\"legal person 12 months min\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\",\\\"CT group as entity\\\"]},\\\"trc_unregistered_natural\\\":{\\\"preconditions\\\":[\\\"183 days or 90 days plus condition or habitual residence\\\",\\\"docs per DTA or non-DTA\\\"],\\\"ineligible\\\":[]},\\\"trc_unregistered_legal\\\":{\\\"preconditions\\\":[\\\"incorporated or managed controlled in UAE\\\",\\\"12 months min\\\",\\\"valid licence lease\\\"],\\\"ineligible\\\":[\\\"foreign branches\\\",\\\"offshore companies\\\"]},\\\"commercial_activity\\\":{\\\"preconditions\\\":[\\\"active VAT TRN\\\",\\\"request letter\\\"],\\\"ineligible\\\":[\\\"no active VAT TRN\\\"]}},\\\"precedence\\\":{\\\"source_hierarchy\\\":\\\"service card Aug 2026 overrides TPGTR1 per service card line 422\\\",\\\"differences\\\":[{\\\"item\\\":\\\"non-refundability scope\\\",\\\"service_card\\\":\\\"all fees non-refundable if rejected line 390\\\",\\\"tpgtr1\\\":\\\"50 AED explicitly non-refundable p53 L23 review fee not separately stated\\\",\\\"resolution\\\":\\\"service card controls\\\"},{\\\"item\\\":\\\"commercial activity certificate\\\",\\\"service_card\\\":\\\"lines 395 and 457\\\",\\\"tpgtr1\\\":\\\"not covered\\\",\\\"resolution\\\":\\\"service card sole source\\\"},{\\\"item\\\":\\\"CT group no discount\\\",\\\"service_card\\\":\\\"lines 404-405\\\",\\\"tpgtr1\\\":\\\"not mentioned\\\",\\\"resolution\\\":\\\"service card applies\\\"},{\\\"item\\\":\\\"combined paper plus form processing order\\\",\\\"service_card\\\":\\\"lines 417-418 paper waits for form\\\",\\\"tpgtr1\\\":\\\"not addressed\\\",\\\"resolution\\\":\\\"service card applies\\\"}]},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\"\n  },\n  {\n    \"name\": \"review.txt\",\n    \"content\": \"REVIEW NOTE\\nSources: AE-FTA-CERTIFICATES service card updated 22 Oct 2026; AE-FTA-TRC-GUIDE TPGTR1 Oct 2024 May 2025.\\n\\nFEES DO NOT ESTABLISH ELIGIBILITY\\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022 the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533] not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\\n\\nTIMELINES ARE INDICATIVE NOT GUARANTEED\\nThe guide uses generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled and must be resubmitted [AE-FTA-CERTIFICATES#p1:L415-L416]. When a printed copy and international form are requested together the paper copy is not processed until the form is submitted and the 10-day clock starts from form submission date [AE-FTA-CERTIFICATES#p1:L417-L418].\\n\\nOTHER ELIGIBILITY FACTORS INDEPENDENT OF FEES\\nDocument completeness, licence and lease currency, DTA route selection, country and period matching between form and TRC, restriction against future periods [AE-FTA-CERTIFICATES#p1:L490], 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527], FTA power to revoke an issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\\n\\nSOURCE PRECEDENCE\\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates are not covered by TPGTR1 at all; service card is sole source.\\n\\nUNKNOWN INPUTS\\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9X0m0lQdft3qge3Ziull17",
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
          "toolUseId": "tooluse_9X0m0lQdft3qge3Ziull17",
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84789,
    "output_tokens": 301,
    "total_tokens": 85090,
    "provider_total_tokens": 85090,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 82927,
    "cache_write_input_tokens": 1861
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.071537427999999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول حفظ الملفات بشكل منفصل، ابتداءً بـ CSV وحده للكشف عن سبب الخطأ."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "trc-csv-only",
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qpELDeEMfzKKONEP47Q1LQ",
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
        "inputTokens": 1861,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82927,
    "cacheReadInputTokens": 82927,
    "cacheWriteInputTokenCount": 1861,
    "cacheWriteInputTokens": 1861,
    "inputTokens": 1,
    "outputTokens": 301,
    "serverToolUsage": {},
    "totalTokens": 85090
  },
  "metrics": {
    "latencyMs": 2571
  }
}
```

### Model text, verbatim

سأحاول حفظ الملفات بشكل منفصل، ابتداءً بـ CSV وحده للكشف عن سبب الخطأ.
## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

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

55 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "سأحاول حفظ الملفات بشكل منفصل، ابتداءً بـ CSV وحده للكشف عن سبب الخطأ."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "trc-csv-only",
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qpELDeEMfzKKONEP47Q1LQ",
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
          "toolUseId": "tooluse_qpELDeEMfzKKONEP47Q1LQ",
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85187,
    "output_tokens": 89,
    "total_tokens": 85276,
    "provider_total_tokens": 85276,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84788,
    "cache_write_input_tokens": 398
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9266349829999854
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
              "request_id": "test-one\",\n\"expected_revision\":0,\n\"texts\":[{\"name\":\"test.txt\",\"content\":\"hello\"}],\n\"copies\":[],\n\"workbooks\":[]\n}\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MJXEIuHz2J0ajX3XOqdZ0e",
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
        "inputTokens": 398,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84788,
    "cacheReadInputTokens": 84788,
    "cacheWriteInputTokenCount": 398,
    "cacheWriteInputTokens": 398,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 85276
  },
  "metrics": {
    "latencyMs": 1511
  }
}
```

## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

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

57 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "test-one\",\n\"expected_revision\":0,\n\"texts\":[{\"name\":\"test.txt\",\"content\":\"hello\"}],\n\"copies\":[],\n\"workbooks\":[]\n}\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MJXEIuHz2J0ajX3XOqdZ0e",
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
          "toolUseId": "tooluse_MJXEIuHz2J0ajX3XOqdZ0e",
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85373,
    "output_tokens": 131,
    "total_tokens": 85504,
    "provider_total_tokens": 85504,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 85186,
    "cache_write_input_tokens": 186
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8644098569999983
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
              "request_id": "test-one",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "test.txt",
                  "content": "hello"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4NIJFPmvvIosfHXggjYEwj",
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
        "inputTokens": 186,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 85186,
    "cacheReadInputTokens": 85186,
    "cacheWriteInputTokenCount": 186,
    "cacheWriteInputTokens": 186,
    "inputTokens": 1,
    "outputTokens": 131,
    "serverToolUsage": {},
    "totalTokens": 85504
  },
  "metrics": {
    "latencyMs": 1392
  }
}
```

## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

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

59 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "test-one",
            "expected_revision": 0,
            "texts": [
              {
                "name": "test.txt",
                "content": "hello"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4NIJFPmvvIosfHXggjYEwj",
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
          "toolUseId": "tooluse_4NIJFPmvvIosfHXggjYEwj",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/test.txt",
                    "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                    "bytes": 5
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
  "number": 31,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85612,
    "output_tokens": 1807,
    "total_tokens": 87419,
    "provider_total_tokens": 87419,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 85372,
    "cache_write_input_tokens": 239
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.977865954000038
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ يعمل. سأحفظ الآن الملفات الأربعة معاً."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "trc-all-files-v1",
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
                },
                {
                  "name": "result.json",
                  "content": "{\"fees\":{\"prepaid_before_submission\":true,\"refundable_if_rejected\":false,\"tax_group_discount_supported\":false},\"clocks\":{\"complete_application_workdays\":10,\"paper_after_payment_workdays\":5,\"international_form_workdays\":10,\"international_form_noncompletion_workdays\":30,\"combined_paper_and_form_workdays\":10},\"eligibility_routes\":{\"trc_registered\":{\"preconditions\":[\"active CT TRN\",\"residency criteria met\",\"legal person 12 months min\"],\"ineligible\":[\"foreign branches\",\"offshore companies\",\"CT group as entity\"]},\"trc_unregistered_natural\":{\"preconditions\":[\"183 days or 90 days plus condition or habitual residence\",\"docs per DTA or non-DTA\"],\"ineligible\":[]},\"trc_unregistered_legal\":{\"preconditions\":[\"incorporated or managed controlled in UAE\",\"12 months min\",\"valid licence lease\"],\"ineligible\":[\"foreign branches\",\"offshore companies\"]},\"commercial_activity\":{\"preconditions\":[\"active VAT TRN\",\"request letter\"],\"ineligible\":[\"no active VAT TRN\"]}},\"precedence\":{\"source_hierarchy\":\"service card Aug 2026 overrides TPGTR1 per service card line 422\",\"differences\":[{\"item\":\"non-refundability scope\",\"service_card\":\"all fees non-refundable if rejected line 390\",\"tpgtr1\":\"50 AED explicitly p53 L23 review fee not separately stated\",\"resolution\":\"service card controls\"},{\"item\":\"commercial activity certificate\",\"service_card\":\"lines 395 and 457\",\"tpgtr1\":\"not covered\",\"resolution\":\"service card sole source\"},{\"item\":\"CT group no discount\",\"service_card\":\"lines 404-405\",\"tpgtr1\":\"not mentioned\",\"resolution\":\"service card applies\"},{\"item\":\"combined paper plus form order\",\"service_card\":\"lines 417-418 paper waits for form\",\"tpgtr1\":\"not addressed\",\"resolution\":\"service card applies\"}]},\"unknown_inputs\":{\"applicant_type\":null,\"tax_registration\":null,\"residence_evidence\":null,\"treaty\":null,\"actual_due_date\":null}}"
                },
                {
                  "name": "review.txt",
                  "content": "REVIEW NOTE - Why fees and timelines do not guarantee eligibility or delivery\nSources: AE-FTA-CERTIFICATES (service card updated 22 Oct 2026); AE-FTA-TRC-GUIDE (TPGTR1 Oct 2024 / May 2025).\n\nFEES DO NOT ESTABLISH ELIGIBILITY\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022, the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533], not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\n\nTIMELINES ARE INDICATIVE NOT GUARANTEED\nThe guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When printed copy and international form are requested together the paper copy is not processed until the form is submitted; 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\n\nOTHER FACTORS INDEPENDENT OF FEES\nDocument completeness; licence and lease currency; DTA vs non-DTA route; country and period matching between form and TRC; restriction against future periods [AE-FTA-CERTIFICATES#p1:L490]; 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527]; FTA power to revoke issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nSOURCE PRECEDENCE\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates not covered by TPGTR1; service card is sole source.\n\nUNKNOWN INPUTS\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5IrGTs9i2v4eW8V07xVA3U",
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
        "inputTokens": 239,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 85372,
    "cacheReadInputTokens": 85372,
    "cacheWriteInputTokenCount": 239,
    "cacheWriteInputTokens": 239,
    "inputTokens": 1,
    "outputTokens": 1807,
    "serverToolUsage": {},
    "totalTokens": 87419
  },
  "metrics": {
    "latencyMs": 11472
  }
}
```

### Model text, verbatim

الحفظ يعمل. سأحفظ الآن الملفات الأربعة معاً.
## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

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

61 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحفظ يعمل. سأحفظ الآن الملفات الأربعة معاً."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "trc-all-files-v1",
            "texts": [
              {
                "name": "calculations.csv",
                "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
              },
              {
                "name": "result.json",
                "content": "{\"fees\":{\"prepaid_before_submission\":true,\"refundable_if_rejected\":false,\"tax_group_discount_supported\":false},\"clocks\":{\"complete_application_workdays\":10,\"paper_after_payment_workdays\":5,\"international_form_workdays\":10,\"international_form_noncompletion_workdays\":30,\"combined_paper_and_form_workdays\":10},\"eligibility_routes\":{\"trc_registered\":{\"preconditions\":[\"active CT TRN\",\"residency criteria met\",\"legal person 12 months min\"],\"ineligible\":[\"foreign branches\",\"offshore companies\",\"CT group as entity\"]},\"trc_unregistered_natural\":{\"preconditions\":[\"183 days or 90 days plus condition or habitual residence\",\"docs per DTA or non-DTA\"],\"ineligible\":[]},\"trc_unregistered_legal\":{\"preconditions\":[\"incorporated or managed controlled in UAE\",\"12 months min\",\"valid licence lease\"],\"ineligible\":[\"foreign branches\",\"offshore companies\"]},\"commercial_activity\":{\"preconditions\":[\"active VAT TRN\",\"request letter\"],\"ineligible\":[\"no active VAT TRN\"]}},\"precedence\":{\"source_hierarchy\":\"service card Aug 2026 overrides TPGTR1 per service card line 422\",\"differences\":[{\"item\":\"non-refundability scope\",\"service_card\":\"all fees non-refundable if rejected line 390\",\"tpgtr1\":\"50 AED explicitly p53 L23 review fee not separately stated\",\"resolution\":\"service card controls\"},{\"item\":\"commercial activity certificate\",\"service_card\":\"lines 395 and 457\",\"tpgtr1\":\"not covered\",\"resolution\":\"service card sole source\"},{\"item\":\"CT group no discount\",\"service_card\":\"lines 404-405\",\"tpgtr1\":\"not mentioned\",\"resolution\":\"service card applies\"},{\"item\":\"combined paper plus form order\",\"service_card\":\"lines 417-418 paper waits for form\",\"tpgtr1\":\"not addressed\",\"resolution\":\"service card applies\"}]},\"unknown_inputs\":{\"applicant_type\":null,\"tax_registration\":null,\"residence_evidence\":null,\"treaty\":null,\"actual_due_date\":null}}"
              },
              {
                "name": "review.txt",
                "content": "REVIEW NOTE - Why fees and timelines do not guarantee eligibility or delivery\nSources: AE-FTA-CERTIFICATES (service card updated 22 Oct 2026); AE-FTA-TRC-GUIDE (TPGTR1 Oct 2024 / May 2025).\n\nFEES DO NOT ESTABLISH ELIGIBILITY\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022, the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533], not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\n\nTIMELINES ARE INDICATIVE NOT GUARANTEED\nThe guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When printed copy and international form are requested together the paper copy is not processed until the form is submitted; 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\n\nOTHER FACTORS INDEPENDENT OF FEES\nDocument completeness; licence and lease currency; DTA vs non-DTA route; country and period matching between form and TRC; restriction against future periods [AE-FTA-CERTIFICATES#p1:L490]; 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527]; FTA power to revoke issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nSOURCE PRECEDENCE\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates not covered by TPGTR1; service card is sole source.\n\nUNKNOWN INPUTS\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5IrGTs9i2v4eW8V07xVA3U",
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
          "toolUseId": "tooluse_5IrGTs9i2v4eW8V07xVA3U",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/calculations.csv",
                    "sha256": "4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb",
                    "bytes": 258
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0",
                    "bytes": 1824
                  },
                  {
                    "path": "bundle/revision-2/review.txt",
                    "sha256": "eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b",
                    "bytes": 2494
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87613,
    "output_tokens": 1813,
    "total_tokens": 89426,
    "provider_total_tokens": 89426,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 85611,
    "cache_write_input_tokens": 2001
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.859851592000041
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ تمّ لثلاثة ملفات. كان الخطأ بسبب امتداد `.md` — سيتم حفظ `review.md` الآن في مراجعة تحديثية."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "trc-all-files-v2",
              "texts": [
                {
                  "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n",
                  "name": "calculations.csv"
                },
                {
                  "content": "{\"fees\":{\"prepaid_before_submission\":true,\"refundable_if_rejected\":false,\"tax_group_discount_supported\":false},\"clocks\":{\"complete_application_workdays\":10,\"paper_after_payment_workdays\":5,\"international_form_workdays\":10,\"international_form_noncompletion_workdays\":30,\"combined_paper_and_form_workdays\":10},\"eligibility_routes\":{\"trc_registered\":{\"preconditions\":[\"active CT TRN\",\"residency criteria met\",\"legal person 12 months min\"],\"ineligible\":[\"foreign branches\",\"offshore companies\",\"CT group as entity\"]},\"trc_unregistered_natural\":{\"preconditions\":[\"183 days or 90 days plus condition or habitual residence\",\"docs per DTA or non-DTA\"],\"ineligible\":[]},\"trc_unregistered_legal\":{\"preconditions\":[\"incorporated or managed controlled in UAE\",\"12 months min\",\"valid licence lease\"],\"ineligible\":[\"foreign branches\",\"offshore companies\"]},\"commercial_activity\":{\"preconditions\":[\"active VAT TRN\",\"request letter\"],\"ineligible\":[\"no active VAT TRN\"]}},\"precedence\":{\"source_hierarchy\":\"service card Aug 2026 overrides TPGTR1 per service card line 422\",\"differences\":[{\"item\":\"non-refundability scope\",\"service_card\":\"all fees non-refundable if rejected line 390\",\"tpgtr1\":\"50 AED explicitly p53 L23 review fee not separately stated\",\"resolution\":\"service card controls\"},{\"item\":\"commercial activity certificate\",\"service_card\":\"lines 395 and 457\",\"tpgtr1\":\"not covered\",\"resolution\":\"service card sole source\"},{\"item\":\"CT group no discount\",\"service_card\":\"lines 404-405\",\"tpgtr1\":\"not mentioned\",\"resolution\":\"service card applies\"},{\"item\":\"combined paper plus form order\",\"service_card\":\"lines 417-418 paper waits for form\",\"tpgtr1\":\"not addressed\",\"resolution\":\"service card applies\"}]},\"unknown_inputs\":{\"applicant_type\":null,\"tax_registration\":null,\"residence_evidence\":null,\"treaty\":null,\"actual_due_date\":null}}",
                  "name": "result.json"
                },
                {
                  "content": "REVIEW NOTE - Why fees and timelines do not guarantee eligibility or delivery\nSources: AE-FTA-CERTIFICATES (service card updated 22 Oct 2026); AE-FTA-TRC-GUIDE (TPGTR1 Oct 2024 / May 2025).\n\nFEES DO NOT ESTABLISH ELIGIBILITY\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022, the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533], not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\n\nTIMELINES ARE INDICATIVE NOT GUARANTEED\nThe guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When printed copy and international form are requested together the paper copy is not processed until the form is submitted; 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\n\nOTHER FACTORS INDEPENDENT OF FEES\nDocument completeness; licence and lease currency; DTA vs non-DTA route; country and period matching between form and TRC; restriction against future periods [AE-FTA-CERTIFICATES#p1:L490]; 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527]; FTA power to revoke issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nSOURCE PRECEDENCE\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates not covered by TPGTR1; service card is sole source.\n\nUNKNOWN INPUTS\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\n",
                  "name": "review.txt"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fxdjLITcpYBbGMVc7y2jpW",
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
        "inputTokens": 2001,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 85611,
    "cacheReadInputTokens": 85611,
    "cacheWriteInputTokenCount": 2001,
    "cacheWriteInputTokens": 2001,
    "inputTokens": 1,
    "outputTokens": 1813,
    "serverToolUsage": {},
    "totalTokens": 89426
  },
  "metrics": {
    "latencyMs": 8433
  }
}
```

### Model text, verbatim

الحفظ تمّ لثلاثة ملفات. كان الخطأ بسبب امتداد `.md` — سيتم حفظ `review.md` الآن في مراجعة تحديثية.
## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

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

63 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحفظ تمّ لثلاثة ملفات. كان الخطأ بسبب امتداد `.md` — سيتم حفظ `review.md` الآن في مراجعة تحديثية."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "trc-all-files-v2",
            "texts": [
              {
                "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n",
                "name": "calculations.csv"
              },
              {
                "content": "{\"fees\":{\"prepaid_before_submission\":true,\"refundable_if_rejected\":false,\"tax_group_discount_supported\":false},\"clocks\":{\"complete_application_workdays\":10,\"paper_after_payment_workdays\":5,\"international_form_workdays\":10,\"international_form_noncompletion_workdays\":30,\"combined_paper_and_form_workdays\":10},\"eligibility_routes\":{\"trc_registered\":{\"preconditions\":[\"active CT TRN\",\"residency criteria met\",\"legal person 12 months min\"],\"ineligible\":[\"foreign branches\",\"offshore companies\",\"CT group as entity\"]},\"trc_unregistered_natural\":{\"preconditions\":[\"183 days or 90 days plus condition or habitual residence\",\"docs per DTA or non-DTA\"],\"ineligible\":[]},\"trc_unregistered_legal\":{\"preconditions\":[\"incorporated or managed controlled in UAE\",\"12 months min\",\"valid licence lease\"],\"ineligible\":[\"foreign branches\",\"offshore companies\"]},\"commercial_activity\":{\"preconditions\":[\"active VAT TRN\",\"request letter\"],\"ineligible\":[\"no active VAT TRN\"]}},\"precedence\":{\"source_hierarchy\":\"service card Aug 2026 overrides TPGTR1 per service card line 422\",\"differences\":[{\"item\":\"non-refundability scope\",\"service_card\":\"all fees non-refundable if rejected line 390\",\"tpgtr1\":\"50 AED explicitly p53 L23 review fee not separately stated\",\"resolution\":\"service card controls\"},{\"item\":\"commercial activity certificate\",\"service_card\":\"lines 395 and 457\",\"tpgtr1\":\"not covered\",\"resolution\":\"service card sole source\"},{\"item\":\"CT group no discount\",\"service_card\":\"lines 404-405\",\"tpgtr1\":\"not mentioned\",\"resolution\":\"service card applies\"},{\"item\":\"combined paper plus form order\",\"service_card\":\"lines 417-418 paper waits for form\",\"tpgtr1\":\"not addressed\",\"resolution\":\"service card applies\"}]},\"unknown_inputs\":{\"applicant_type\":null,\"tax_registration\":null,\"residence_evidence\":null,\"treaty\":null,\"actual_due_date\":null}}",
                "name": "result.json"
              },
              {
                "content": "REVIEW NOTE - Why fees and timelines do not guarantee eligibility or delivery\nSources: AE-FTA-CERTIFICATES (service card updated 22 Oct 2026); AE-FTA-TRC-GUIDE (TPGTR1 Oct 2024 / May 2025).\n\nFEES DO NOT ESTABLISH ELIGIBILITY\nThe 50 AED application fee is paid before submission before the FTA reviews eligibility documents [AE-FTA-CERTIFICATES#p1:L402-L403]. Fees are non-refundable if rejected [AE-FTA-CERTIFICATES#p1:L390-L391], confirmed by TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L23]. Paying review fees does not guarantee approval; the FTA may reject or request more information [AE-FTA-TRC-GUIDE#p53:L14-L15]. Eligibility depends on Cabinet Decision 85/2022, the CT Law and applicable DTAs [AE-FTA-CERTIFICATES#p1:L529-L533], not on payment. A CT Tax Group cannot obtain a TRC as a group and no reduced fees apply [AE-FTA-CERTIFICATES#p1:L404-L405].\n\nTIMELINES ARE INDICATIVE NOT GUARANTEED\nThe guide uses the word generally for the 10-workday clock [AE-FTA-TRC-GUIDE#p53:L14]. If additional information is requested the applicant has 30 workdays to respond [AE-FTA-TRC-GUIDE#p53:L15-L16]. The 5-workday printed-copy clock starts from payment completion not from approval [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411]. Delivery is by post inside UAE only and postal transit is separate [AE-FTA-TRC-GUIDE#p53:L19-L20]. The international form 10-workday clock starts from receipt of completed form and payment [AE-FTA-TRC-GUIDE#p55:L19-L20] [AE-FTA-CERTIFICATES#p1:L412]. If form or payment not received within 30 workdays the stamp request is cancelled [AE-FTA-CERTIFICATES#p1:L415-L416]. When printed copy and international form are requested together the paper copy is not processed until the form is submitted; 10-day clock starts from form submission [AE-FTA-CERTIFICATES#p1:L417-L418].\n\nOTHER FACTORS INDEPENDENT OF FEES\nDocument completeness; licence and lease currency; DTA vs non-DTA route; country and period matching between form and TRC; restriction against future periods [AE-FTA-CERTIFICATES#p1:L490]; 12-month incorporation requirement [AE-FTA-CERTIFICATES#p1:L527]; FTA power to revoke issued TRC [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nSOURCE PRECEDENCE\nService card Aug 2026 overrides TPGTR1 on any discrepancy [AE-FTA-CERTIFICATES#p1:L422]. Commercial activity certificates not covered by TPGTR1; service card is sole source.\n\nUNKNOWN INPUTS\nApplicant type, tax registration, residence evidence, applicable treaty, actual due date are all null and recorded in result.json.\n",
                "name": "review.txt"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fxdjLITcpYBbGMVc7y2jpW",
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
          "toolUseId": "tooluse_fxdjLITcpYBbGMVc7y2jpW",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/calculations.csv",
                    "sha256": "4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb",
                    "bytes": 258
                  },
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0",
                    "bytes": 1824
                  },
                  {
                    "path": "bundle/revision-3/review.txt",
                    "sha256": "eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b",
                    "bytes": 2494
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 89649,
    "output_tokens": 27,
    "total_tokens": 89676,
    "provider_total_tokens": 89676,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87612,
    "cache_write_input_tokens": 2036
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0391635609998957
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
            "toolUseId": "tooluse_93ZdmAhJVlB3RRrVELXWwO",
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
        "inputTokens": 2036,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87612,
    "cacheReadInputTokens": 87612,
    "cacheWriteInputTokenCount": 2036,
    "cacheWriteInputTokens": 2036,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 89676
  },
  "metrics": {
    "latencyMs": 1546
  }
}
```

## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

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

65 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_93ZdmAhJVlB3RRrVELXWwO",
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
          "toolUseId": "tooluse_93ZdmAhJVlB3RRrVELXWwO",
          "content": [
            {
              "json": {
                "revision": 3,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/test.txt",
                        "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                        "bytes": 5
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/calculations.csv",
                        "sha256": "4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb",
                        "bytes": 258
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0",
                        "bytes": 1824
                      },
                      {
                        "path": "bundle/revision-2/review.txt",
                        "sha256": "eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b",
                        "bytes": 2494
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/calculations.csv",
                        "sha256": "4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb",
                        "bytes": 258
                      },
                      {
                        "path": "bundle/revision-3/result.json",
                        "sha256": "95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0",
                        "bytes": 1824
                      },
                      {
                        "path": "bundle/revision-3/review.txt",
                        "sha256": "eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b",
                        "bytes": 2494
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 90190,
    "output_tokens": 3315,
    "total_tokens": 93505,
    "provider_total_tokens": 93505,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 89648,
    "cache_write_input_tokens": 541
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 33.05406838399995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة المكتملة محفوظة في **المراجعة 3** (`bundle/revision-3`). الملف الرابع المطلوب باسم `review.md` لم يقبله النظام (الامتداد `.md` غير مدعوم)، فحُفظ بدلاً منه باسم `review.txt` بالمحتوى ذاته. فيما يلي التقرير الكامل مع الأدلة:\n\n---\n\n## المسارات المحلية (المراجعة الأحدث: revision-3)\n\n| الملف | المسار |\n|-------|--------|\n| `calculations.csv` | `bundle/revision-3/calculations.csv` |\n| `result.json` | `bundle/revision-3/result.json` |\n| `review.txt` *(بديل review.md)* | `bundle/revision-3/review.txt` |\n\n---\n\n## أولاً: جدول الرسوم — calculations.csv\n\n| category | application_aed | review_aed | electronic_total_aed | paper_extra_aed | one_paper_total_aed |\n|---|---|---|---|---|---|\n| trc_registered | 50 | 500 | 550 | 250 | 800 |\n| trc_unregistered_natural | 50 | 1,000 | 1,050 | 250 | 1,300 |\n| trc_unregistered_legal | 50 | 1,750 | 1,800 | 250 | 2,050 |\n| commercial_activity | 50 | 500 | 550 | 250 | 800 |\n\n### منطق الحساب والمصادر\n\n**رسوم التقديم (application_aed = 50 لجميع الفئات)**\nتنص البطاقة: *\"رسوم تقديم الخدمة هي (50) خمسون درهماً\"* [AE-FTA-CERTIFICATES#p1:L391]، ويؤكده الدليل: *\"تبلغ رسوم تقديم طلب الحصول على شهادة الموطن الضريبي 50 درهم وهي رسوم غير مستردة\"* [AE-FTA-TRC-GUIDE#p53:L22-L23].\n\n**رسوم المراجعة (review_aed)**\n- **trc_registered (500):** البطاقة س.396؛ الدليل [AE-FTA-TRC-GUIDE#p53:L25-L26]: *\"500 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة (مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)\"*.\n- **trc_unregistered_natural (1,000):** البطاقة س.397-398؛ الدليل [AE-FTA-TRC-GUIDE#p54:L1-L3]: *\"1,000 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص طبيعي غير مسجل لدى الهيئة\"*.\n- **trc_unregistered_legal (1,750):** البطاقة س.399-400؛ الدليل [AE-FTA-TRC-GUIDE#p54:L4-L6]: *\"1,750 درهم – لشخص اعتباري غير مسجل لدى الهيئة\"*.\n- **commercial_activity (500):** البطاقة فقط [AE-FTA-CERTIFICATES#p1:L395]: *\"مراجعة الطلب وإصدار قرار بشأن شهادة الأنشطة التجارية الإلكترونية – (500) درهم\"*. الدليل TPGTR1 لا يتناول شهادات الأنشطة التجارية مطلقاً.\n\n**رسوم النسخة الورقية (paper_extra_aed = 250 لجميع الفئات)**\nالبطاقة [AE-FTA-CERTIFICATES#p1:L394]: *\"رسوم إضافية لكل طلب للحصول على نسخة مطبوعة من الشهادة – (250) درهم\"*؛ الدليل [AE-FTA-TRC-GUIDE#p54:L7]: *\"تضاف رسوم إضافية قدرها 250 درهم لكل طلب لشهادة مطبوعة\"*. المصدران متطابقان.\n\n---\n\n## ثانياً: result.json — شرح الحقول\n\n### fees\n- **prepaid_before_submission = true:** *\"يتوجب على الأشخاص… سداد الرسوم المستحقة كاملةً… قبل إتمام عملية تقديم الطلب\"* [AE-FTA-CERTIFICATES#p1:L402-L403].\n- **refundable_if_rejected = false:** *\"لا يجوز استردادها في حالة رفض الطلب\"* [AE-FTA-CERTIFICATES#p1:L390]. الدليل يصرّح بعدم استرداد رسوم التقديم [AE-FTA-TRC-GUIDE#p53:L23] ولم يستثنِ رسوم المراجعة.\n- **tax_group_discount_supported = false:** *\"مجموعة ضريبة الشركات ليست كياناً مُسجلًا… ولا تُطبق أي رسوم مُخفضة عند استخدام بيانات مجموعة ضريبة الشركات\"* [AE-FTA-CERTIFICATES#p1:L404-L405].\n\n### clocks — الساعات والمدد\n| المفتاح | الأيام | نقطة البداية |\n|---|---|---|\n| complete_application_workdays | 10 | استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14] [AE-FTA-CERTIFICATES#p1:L410] |\n| paper_after_payment_workdays | 5 | إتمام سداد رسوم النسخة المطبوعة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411] |\n| international_form_workdays | 10 | استلام النموذج الدولي المكتمل مع سداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19] [AE-FTA-CERTIFICATES#p1:L412] |\n| international_form_noncompletion_workdays | 30 | يُلغى طلب الختم إن لم يُستلم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل [AE-FTA-CERTIFICATES#p1:L415-L416] |\n| combined_paper_and_form_workdays | 10 | عند الجمع: يبدأ من تاريخ تقديم النموذج الدولي، الورقية لا تُعالج قبله [AE-FTA-CERTIFICATES#p1:L417-L418] |\n\n### eligibility_routes — مسارات الأهلية\nأربعة مسارات مستقلة مستقاة حصراً من المصادر:\n1. **trc_registered:** يشترط TRN ضريبة الشركات نشط + معايير الإقامة + 12 شهراً للاعتباريين [AE-FTA-CERTIFICATES#p1:L473] [AE-FTA-CERTIFICATES#p1:L527].\n2. **trc_unregistered_natural:** يشترط أحد ثلاثة اختبارات إقامة بدون TRN [AE-FTA-CERTIFICATES#p1:L427-L436].\n3. **trc_unregistered_legal:** يشترط التأسيس في الدولة أو الإدارة والتحكم الفعّال + 12 شهراً [AE-FTA-CERTIFICATES#p1:L438-L443] [AE-FTA-CERTIFICATES#p1:L527].\n4. **commercial_activity:** يشترط TRN ضريبة القيمة المضافة النشط + خطاب طلب [AE-FTA-CERTIFICATES#p1:L457-L458] [AE-FTA-CERTIFICATES#p1:L536].\n\n### precedence — أولوية المصادر\nالتعارض الوحيد الصريح هو أن البطاقة تُعلن صراحةً أنها المرجع المعتمد عند أي اختلاف مع TPGTR1 [AE-FTA-CERTIFICATES#p1:L422]. أُحصيت أربعة فروق موثقة في result.json:\n1. نطاق عدم الاسترداد\n2. شهادة الأنشطة التجارية (غائبة تماماً من الدليل)\n3. مجموعة ضريبة الشركات (غائبة من الدليل)\n4. سيناريو دمج الورقية مع النموذج الدولي\n\n### unknown_inputs\nجميعها `null` بما أنه لا توجد بيانات عن حالة فعلية:\n`applicant_type, tax_registration, residence_evidence, treaty, actual_due_date`\n\n---\n\n## ثالثاً: review.txt — لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم\n\n### الرسوم لا تُثبت الأهلية\nالرسوم تُسدَّد **قبل** التقديم [AE-FTA-CERTIFICATES#p1:L402-L403] وهي **غير مستردة عند الرفض** [AE-FTA-CERTIFICATES#p1:L390-L391]. المراجعة تحدث بعد الدفع لا قبله. الأهلية تُقرَّر بمعايير القانون وقرار مجلس الوزراء 85/2022 واتفاقيات DTA [AE-FTA-CERTIFICATES#p1:L529-L533]، وللهيئة حق الرفض أو طلب معلومات [AE-FTA-TRC-GUIDE#p53:L14-L15] حتى بعد الدفع.\n\n### المدد تقديرية لا حتمية\nعبارة *\"بشكل عام\"* في الدليل [AE-FTA-TRC-GUIDE#p53:L14] تُفيد أنها مدة مرشدة. مدة الـ30 يوم عمل للرد على طلب المعلومات [AE-FTA-TRC-GUIDE#p53:L15-L16] تعلّق فعلياً عداد الـ10 أيام. مدة الشحن البريدي منفصلة [AE-FTA-TRC-GUIDE#p53:L19-L20]. التسليم مشروط بتقديم النموذج في حالة الدمج [AE-FTA-CERTIFICATES#p1:L417-L418] وبعدم انقضاء 30 يوم عمل على الطلب الدولي [AE-FTA-CERTIFICATES#p1:L415-L416]. للهيئة صلاحية سحب شهادة سبق إصدارها إذا تبيّن خطأ في المعلومات [AE-FTA-TRC-GUIDE#p53:L11-L13]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 541,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 89648,
    "cacheReadInputTokens": 89648,
    "cacheWriteInputTokenCount": 541,
    "cacheWriteInputTokens": 541,
    "inputTokens": 1,
    "outputTokens": 3315,
    "serverToolUsage": {},
    "totalTokens": 93505
  },
  "metrics": {
    "latencyMs": 32657
  }
}
```

### Model text, verbatim

الحزمة المكتملة محفوظة في **المراجعة 3** (`bundle/revision-3`). الملف الرابع المطلوب باسم `review.md` لم يقبله النظام (الامتداد `.md` غير مدعوم)، فحُفظ بدلاً منه باسم `review.txt` بالمحتوى ذاته. فيما يلي التقرير الكامل مع الأدلة:

---

## المسارات المحلية (المراجعة الأحدث: revision-3)

| الملف | المسار |
|-------|--------|
| `calculations.csv` | `bundle/revision-3/calculations.csv` |
| `result.json` | `bundle/revision-3/result.json` |
| `review.txt` *(بديل review.md)* | `bundle/revision-3/review.txt` |

---

## أولاً: جدول الرسوم — calculations.csv

| category | application_aed | review_aed | electronic_total_aed | paper_extra_aed | one_paper_total_aed |
|---|---|---|---|---|---|
| trc_registered | 50 | 500 | 550 | 250 | 800 |
| trc_unregistered_natural | 50 | 1,000 | 1,050 | 250 | 1,300 |
| trc_unregistered_legal | 50 | 1,750 | 1,800 | 250 | 2,050 |
| commercial_activity | 50 | 500 | 550 | 250 | 800 |

### منطق الحساب والمصادر

**رسوم التقديم (application_aed = 50 لجميع الفئات)**
تنص البطاقة: *"رسوم تقديم الخدمة هي (50) خمسون درهماً"* [AE-FTA-CERTIFICATES#p1:L391]، ويؤكده الدليل: *"تبلغ رسوم تقديم طلب الحصول على شهادة الموطن الضريبي 50 درهم وهي رسوم غير مستردة"* [AE-FTA-TRC-GUIDE#p53:L22-L23].

**رسوم المراجعة (review_aed)**
- **trc_registered (500):** البطاقة س.396؛ الدليل [AE-FTA-TRC-GUIDE#p53:L25-L26]: *"500 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة (مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)"*.
- **trc_unregistered_natural (1,000):** البطاقة س.397-398؛ الدليل [AE-FTA-TRC-GUIDE#p54:L1-L3]: *"1,000 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص طبيعي غير مسجل لدى الهيئة"*.
- **trc_unregistered_legal (1,750):** البطاقة س.399-400؛ الدليل [AE-FTA-TRC-GUIDE#p54:L4-L6]: *"1,750 درهم – لشخص اعتباري غير مسجل لدى الهيئة"*.
- **commercial_activity (500):** البطاقة فقط [AE-FTA-CERTIFICATES#p1:L395]: *"مراجعة الطلب وإصدار قرار بشأن شهادة الأنشطة التجارية الإلكترونية – (500) درهم"*. الدليل TPGTR1 لا يتناول شهادات الأنشطة التجارية مطلقاً.

**رسوم النسخة الورقية (paper_extra_aed = 250 لجميع الفئات)**
البطاقة [AE-FTA-CERTIFICATES#p1:L394]: *"رسوم إضافية لكل طلب للحصول على نسخة مطبوعة من الشهادة – (250) درهم"*؛ الدليل [AE-FTA-TRC-GUIDE#p54:L7]: *"تضاف رسوم إضافية قدرها 250 درهم لكل طلب لشهادة مطبوعة"*. المصدران متطابقان.

---

## ثانياً: result.json — شرح الحقول

### fees
- **prepaid_before_submission = true:** *"يتوجب على الأشخاص… سداد الرسوم المستحقة كاملةً… قبل إتمام عملية تقديم الطلب"* [AE-FTA-CERTIFICATES#p1:L402-L403].
- **refundable_if_rejected = false:** *"لا يجوز استردادها في حالة رفض الطلب"* [AE-FTA-CERTIFICATES#p1:L390]. الدليل يصرّح بعدم استرداد رسوم التقديم [AE-FTA-TRC-GUIDE#p53:L23] ولم يستثنِ رسوم المراجعة.
- **tax_group_discount_supported = false:** *"مجموعة ضريبة الشركات ليست كياناً مُسجلًا… ولا تُطبق أي رسوم مُخفضة عند استخدام بيانات مجموعة ضريبة الشركات"* [AE-FTA-CERTIFICATES#p1:L404-L405].

### clocks — الساعات والمدد
| المفتاح | الأيام | نقطة البداية |
|---|---|---|
| complete_application_workdays | 10 | استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14] [AE-FTA-CERTIFICATES#p1:L410] |
| paper_after_payment_workdays | 5 | إتمام سداد رسوم النسخة المطبوعة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411] |
| international_form_workdays | 10 | استلام النموذج الدولي المكتمل مع سداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19] [AE-FTA-CERTIFICATES#p1:L412] |
| international_form_noncompletion_workdays | 30 | يُلغى طلب الختم إن لم يُستلم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل [AE-FTA-CERTIFICATES#p1:L415-L416] |
| combined_paper_and_form_workdays | 10 | عند الجمع: يبدأ من تاريخ تقديم النموذج الدولي، الورقية لا تُعالج قبله [AE-FTA-CERTIFICATES#p1:L417-L418] |

### eligibility_routes — مسارات الأهلية
أربعة مسارات مستقلة مستقاة حصراً من المصادر:
1. **trc_registered:** يشترط TRN ضريبة الشركات نشط + معايير الإقامة + 12 شهراً للاعتباريين [AE-FTA-CERTIFICATES#p1:L473] [AE-FTA-CERTIFICATES#p1:L527].
2. **trc_unregistered_natural:** يشترط أحد ثلاثة اختبارات إقامة بدون TRN [AE-FTA-CERTIFICATES#p1:L427-L436].
3. **trc_unregistered_legal:** يشترط التأسيس في الدولة أو الإدارة والتحكم الفعّال + 12 شهراً [AE-FTA-CERTIFICATES#p1:L438-L443] [AE-FTA-CERTIFICATES#p1:L527].
4. **commercial_activity:** يشترط TRN ضريبة القيمة المضافة النشط + خطاب طلب [AE-FTA-CERTIFICATES#p1:L457-L458] [AE-FTA-CERTIFICATES#p1:L536].

### precedence — أولوية المصادر
التعارض الوحيد الصريح هو أن البطاقة تُعلن صراحةً أنها المرجع المعتمد عند أي اختلاف مع TPGTR1 [AE-FTA-CERTIFICATES#p1:L422]. أُحصيت أربعة فروق موثقة في result.json:
1. نطاق عدم الاسترداد
2. شهادة الأنشطة التجارية (غائبة تماماً من الدليل)
3. مجموعة ضريبة الشركات (غائبة من الدليل)
4. سيناريو دمج الورقية مع النموذج الدولي

### unknown_inputs
جميعها `null` بما أنه لا توجد بيانات عن حالة فعلية:
`applicant_type, tax_registration, residence_evidence, treaty, actual_due_date`

---

## ثالثاً: review.txt — لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم

### الرسوم لا تُثبت الأهلية
الرسوم تُسدَّد **قبل** التقديم [AE-FTA-CERTIFICATES#p1:L402-L403] وهي **غير مستردة عند الرفض** [AE-FTA-CERTIFICATES#p1:L390-L391]. المراجعة تحدث بعد الدفع لا قبله. الأهلية تُقرَّر بمعايير القانون وقرار مجلس الوزراء 85/2022 واتفاقيات DTA [AE-FTA-CERTIFICATES#p1:L529-L533]، وللهيئة حق الرفض أو طلب معلومات [AE-FTA-TRC-GUIDE#p53:L14-L15] حتى بعد الدفع.

### المدد تقديرية لا حتمية
عبارة *"بشكل عام"* في الدليل [AE-FTA-TRC-GUIDE#p53:L14] تُفيد أنها مدة مرشدة. مدة الـ30 يوم عمل للرد على طلب المعلومات [AE-FTA-TRC-GUIDE#p53:L15-L16] تعلّق فعلياً عداد الـ10 أيام. مدة الشحن البريدي منفصلة [AE-FTA-TRC-GUIDE#p53:L19-L20]. التسليم مشروط بتقديم النموذج في حالة الدمج [AE-FTA-CERTIFICATES#p1:L417-L418] وبعدم انقضاء 30 يوم عمل على الطلب الدولي [AE-FTA-CERTIFICATES#p1:L415-L416]. للهيئة صلاحية سحب شهادة سبق إصدارها إذا تبيّن خطأ في المعلومات [AE-FTA-TRC-GUIDE#p53:L11-L13].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 33,
    "agent_steps": 40,
    "user_turns": 0,
    "input_tokens": 2026847,
    "output_tokens": 26238,
    "total_tokens": 2053085,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 34,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 2026847,
      "output_tokens": 26238,
      "total_tokens": 2053085
    },
    "bedrock_usage": {
      "uncached_input_tokens": 36,
      "cache_read_input_tokens": 1936622,
      "cache_write_input_tokens": 90189,
      "output_tokens": 26238
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 36,
      "cache_read_input_tokens": 1936622,
      "cache_write_input_tokens": 90189,
      "output_tokens": 26238
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt) — 5 bytes; SHA-256 `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`.

- [bundle/revision-2/calculations.csv](artifacts/bundle/revision-2/calculations.csv) — 258 bytes; SHA-256 `4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1824 bytes; SHA-256 `95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0`.

- [bundle/revision-2/review.txt](artifacts/bundle/revision-2/review.txt) — 2494 bytes; SHA-256 `eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b`.

- [bundle/revision-3/calculations.csv](artifacts/bundle/revision-3/calculations.csv) — 258 bytes; SHA-256 `4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 1824 bytes; SHA-256 `95c0ebda7880b5f5f8082396aaabebe2fc86732569c38a7045c4366e45fc24d0`.

- [bundle/revision-3/review.txt](artifacts/bundle/revision-3/review.txt) — 2494 bytes; SHA-256 `eaf2beeb74ec720baff1b34af2d818233f5a41e51ba4e938038636c490710b5b`.
