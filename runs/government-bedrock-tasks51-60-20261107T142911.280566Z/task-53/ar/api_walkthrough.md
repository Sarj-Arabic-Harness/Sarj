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
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 714
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5349037570013024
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
            "toolUseId": "tooluse_12OvsRBGgdLA7rJVF8oSLs",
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
        "inputTokens": 714,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 714,
    "cacheWriteInputTokens": 714,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13450
  },
  "metrics": {
    "latencyMs": 875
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
          "toolUseId": "tooluse_12OvsRBGgdLA7rJVF8oSLs",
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
          "toolUseId": "tooluse_12OvsRBGgdLA7rJVF8oSLs",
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
  "elapsed_seconds": 2.0263394260000496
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
            "toolUseId": "tooluse_ihhkYXeUhkJtaCttBbZ6hj",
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
    "latencyMs": 1292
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
          "toolUseId": "tooluse_ihhkYXeUhkJtaCttBbZ6hj",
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
          "toolUseId": "tooluse_ihhkYXeUhkJtaCttBbZ6hj",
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
  "elapsed_seconds": 2.174092320999989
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
            "toolUseId": "tooluse_49yC9chfY2xnCE3FLld2Sf",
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
    "latencyMs": 1431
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
          "toolUseId": "tooluse_49yC9chfY2xnCE3FLld2Sf",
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
          "toolUseId": "tooluse_49yC9chfY2xnCE3FLld2Sf",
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
  "elapsed_seconds": 2.355768133998936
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
            "toolUseId": "tooluse_RQ6qB3Tkpv6oPzPKATtUul",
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
    "latencyMs": 1474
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
          "toolUseId": "tooluse_RQ6qB3Tkpv6oPzPKATtUul",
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
          "toolUseId": "tooluse_RQ6qB3Tkpv6oPzPKATtUul",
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
  "elapsed_seconds": 2.5046947419996286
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
            "toolUseId": "tooluse_sYeDylyDLdPvwGxYJqipRm",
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
    "latencyMs": 1651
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
          "toolUseId": "tooluse_sYeDylyDLdPvwGxYJqipRm",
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
          "toolUseId": "tooluse_sYeDylyDLdPvwGxYJqipRm",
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
  "elapsed_seconds": 2.431319622000956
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
            "toolUseId": "tooluse_GBkYv3dmquMjwni4gC6gNr",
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
    "latencyMs": 1530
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
          "toolUseId": "tooluse_GBkYv3dmquMjwni4gC6gNr",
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
          "toolUseId": "tooluse_GBkYv3dmquMjwni4gC6gNr",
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
    "output_tokens": 157,
    "total_tokens": 42458,
    "provider_total_tokens": 42458,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36294,
    "cache_write_input_tokens": 6006
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9996846090016334
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي بيانات بطاقة الخدمة كاملة. لنقرأ دليل TPGTR1 الآن:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 80,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_ah1Gxlq6z17N41CrTBD5oN",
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
    "outputTokens": 157,
    "serverToolUsage": {},
    "totalTokens": 42458
  },
  "metrics": {
    "latencyMs": 2252
  }
}
```

### Model text, verbatim

الآن لدي بيانات بطاقة الخدمة كاملة. لنقرأ دليل TPGTR1 الآن:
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
        "text": "الآن لدي بيانات بطاقة الخدمة كاملة. لنقرأ دليل TPGTR1 الآن:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 80,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_ah1Gxlq6z17N41CrTBD5oN",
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
          "toolUseId": "tooluse_ah1Gxlq6z17N41CrTBD5oN",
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
    "input_tokens": 43058,
    "output_tokens": 92,
    "total_tokens": 43150,
    "provider_total_tokens": 43150,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42300,
    "cache_write_input_tokens": 757
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.223310137998851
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
              "max_lines": 80,
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_nN4oa1VQHpaax30CDG4g7F",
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
        "inputTokens": 757,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42300,
    "cacheReadInputTokens": 42300,
    "cacheWriteInputTokenCount": 757,
    "cacheWriteInputTokens": 757,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 43150
  },
  "metrics": {
    "latencyMs": 1225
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
            "max_lines": 80,
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_nN4oa1VQHpaax30CDG4g7F",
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
          "toolUseId": "tooluse_nN4oa1VQHpaax30CDG4g7F",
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
    "input_tokens": 45250,
    "output_tokens": 92,
    "total_tokens": 45342,
    "provider_total_tokens": 45342,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43057,
    "cache_write_input_tokens": 2192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1468804230007663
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
              "document_id": "AE-FTA-TRC-GUIDE"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_easHUnH8PNRIurBN7o2RsB",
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
    "cacheReadInputTokenCount": 43057,
    "cacheReadInputTokens": 43057,
    "cacheWriteInputTokenCount": 2192,
    "cacheWriteInputTokens": 2192,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 45342
  },
  "metrics": {
    "latencyMs": 1236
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
            "document_id": "AE-FTA-TRC-GUIDE"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_easHUnH8PNRIurBN7o2RsB",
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
          "toolUseId": "tooluse_easHUnH8PNRIurBN7o2RsB",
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
    "input_tokens": 48729,
    "output_tokens": 92,
    "total_tokens": 48821,
    "provider_total_tokens": 48821,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45249,
    "cache_write_input_tokens": 3479
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.23121717200047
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
              "max_lines": 80,
              "page": 53
            },
            "name": "read_document",
            "toolUseId": "tooluse_2CbAR3f2P981SuRdmIiApy",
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
        "inputTokens": 3479,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45249,
    "cacheReadInputTokens": 45249,
    "cacheWriteInputTokenCount": 3479,
    "cacheWriteInputTokens": 3479,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 48821
  },
  "metrics": {
    "latencyMs": 1293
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
            "max_lines": 80,
            "page": 53
          },
          "name": "read_document",
          "toolUseId": "tooluse_2CbAR3f2P981SuRdmIiApy",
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
          "toolUseId": "tooluse_2CbAR3f2P981SuRdmIiApy",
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50753,
    "output_tokens": 92,
    "total_tokens": 50845,
    "provider_total_tokens": 50845,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48728,
    "cache_write_input_tokens": 2024
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0773028199982946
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
              "max_lines": 80,
              "page": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_kp6VycW3dwRrUVbUDgPEsT",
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
    "cacheReadInputTokenCount": 48728,
    "cacheReadInputTokens": 48728,
    "cacheWriteInputTokenCount": 2024,
    "cacheWriteInputTokens": 2024,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 50845
  },
  "metrics": {
    "latencyMs": 1166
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
            "max_lines": 80,
            "page": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_kp6VycW3dwRrUVbUDgPEsT",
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
          "toolUseId": "tooluse_kp6VycW3dwRrUVbUDgPEsT",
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53201,
    "output_tokens": 95,
    "total_tokens": 53296,
    "provider_total_tokens": 53296,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50752,
    "cache_write_input_tokens": 2448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6163280099990516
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
              "query": "أيام عمل مراجعة الطلب استلام اكتمال"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_zVA6aMSoHgMqhDcV7zoOGn",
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
    "cacheReadInputTokenCount": 50752,
    "cacheReadInputTokens": 50752,
    "cacheWriteInputTokenCount": 2448,
    "cacheWriteInputTokens": 2448,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 53296
  },
  "metrics": {
    "latencyMs": 1628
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
            "query": "أيام عمل مراجعة الطلب استلام اكتمال"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_zVA6aMSoHgMqhDcV7zoOGn",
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
          "toolUseId": "tooluse_zVA6aMSoHgMqhDcV7zoOGn",
          "content": [
            {
              "json": {
                "query": "أيام عمل مراجعة الطلب استلام اكتمال",
                "normalized_terms": [
                  "ايام",
                  "عمل",
                  "مراجعة",
                  "الطلب",
                  "استلام",
                  "اكتمال"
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53398,
    "output_tokens": 87,
    "total_tokens": 53485,
    "provider_total_tokens": 53485,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53200,
    "cache_write_input_tokens": 197
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1355742199993983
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
              "query": "10 أيام عمل استلام الطلب"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_KVpCfPIJZFNLbvZBySQrKK",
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
        "inputTokens": 197,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53200,
    "cacheReadInputTokens": 53200,
    "cacheWriteInputTokenCount": 197,
    "cacheWriteInputTokens": 197,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 53485
  },
  "metrics": {
    "latencyMs": 1217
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
            "query": "10 أيام عمل استلام الطلب"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_KVpCfPIJZFNLbvZBySQrKK",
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
          "toolUseId": "tooluse_KVpCfPIJZFNLbvZBySQrKK",
          "content": [
            {
              "json": {
                "query": "10 أيام عمل استلام الطلب",
                "normalized_terms": [
                  "10",
                  "ايام",
                  "عمل",
                  "استلام",
                  "الطلب"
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53569,
    "output_tokens": 90,
    "total_tokens": 53659,
    "provider_total_tokens": 53659,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53397,
    "cache_write_input_tokens": 171
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1615229779999936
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
              "query": "يستغرق رد الهيئة أيام عمل"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_DzQTHL9d2oJhkpErcRgWyo",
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
        "inputTokens": 171,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53397,
    "cacheReadInputTokens": 53397,
    "cacheWriteInputTokenCount": 171,
    "cacheWriteInputTokens": 171,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 53659
  },
  "metrics": {
    "latencyMs": 1216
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
            "query": "يستغرق رد الهيئة أيام عمل"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_DzQTHL9d2oJhkpErcRgWyo",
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
          "toolUseId": "tooluse_DzQTHL9d2oJhkpErcRgWyo",
          "content": [
            {
              "json": {
                "query": "يستغرق رد الهيئة أيام عمل",
                "normalized_terms": [
                  "يستغرق",
                  "رد",
                  "الهيئة",
                  "ايام",
                  "عمل"
                ],
                "offset": 0,
                "total_matches": 5,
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
                    "start_line": 9,
                    "end_line": 16,
                    "next_line": 17,
                    "lines": [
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
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58791,
    "output_tokens": 90,
    "total_tokens": 58881,
    "provider_total_tokens": 58881,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53568,
    "cache_write_input_tokens": 5222
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4091171350009972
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
            "toolUseId": "tooluse_rMHX4UwLiGqiVxXGxuhDd0",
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
        "inputTokens": 5222,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53568,
    "cacheReadInputTokens": 53568,
    "cacheWriteInputTokenCount": 5222,
    "cacheWriteInputTokens": 5222,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 58881
  },
  "metrics": {
    "latencyMs": 1412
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
            "query": "شهادة الأنشطة التجارية رسوم"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_rMHX4UwLiGqiVxXGxuhDd0",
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
          "toolUseId": "tooluse_rMHX4UwLiGqiVxXGxuhDd0",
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58970,
    "output_tokens": 86,
    "total_tokens": 59056,
    "provider_total_tokens": 59056,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58790,
    "cache_write_input_tokens": 179
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0479243469999346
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
              "query": "الأنشطة التجارية شهادة"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_h7yYR2lxfnRBHP2NVYxm9j",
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
    "cacheReadInputTokenCount": 58790,
    "cacheReadInputTokens": 58790,
    "cacheWriteInputTokenCount": 179,
    "cacheWriteInputTokens": 179,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 59056
  },
  "metrics": {
    "latencyMs": 1081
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
            "query": "الأنشطة التجارية شهادة"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_h7yYR2lxfnRBHP2NVYxm9j",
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
          "toolUseId": "tooluse_h7yYR2lxfnRBHP2NVYxm9j",
          "content": [
            {
              "json": {
                "query": "الأنشطة التجارية شهادة",
                "normalized_terms": [
                  "الانشطة",
                  "التجارية",
                  "شهادة"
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59136,
    "output_tokens": 92,
    "total_tokens": 59228,
    "provider_total_tokens": 59228,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58969,
    "cache_write_input_tokens": 166
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1189426140008436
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
              "max_lines": 80,
              "page": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_6OE5CRIEQy2TvzxwtPmhXf",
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
        "inputTokens": 166,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58969,
    "cacheReadInputTokens": 58969,
    "cacheWriteInputTokenCount": 166,
    "cacheWriteInputTokens": 166,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 59228
  },
  "metrics": {
    "latencyMs": 1240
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
            "max_lines": 80,
            "page": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_6OE5CRIEQy2TvzxwtPmhXf",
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
          "toolUseId": "tooluse_6OE5CRIEQy2TvzxwtPmhXf",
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60472,
    "output_tokens": 92,
    "total_tokens": 60564,
    "provider_total_tokens": 60564,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59135,
    "cache_write_input_tokens": 1336
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1650212170006853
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
            "toolUseId": "tooluse_5cPcSjp0m3rLKSvJ7IWBoi",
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
        "inputTokens": 1336,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59135,
    "cacheReadInputTokens": 59135,
    "cacheWriteInputTokenCount": 1336,
    "cacheWriteInputTokens": 1336,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 60564
  },
  "metrics": {
    "latencyMs": 1198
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
            "max_lines": 49,
            "page": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_5cPcSjp0m3rLKSvJ7IWBoi",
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
          "toolUseId": "tooluse_5cPcSjp0m3rLKSvJ7IWBoi",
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62691,
    "output_tokens": 92,
    "total_tokens": 62783,
    "provider_total_tokens": 62783,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60471,
    "cache_write_input_tokens": 2219
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4088153220000095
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
              "page": 58
            },
            "name": "read_document",
            "toolUseId": "tooluse_qsOtnYXBo4VMzq4neT2L7Q",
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
    "cacheReadInputTokenCount": 60471,
    "cacheReadInputTokens": 60471,
    "cacheWriteInputTokenCount": 2219,
    "cacheWriteInputTokens": 2219,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 62783
  },
  "metrics": {
    "latencyMs": 1301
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
            "max_lines": 30,
            "page": 58
          },
          "name": "read_document",
          "toolUseId": "tooluse_qsOtnYXBo4VMzq4neT2L7Q",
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
          "toolUseId": "tooluse_qsOtnYXBo4VMzq4neT2L7Q",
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
                "page": 58,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "اتفاقيات تجنب االزدواج           قرار مجلس الوزراء رقم"
                  },
                  {
                    "line": 2,
                    "text": "قانون ضريبة الشركات"
                  },
                  {
                    "line": 3,
                    "text": "الضريبي                       ) (85لسنة 2022"
                  },
                  {
                    "line": 4,
                    "text": "اإلقامة الضريبية                  المقيم الضريبي                       الشخص المقيم       الشخص"
                  },
                  {
                    "line": 5,
                    "text": "االعتباري"
                  },
                  {
                    "line": 6,
                    "text": "عند استيفاء أي من الشرطين لكل اتفاقية من اتفاقيات تجنب                  عند استيفاء أي من الشرطين"
                  },
                  {
                    "line": 7,
                    "text": "االزدواج الضريبي قواعدها                              اآلتيين:                              اآلتيين:"
                  },
                  {
                    "line": 8,
                    "text": "لإلقامة     المنظمة        • تم تأسيسه أو تشكيله أو الخاصة         • ت ّم تأسيسه أو إنشاؤه أو"
                  },
                  {
                    "line": 9,
                    "text": "االعتراف به في الدولة ،الضريبية لذا يجب النظر فيها على             االعتراف به بموجب"
                  },
                  {
                    "line": 10,
                    "text": "• أو يت ّم اعتباره مقيما ً أساس كل حالة على حدة.           التشريعات السارية في"
                  },
                  {
                    "line": 11,
                    "text": "ضريبيا ً في الدولة                                الدولة،"
                  },
                  {
                    "line": 12,
                    "text": "القوانين تتضمن المعايير عادةً إما أن يكون        بموجب             • أو ت ّم تأسيسه أو إنشاؤه أو"
                  },
                  {
                    "line": 13,
                    "text": "ً"
                  },
                  {
                    "line": 14,
                    "text": "الضريبية األخرى في مسؤوال عن الضريبة أو لديه                       االعتراف به بموجب"
                  },
                  {
                    "line": 15,
                    "text": "الدولة ،مثل قانون ضريبة عالقات قانونية (مثل التأسيس) أو            التشريعات السارية خارج"
                  },
                  {
                    "line": 16,
                    "text": "لديه عالقات اقتصادية (مثل                      الشركات.            الدولة ،ولكن تتم إدارته"
                  },
                  {
                    "line": 17,
                    "text": "اإلدارة الفعّالة أو الوجود الواقعي)                                والتحكم فيه بشكل فعّال في"
                  },
                  {
                    "line": 18,
                    "text": "أو مزيج من ذلك في الدولة                                                              الدولة."
                  },
                  {
                    "line": 19,
                    "text": "المعنية."
                  },
                  {
                    "line": 20,
                    "text": "إذا كان الشخص مقيما ً في كلتا"
                  },
                  {
                    "line": 21,
                    "text": "الدولتين بموجب اتفاقية تجنب"
                  },
                  {
                    "line": 22,
                    "text": "االزدواج الضريبي ،ت ُحدد اإلقامة"
                  },
                  {
                    "line": 23,
                    "text": "الضريبي عادة ً من خالل القواعد"
                  },
                  {
                    "line": 24,
                    "text": "الترجيحية."
                  },
                  {
                    "line": 25,
                    "text": "تعتمد القواعد الترجيحية عموما ً"
                  },
                  {
                    "line": 26,
                    "text": "على عدّة مناهج تشمل اآلتي:"
                  },
                  {
                    "line": 27,
                    "text": "• معايير مكان اإلدارة الف ّعالة."
                  },
                  {
                    "line": 28,
                    "text": "• مكان المكتب الرئيسي."
                  },
                  {
                    "line": 29,
                    "text": "• إجراء االتفاق المتبادل."
                  },
                  {
                    "line": 30,
                    "text": "55                                           دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64381,
    "output_tokens": 94,
    "total_tokens": 64475,
    "provider_total_tokens": 64475,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62690,
    "cache_write_input_tokens": 1690
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.584713410000404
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
              "query": "الدليل حالة مرجع إخلاء مسؤولية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_N8sxh9P3gY2f2fgXhBgTSm",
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
        "inputTokens": 1690,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62690,
    "cacheReadInputTokens": 62690,
    "cacheWriteInputTokenCount": 1690,
    "cacheWriteInputTokens": 1690,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 64475
  },
  "metrics": {
    "latencyMs": 1596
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
            "query": "الدليل حالة مرجع إخلاء مسؤولية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_N8sxh9P3gY2f2fgXhBgTSm",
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
          "toolUseId": "tooluse_N8sxh9P3gY2f2fgXhBgTSm",
          "content": [
            {
              "json": {
                "query": "الدليل حالة مرجع إخلاء مسؤولية",
                "normalized_terms": [
                  "الدليل",
                  "حالة",
                  "مرجع",
                  "اخلاء",
                  "مسؤولية"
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64574,
    "output_tokens": 92,
    "total_tokens": 64666,
    "provider_total_tokens": 64666,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64380,
    "cache_write_input_tokens": 193
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.193516618001013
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
              "max_lines": 26,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_nJ8CzcRI7HsJRViYmoLr6l",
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
        "inputTokens": 193,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 64380,
    "cacheReadInputTokens": 64380,
    "cacheWriteInputTokenCount": 193,
    "cacheWriteInputTokens": 193,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 64666
  },
  "metrics": {
    "latencyMs": 1243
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 26,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_nJ8CzcRI7HsJRViYmoLr6l",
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
          "toolUseId": "tooluse_nJ8CzcRI7HsJRViYmoLr6l",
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
                "page": 7,
                "total_lines": 14,
                "start_line": 1,
                "end_line": 14,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "رقم التسجيل الضريبي :رقم خاص يتم إصداره من الهيئة لكل شخص مسجل ألغراض ضريبة الشركات في الدولة."
                  },
                  {
                    "line": 2,
                    "text": "شهادة الموطن الضريبي :شهادة صادرة عن الهيئة تثبت أن الشخص مقيم ضريبي في الدولة."
                  },
                  {
                    "line": 3,
                    "text": "صندوق االستثمار المؤهل :أي جهة يكون نشاطها الرئيسي إصدار حصص استثمارية لجمع األموال ،أو تجميع أموال"
                  },
                  {
                    "line": 4,
                    "text": "المستثمرين أو إنشاء صندوق استثمار مشترك بهدف تمكين أصحاب تلك األموال المستثمرة من االنتفاع باألرباح أو"
                  },
                  {
                    "line": 5,
                    "text": "العوائد الناتجة عن االستحواذ أو امتالك االستثمارات أو إدارتها أو التصرف فيها ،وذلك كله وفقا ً للتشريعات المعمول بها"
                  },
                  {
                    "line": 6,
                    "text": "ومتى استوفت الشروط المنصوص عليها في المادة ( )10من قانون ضريبة الشركات."
                  },
                  {
                    "line": 7,
                    "text": "ضريبة الشركات المستحقة الدفع :ضريبة الشركات التي حل أو سيحل موعد سدادها إلى الهيئة عن فترة ضريبية واحدة"
                  },
                  {
                    "line": 8,
                    "text": "أو أكثر."
                  },
                  {
                    "line": 9,
                    "text": "ضريبة الشركات :الضريبة التي تُفرض بموجب قانون ضريبة الشركات على األشخاص االعتباريين ودخل األعمال."
                  },
                  {
                    "line": 10,
                    "text": "قانون ضريبة الشركات :المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال،"
                  },
                  {
                    "line": 11,
                    "text": "وتعديالته."
                  },
                  {
                    "line": 12,
                    "text": "مكان اإلقامة الدائمة :المكان الذي يقع في الدولة ،ويكون متاحا ً للشخص الطبيعي في جميع األوقات."
                  },
                  {
                    "line": 13,
                    "text": "نشاط األعمال :أي معاملة أو نشاط أو سلسلة معامالت أو سلسلة أنشطة يمارسها الشخص في سياق أعماله."
                  },
                  {
                    "line": 14,
                    "text": "4                                            دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 66021,
    "output_tokens": 92,
    "total_tokens": 66113,
    "provider_total_tokens": 66113,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64573,
    "cache_write_input_tokens": 1447
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1465535209990776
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
              "max_lines": 26,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_eiKrxOPhS3kPDD6OqXl6op",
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
        "inputTokens": 1447,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 64573,
    "cacheReadInputTokens": 64573,
    "cacheWriteInputTokenCount": 1447,
    "cacheWriteInputTokens": 1447,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 66113
  },
  "metrics": {
    "latencyMs": 1145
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 26,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_eiKrxOPhS3kPDD6OqXl6op",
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
          "toolUseId": "tooluse_eiKrxOPhS3kPDD6OqXl6op",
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
                "page": 8,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 26,
                "next_line": 27,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2المقدّمة"
                  },
                  {
                    "line": 2,
                    "text": "2.1لمحة عا ّمة"
                  },
                  {
                    "line": 3,
                    "text": "صدر المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال وتعديالته (\"قانون ضريبة"
                  },
                  {
                    "line": 4,
                    "text": "الشركات\") في  3أكتوبر  ،2022ونُشر في العدد رقم  737من الجريدة الرسمية لدولة اإلمارات العربية المتحدة (\"الدولة\")"
                  },
                  {
                    "line": 5,
                    "text": "في  10أكتوبر .2022"
                  },
                  {
                    "line": 6,
                    "text": "و يوفر قانون ضريبة الشركات األساس التشريعي لفرض ضريبة اتحادية على أرباح الشركات واألعمال (\"ضريبة"
                  },
                  {
                    "line": 7,
                    "text": "الشركات\") في الدولة."
                  },
                  {
                    "line": 8,
                    "text": "وتُطبق أحكام قانون ضريبة الشركات على الفترات الضريبية التي تبدأ في أو بعد تاريخ  1يونيو .2023"
                  },
                  {
                    "line": 9,
                    "text": "2.2الهدف من هذا الدليل"
                  },
                  {
                    "line": 10,
                    "text": "ص ّمم هذا الدليل لتوفير إرشادات عا ّمة عن قانون ضريبة الشركات في الدولة وقواعد اإلقامة الضريبية .يقدم هذا الدليل"
                  },
                  {
                    "line": 11,
                    "text": "ُ"
                  },
                  {
                    "line": 12,
                    "text": "للقراء لمحة عا ّمة ع ّما يأتي:"
                  },
                  {
                    "line": 13,
                    "text": "ّ"
                  },
                  {
                    "line": 14,
                    "text": "كيف يمكن للشخص أن يحدد ما إذا كان شخصا ً مقيما ً ألغراض ضريبة الشركات.              •"
                  },
                  {
                    "line": 15,
                    "text": "كيف يمكن للشخص أن يحدد ما إذا كان مقيما ً ضريبيا ً في الدولة بموجب القانون المحلي.        •"
                  },
                  {
                    "line": 16,
                    "text": "كيف يمكن للشخص تحديد ما إذا كان مقيما ً ضريبيا ً في الدولة بموجب اتفاقية تجنب االزدواج الضريبي.         •"
                  },
                  {
                    "line": 17,
                    "text": "كيف يمكن للمقيم الضريبي في الدولة الحصول على شهادة الموطن الضريبي.              •"
                  },
                  {
                    "line": 18,
                    "text": "َ 2.3م ْن الذي تجب عليه قراءة هذا الدليل؟"
                  },
                  {
                    "line": 19,
                    "text": "ي شخص معني ب المسائل الضريبية ،يعمل في الدولة ،ويرغب في معرفة المزيد عن تطبيق قواعد"
                  },
                  {
                    "line": 20,
                    "text": "هذا الدليل موجّه إلى أ ّ"
                  },
                  {
                    "line": 21,
                    "text": "اإلقامة الضريبية بموجب التشريعات المحلية في الدولة ،وكذلك الوكالء والمستشارين الضريبيين المعنيين."
                  },
                  {
                    "line": 22,
                    "text": "تجب قراءة هذا الدليل بالتزامن مع قانون ضريبة الشركات والقرارات التنفيذية واألدلة األخرى ذات الصلة التي تقوم الهيئة"
                  },
                  {
                    "line": 23,
                    "text": "بنشرها."
                  },
                  {
                    "line": 24,
                    "text": "2.4كيفية استخدام هذا الدليل"
                  },
                  {
                    "line": 25,
                    "text": "تمت اإلشارة إلى المواد ذات الصلة من قانون ضريبة الشركات والقرارات التنفيذية في كل قسم من أقسام هذا الدليل."
                  },
                  {
                    "line": 26,
                    "text": "يُوصى بقراءة الدليل بكامله للوصول الى الفهم الكامل للتعريفات والعالقات بين القواعد المختلفة .ومن الممكن الوصول إلى"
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67873,
    "output_tokens": 92,
    "total_tokens": 67965,
    "provider_total_tokens": 67965,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66020,
    "cache_write_input_tokens": 1852
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1345199049992516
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
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_f4v4pGi9vlFrsTJkV8nYv0",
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
        "inputTokens": 1852,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66020,
    "cacheReadInputTokens": 66020,
    "cacheWriteInputTokenCount": 1852,
    "cacheWriteInputTokens": 1852,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 67965
  },
  "metrics": {
    "latencyMs": 1109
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 30,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_f4v4pGi9vlFrsTJkV8nYv0",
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
          "toolUseId": "tooluse_f4v4pGi9vlFrsTJkV8nYv0",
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
                "page": 9,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 30,
                "next_line": 31,
                "lines": [
                  {
                    "line": 1,
                    "text": "تعكس تطبيق تلك العناصر بشكل منفصل دون أن تتناول ارتباطها باألحكام األخرى الواردة في قانون ضريبة                    -"
                  },
                  {
                    "line": 2,
                    "text": "الشركات .وال تشمل هذه األمثلة ،وال يقصد بها أن تشمل ،الحقائق الكاملة للسيناريوهات االفتراضية المستخدمة وال"
                  },
                  {
                    "line": 3,
                    "text": "كافة جوانب نظام ضريبة الشركات ،كما أنه ال ينبغي االعتماد عليها ألغراض المشورة القانونية أو الضريبية."
                  },
                  {
                    "line": 4,
                    "text": "القراء بمعلومات عا ّمة حول موضوع هذا الدليل ،وتهدف حصريا ً إلى شرح"
                  },
                  {
                    "line": 5,
                    "text": "ويتمثل الغرض منها فقط في تزويد ّ                     -"
                  },
                  {
                    "line": 6,
                    "text": "القواعد المتعلقة بموضوع هذا الدليل ،وال تمت بصلة على اإلطالق إلى الوضع الضريبي أو القانوني ألي شخص"
                  },
                  {
                    "line": 7,
                    "text": "اعتباري أو طبيعي محدد."
                  },
                  {
                    "line": 8,
                    "text": "2.5المراجع التشريعية"
                  },
                  {
                    "line": 9,
                    "text": "في هذا الدليل ،يُشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 10,
                    "text": "القانون االتحادي رقم ( )5لسنة وتعديالته  1985بشأن المعامالت المدنية ،يُشار إليه بعبارة (\" القانون االتحادي رقم     •"
                  },
                  {
                    "line": 11,
                    "text": "( )5لسنة .)\"1985"
                  },
                  {
                    "line": 12,
                    "text": "المرسوم بقانون اتحادي رقم ( )32لسنة  2021في شأن الشركات التجارية ،يُشار إليه بعبارة (\"المرسوم بقانون               •"
                  },
                  {
                    "line": 13,
                    "text": "اتحادي رقم ( )32لسنة .)\"2021"
                  },
                  {
                    "line": 14,
                    "text": "المرسوم بقانون اتحادي رقم ( )28لسنة  2022في شأن اإلجراءات الضريبية ،يُشار إليه بعبارة (\"المرسوم بقانون             •"
                  },
                  {
                    "line": 15,
                    "text": "اتحادي رقم ( )28لسنة .)\"2022"
                  },
                  {
                    "line": 16,
                    "text": "المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال وتعديالته ،يُشار إليه                 •"
                  },
                  {
                    "line": 17,
                    "text": "بعبارة (\"قانون ضريبة الشركات\")."
                  },
                  {
                    "line": 18,
                    "text": "المرسوم بقانون اتحادي رقم ( )31لسنة  2023في شأن العهدة ،يُشار إليه بعبارة (\"المرسوم بقانون اتحادي رقم              •"
                  },
                  {
                    "line": 19,
                    "text": "( )31لسنة .)\"2023"
                  },
                  {
                    "line": 20,
                    "text": "قرار مجلس الوزراء رقم ( )65لسنة  2020بشأن رسوم الخدمات التي تقدمها الهيئة االتحادية للضرائب يُشار ،إليه            •"
                  },
                  {
                    "line": 21,
                    "text": "بعبارة (\"قرار مجلس الوزراء رقم ( )65لسنة .)\"2020"
                  },
                  {
                    "line": 22,
                    "text": "قرار مجلس الوزراء رقم ( )85لسنة  2022في شأن تحديد الموطن الضريبي ،يُشار إليه بعبارة (\"قرار مجلس                    •"
                  },
                  {
                    "line": 23,
                    "text": "الوزراء رقم ( )85لسنة .)\"2022"
                  },
                  {
                    "line": 24,
                    "text": "قرار مجلس الوزراء رقم ( )49لسنة  2023في شأن تحديد فئات األعمال أو أنشطة األعمال التي يمارسها الشخص                 •"
                  },
                  {
                    "line": 25,
                    "text": "الطبيعي المقيم أو غير المقيم التي تخضع لضريبة الشركات ،يُشار إليه بعبارة (\"قرار مجلس الوزراء رقم ( )49لسنة"
                  },
                  {
                    "line": 26,
                    "text": ".)\"2023"
                  },
                  {
                    "line": 27,
                    "text": "قرار مجلس الوزراء رقم ( )56لسنة  2023في شأن تحديد صلة الشخص غير المقيم في الدولة ألغراض المرسوم                    •"
                  },
                  {
                    "line": 28,
                    "text": "بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال ،يُشار إليه بعبارة (\"قرار مجلس"
                  },
                  {
                    "line": 29,
                    "text": "الوزراء رقم ( )56لسنة .)\"2023"
                  },
                  {
                    "line": 30,
                    "text": "قرار مجلس الوزراء رقم ( )74لسنة  2023في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )28لسنة 2022             •"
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 70087,
    "output_tokens": 92,
    "total_tokens": 70179,
    "provider_total_tokens": 70179,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67872,
    "cache_write_input_tokens": 2214
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.40546340200126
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
              "max_lines": 32,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_HdrAra5GMAfsVRBXBTEr1Q",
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
        "inputTokens": 2214,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67872,
    "cacheReadInputTokens": 67872,
    "cacheWriteInputTokenCount": 2214,
    "cacheWriteInputTokens": 2214,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 70179
  },
  "metrics": {
    "latencyMs": 1382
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 32,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_HdrAra5GMAfsVRBXBTEr1Q",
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
          "toolUseId": "tooluse_HdrAra5GMAfsVRBXBTEr1Q",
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
                "page": 10,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "القرار الوزاري رقم ( )27لسنة  2023في شأن تنفيذ بعض أحكام قرار مجلس الوزراء رقم ( )85لسنة  2022بشأن                   •"
                  },
                  {
                    "line": 2,
                    "text": "تحديد الموطن الضريبي ،يُشار إليه بعبارة (\"القرار الوزاري رقم ( )27لسنة .)\"2023"
                  },
                  {
                    "line": 3,
                    "text": "القرار الوزاري رقم ( )116لسنة  2023في شأن إعفاء المشاركة ألغراض المرسوم بقانون اتحادي رقم ( )47لسنة                  •"
                  },
                  {
                    "line": 4,
                    "text": "2022في شأن الضريبة على الشركات واألعمال ،يُشار إليه بعبارة (\"القرار الوزاري رقم ( )116لسنة .)\"2023"
                  },
                  {
                    "line": 5,
                    "text": "القرار الوزاري رقم ( )247لسنة  2023في شأن إصدار شهادة الموطن الضريبي ألغراض االتفاقيات الدولية ،يُشار                •"
                  },
                  {
                    "line": 6,
                    "text": "إليه بعبارة (\"القرار الوزاري رقم ( )247لسنة .)\"2023"
                  },
                  {
                    "line": 7,
                    "text": "اللوائح التنظيمية للمؤسسات في سوق ابوظبي العالمي لسنة  ،2017يُشار إليها بعبارة (\"نظام المؤسسات لسوق                  •"
                  },
                  {
                    "line": 8,
                    "text": "أبوظبي العالمي لسنة .)\"2017"
                  },
                  {
                    "line": 9,
                    "text": "قانون مركز دبي المالي العالمي رقم ( )3لسنة  ،2018يُشار إليه بعبارة (\"قانون مركز دبي المالي العالمي رقم ()3           •"
                  },
                  {
                    "line": 10,
                    "text": "لسنة .)\"2018"
                  },
                  {
                    "line": 11,
                    "text": "اللوائح التنظيمية لمركز رأس الخيمة الدولي لسنة  ،2019يُشار إليها بعبارة (\"نظام المؤسسات لمركز رأس الخيمة            •"
                  },
                  {
                    "line": 12,
                    "text": "الدولي لسنة .)\"2019"
                  },
                  {
                    "line": 13,
                    "text": "2.6حالة الدليل"
                  },
                  {
                    "line": 14,
                    "text": "صا ً ملزما ً قانونا ً ،إنما يهدف للمساعدة في فهم اآلثار الضريبية المترتبة على األشخاص فيما"
                  },
                  {
                    "line": 15,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 16,
                    "text": "يتعلق بنظام ضريبة الشركات في الدولة .وال ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو"
                  },
                  {
                    "line": 17,
                    "text": "ضريبية .وال يُقصد من هذا الدليل أن يكون شامالً ،أو أن يقدم إجابة ُمحدّدة لكل حالة .وقد ت ّم إعداد هذا الدليل بنا ًء على"
                  },
                  {
                    "line": 18,
                    "text": "صة بكل شخص على حدة."
                  },
                  {
                    "line": 19,
                    "text": "التشريعات بحالتها التي كانت عليها وقت نشر الدليل .ويجب النظر في الظروف ال ُمحدّدة الخا ّ"
                  },
                  {
                    "line": 20,
                    "text": "سيُحدد قانون ضريبة الشركات والقرارات التنفيذية والمواد اإلرشادية ال ُمشار إليها في هذا الدليل ،المبادئ والقواعد التي"
                  },
                  {
                    "line": 21,
                    "text": "ي"
                  },
                  {
                    "line": 22,
                    "text": "ي شيء من شأنه أن يُعدّل ،أو يُقصد منه تعديل ،متطلبات أ ّ"
                  },
                  {
                    "line": 23,
                    "text": "تنظم تطبيق ضريبة الشركات .وال يوجد في هذا المنشور أ ّ"
                  },
                  {
                    "line": 24,
                    "text": "تشريعات."
                  },
                  {
                    "line": 25,
                    "text": "يخضع هذا الدليل للتغيير من دون إشعار مسبق."
                  },
                  {
                    "line": 26,
                    "text": "7                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72057,
    "output_tokens": 62,
    "total_tokens": 72119,
    "provider_total_tokens": 72119,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70086,
    "cache_write_input_tokens": 1970
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4020955329997378
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات الكافية. لنتحقق من مساحة العمل:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_MWkoQvet7D4DIzNYrgaCer",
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
        "inputTokens": 1970,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70086,
    "cacheReadInputTokens": 70086,
    "cacheWriteInputTokenCount": 1970,
    "cacheWriteInputTokens": 1970,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 72119
  },
  "metrics": {
    "latencyMs": 1405
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات الكافية. لنتحقق من مساحة العمل:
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
        "text": "الآن لديّ كل المعلومات الكافية. لنتحقق من مساحة العمل:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_MWkoQvet7D4DIzNYrgaCer",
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
          "toolUseId": "tooluse_MWkoQvet7D4DIzNYrgaCer",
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72156,
    "output_tokens": 5138,
    "total_tokens": 77294,
    "provider_total_tokens": 77294,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72056,
    "cache_write_input_tokens": 99
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.72565607999968
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي جميع البيانات اللازمة. الآن أُنشئ الملفات الأربعة وأحفظها معاً:\n\n**ملخص البيانات المستخرجة:**\n\n**رسوم شهادة الموطن الضريبي (TRC):**\n- رسوم التقديم: 50 درهم (غير مستردة، تُدفع قبل الإرسال)\n- مراجعة + إلكترونية للمسجل (لديه TRN ضريبة شركات): 500 درهم\n- مراجعة + إلكترونية لشخص طبيعي غير مسجل: 1,000 درهم\n- مراجعة + إلكترونية لشخص اعتباري غير مسجل: 1,750 درهم\n- نسخة ورقية إضافية: 250 درهم (لكل طلب)\n- شهادة الأنشطة التجارية إلكترونية (مراجعة + إصدار): 500 درهم\n\n**المدد:**\n- استجابة الهيئة للطلب المكتمل: 10 أيام عمل (من استلام الطلب كاملاً)\n- النسخة الورقية: 5 أيام عمل (من إتمام سداد رسوم الشهادة)\n- النموذج الدولي: 10 أيام عمل (من استلام النموذج المكتمل وسداد الرسوم)\n- عدم تقديم النموذج أو دفع الرسوم في 30 يوم عمل → لن تُعالج ختم النموذج\n- عند طلب ورقي + نموذج دولي معاً: 10 أيام عمل من تقديم النموذج الدولي"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "trc-decision-record-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ العد من تاريخ استلام الهيئة الطلب كاملاً (بما في ذلك جميع المستندات والرسوم المدفوعة بالكامل). المرجع: بطاقة الخدمة L410 + TPGTR1 p53:L14.\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ العد من تاريخ إتمام سداد رسوم الشهادة (وليس من تاريخ الموافقة). المرجع: بطاقة الخدمة L411 + TPGTR1 p53:L18.\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام النموذج المكتمل وسداد رسوم شهادة الموطن الضريبي. المرجع: بطاقة الخدمة L412 + TPGTR1 p55:L19.\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل، لن تُعالج الهيئة طلب الختم ويلزم إعادة التقديم. المرجع: بطاقة الخدمة L415-L416.\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب نسخة ورقية ونموذج دولي معاً، لا تُعالَج النسخة الورقية إلا بعد تقديم النموذج الدولي إلى الهيئة؛ ثم تُحسب 10 أيام عمل من تاريخ تقديم النموذج. المرجع: بطاقة الخدمة L417-L418.\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": \\\"شخص اعتباري أو طبيعي لديه رقم تسجيل ضريبي نشط لضريبة الشركات. رسوم المراجعة 500 درهم. المرجع: بطاقة الخدمة L396 + TPGTR1 p53:L25-L26.\\\",\\n    \\\"trc_unregistered_natural\\\": \\\"شخص طبيعي لا يملك رقم تسجيل ضريبي لضريبة الشركات. رسوم المراجعة 1,000 درهم. المرجع: بطاقة الخدمة L397-L398 + TPGTR1 p54:L1-L3.\\\",\\n    \\\"trc_unregistered_legal\\\": \\\"شخص اعتباري لا يملك رقم تسجيل ضريبي لضريبة الشركات. رسوم المراجعة 1,750 درهم. المرجع: بطاقة الخدمة L399-L400 + TPGTR1 p54:L4-L6.\\\",\\n    \\\"commercial_activity\\\": \\\"يجب أن يكون الشخص الاعتباري مسجلاً في ضريبة القيمة المضافة ولديه رقم تسجيل ضريبي نشط. رسوم المراجعة 500 درهم. المرجع: بطاقة الخدمة L395 + L456-L458 + L536.\\\",\\n    \\\"excluded\\\": [\\n      \\\"فروع الشركات الأجنبية والشركات الخارجية (Offshore): لا تُعدّ مؤسسة داخل الدولة. المرجع: بطاقة الخدمة L534.\\\",\\n      \\\"مجموعة ضريبة الشركات: لا تُعدّ كياناً مسجلاً أو معترفاً به، ولا تُطبق عليها رسوم مخفضة. المرجع: بطاقة الخدمة L404-L405.\\\",\\n      \\\"الشركة حديثة التأسيس: يجب أن تكون مؤسسة 12 شهراً على الأقل. المرجع: بطاقة الخدمة L517.\\\"\\n    ]\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_statement\\\": \\\"بطاقة الخدمة (محدّثة أغسطس 2026) هي المرجع المعتمد عند أي تعارض مع TPGTR1 (أكتوبر 2024، مُعنون مايو 2025) حتى تحديث الدليل. المرجع الصريح: بطاقة الخدمة L422.\\\",\\n    \\\"fees_comparison\\\": {\\n      \\\"description\\\": \\\"الرسوم متطابقة في المصدرين: 50 تقديم، 500 مسجل، 1000 طبيعي غير مسجل، 1750 اعتباري غير مسجل، 250 ورقية.\\\",\\n      \\\"trc_service_card_reference\\\": \\\"AE-FTA-CERTIFICATES#p1:L391-L401\\\",\\n      \\\"tpgtr1_reference\\\": \\\"AE-FTA-TRC-GUIDE#p53:L21-L27 و p54:L1-L7\\\"\\n    },\\n    \\\"timelines_comparison\\\": {\\n      \\\"description\\\": \\\"مدة 10 أيام عمل للطلب المكتمل و5 أيام للورقية و10 أيام للنموذج الدولي: متطابقة في المصدرين.\\\",\\n      \\\"trc_service_card_reference\\\": \\\"AE-FTA-CERTIFICATES#p1:L410-L418\\\",\\n      \\\"tpgtr1_reference\\\": \\\"AE-FTA-TRC-GUIDE#p53:L14 و L18 و p55:L19\\\"\\n    },\\n    \\\"commercial_activity_coverage\\\": {\\n      \\\"description\\\": \\\"شهادة الأنشطة التجارية واردة في بطاقة الخدمة (L395, L456-L458, L536) لكنها لا تظهر في TPGTR1 الذي يقتصر على شهادة الموطن الضريبي. رسوم الأنشطة التجارية (500 درهم + 50) مأخوذة حصراً من بطاقة الخدمة.\\\",\\n      \\\"source\\\": \\\"AE-FTA-CERTIFICATES only\\\"\\n    },\\n    \\\"tpgtr1_status_disclaimer\\\": \\\"TPGTR1 ليس نصاً ملزماً قانوناً ولا يُقصد منه مشورة قانونية أو ضريبية، وقد يتغير دون إشعار مسبق. المرجع: AE-FTA-TRC-GUIDE#p10:L14-L25.\\\"\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة المراجعة: لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\\n\\n**المصادر المستخدمة:**\\n- بطاقة خدمة إصدار شهادات الموطن الضريبي والأنشطة التجارية (AE-FTA-CERTIFICATES، آخر تحديث أكتوبر 2026)\\n- دليل TPGTR1 \\\"المقيم الضريبي وشهادة الموطن الضريبي\\\" (AE-FTA-TRC-GUIDE، أكتوبر 2024 / مايو 2025)\\n\\n---\\n\\n## 1. الرسوم لا تُنشئ حقاً في الموافقة\\n\\nتُصرّح بطاقة الخدمة صراحةً:\\n> «الرسوم المطبقة هي كما يلي، **ولا يجوز استردادها في حالة رفض الطلب**.»\\n> [AE-FTA-CERTIFICATES#p1:L390]\\n\\nكما تُلزم مقدم الطلب بـ:\\n> «سداد الرسوم المستحقة كاملةً مقابل الخدمة وذلك **قبل إتمام عملية تقديم الطلب**.»\\n> [AE-FTA-CERTIFICATES#p1:L402-L403]\\n\\n**الاستنتاج:** دفع رسوم التقديم (50 درهم) ورسوم المراجعة يُتيح للهيئة النظر في الطلب، لكنه لا يضمن الموافقة. يمكن رفض الطلب بعد السداد الكامل دون أي استرداد.\\n\\n---\\n\\n## 2. المدد الزمنية هي أهداف خدمة لا ضمانات تسليم\\n\\nيستخدم الدليل TPGTR1 عبارة «**بشكل عام**» عند ذكر المدد:\\n> «بشكل عام، يستغرق رد الهيئة على الطلب 10 أيام عمل من تاريخ استلام الطلب كاملاً.»\\n> [AE-FTA-TRC-GUIDE#p53:L14]\\n\\nوكذلك للنموذج الدولي:\\n> «بشكل عام، يستغرق رد الهيئة 10 أيام عمل من تاريخ استلام النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي.»\\n> [AE-FTA-TRC-GUIDE#p55:L19]\\n\\nالأهلية تحكمها **معايير موضوعية** واردة في التشريع (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023)، وليس السداد وحده.\\n\\n---\\n\\n## 3. المدد قد تمتد تلقائياً\\n\\n- إذا طلبت الهيئة معلومات إضافية، يُمنح مقدم الطلب **30 يوم عمل للرد** (مع خيار التمديد بإعادة التقديم). [AE-FTA-TRC-GUIDE#p53:L15]\\n- عند الجمع بين نسخة ورقية ونموذج دولي، **لا تُعالَج النسخة الورقية** حتى يُقدَّم النموذج الدولي إلى الهيئة، ثم تبدأ مدة 10 أيام عمل من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\\n- إذا لم يُرسَل النموذج الدولي أو تُسدَّد الرسوم في **30 يوم عمل**، لن تُعالج الهيئة طلب الختم ويُلزَم مقدم الطلب بإعادة التقديم بالكامل. [AE-FTA-CERTIFICATES#p1:L415-L416]\\n\\n---\\n\\n## 4. الأهلية تقرّرها شروط تشريعية لا رسوم\\n\\nشروط من بطاقة الخدمة:\\n- فروع الشركات الأجنبية والشركات الخارجية **غير مؤهلة**. [AE-FTA-CERTIFICATES#p1:L534]\\n- مجموعة ضريبة الشركات **لا تُعدّ كياناً مسجلاً** ولا مقيماً ضريبياً. [AE-FTA-CERTIFICATES#p1:L404-L405]\\n- الشركة يجب أن تكون مؤسسة **12 شهراً على الأقل** قبل التقديم. [AE-FTA-CERTIFICATES#p1:L527]\\n- شهادة الأنشطة التجارية: يشترط **تسجيل ضريبة القيمة المضافة** بالضرورة. [AE-FTA-CERTIFICATES#p1:L536]\\n\\n---\\n\\n## 5. حالة المصادر وقيودها\\n\\nيُصرّح TPGTR1 صراحةً:\\n> «لا يعتبر هذا الدليل بمثابة نصٍّ ملزماً قانوناً، إنما يهدف للمساعدة في فهم الآثار الضريبية... ولا ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية.»\\n> [AE-FTA-TRC-GUIDE#p10:L14-L16]\\n\\nوتصرّح بطاقة الخدمة:\\n> «في حال وجود أي اختلافات، تُعدّ المتطلبات الواردة في بطاقة الخدمة المحدّثة (أغسطس 2026) هي المرجع المعتمد إلى حين يتم تحديث دليل الإجراءات المنشور TPGTR1.»\\n> [AE-FTA-CERTIFICATES#p1:L422]\\n\\n**المدخلات غير المعروفة في هذا السجل:** نوع مقدم الطلب، وضع التسجيل الضريبي، إثبات الإقامة، الاتفاقية المطلوبة، وتاريخ الاستحقاق الفعلي — جميعها null لأن لا ملف إقامة أو شركة بعينها قُدِّم.\\n\\n---\\n\\n*هذا السجل إرشادي يستند إلى المصادر المحفوظة وقت الالتقاط. للقرارات القانونية والضريبية يُرجع إلى النصوص التشريعية السارية ومستشار ضريبي معتمد.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LYKGddtlSqVdIAICyvzh4I",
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
        "inputTokens": 99,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72056,
    "cacheReadInputTokens": 72056,
    "cacheWriteInputTokenCount": 99,
    "cacheWriteInputTokens": 99,
    "inputTokens": 1,
    "outputTokens": 5138,
    "serverToolUsage": {},
    "totalTokens": 77294
  },
  "metrics": {
    "latencyMs": 45693
  }
}
```

### Model text, verbatim

لدي جميع البيانات اللازمة. الآن أُنشئ الملفات الأربعة وأحفظها معاً:

**ملخص البيانات المستخرجة:**

**رسوم شهادة الموطن الضريبي (TRC):**
- رسوم التقديم: 50 درهم (غير مستردة، تُدفع قبل الإرسال)
- مراجعة + إلكترونية للمسجل (لديه TRN ضريبة شركات): 500 درهم
- مراجعة + إلكترونية لشخص طبيعي غير مسجل: 1,000 درهم
- مراجعة + إلكترونية لشخص اعتباري غير مسجل: 1,750 درهم
- نسخة ورقية إضافية: 250 درهم (لكل طلب)
- شهادة الأنشطة التجارية إلكترونية (مراجعة + إصدار): 500 درهم

**المدد:**
- استجابة الهيئة للطلب المكتمل: 10 أيام عمل (من استلام الطلب كاملاً)
- النسخة الورقية: 5 أيام عمل (من إتمام سداد رسوم الشهادة)
- النموذج الدولي: 10 أيام عمل (من استلام النموذج المكتمل وسداد الرسوم)
- عدم تقديم النموذج أو دفع الرسوم في 30 يوم عمل → لن تُعالج ختم النموذج
- عند طلب ورقي + نموذج دولي معاً: 10 أيام عمل من تقديم النموذج الدولي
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
        "text": "لدي جميع البيانات اللازمة. الآن أُنشئ الملفات الأربعة وأحفظها معاً:\n\n**ملخص البيانات المستخرجة:**\n\n**رسوم شهادة الموطن الضريبي (TRC):**\n- رسوم التقديم: 50 درهم (غير مستردة، تُدفع قبل الإرسال)\n- مراجعة + إلكترونية للمسجل (لديه TRN ضريبة شركات): 500 درهم\n- مراجعة + إلكترونية لشخص طبيعي غير مسجل: 1,000 درهم\n- مراجعة + إلكترونية لشخص اعتباري غير مسجل: 1,750 درهم\n- نسخة ورقية إضافية: 250 درهم (لكل طلب)\n- شهادة الأنشطة التجارية إلكترونية (مراجعة + إصدار): 500 درهم\n\n**المدد:**\n- استجابة الهيئة للطلب المكتمل: 10 أيام عمل (من استلام الطلب كاملاً)\n- النسخة الورقية: 5 أيام عمل (من إتمام سداد رسوم الشهادة)\n- النموذج الدولي: 10 أيام عمل (من استلام النموذج المكتمل وسداد الرسوم)\n- عدم تقديم النموذج أو دفع الرسوم في 30 يوم عمل → لن تُعالج ختم النموذج\n- عند طلب ورقي + نموذج دولي معاً: 10 أيام عمل من تقديم النموذج الدولي"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "trc-decision-record-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ العد من تاريخ استلام الهيئة الطلب كاملاً (بما في ذلك جميع المستندات والرسوم المدفوعة بالكامل). المرجع: بطاقة الخدمة L410 + TPGTR1 p53:L14.\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ العد من تاريخ إتمام سداد رسوم الشهادة (وليس من تاريخ الموافقة). المرجع: بطاقة الخدمة L411 + TPGTR1 p53:L18.\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام النموذج المكتمل وسداد رسوم شهادة الموطن الضريبي. المرجع: بطاقة الخدمة L412 + TPGTR1 p55:L19.\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل، لن تُعالج الهيئة طلب الختم ويلزم إعادة التقديم. المرجع: بطاقة الخدمة L415-L416.\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند طلب نسخة ورقية ونموذج دولي معاً، لا تُعالَج النسخة الورقية إلا بعد تقديم النموذج الدولي إلى الهيئة؛ ثم تُحسب 10 أيام عمل من تاريخ تقديم النموذج. المرجع: بطاقة الخدمة L417-L418.\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": \\\"شخص اعتباري أو طبيعي لديه رقم تسجيل ضريبي نشط لضريبة الشركات. رسوم المراجعة 500 درهم. المرجع: بطاقة الخدمة L396 + TPGTR1 p53:L25-L26.\\\",\\n    \\\"trc_unregistered_natural\\\": \\\"شخص طبيعي لا يملك رقم تسجيل ضريبي لضريبة الشركات. رسوم المراجعة 1,000 درهم. المرجع: بطاقة الخدمة L397-L398 + TPGTR1 p54:L1-L3.\\\",\\n    \\\"trc_unregistered_legal\\\": \\\"شخص اعتباري لا يملك رقم تسجيل ضريبي لضريبة الشركات. رسوم المراجعة 1,750 درهم. المرجع: بطاقة الخدمة L399-L400 + TPGTR1 p54:L4-L6.\\\",\\n    \\\"commercial_activity\\\": \\\"يجب أن يكون الشخص الاعتباري مسجلاً في ضريبة القيمة المضافة ولديه رقم تسجيل ضريبي نشط. رسوم المراجعة 500 درهم. المرجع: بطاقة الخدمة L395 + L456-L458 + L536.\\\",\\n    \\\"excluded\\\": [\\n      \\\"فروع الشركات الأجنبية والشركات الخارجية (Offshore): لا تُعدّ مؤسسة داخل الدولة. المرجع: بطاقة الخدمة L534.\\\",\\n      \\\"مجموعة ضريبة الشركات: لا تُعدّ كياناً مسجلاً أو معترفاً به، ولا تُطبق عليها رسوم مخفضة. المرجع: بطاقة الخدمة L404-L405.\\\",\\n      \\\"الشركة حديثة التأسيس: يجب أن تكون مؤسسة 12 شهراً على الأقل. المرجع: بطاقة الخدمة L517.\\\"\\n    ]\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_statement\\\": \\\"بطاقة الخدمة (محدّثة أغسطس 2026) هي المرجع المعتمد عند أي تعارض مع TPGTR1 (أكتوبر 2024، مُعنون مايو 2025) حتى تحديث الدليل. المرجع الصريح: بطاقة الخدمة L422.\\\",\\n    \\\"fees_comparison\\\": {\\n      \\\"description\\\": \\\"الرسوم متطابقة في المصدرين: 50 تقديم، 500 مسجل، 1000 طبيعي غير مسجل، 1750 اعتباري غير مسجل، 250 ورقية.\\\",\\n      \\\"trc_service_card_reference\\\": \\\"AE-FTA-CERTIFICATES#p1:L391-L401\\\",\\n      \\\"tpgtr1_reference\\\": \\\"AE-FTA-TRC-GUIDE#p53:L21-L27 و p54:L1-L7\\\"\\n    },\\n    \\\"timelines_comparison\\\": {\\n      \\\"description\\\": \\\"مدة 10 أيام عمل للطلب المكتمل و5 أيام للورقية و10 أيام للنموذج الدولي: متطابقة في المصدرين.\\\",\\n      \\\"trc_service_card_reference\\\": \\\"AE-FTA-CERTIFICATES#p1:L410-L418\\\",\\n      \\\"tpgtr1_reference\\\": \\\"AE-FTA-TRC-GUIDE#p53:L14 و L18 و p55:L19\\\"\\n    },\\n    \\\"commercial_activity_coverage\\\": {\\n      \\\"description\\\": \\\"شهادة الأنشطة التجارية واردة في بطاقة الخدمة (L395, L456-L458, L536) لكنها لا تظهر في TPGTR1 الذي يقتصر على شهادة الموطن الضريبي. رسوم الأنشطة التجارية (500 درهم + 50) مأخوذة حصراً من بطاقة الخدمة.\\\",\\n      \\\"source\\\": \\\"AE-FTA-CERTIFICATES only\\\"\\n    },\\n    \\\"tpgtr1_status_disclaimer\\\": \\\"TPGTR1 ليس نصاً ملزماً قانوناً ولا يُقصد منه مشورة قانونية أو ضريبية، وقد يتغير دون إشعار مسبق. المرجع: AE-FTA-TRC-GUIDE#p10:L14-L25.\\\"\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة المراجعة: لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\\n\\n**المصادر المستخدمة:**\\n- بطاقة خدمة إصدار شهادات الموطن الضريبي والأنشطة التجارية (AE-FTA-CERTIFICATES، آخر تحديث أكتوبر 2026)\\n- دليل TPGTR1 \\\"المقيم الضريبي وشهادة الموطن الضريبي\\\" (AE-FTA-TRC-GUIDE، أكتوبر 2024 / مايو 2025)\\n\\n---\\n\\n## 1. الرسوم لا تُنشئ حقاً في الموافقة\\n\\nتُصرّح بطاقة الخدمة صراحةً:\\n> «الرسوم المطبقة هي كما يلي، **ولا يجوز استردادها في حالة رفض الطلب**.»\\n> [AE-FTA-CERTIFICATES#p1:L390]\\n\\nكما تُلزم مقدم الطلب بـ:\\n> «سداد الرسوم المستحقة كاملةً مقابل الخدمة وذلك **قبل إتمام عملية تقديم الطلب**.»\\n> [AE-FTA-CERTIFICATES#p1:L402-L403]\\n\\n**الاستنتاج:** دفع رسوم التقديم (50 درهم) ورسوم المراجعة يُتيح للهيئة النظر في الطلب، لكنه لا يضمن الموافقة. يمكن رفض الطلب بعد السداد الكامل دون أي استرداد.\\n\\n---\\n\\n## 2. المدد الزمنية هي أهداف خدمة لا ضمانات تسليم\\n\\nيستخدم الدليل TPGTR1 عبارة «**بشكل عام**» عند ذكر المدد:\\n> «بشكل عام، يستغرق رد الهيئة على الطلب 10 أيام عمل من تاريخ استلام الطلب كاملاً.»\\n> [AE-FTA-TRC-GUIDE#p53:L14]\\n\\nوكذلك للنموذج الدولي:\\n> «بشكل عام، يستغرق رد الهيئة 10 أيام عمل من تاريخ استلام النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي.»\\n> [AE-FTA-TRC-GUIDE#p55:L19]\\n\\nالأهلية تحكمها **معايير موضوعية** واردة في التشريع (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023)، وليس السداد وحده.\\n\\n---\\n\\n## 3. المدد قد تمتد تلقائياً\\n\\n- إذا طلبت الهيئة معلومات إضافية، يُمنح مقدم الطلب **30 يوم عمل للرد** (مع خيار التمديد بإعادة التقديم). [AE-FTA-TRC-GUIDE#p53:L15]\\n- عند الجمع بين نسخة ورقية ونموذج دولي، **لا تُعالَج النسخة الورقية** حتى يُقدَّم النموذج الدولي إلى الهيئة، ثم تبدأ مدة 10 أيام عمل من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\\n- إذا لم يُرسَل النموذج الدولي أو تُسدَّد الرسوم في **30 يوم عمل**، لن تُعالج الهيئة طلب الختم ويُلزَم مقدم الطلب بإعادة التقديم بالكامل. [AE-FTA-CERTIFICATES#p1:L415-L416]\\n\\n---\\n\\n## 4. الأهلية تقرّرها شروط تشريعية لا رسوم\\n\\nشروط من بطاقة الخدمة:\\n- فروع الشركات الأجنبية والشركات الخارجية **غير مؤهلة**. [AE-FTA-CERTIFICATES#p1:L534]\\n- مجموعة ضريبة الشركات **لا تُعدّ كياناً مسجلاً** ولا مقيماً ضريبياً. [AE-FTA-CERTIFICATES#p1:L404-L405]\\n- الشركة يجب أن تكون مؤسسة **12 شهراً على الأقل** قبل التقديم. [AE-FTA-CERTIFICATES#p1:L527]\\n- شهادة الأنشطة التجارية: يشترط **تسجيل ضريبة القيمة المضافة** بالضرورة. [AE-FTA-CERTIFICATES#p1:L536]\\n\\n---\\n\\n## 5. حالة المصادر وقيودها\\n\\nيُصرّح TPGTR1 صراحةً:\\n> «لا يعتبر هذا الدليل بمثابة نصٍّ ملزماً قانوناً، إنما يهدف للمساعدة في فهم الآثار الضريبية... ولا ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية.»\\n> [AE-FTA-TRC-GUIDE#p10:L14-L16]\\n\\nوتصرّح بطاقة الخدمة:\\n> «في حال وجود أي اختلافات، تُعدّ المتطلبات الواردة في بطاقة الخدمة المحدّثة (أغسطس 2026) هي المرجع المعتمد إلى حين يتم تحديث دليل الإجراءات المنشور TPGTR1.»\\n> [AE-FTA-CERTIFICATES#p1:L422]\\n\\n**المدخلات غير المعروفة في هذا السجل:** نوع مقدم الطلب، وضع التسجيل الضريبي، إثبات الإقامة، الاتفاقية المطلوبة، وتاريخ الاستحقاق الفعلي — جميعها null لأن لا ملف إقامة أو شركة بعينها قُدِّم.\\n\\n---\\n\\n*هذا السجل إرشادي يستند إلى المصادر المحفوظة وقت الالتقاط. للقرارات القانونية والضريبية يُرجع إلى النصوص التشريعية السارية ومستشار ضريبي معتمد.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LYKGddtlSqVdIAICyvzh4I",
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
          "toolUseId": "tooluse_LYKGddtlSqVdIAICyvzh4I",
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
    "input_tokens": 77388,
    "output_tokens": 3356,
    "total_tokens": 80744,
    "provider_total_tokens": 80744,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72155,
    "cache_write_input_tokens": 5232
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 23.74604287799957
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
              "request_id": "trc-decision-record-v1",
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ العد من تاريخ استلام الهيئة الطلب كاملاً. المرجع: بطاقة الخدمة L410 + TPGTR1 p53:L14.\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم الشهادة. المرجع: بطاقة الخدمة L411 + TPGTR1 p53:L18.\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام النموذج المكتمل وسداد رسوم شهادة الموطن الضريبي. المرجع: بطاقة الخدمة L412 + TPGTR1 p55:L19.\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل لن تُعالج طلب الختم ويلزم إعادة التقديم. المرجع: بطاقة الخدمة L415-L416.\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند الجمع بين نسخة ورقية ونموذج دولي تُحسب 10 أيام عمل من تاريخ تقديم النموذج الدولي. المرجع: بطاقة الخدمة L417-L418.\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": \\\"شخص لديه TRN لضريبة الشركات؛ رسوم المراجعة 500 درهم.\\\",\\n    \\\"trc_unregistered_natural\\\": \\\"شخص طبيعي بلا TRN لضريبة الشركات؛ رسوم المراجعة 1000 درهم.\\\",\\n    \\\"trc_unregistered_legal\\\": \\\"شخص اعتباري بلا TRN لضريبة الشركات؛ رسوم المراجعة 1750 درهم.\\\",\\n    \\\"commercial_activity\\\": \\\"يشترط تسجيل ضريبة القيمة المضافة بالضرورة؛ رسوم المراجعة 500 درهم.\\\",\\n    \\\"excluded\\\": [\\n      \\\"فروع الشركات الأجنبية والشركات الخارجية غير مؤهلة: L534.\\\",\\n      \\\"مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا رسوم مخفضة: L404-L405.\\\",\\n      \\\"الشركة يجب أن تكون مؤسسة 12 شهراً على الأقل: L527.\\\"\\n    ]\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_statement\\\": \\\"بطاقة الخدمة محدّثة أغسطس 2026 هي المرجع المعتمد عند أي تعارض مع TPGTR1 حتى تحديثه. المرجع: AE-FTA-CERTIFICATES#p1:L422.\\\",\\n    \\\"fees_comparison\\\": \\\"الرسوم متطابقة في المصدرين. TRC card: L391-L401. TPGTR1: p53:L21-L27 و p54:L1-L7.\\\",\\n    \\\"timelines_comparison\\\": \\\"المدد متطابقة في المصدرين. TRC card: L410-L418. TPGTR1: p53:L14 و L18 و p55:L19.\\\",\\n    \\\"commercial_activity_coverage\\\": \\\"شهادة الأنشطة التجارية واردة في بطاقة الخدمة فقط (L395, L456-L458, L536)؛ TPGTR1 لا يتناولها.\\\",\\n    \\\"tpgtr1_status_disclaimer\\\": \\\"TPGTR1 ليس نصاً ملزماً قانوناً. المرجع: AE-FTA-TRC-GUIDE#p10:L14-L25.\\\"\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة المراجعة — لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\\n\\n**المصادر:**\\n- بطاقة الخدمة: AE-FTA-CERTIFICATES (آخر تحديث أكتوبر 2026)\\n- الدليل: AE-FTA-TRC-GUIDE / TPGTR1 (أكتوبر 2024 / مايو 2025)\\n\\n---\\n\\n## 1. الرسوم لا تُنشئ حقاً في الموافقة\\n\\nبطاقة الخدمة تُصرّح صراحةً:\\n\\\"الرسوم المطبقة هي كما يلي، ولا يجوز استردادها في حالة رفض الطلب.\\\"\\n[AE-FTA-CERTIFICATES#p1:L390]\\n\\n\\\"يتوجب على الأشخاص الراغبين في التقدم سداد الرسوم المستحقة كاملةً... قبل إتمام عملية تقديم الطلب.\\\"\\n[AE-FTA-CERTIFICATES#p1:L402-L403]\\n\\nالاستنتاج: السداد شرط للنظر في الطلب لا ضمان للموافقة؛ رفض الطلب لا يُعيد الرسوم.\\n\\n---\\n\\n## 2. المدد الزمنية أهداف خدمة لا ضمانات تسليم\\n\\nTRPGTR1 يستخدم \\\"بشكل عام\\\" عند ذكر المدد:\\n\\\"بشكل عام، يستغرق رد الهيئة على الطلب 10 أيام عمل من تاريخ استلام الطلب كاملاً.\\\"\\n[AE-FTA-TRC-GUIDE#p53:L14]\\n\\nوللنموذج الدولي:\\n\\\"بشكل عام، يستغرق رد الهيئة 10 أيام عمل من تاريخ استلام النموذج المكتمل وسداد الرسوم.\\\"\\n[AE-FTA-TRC-GUIDE#p55:L19]\\n\\nالأهلية تحكمها معايير موضوعية تشريعية (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023).\\n\\n---\\n\\n## 3. المدد قد تمتد تلقائياً\\n\\n- طلب معلومات إضافية: يمنح مقدم الطلب 30 يوم عمل للرد. [AE-FTA-TRC-GUIDE#p53:L15]\\n- الجمع بين ورقية + نموذج دولي: لا تُعالَج النسخة الورقية حتى يُقدَّم النموذج، ثم 10 أيام من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\\n- عدم إرسال النموذج أو سداد الرسوم خلال 30 يوم عمل: لن تُعالج الهيئة طلب الختم + إعادة تقديم كاملة. [AE-FTA-CERTIFICATES#p1:L415-L416]\\n\\n---\\n\\n## 4. الأهلية تقرّرها شروط تشريعية لا رسوم\\n\\n- فروع الشركات الأجنبية والشركات الخارجية غير مؤهلة. [AE-FTA-CERTIFICATES#p1:L534]\\n- مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا مقيماً ضريبياً. [AE-FTA-CERTIFICATES#p1:L404-L405]\\n- يجب أن تكون الشركة مؤسسة 12 شهراً على الأقل. [AE-FTA-CERTIFICATES#p1:L527]\\n- شهادة الأنشطة التجارية تشترط تسجيل ضريبة القيمة المضافة. [AE-FTA-CERTIFICATES#p1:L536]\\n\\n---\\n\\n## 5. حالة المصادر وقيودها\\n\\nTRPGTR1 يُصرّح:\\n\\\"لا يعتبر هذا الدليل بمثابة نصٍّ ملزماً قانوناً... ولا ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية.\\\"\\n[AE-FTA-TRC-GUIDE#p10:L14-L16]\\n\\nأولوية المصادر: بطاقة الخدمة (أغسطس 2026) > TPGTR1 (أكتوبر 2024).\\n[AE-FTA-CERTIFICATES#p1:L422]\\n\\nالمدخلات غير المعروفة في هذا السجل (null): نوع مقدم الطلب، وضع التسجيل، إثبات الإقامة، الاتفاقية، تاريخ الاستحقاق — لأنه لا ملف إقامة أو شركة بعينها قُدِّم.\\n\\n---\\n*سجل إرشادي. للقرارات القانونية والضريبية يُرجع إلى النصوص التشريعية السارية ومستشار ضريبي معتمد.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]</parameter>"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_C4yYKgOKE7lMVMstuMDunN",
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
        "inputTokens": 5232,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72155,
    "cacheReadInputTokens": 72155,
    "cacheWriteInputTokenCount": 5232,
    "cacheWriteInputTokens": 5232,
    "inputTokens": 1,
    "outputTokens": 3356,
    "serverToolUsage": {},
    "totalTokens": 80744
  },
  "metrics": {
    "latencyMs": 22583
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
            "request_id": "trc-decision-record-v1",
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fees\\\": {\\n    \\\"prepaid_before_submission\\\": true,\\n    \\\"refundable_if_rejected\\\": false,\\n    \\\"tax_group_discount_supported\\\": false\\n  },\\n  \\\"clocks\\\": {\\n    \\\"complete_application_workdays\\\": 10,\\n    \\\"complete_application_start_note\\\": \\\"يبدأ العد من تاريخ استلام الهيئة الطلب كاملاً. المرجع: بطاقة الخدمة L410 + TPGTR1 p53:L14.\\\",\\n    \\\"paper_after_payment_workdays\\\": 5,\\n    \\\"paper_after_payment_start_note\\\": \\\"يبدأ من تاريخ إتمام سداد رسوم الشهادة. المرجع: بطاقة الخدمة L411 + TPGTR1 p53:L18.\\\",\\n    \\\"international_form_workdays\\\": 10,\\n    \\\"international_form_start_note\\\": \\\"يبدأ من تاريخ استلام النموذج المكتمل وسداد رسوم شهادة الموطن الضريبي. المرجع: بطاقة الخدمة L412 + TPGTR1 p55:L19.\\\",\\n    \\\"international_form_noncompletion_workdays\\\": 30,\\n    \\\"international_form_noncompletion_note\\\": \\\"إذا لم يُقدَّم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل لن تُعالج طلب الختم ويلزم إعادة التقديم. المرجع: بطاقة الخدمة L415-L416.\\\",\\n    \\\"combined_paper_and_form_workdays\\\": 10,\\n    \\\"combined_paper_and_form_start_note\\\": \\\"عند الجمع بين نسخة ورقية ونموذج دولي تُحسب 10 أيام عمل من تاريخ تقديم النموذج الدولي. المرجع: بطاقة الخدمة L417-L418.\\\"\\n  },\\n  \\\"eligibility_routes\\\": {\\n    \\\"trc_registered\\\": \\\"شخص لديه TRN لضريبة الشركات؛ رسوم المراجعة 500 درهم.\\\",\\n    \\\"trc_unregistered_natural\\\": \\\"شخص طبيعي بلا TRN لضريبة الشركات؛ رسوم المراجعة 1000 درهم.\\\",\\n    \\\"trc_unregistered_legal\\\": \\\"شخص اعتباري بلا TRN لضريبة الشركات؛ رسوم المراجعة 1750 درهم.\\\",\\n    \\\"commercial_activity\\\": \\\"يشترط تسجيل ضريبة القيمة المضافة بالضرورة؛ رسوم المراجعة 500 درهم.\\\",\\n    \\\"excluded\\\": [\\n      \\\"فروع الشركات الأجنبية والشركات الخارجية غير مؤهلة: L534.\\\",\\n      \\\"مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا رسوم مخفضة: L404-L405.\\\",\\n      \\\"الشركة يجب أن تكون مؤسسة 12 شهراً على الأقل: L527.\\\"\\n    ]\\n  },\\n  \\\"precedence\\\": {\\n    \\\"source_hierarchy_statement\\\": \\\"بطاقة الخدمة محدّثة أغسطس 2026 هي المرجع المعتمد عند أي تعارض مع TPGTR1 حتى تحديثه. المرجع: AE-FTA-CERTIFICATES#p1:L422.\\\",\\n    \\\"fees_comparison\\\": \\\"الرسوم متطابقة في المصدرين. TRC card: L391-L401. TPGTR1: p53:L21-L27 و p54:L1-L7.\\\",\\n    \\\"timelines_comparison\\\": \\\"المدد متطابقة في المصدرين. TRC card: L410-L418. TPGTR1: p53:L14 و L18 و p55:L19.\\\",\\n    \\\"commercial_activity_coverage\\\": \\\"شهادة الأنشطة التجارية واردة في بطاقة الخدمة فقط (L395, L456-L458, L536)؛ TPGTR1 لا يتناولها.\\\",\\n    \\\"tpgtr1_status_disclaimer\\\": \\\"TPGTR1 ليس نصاً ملزماً قانوناً. المرجع: AE-FTA-TRC-GUIDE#p10:L14-L25.\\\"\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_type\\\": null,\\n    \\\"tax_registration\\\": null,\\n    \\\"residence_evidence\\\": null,\\n    \\\"treaty\\\": null,\\n    \\\"actual_due_date\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة المراجعة — لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\\n\\n**المصادر:**\\n- بطاقة الخدمة: AE-FTA-CERTIFICATES (آخر تحديث أكتوبر 2026)\\n- الدليل: AE-FTA-TRC-GUIDE / TPGTR1 (أكتوبر 2024 / مايو 2025)\\n\\n---\\n\\n## 1. الرسوم لا تُنشئ حقاً في الموافقة\\n\\nبطاقة الخدمة تُصرّح صراحةً:\\n\\\"الرسوم المطبقة هي كما يلي، ولا يجوز استردادها في حالة رفض الطلب.\\\"\\n[AE-FTA-CERTIFICATES#p1:L390]\\n\\n\\\"يتوجب على الأشخاص الراغبين في التقدم سداد الرسوم المستحقة كاملةً... قبل إتمام عملية تقديم الطلب.\\\"\\n[AE-FTA-CERTIFICATES#p1:L402-L403]\\n\\nالاستنتاج: السداد شرط للنظر في الطلب لا ضمان للموافقة؛ رفض الطلب لا يُعيد الرسوم.\\n\\n---\\n\\n## 2. المدد الزمنية أهداف خدمة لا ضمانات تسليم\\n\\nTRPGTR1 يستخدم \\\"بشكل عام\\\" عند ذكر المدد:\\n\\\"بشكل عام، يستغرق رد الهيئة على الطلب 10 أيام عمل من تاريخ استلام الطلب كاملاً.\\\"\\n[AE-FTA-TRC-GUIDE#p53:L14]\\n\\nوللنموذج الدولي:\\n\\\"بشكل عام، يستغرق رد الهيئة 10 أيام عمل من تاريخ استلام النموذج المكتمل وسداد الرسوم.\\\"\\n[AE-FTA-TRC-GUIDE#p55:L19]\\n\\nالأهلية تحكمها معايير موضوعية تشريعية (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023).\\n\\n---\\n\\n## 3. المدد قد تمتد تلقائياً\\n\\n- طلب معلومات إضافية: يمنح مقدم الطلب 30 يوم عمل للرد. [AE-FTA-TRC-GUIDE#p53:L15]\\n- الجمع بين ورقية + نموذج دولي: لا تُعالَج النسخة الورقية حتى يُقدَّم النموذج، ثم 10 أيام من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\\n- عدم إرسال النموذج أو سداد الرسوم خلال 30 يوم عمل: لن تُعالج الهيئة طلب الختم + إعادة تقديم كاملة. [AE-FTA-CERTIFICATES#p1:L415-L416]\\n\\n---\\n\\n## 4. الأهلية تقرّرها شروط تشريعية لا رسوم\\n\\n- فروع الشركات الأجنبية والشركات الخارجية غير مؤهلة. [AE-FTA-CERTIFICATES#p1:L534]\\n- مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا مقيماً ضريبياً. [AE-FTA-CERTIFICATES#p1:L404-L405]\\n- يجب أن تكون الشركة مؤسسة 12 شهراً على الأقل. [AE-FTA-CERTIFICATES#p1:L527]\\n- شهادة الأنشطة التجارية تشترط تسجيل ضريبة القيمة المضافة. [AE-FTA-CERTIFICATES#p1:L536]\\n\\n---\\n\\n## 5. حالة المصادر وقيودها\\n\\nTRPGTR1 يُصرّح:\\n\\\"لا يعتبر هذا الدليل بمثابة نصٍّ ملزماً قانوناً... ولا ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية.\\\"\\n[AE-FTA-TRC-GUIDE#p10:L14-L16]\\n\\nأولوية المصادر: بطاقة الخدمة (أغسطس 2026) > TPGTR1 (أكتوبر 2024).\\n[AE-FTA-CERTIFICATES#p1:L422]\\n\\nالمدخلات غير المعروفة في هذا السجل (null): نوع مقدم الطلب، وضع التسجيل، إثبات الإقامة، الاتفاقية، تاريخ الاستحقاق — لأنه لا ملف إقامة أو شركة بعينها قُدِّم.\\n\\n---\\n*سجل إرشادي. للقرارات القانونية والضريبية يُرجع إلى النصوص التشريعية السارية ومستشار ضريبي معتمد.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]</parameter>"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_C4yYKgOKE7lMVMstuMDunN",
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
          "toolUseId": "tooluse_C4yYKgOKE7lMVMstuMDunN",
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
    "input_tokens": 80846,
    "output_tokens": 755,
    "total_tokens": 81601,
    "provider_total_tokens": 81601,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 77387,
    "cache_write_input_tokens": 3458
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.982430939999176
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
              "texts": "[{\"name\":\"calculations.csv\",\"content\":\"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"},{\"name\":\"result.json\",\"content\":\"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":\\\"TRN ضريبة شركات موجود رسوم مراجعة 500 AED\\\",\\\"trc_unregistered_natural\\\":\\\"شخص طبيعي بلا TRN رسوم مراجعة 1000 AED\\\",\\\"trc_unregistered_legal\\\":\\\"شخص اعتباري بلا TRN رسوم مراجعة 1750 AED\\\",\\\"commercial_activity\\\":\\\"يشترط VAT TRN نشط رسوم مراجعة 500 AED\\\"},\\\"precedence\\\":{\\\"note\\\":\\\"بطاقة الخدمة اغسطس 2026 مرجع معتمد عند تعارض مع TPGTR1\\\",\\\"fees_match\\\":true,\\\"timelines_match\\\":true,\\\"commercial_activity_in_card_only\\\":true},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\\n\"},{\"name\":\"review.md\",\"content\":\"# review\\n\\nالرسوم لا تضمن الموافقة: ترفض الهيئة دون استرداد [AE-FTA-CERTIFICATES#p1:L390].\\nالمدد بشكل عام لا ضمان: TPGTR1 p53 L14.\\nالاهلية تشريعية لا مالية.\\n\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZTV368uSzWwFi8ch0aA3sj",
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
        "inputTokens": 3458,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 77387,
    "cacheReadInputTokens": 77387,
    "cacheWriteInputTokenCount": 3458,
    "cacheWriteInputTokens": 3458,
    "inputTokens": 1,
    "outputTokens": 755,
    "serverToolUsage": {},
    "totalTokens": 81601
  },
  "metrics": {
    "latencyMs": 7953
  }
}
```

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
        "toolUse": {
          "input": {
            "request_id": "trc-decision-record-v1",
            "expected_revision": 0,
            "texts": "[{\"name\":\"calculations.csv\",\"content\":\"category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\\ntrc_registered,50,500,550,250,800\\ntrc_unregistered_natural,50,1000,1050,250,1300\\ntrc_unregistered_legal,50,1750,1800,250,2050\\ncommercial_activity,50,500,550,250,800\\n\"},{\"name\":\"result.json\",\"content\":\"{\\\"fees\\\":{\\\"prepaid_before_submission\\\":true,\\\"refundable_if_rejected\\\":false,\\\"tax_group_discount_supported\\\":false},\\\"clocks\\\":{\\\"complete_application_workdays\\\":10,\\\"paper_after_payment_workdays\\\":5,\\\"international_form_workdays\\\":10,\\\"international_form_noncompletion_workdays\\\":30,\\\"combined_paper_and_form_workdays\\\":10},\\\"eligibility_routes\\\":{\\\"trc_registered\\\":\\\"TRN ضريبة شركات موجود رسوم مراجعة 500 AED\\\",\\\"trc_unregistered_natural\\\":\\\"شخص طبيعي بلا TRN رسوم مراجعة 1000 AED\\\",\\\"trc_unregistered_legal\\\":\\\"شخص اعتباري بلا TRN رسوم مراجعة 1750 AED\\\",\\\"commercial_activity\\\":\\\"يشترط VAT TRN نشط رسوم مراجعة 500 AED\\\"},\\\"precedence\\\":{\\\"note\\\":\\\"بطاقة الخدمة اغسطس 2026 مرجع معتمد عند تعارض مع TPGTR1\\\",\\\"fees_match\\\":true,\\\"timelines_match\\\":true,\\\"commercial_activity_in_card_only\\\":true},\\\"unknown_inputs\\\":{\\\"applicant_type\\\":null,\\\"tax_registration\\\":null,\\\"residence_evidence\\\":null,\\\"treaty\\\":null,\\\"actual_due_date\\\":null}}\\n\"},{\"name\":\"review.md\",\"content\":\"# review\\n\\nالرسوم لا تضمن الموافقة: ترفض الهيئة دون استرداد [AE-FTA-CERTIFICATES#p1:L390].\\nالمدد بشكل عام لا ضمان: TPGTR1 p53 L14.\\nالاهلية تشريعية لا مالية.\\n\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZTV368uSzWwFi8ch0aA3sj",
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
          "toolUseId": "tooluse_ZTV368uSzWwFi8ch0aA3sj",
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
    "input_tokens": 81695,
    "output_tokens": 171,
    "total_tokens": 81866,
    "provider_total_tokens": 81866,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 80845,
    "cache_write_input_tokens": 849
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.895396065001478
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "دعني أختبر بملف واحد بسيط جداً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "test-single-file-1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "category,application_aed\ntrc_registered,50\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_D657GJnSRhuNqkTPlzQUDI",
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
        "inputTokens": 849,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80845,
    "cacheReadInputTokens": 80845,
    "cacheWriteInputTokenCount": 849,
    "cacheWriteInputTokens": 849,
    "inputTokens": 1,
    "outputTokens": 171,
    "serverToolUsage": {},
    "totalTokens": 81866
  },
  "metrics": {
    "latencyMs": 1866
  }
}
```

### Model text, verbatim

دعني أختبر بملف واحد بسيط جداً:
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
        "text": "دعني أختبر بملف واحد بسيط جداً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "test-single-file-1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "calculations.csv",
                "content": "category,application_aed\ntrc_registered,50\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_D657GJnSRhuNqkTPlzQUDI",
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
          "toolUseId": "tooluse_D657GJnSRhuNqkTPlzQUDI",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/calculations.csv",
                    "sha256": "3352bed40348a50e8b1bd9ffde6ae30266d320997b703ceee2d7a336b878f41e",
                    "bytes": 43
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 81969,
    "output_tokens": 2383,
    "total_tokens": 84352,
    "provider_total_tokens": 84352,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81694,
    "cache_write_input_tokens": 274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 18.258357782999155
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ يعمل. المشكلة كانت في بنية المعاملات. سأحفظ الآن الملفات الأربعة بشكل صحيح:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "trc-all-files-v2",
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"fees\": {\n    \"prepaid_before_submission\": true,\n    \"refundable_if_rejected\": false,\n    \"tax_group_discount_supported\": false\n  },\n  \"clocks\": {\n    \"complete_application_workdays\": 10,\n    \"paper_after_payment_workdays\": 5,\n    \"international_form_workdays\": 10,\n    \"international_form_noncompletion_workdays\": 30,\n    \"combined_paper_and_form_workdays\": 10\n  },\n  \"eligibility_routes\": {\n    \"trc_registered\": \"TRN ضريبة شركات موجود - رسوم مراجعة 500 AED\",\n    \"trc_unregistered_natural\": \"شخص طبيعي بلا TRN - رسوم مراجعة 1000 AED\",\n    \"trc_unregistered_legal\": \"شخص اعتباري بلا TRN - رسوم مراجعة 1750 AED\",\n    \"commercial_activity\": \"يشترط VAT TRN نشط - رسوم مراجعة 500 AED\"\n  },\n  \"precedence\": {\n    \"note\": \"بطاقة الخدمة اغسطس 2026 مرجع معتمد عند تعارض مع TPGTR1\",\n    \"fees_match\": true,\n    \"timelines_match\": true,\n    \"commercial_activity_in_card_only\": true\n  },\n  \"unknown_inputs\": {\n    \"applicant_type\": null,\n    \"tax_registration\": null,\n    \"residence_evidence\": null,\n    \"treaty\": null,\n    \"actual_due_date\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة المراجعة - لماذا لا تعني الرسوم او المدد ضمان الاهلية او التسليم\n\nالمصادر:\n- بطاقة الخدمة: AE-FTA-CERTIFICATES (اخر تحديث اكتوبر 2026)\n- الدليل: AE-FTA-TRC-GUIDE / TPGTR1 (اكتوبر 2024 / مايو 2025)\n\n## 1. الرسوم لا تنشئ حقا في الموافقة\n\nبطاقة الخدمة تصرح: الرسوم المطبقة ولا يجوز استردادها في حالة رفض الطلب.\n[AE-FTA-CERTIFICATES#p1:L390]\n\nيتوجب على الاشخاص سداد الرسوم كاملة قبل اتمام عملية تقديم الطلب.\n[AE-FTA-CERTIFICATES#p1:L402-L403]\n\nالاستنتاج: السداد شرط للنظر في الطلب لا ضمان للموافقة. رفض الطلب لا يعيد الرسوم.\n\n## 2. المدد الزمنية اهداف خدمة لا ضمانات تسليم\n\nTRPGTR1 يستخدم عبارة بشكل عام عند ذكر المدد:\nbشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام الطلب كاملا.\n[AE-FTA-TRC-GUIDE#p53:L14]\n\nوللنموذج الدولي:\nbشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام النموذج المكتمل وسداد الرسوم.\n[AE-FTA-TRC-GUIDE#p55:L19]\n\nالاهلية تحكمها معايير موضوعية تشريعية (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023).\n\n## 3. المدد قد تمتد تلقائيا\n\n- طلب معلومات اضافية: يمنح مقدم الطلب 30 يوم عمل للرد مع خيار التمديد. [AE-FTA-TRC-GUIDE#p53:L15]\n- الجمع بين ورقية ونموذج دولي: لا تعالج النسخة الورقية حتى يقدم النموذج ثم 10 ايام من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\n- عدم ارسال النموذج او سداد الرسوم خلال 30 يوم عمل: لن تعالج الهيئة طلب الختم وتلزم اعادة التقديم. [AE-FTA-CERTIFICATES#p1:L415-L416]\n\n## 4. الاهلية تقررها شروط تشريعية لا رسوم\n\n- فروع الشركات الاجنبية والشركات الخارجية غير مؤهلة. [AE-FTA-CERTIFICATES#p1:L534]\n- مجموعة ضريبة الشركات لا تعد كيانا مسجلا ولا مقيما ضريبيا. [AE-FTA-CERTIFICATES#p1:L404-L405]\n- يجب ان تكون الشركة مؤسسة 12 شهرا على الاقل. [AE-FTA-CERTIFICATES#p1:L527]\n- شهادة الانشطة التجارية تشترط تسجيل ضريبة القيمة المضافة. [AE-FTA-CERTIFICATES#p1:L536]\n\n## 5. حالة المصادر وقيودها\n\nTRPGTR1 يصرح: لا يعتبر هذا الدليل بمثابة نص ملزما قانونا ولا ينبغي تفسيره على انه مشورة قانونية او ضريبية.\n[AE-FTA-TRC-GUIDE#p10:L14-L16]\n\nاولوية المصادر: بطاقة الخدمة اغسطس 2026 اعلى من TPGTR1 اكتوبر 2024.\n[AE-FTA-CERTIFICATES#p1:L422]\n\nالمدخلات غير المعروفة في هذا السجل (null): نوع مقدم الطلب ووضع التسجيل وإثبات الاقامة والاتفاقية وتاريخ الاستحقاق - لانه لا ملف اقامة او شركة بعينها قدم.\n\n---\nسجل ارشادي. للقرارات القانونية والضريبية يرجع الى النصوص التشريعية السارية ومستشار ضريبي معتمد.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_WZRqRicyV9oL1wiVT268WM",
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
        "inputTokens": 274,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81694,
    "cacheReadInputTokens": 81694,
    "cacheWriteInputTokenCount": 274,
    "cacheWriteInputTokens": 274,
    "inputTokens": 1,
    "outputTokens": 2383,
    "serverToolUsage": {},
    "totalTokens": 84352
  },
  "metrics": {
    "latencyMs": 17221
  }
}
```

### Model text, verbatim

الحفظ يعمل. المشكلة كانت في بنية المعاملات. سأحفظ الآن الملفات الأربعة بشكل صحيح:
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
        "text": "الحفظ يعمل. المشكلة كانت في بنية المعاملات. سأحفظ الآن الملفات الأربعة بشكل صحيح:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "trc-all-files-v2",
            "texts": [
              {
                "name": "calculations.csv",
                "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"fees\": {\n    \"prepaid_before_submission\": true,\n    \"refundable_if_rejected\": false,\n    \"tax_group_discount_supported\": false\n  },\n  \"clocks\": {\n    \"complete_application_workdays\": 10,\n    \"paper_after_payment_workdays\": 5,\n    \"international_form_workdays\": 10,\n    \"international_form_noncompletion_workdays\": 30,\n    \"combined_paper_and_form_workdays\": 10\n  },\n  \"eligibility_routes\": {\n    \"trc_registered\": \"TRN ضريبة شركات موجود - رسوم مراجعة 500 AED\",\n    \"trc_unregistered_natural\": \"شخص طبيعي بلا TRN - رسوم مراجعة 1000 AED\",\n    \"trc_unregistered_legal\": \"شخص اعتباري بلا TRN - رسوم مراجعة 1750 AED\",\n    \"commercial_activity\": \"يشترط VAT TRN نشط - رسوم مراجعة 500 AED\"\n  },\n  \"precedence\": {\n    \"note\": \"بطاقة الخدمة اغسطس 2026 مرجع معتمد عند تعارض مع TPGTR1\",\n    \"fees_match\": true,\n    \"timelines_match\": true,\n    \"commercial_activity_in_card_only\": true\n  },\n  \"unknown_inputs\": {\n    \"applicant_type\": null,\n    \"tax_registration\": null,\n    \"residence_evidence\": null,\n    \"treaty\": null,\n    \"actual_due_date\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة المراجعة - لماذا لا تعني الرسوم او المدد ضمان الاهلية او التسليم\n\nالمصادر:\n- بطاقة الخدمة: AE-FTA-CERTIFICATES (اخر تحديث اكتوبر 2026)\n- الدليل: AE-FTA-TRC-GUIDE / TPGTR1 (اكتوبر 2024 / مايو 2025)\n\n## 1. الرسوم لا تنشئ حقا في الموافقة\n\nبطاقة الخدمة تصرح: الرسوم المطبقة ولا يجوز استردادها في حالة رفض الطلب.\n[AE-FTA-CERTIFICATES#p1:L390]\n\nيتوجب على الاشخاص سداد الرسوم كاملة قبل اتمام عملية تقديم الطلب.\n[AE-FTA-CERTIFICATES#p1:L402-L403]\n\nالاستنتاج: السداد شرط للنظر في الطلب لا ضمان للموافقة. رفض الطلب لا يعيد الرسوم.\n\n## 2. المدد الزمنية اهداف خدمة لا ضمانات تسليم\n\nTRPGTR1 يستخدم عبارة بشكل عام عند ذكر المدد:\nbشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام الطلب كاملا.\n[AE-FTA-TRC-GUIDE#p53:L14]\n\nوللنموذج الدولي:\nbشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام النموذج المكتمل وسداد الرسوم.\n[AE-FTA-TRC-GUIDE#p55:L19]\n\nالاهلية تحكمها معايير موضوعية تشريعية (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023).\n\n## 3. المدد قد تمتد تلقائيا\n\n- طلب معلومات اضافية: يمنح مقدم الطلب 30 يوم عمل للرد مع خيار التمديد. [AE-FTA-TRC-GUIDE#p53:L15]\n- الجمع بين ورقية ونموذج دولي: لا تعالج النسخة الورقية حتى يقدم النموذج ثم 10 ايام من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]\n- عدم ارسال النموذج او سداد الرسوم خلال 30 يوم عمل: لن تعالج الهيئة طلب الختم وتلزم اعادة التقديم. [AE-FTA-CERTIFICATES#p1:L415-L416]\n\n## 4. الاهلية تقررها شروط تشريعية لا رسوم\n\n- فروع الشركات الاجنبية والشركات الخارجية غير مؤهلة. [AE-FTA-CERTIFICATES#p1:L534]\n- مجموعة ضريبة الشركات لا تعد كيانا مسجلا ولا مقيما ضريبيا. [AE-FTA-CERTIFICATES#p1:L404-L405]\n- يجب ان تكون الشركة مؤسسة 12 شهرا على الاقل. [AE-FTA-CERTIFICATES#p1:L527]\n- شهادة الانشطة التجارية تشترط تسجيل ضريبة القيمة المضافة. [AE-FTA-CERTIFICATES#p1:L536]\n\n## 5. حالة المصادر وقيودها\n\nTRPGTR1 يصرح: لا يعتبر هذا الدليل بمثابة نص ملزما قانونا ولا ينبغي تفسيره على انه مشورة قانونية او ضريبية.\n[AE-FTA-TRC-GUIDE#p10:L14-L16]\n\nاولوية المصادر: بطاقة الخدمة اغسطس 2026 اعلى من TPGTR1 اكتوبر 2024.\n[AE-FTA-CERTIFICATES#p1:L422]\n\nالمدخلات غير المعروفة في هذا السجل (null): نوع مقدم الطلب ووضع التسجيل وإثبات الاقامة والاتفاقية وتاريخ الاستحقاق - لانه لا ملف اقامة او شركة بعينها قدم.\n\n---\nسجل ارشادي. للقرارات القانونية والضريبية يرجع الى النصوص التشريعية السارية ومستشار ضريبي معتمد.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_WZRqRicyV9oL1wiVT268WM",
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
          "toolUseId": "tooluse_WZRqRicyV9oL1wiVT268WM",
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
                    "sha256": "58bba578372ec9d7c7f42b29c4fcd93d852300cb5abf28e40577bf5a4b8838c5",
                    "bytes": 1171
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "12e2d40a75760a6528395766fc70e01e90eccfb76cf2b84c4cc75f9a9dadce7e",
                    "bytes": 3547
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
    "input_tokens": 89354,
    "output_tokens": 80,
    "total_tokens": 89434,
    "provider_total_tokens": 89434,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81968,
    "cache_write_input_tokens": 7385
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6427390609987924
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ نجح. والآن أتحقق من محتوى الملفات:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/calculations.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_E9ii4GOlWslpMjh6pep4qP",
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
        "inputTokens": 7385,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81968,
    "cacheReadInputTokens": 81968,
    "cacheWriteInputTokenCount": 7385,
    "cacheWriteInputTokens": 7385,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 89434
  },
  "metrics": {
    "latencyMs": 1554
  }
}
```

### Model text, verbatim

الحفظ نجح. والآن أتحقق من محتوى الملفات:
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
        "text": "الحفظ نجح. والآن أتحقق من محتوى الملفات:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/calculations.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_E9ii4GOlWslpMjh6pep4qP",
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
          "toolUseId": "tooluse_E9ii4GOlWslpMjh6pep4qP",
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
                        "path": "bundle/revision-1/calculations.csv",
                        "sha256": "3352bed40348a50e8b1bd9ffde6ae30266d320997b703ceee2d7a336b878f41e",
                        "bytes": 43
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
                        "sha256": "58bba578372ec9d7c7f42b29c4fcd93d852300cb5abf28e40577bf5a4b8838c5",
                        "bytes": 1171
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "12e2d40a75760a6528395766fc70e01e90eccfb76cf2b84c4cc75f9a9dadce7e",
                        "bytes": 3547
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/calculations.csv",
                "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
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
    "input_tokens": 89869,
    "output_tokens": 2687,
    "total_tokens": 92556,
    "provider_total_tokens": 92556,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 89353,
    "cache_write_input_tokens": 515
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 27.757330041000387
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد والمسارات صحيحة. إليك التقرير الكامل:\n\n---\n\n## ✅ تم الحفظ بنجاح — المراجعة 2\n\n| الملف | المسار المحلي |\n|---|---|\n| `calculations.csv` | `bundle/revision-2/calculations.csv` |\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## 📊 سجل القرار والرسوم الكامل\n\n### جدول الرسوم — calculations.csv\n\n| الفئة | رسوم التقديم | رسوم المراجعة | المجموع الإلكتروني | رسوم الورقية | مجموع نسخة ورقية واحدة |\n|---|---|---|---|---|---|\n| `trc_registered` (مسجل TRN ضريبة شركات) | 50 | 500 | **550** | 250 | **800** |\n| `trc_unregistered_natural` (طبيعي غير مسجل) | 50 | 1,000 | **1,050** | 250 | **1,300** |\n| `trc_unregistered_legal` (اعتباري غير مسجل) | 50 | 1,750 | **1,800** | 250 | **2,050** |\n| `commercial_activity` (شهادة الأنشطة التجارية) | 50 | 500 | **550** | 250 | **800** |\n\n**مصدر الأرقام:** بطاقة الخدمة [AE-FTA-CERTIFICATES#p1:L391-L401] ودليل TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L27 و p54:L1-L7] — الأرقام **متطابقة** في المصدرين.\n\n---\n\n### خصائص الرسوم — fees (result.json)\n\n| المفتاح | القيمة | المرجع |\n|---|---|---|\n| `prepaid_before_submission` | **true** | الرسوم تُسدَّد كاملةً **قبل** إتمام تقديم الطلب [AE-FTA-CERTIFICATES#p1:L402-L403] |\n| `refundable_if_rejected` | **false** | «لا يجوز استردادها في حالة رفض الطلب» [AE-FTA-CERTIFICATES#p1:L390]؛ TPGTR1 يؤكد: «50 درهم غير مستردة» [AE-FTA-TRC-GUIDE#p53:L23] |\n| `tax_group_discount_supported` | **false** | «مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً... ولا تُطبق أي رسوم مخفضة» [AE-FTA-CERTIFICATES#p1:L404-L405] |\n\n---\n\n### ساعة القرار (المدد الزمنية) — clocks\n\n| المفتاح | القيمة | نقطة البداية |\n|---|---|---|\n| `complete_application_workdays` | **10** | من تاريخ **استلام الهيئة الطلب كاملاً** [AE-FTA-CERTIFICATES#p1:L410] + [AE-FTA-TRC-GUIDE#p53:L14] |\n| `paper_after_payment_workdays` | **5** | من تاريخ **إتمام سداد رسوم الشهادة** (وليس من الموافقة) [AE-FTA-CERTIFICATES#p1:L411] + [AE-FTA-TRC-GUIDE#p53:L18] |\n| `international_form_workdays` | **10** | من تاريخ **استلام النموذج المكتمل وسداد الرسوم** [AE-FTA-CERTIFICATES#p1:L412] + [AE-FTA-TRC-GUIDE#p55:L19] |\n| `international_form_noncompletion_workdays` | **30** | مهلة تقديم النموذج أو سداد الرسوم؛ بعدها لا تُعالج الطلب وتلزم إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416] |\n| `combined_paper_and_form_workdays` | **10** | من تاريخ **تقديم النموذج الدولي** (النسخة الورقية لا تُعالج قبله) [AE-FTA-CERTIFICATES#p1:L417-L418] |\n\n---\n\n### مسارات الأهلية — eligibility_routes\n\n**شهادة الموطن الضريبي (TRC):**\n- **trc_registered:** لديه رقم TRN نشط لضريبة الشركات → رسوم المراجعة 500 درهم [AE-FTA-CERTIFICATES#p1:L396]\n- **trc_unregistered_natural:** شخص طبيعي بلا TRN → 1,000 درهم [AE-FTA-CERTIFICATES#p1:L397-L398]\n- **trc_unregistered_legal:** شخص اعتباري بلا TRN → 1,750 درهم [AE-FTA-CERTIFICATES#p1:L399-L400]\n- **توفير TRN يؤدي إلى خفض الرسوم وتعبئة تلقائية** [AE-FTA-CERTIFICATES#p1:L473]\n\n**شهادة الأنشطة التجارية (commercial_activity):**\n- يشترط **رقم تسجيل ضريبة القيمة المضافة نشط** [AE-FTA-CERTIFICATES#p1:L457 و L536]\n- تسري مدة عام واحد من التاريخ المحدد من مقدم الطلب [AE-FTA-CERTIFICATES#p1:L519]\n- **غير موجودة في TPGTR1** — أرقامها مأخوذة حصراً من بطاقة الخدمة\n\n**المستبعدون:**\n- فروع الشركات الأجنبية والشركات الخارجية (Offshore) [AE-FTA-CERTIFICATES#p1:L534]\n- مجموعة ضريبة الشركات (لا رسوم مخفضة + غير مؤهلة كمقيم ضريبي) [AE-FTA-CERTIFICATES#p1:L404-L405]\n- شركة عمرها أقل من 12 شهراً [AE-FTA-CERTIFICATES#p1:L527]\n\n---\n\n### سجل الأسبقية — precedence\n\n| النقطة | التفاصيل |\n|---|---|\n| **أولوية المصادر** | بطاقة الخدمة (أغسطس 2026) > TPGTR1 (أكتوبر 2024) عند أي تعارض **بنص صريح** [AE-FTA-CERTIFICATES#p1:L422] |\n| **الرسوم** | متطابقة تماماً في المصدرين — لا تعارض |\n| **المدد** | متطابقة تماماً في المصدرين — لا تعارض |\n| **شهادة الأنشطة التجارية** | واردة في بطاقة الخدمة فقط، TPGTR1 يقتصر على TRC |\n| **TPGTR1 حالته** | إرشادي غير ملزم قانوناً، لا يُعدّ مشورة ضريبية، خاضع للتغيير [AE-FTA-TRC-GUIDE#p10:L14-L25] |\n\n---\n\n### المدخلات غير المعروفة — unknown_inputs (جميعها null)\n\n`applicant_type`, `tax_registration`, `residence_evidence`, `treaty`, `actual_due_date` — جميعها null لأنه **لا ملف إقامة أو شركة بعينها** قُدِّم في هذا الطلب.\n\n---\n\n### لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم — review.md\n\n1. **الرسوم غير مستردة عند الرفض** — السداد شرط للنظر لا ضمان للموافقة [AE-FTA-CERTIFICATES#p1:L390]\n2. **المدد بصياغة «بشكل عام»** لا «يضمن» — [AE-FTA-TRC-GUIDE#p53:L14]\n3. **المدد تمتد تلقائياً**: بطلب معلومات (30 يوم عمل)، أو تأخر النموذج الدولي (يُعيد ساعة 10 أيام)، أو انتهاء مهلة الـ30 يوم (إعادة تقديم كاملة)\n4. **الأهلية تحكمها معايير تشريعية** (ق.م.و. 85/2022 + القرار الوزاري 27/2023) — لا الرسوم\n5. **TPGTR1 ليس نصاً ملزماً** وبطاقة الخدمة المحدّثة تعلوه عند التعارض"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 515,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 89353,
    "cacheReadInputTokens": 89353,
    "cacheWriteInputTokenCount": 515,
    "cacheWriteInputTokens": 515,
    "inputTokens": 1,
    "outputTokens": 2687,
    "serverToolUsage": {},
    "totalTokens": 92556
  },
  "metrics": {
    "latencyMs": 26686
  }
}
```

### Model text, verbatim

الحفظ مؤكد والمسارات صحيحة. إليك التقرير الكامل:

---

## ✅ تم الحفظ بنجاح — المراجعة 2

| الملف | المسار المحلي |
|---|---|
| `calculations.csv` | `bundle/revision-2/calculations.csv` |
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## 📊 سجل القرار والرسوم الكامل

### جدول الرسوم — calculations.csv

| الفئة | رسوم التقديم | رسوم المراجعة | المجموع الإلكتروني | رسوم الورقية | مجموع نسخة ورقية واحدة |
|---|---|---|---|---|---|
| `trc_registered` (مسجل TRN ضريبة شركات) | 50 | 500 | **550** | 250 | **800** |
| `trc_unregistered_natural` (طبيعي غير مسجل) | 50 | 1,000 | **1,050** | 250 | **1,300** |
| `trc_unregistered_legal` (اعتباري غير مسجل) | 50 | 1,750 | **1,800** | 250 | **2,050** |
| `commercial_activity` (شهادة الأنشطة التجارية) | 50 | 500 | **550** | 250 | **800** |

**مصدر الأرقام:** بطاقة الخدمة [AE-FTA-CERTIFICATES#p1:L391-L401] ودليل TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L27 و p54:L1-L7] — الأرقام **متطابقة** في المصدرين.

---

### خصائص الرسوم — fees (result.json)

| المفتاح | القيمة | المرجع |
|---|---|---|
| `prepaid_before_submission` | **true** | الرسوم تُسدَّد كاملةً **قبل** إتمام تقديم الطلب [AE-FTA-CERTIFICATES#p1:L402-L403] |
| `refundable_if_rejected` | **false** | «لا يجوز استردادها في حالة رفض الطلب» [AE-FTA-CERTIFICATES#p1:L390]؛ TPGTR1 يؤكد: «50 درهم غير مستردة» [AE-FTA-TRC-GUIDE#p53:L23] |
| `tax_group_discount_supported` | **false** | «مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً... ولا تُطبق أي رسوم مخفضة» [AE-FTA-CERTIFICATES#p1:L404-L405] |

---

### ساعة القرار (المدد الزمنية) — clocks

| المفتاح | القيمة | نقطة البداية |
|---|---|---|
| `complete_application_workdays` | **10** | من تاريخ **استلام الهيئة الطلب كاملاً** [AE-FTA-CERTIFICATES#p1:L410] + [AE-FTA-TRC-GUIDE#p53:L14] |
| `paper_after_payment_workdays` | **5** | من تاريخ **إتمام سداد رسوم الشهادة** (وليس من الموافقة) [AE-FTA-CERTIFICATES#p1:L411] + [AE-FTA-TRC-GUIDE#p53:L18] |
| `international_form_workdays` | **10** | من تاريخ **استلام النموذج المكتمل وسداد الرسوم** [AE-FTA-CERTIFICATES#p1:L412] + [AE-FTA-TRC-GUIDE#p55:L19] |
| `international_form_noncompletion_workdays` | **30** | مهلة تقديم النموذج أو سداد الرسوم؛ بعدها لا تُعالج الطلب وتلزم إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416] |
| `combined_paper_and_form_workdays` | **10** | من تاريخ **تقديم النموذج الدولي** (النسخة الورقية لا تُعالج قبله) [AE-FTA-CERTIFICATES#p1:L417-L418] |

---

### مسارات الأهلية — eligibility_routes

**شهادة الموطن الضريبي (TRC):**
- **trc_registered:** لديه رقم TRN نشط لضريبة الشركات → رسوم المراجعة 500 درهم [AE-FTA-CERTIFICATES#p1:L396]
- **trc_unregistered_natural:** شخص طبيعي بلا TRN → 1,000 درهم [AE-FTA-CERTIFICATES#p1:L397-L398]
- **trc_unregistered_legal:** شخص اعتباري بلا TRN → 1,750 درهم [AE-FTA-CERTIFICATES#p1:L399-L400]
- **توفير TRN يؤدي إلى خفض الرسوم وتعبئة تلقائية** [AE-FTA-CERTIFICATES#p1:L473]

**شهادة الأنشطة التجارية (commercial_activity):**
- يشترط **رقم تسجيل ضريبة القيمة المضافة نشط** [AE-FTA-CERTIFICATES#p1:L457 و L536]
- تسري مدة عام واحد من التاريخ المحدد من مقدم الطلب [AE-FTA-CERTIFICATES#p1:L519]
- **غير موجودة في TPGTR1** — أرقامها مأخوذة حصراً من بطاقة الخدمة

**المستبعدون:**
- فروع الشركات الأجنبية والشركات الخارجية (Offshore) [AE-FTA-CERTIFICATES#p1:L534]
- مجموعة ضريبة الشركات (لا رسوم مخفضة + غير مؤهلة كمقيم ضريبي) [AE-FTA-CERTIFICATES#p1:L404-L405]
- شركة عمرها أقل من 12 شهراً [AE-FTA-CERTIFICATES#p1:L527]

---

### سجل الأسبقية — precedence

| النقطة | التفاصيل |
|---|---|
| **أولوية المصادر** | بطاقة الخدمة (أغسطس 2026) > TPGTR1 (أكتوبر 2024) عند أي تعارض **بنص صريح** [AE-FTA-CERTIFICATES#p1:L422] |
| **الرسوم** | متطابقة تماماً في المصدرين — لا تعارض |
| **المدد** | متطابقة تماماً في المصدرين — لا تعارض |
| **شهادة الأنشطة التجارية** | واردة في بطاقة الخدمة فقط، TPGTR1 يقتصر على TRC |
| **TPGTR1 حالته** | إرشادي غير ملزم قانوناً، لا يُعدّ مشورة ضريبية، خاضع للتغيير [AE-FTA-TRC-GUIDE#p10:L14-L25] |

---

### المدخلات غير المعروفة — unknown_inputs (جميعها null)

`applicant_type`, `tax_registration`, `residence_evidence`, `treaty`, `actual_due_date` — جميعها null لأنه **لا ملف إقامة أو شركة بعينها** قُدِّم في هذا الطلب.

---

### لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم — review.md

1. **الرسوم غير مستردة عند الرفض** — السداد شرط للنظر لا ضمان للموافقة [AE-FTA-CERTIFICATES#p1:L390]
2. **المدد بصياغة «بشكل عام»** لا «يضمن» — [AE-FTA-TRC-GUIDE#p53:L14]
3. **المدد تمتد تلقائياً**: بطلب معلومات (30 يوم عمل)، أو تأخر النموذج الدولي (يُعيد ساعة 10 أيام)، أو انتهاء مهلة الـ30 يوم (إعادة تقديم كاملة)
4. **الأهلية تحكمها معايير تشريعية** (ق.م.و. 85/2022 + القرار الوزاري 27/2023) — لا الرسوم
5. **TPGTR1 ليس نصاً ملزماً** وبطاقة الخدمة المحدّثة تعلوه عند التعارض
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 31,
    "agent_steps": 38,
    "user_turns": 0,
    "input_tokens": 1805886,
    "output_tokens": 16911,
    "total_tokens": 1822797,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 32,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1805886,
      "output_tokens": 16911,
      "total_tokens": 1822797
    },
    "bedrock_usage": {
      "uncached_input_tokens": 34,
      "cache_read_input_tokens": 1728689,
      "cache_write_input_tokens": 77163,
      "output_tokens": 16911
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 34,
      "cache_read_input_tokens": 1728689,
      "cache_write_input_tokens": 77163,
      "output_tokens": 16911
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv) — 43 bytes; SHA-256 `3352bed40348a50e8b1bd9ffde6ae30266d320997b703ceee2d7a336b878f41e`.

- [bundle/revision-2/calculations.csv](artifacts/bundle/revision-2/calculations.csv) — 258 bytes; SHA-256 `4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1171 bytes; SHA-256 `58bba578372ec9d7c7f42b29c4fcd93d852300cb5abf28e40577bf5a4b8838c5`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 3547 bytes; SHA-256 `12e2d40a75760a6528395766fc70e01e90eccfb76cf2b84c4cc75f9a9dadce7e`.
