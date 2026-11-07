# Exact Bedrock Converse walkthrough — GOV-TA-QA-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-007-ar",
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
    "conditions_sha256": "ccc61b6fb8fc1c4a056253096f4493aba096a5cefb942ce9fc1364d9c4adc521",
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
        "text": "صمّم جدول فرز للشكاوى الصحية في قطر اعتماداً على بطاقتي مركز الاتصال والتحقيق في الممارسات المهنية. أريده للموظف الذي يجهز المتطلبات ويشرح حدود كل مسار، وليس لتشخيص حالة أو تقديم شكوى فعلية. احفظ result.json بمفاتيح contact_center,professional_investigation,decision_rules,nodes,unknown_inputs. contact_center يحتوي published_days,published_extra_minutes أعداداً وfirst_degree_representation_allowed قيمة منطقية. professional_investigation يحتوي published_days,published_extra_hours,inactivity_closure_days أعداداً وfinancial_compensation_in_scope,concurrent_other_authority_case_allowed,third_party_documents_publicly_shareable قيماً منطقية. decision_rules يشرح شروط اختيار المسار والأدلة المشروطة والنتائج ومن يستلمها. unknown_inputs يحتوي complaint_subject,relationship,patient_capacity,other_authority_proceeding,medical_report بقيم null. اكتب review.md يفرق قبول الشكوى من نتيجة التحقيق ومن طلب التعويض، ويشرح كيف تفهم المدد المعروضة. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13410,
    "output_tokens": 53,
    "total_tokens": 13463,
    "provider_total_tokens": 13463,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 702
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7062694619999093
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_IyvEulVnqi3ZWmatYOZIS8",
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
        "inputTokens": 702,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 702,
    "cacheWriteInputTokens": 702,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13463
  },
  "metrics": {
    "latencyMs": 1004
  }
}
```

### Model text, verbatim

سأبدأ بفحص الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_IyvEulVnqi3ZWmatYOZIS8",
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
          "toolUseId": "tooluse_IyvEulVnqi3ZWmatYOZIS8",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-HEALTH-COMPLAINT",
                    "title": "تقديم شكوى ضد الممارسات الصحية",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B4%D9%83%D9%88%D9%89-%D8%B6%D8%AF-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9/677697f1d1b763781e712431",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:41.664086+00:00",
                    "sha256": "9ca3c2be9f5af14397729b388521f2a99698520988c43c05cdec606554adac3f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      57
                    ]
                  },
                  {
                    "document_id": "QA-HEALTH-INVESTIGATION",
                    "title": "التحقيق في الممارسات المهنية للممارسين الصحيين",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A7%D9%84%D8%AA%D8%AD%D9%82%D9%8A%D9%82-%D9%81%D9%8A-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D9%8A%D9%86-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D9%8A%D9%86-%D8%B4%D9%83%D8%A7%D9%88%D9%89-%D8%A3%D9%88-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A7%D8%AA-%D9%85%D8%B1%D8%B6%D9%8A%D8%A9-%D8%A3%D9%88-%D8%A5%D8%B9%D9%84%D8%A7%D9%86%D8%A7%D8%AA/677697f3d1b763781e712435",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:41.782137+00:00",
                    "sha256": "f0a453e401126dfe4b318e6054687d27dd14f96a343113a84065940a7f920dda",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      61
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
    "input_tokens": 14373,
    "output_tokens": 108,
    "total_tokens": 14481,
    "provider_total_tokens": 14481,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13407,
    "cache_write_input_tokens": 965
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9308668539997598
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
              "document_id": "QA-HEALTH-COMPLAINT",
              "page": 1,
              "start_line": 1,
              "max_lines": 57
            },
            "name": "read_document",
            "toolUseId": "tooluse_6ptDfl1LewiGGaRwVgdAtw",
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
        "inputTokens": 965,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13407,
    "cacheReadInputTokens": 13407,
    "cacheWriteInputTokenCount": 965,
    "cacheWriteInputTokens": 965,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 14481
  },
  "metrics": {
    "latencyMs": 1193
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
            "document_id": "QA-HEALTH-COMPLAINT",
            "page": 1,
            "start_line": 1,
            "max_lines": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_6ptDfl1LewiGGaRwVgdAtw",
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
          "toolUseId": "tooluse_6ptDfl1LewiGGaRwVgdAtw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HEALTH-COMPLAINT",
                  "title": "تقديم شكوى ضد الممارسات الصحية",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B4%D9%83%D9%88%D9%89-%D8%B6%D8%AF-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9/677697f1d1b763781e712431",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:41.664086+00:00",
                  "sha256": "9ca3c2be9f5af14397729b388521f2a99698520988c43c05cdec606554adac3f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    57
                  ]
                },
                "page": 1,
                "total_lines": 57,
                "start_line": 1,
                "end_line": 57,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B4%D9%83%D9%88%D9%89-%D8%B6%D8%AF-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9/677697f1d1b763781e712431#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab09bf2726b009169cbf8>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/67751fc14dd1c350421dc5e3>"
                  },
                  {
                    "line": 19,
                    "text": "تقديم شكوى ضد الممارسات الصحية"
                  },
                  {
                    "line": 20,
                    "text": "تقديم شكوى ضد الممارسات الصحية"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 2, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى معالجة الشكاوى المتعلقة بخدمات القطاع الصحي الحكومي والخاص."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. رقم البطاقة الصحية."
                  },
                  {
                    "line": 30,
                    "text": "2. صورة من البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. صورة من جواز السفر ( لزائري الدولة )"
                  },
                  {
                    "line": 32,
                    "text": "4. تقرير صحي حديث (في حال كانت الشكوى طبية)"
                  },
                  {
                    "line": 33,
                    "text": "5. رقم القومسيون الطبي إذا كانت الشكوى متعلقة بخدمات القومسيون الطبي."
                  },
                  {
                    "line": 34,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 35,
                    "text": "1. أن تكون الشكوى مرتبطة بنطاق القطاع الصحي."
                  },
                  {
                    "line": 36,
                    "text": "2. ألا تكون الشكوى مقدمة نيابة عن شخص آخر (ما عدا القرابة من الدرجة الأولى)."
                  },
                  {
                    "line": 37,
                    "text": "3. أن تكون جدية وتستند إلى الأسس الموضوعية."
                  },
                  {
                    "line": 38,
                    "text": "4. استيفاء صاحب الشكوى للبيانات والوثائق المطلوبة من قبل فريق مركز الاتصال الصحي الحكومي."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "مجانية"
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "الخط الساخن: 16000"
                  },
                  {
                    "line": 43,
                    "text": "البريد الالكتروني: ghcc@moph.gov.qa"
                  },
                  {
                    "line": 44,
                    "text": "رابط الموقع الالكتروني:"
                  },
                  {
                    "line": 45,
                    "text": "Ministry of Public / Health - مركز الاتصال الصحي الحكومي (moph.gov.qa) <https://www.moph.gov.qa/arabic/OurServices/eservices/Pages/Governmental-Health-Communication-Center.aspx>"
                  },
                  {
                    "line": 46,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 47,
                    "text": "22 يوم و 40 دقيقة عمل"
                  },
                  {
                    "line": 48,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 49,
                    "text": "لا"
                  },
                  {
                    "line": 50,
                    "text": "نعم"
                  },
                  {
                    "line": 51,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 52,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 53,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 54,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 55,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 56,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 57,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 16971,
    "output_tokens": 108,
    "total_tokens": 17079,
    "provider_total_tokens": 17079,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14372,
    "cache_write_input_tokens": 2598
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.178857273000176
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
              "document_id": "QA-HEALTH-INVESTIGATION",
              "max_lines": 61,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_ChNI4iUwlM6RNltlq4xWy9",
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
        "inputTokens": 2598,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14372,
    "cacheReadInputTokens": 14372,
    "cacheWriteInputTokenCount": 2598,
    "cacheWriteInputTokens": 2598,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 17079
  },
  "metrics": {
    "latencyMs": 1442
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
            "document_id": "QA-HEALTH-INVESTIGATION",
            "max_lines": 61,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_ChNI4iUwlM6RNltlq4xWy9",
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
          "toolUseId": "tooluse_ChNI4iUwlM6RNltlq4xWy9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HEALTH-INVESTIGATION",
                  "title": "التحقيق في الممارسات المهنية للممارسين الصحيين",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A7%D9%84%D8%AA%D8%AD%D9%82%D9%8A%D9%82-%D9%81%D9%8A-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D9%8A%D9%86-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D9%8A%D9%86-%D8%B4%D9%83%D8%A7%D9%88%D9%89-%D8%A3%D9%88-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A7%D8%AA-%D9%85%D8%B1%D8%B6%D9%8A%D8%A9-%D8%A3%D9%88-%D8%A5%D8%B9%D9%84%D8%A7%D9%86%D8%A7%D8%AA/677697f3d1b763781e712435",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:41.782137+00:00",
                  "sha256": "f0a453e401126dfe4b318e6054687d27dd14f96a343113a84065940a7f920dda",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    61
                  ]
                },
                "page": 1,
                "total_lines": 61,
                "start_line": 1,
                "end_line": 61,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A7%D9%84%D8%AA%D8%AD%D9%82%D9%8A%D9%82-%D9%81%D9%8A-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D9%8A%D9%86-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D9%8A%D9%86-%D8%B4%D9%83%D8%A7%D9%88%D9%89-%D8%A3%D9%88-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A7%D8%AA-%D9%85%D8%B1%D8%B6%D9%8A%D8%A9-%D8%A3%D9%88-%D8%A5%D8%B9%D9%84%D8%A7%D9%86%D8%A7%D8%AA/677697f3d1b763781e712435#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab09bf2726b009169cbf8>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/67751fc14dd1c350421dc5e3>"
                  },
                  {
                    "line": 19,
                    "text": "التحقيق في الممارسات المهني..."
                  },
                  {
                    "line": 20,
                    "text": "التحقيق في الممارسات المهنية للممارسين الصحيين (شكاوى أو إجازات مرضية أو إعلانات)"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 2, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى التحقيق في الشكاوى المقدمة من المتعاملين (أفراد أو مؤسسات) ضد الممارسين الصحيين والمنشآت الصحية، وكذلك الإعلانات المخالفة المنشورة عبر وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 26,
                    "text": "التي تخالف التعاميم والسياسات ذات الصلة. حيث تتضمن الخدمة تقييم خطورة تلك الممارسات، وتصعيد الشكاوى عند الحاجة، وحلها باتخاذ الإجراءات اللازمة بالتعاون مع الجهات المختصة في"
                  },
                  {
                    "line": 27,
                    "text": "الوزارة."
                  },
                  {
                    "line": 28,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 29,
                    "text": "تقليدية ,رقمية غير مكتملة"
                  },
                  {
                    "line": 30,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 31,
                    "text": "1. نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي."
                  },
                  {
                    "line": 32,
                    "text": "2. معلومات للتواصل مع المشتكي أو المريض: رقم الهاتف والبريد الإلكتروني."
                  },
                  {
                    "line": 33,
                    "text": "3. صورة من البطاقة الشخصية القطرية للمشتكي والمريض."
                  },
                  {
                    "line": 34,
                    "text": "4. أي صور أو مستندات أو معلومات إضافية يمكن تقديمها من قبل المشتكي (اختياري)."
                  },
                  {
                    "line": 35,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 36,
                    "text": "1. يجب أن تكون الشكوى مكتوبة."
                  },
                  {
                    "line": 37,
                    "text": "2. أن تكون الشكوى/البلاغ ضمن نطاق عمل الإدارة وذات طبيعة طبية/صحية."
                  },
                  {
                    "line": 38,
                    "text": "3. ألا تكون منظورة أمام أي جهة حكومية أخرى (كالسلطات الأمنية أو القضائية في الدولة) سواءً تم تقديمها قبل أو أثناء التحقيق فيها من قبل الكفاءة المهنية."
                  },
                  {
                    "line": 39,
                    "text": "4. ألا تكون متعلقة بالأمور المادية/المالية كالمطالبة بالتعويض المادي أو استرجاع تكاليف العلاج."
                  },
                  {
                    "line": 40,
                    "text": "5. ألا يكون الإجراء محل الشكوى قديم ويصعب التحقيق فيها حسب رأي المختصين في المجال."
                  },
                  {
                    "line": 41,
                    "text": "6. يجب تحديد الجهة المشتكى عليها."
                  },
                  {
                    "line": 42,
                    "text": "7. التعاون مع موظف الكفاءة المهنية المسؤول عن الشكوى من خلال الرد على جميع الاستيضاحات المطلوبة أثناء إجراءات التحقيق، حيث قد تُغلق الشكوى في حال مرور 90 يومًا دون تعاون من المشتكي"
                  },
                  {
                    "line": 43,
                    "text": "8. الالتزام عند تحديد موعد للمريض مع الخبراء للفحص أو المقابلة حيث إنه وفي حال عدم الالتزام قد يترتب على ذلك إغلاق الشكوى."
                  },
                  {
                    "line": 44,
                    "text": "9. عند انتهاء إجراءات التحقيق فإن النتائج تسلم للمريض فقط أو من ينوب عنه في حال كان المريض قاصراً أو فاقد الأهلية."
                  },
                  {
                    "line": 45,
                    "text": "10. لا يتم مشاركة أي مستندات تم الحصول عليها من طرف ثالث أثناء إجراءات التحقيق إلا مع الجهات الرسمية في الدولة (الجهات الأمنية / القضائية)."
                  },
                  {
                    "line": 46,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 47,
                    "text": "مجانية"
                  },
                  {
                    "line": 48,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 49,
                    "text": "FTP@moph.gov.qa"
                  },
                  {
                    "line": 50,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 51,
                    "text": "177 يوم و2 ساعة عمل"
                  },
                  {
                    "line": 52,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 53,
                    "text": "لا"
                  },
                  {
                    "line": 54,
                    "text": "نعم"
                  },
                  {
                    "line": 55,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 56,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 57,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 58,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 59,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 60,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 61,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 20680,
    "output_tokens": 67,
    "total_tokens": 20747,
    "provider_total_tokens": 20747,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16970,
    "cache_write_input_tokens": 3709
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2254526739998255
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لديّ كل البيانات. الآن سأبني الملفين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_audMcUuv1NdkPGYP7Ao8VH",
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
        "inputTokens": 3709,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16970,
    "cacheReadInputTokens": 16970,
    "cacheWriteInputTokenCount": 3709,
    "cacheWriteInputTokens": 3709,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 20747
  },
  "metrics": {
    "latencyMs": 1539
  }
}
```

### Model text, verbatim

ممتاز، لديّ كل البيانات. الآن سأبني الملفين وأحفظهما معاً.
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
        "text": "ممتاز، لديّ كل البيانات. الآن سأبني الملفين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_audMcUuv1NdkPGYP7Ao8VH",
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
          "toolUseId": "tooluse_audMcUuv1NdkPGYP7Ao8VH",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20784,
    "output_tokens": 7609,
    "total_tokens": 28393,
    "provider_total_tokens": 28393,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20679,
    "cache_write_input_tokens": 104
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 65.35528229400006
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
              "request_id": "qatar-health-triage-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": {
                    "contact_center": {
                      "published_days": 22,
                      "published_extra_minutes": 40,
                      "first_degree_representation_allowed": true,
                      "_notes": {
                        "published_days_source": "QA-HEALTH-COMPLAINT#p1:L47",
                        "first_degree_source": "QA-HEALTH-COMPLAINT#p1:L36",
                        "cost": "مجانية",
                        "channel": "رقمية غير مكتملة",
                        "hotline": "16000",
                        "email": "ghcc@moph.gov.qa"
                      }
                    },
                    "professional_investigation": {
                      "published_days": 177,
                      "published_extra_hours": 2,
                      "inactivity_closure_days": 90,
                      "financial_compensation_in_scope": false,
                      "concurrent_other_authority_case_allowed": false,
                      "third_party_documents_publicly_shareable": false,
                      "_notes": {
                        "published_days_source": "QA-HEALTH-INVESTIGATION#p1:L51",
                        "inactivity_closure_source": "QA-HEALTH-INVESTIGATION#p1:L42",
                        "financial_scope_source": "QA-HEALTH-INVESTIGATION#p1:L39",
                        "concurrent_source": "QA-HEALTH-INVESTIGATION#p1:L38",
                        "third_party_source": "QA-HEALTH-INVESTIGATION#p1:L45",
                        "cost": "مجانية",
                        "channels": "تقليدية، رقمية غير مكتملة",
                        "email": "FTP@moph.gov.qa"
                      }
                    },
                    "decision_rules": {
                      "description": "قواعد فرز الشكوى الصحية بين مسار مركز الاتصال ومسار التحقيق في الممارسات المهنية. لا تُنفّذ معاملة حكومية.",
                      "path_A_contact_center": {
                        "label": "مسار أ — مركز الاتصال الصحي الحكومي",
                        "trigger": "شكوى متعلقة بخدمات القطاع الصحي الحكومي أو الخاص بشكل عام",
                        "required_documents_for_employee": [
                          "رقم البطاقة الصحية",
                          "صورة من البطاقة الشخصية القطرية للمشتكي",
                          "صورة من جواز السفر — للزائرين فقط",
                          "تقرير صحي حديث — إذا كانت الشكوى طبية (مشروط)",
                          "رقم القومسيون الطبي — إذا كانت الشكوى عن خدمات القومسيون (مشروط)"
                        ],
                        "eligibility_conditions": [
                          "الشكوى مرتبطة بنطاق القطاع الصحي",
                          "مقدمة من صاحب الشأن مباشرة أو من قريب من الدرجة الأولى فقط",
                          "الشكوى جدية وتستند إلى أسس موضوعية",
                          "استيفاء البيانات والوثائق المطلوبة من فريق مركز الاتصال"
                        ],
                        "outcome_recipient": "مقدم الشكوى (غير محدد صراحة في الوثيقة)",
                        "published_time": "22 يوم و40 دقيقة عمل",
                        "source": "QA-HEALTH-COMPLAINT#p1:L25-L47"
                      },
                      "path_B_professional_investigation": {
                        "label": "مسار ب — التحقيق في الممارسات المهنية",
                        "trigger": "شكوى ضد ممارس صحي أو منشأة صحية بعينها، أو إعلانات مخالفة للتعاميم والسياسات",
                        "required_documents_for_employee": [
                          "نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي)",
                          "رقم هاتف وبريد إلكتروني للمشتكي والمريض",
                          "صورة من البطاقة الشخصية القطرية للمشتكي والمريض",
                          "صور أو مستندات أو معلومات إضافية (اختياري)"
                        ],
                        "eligibility_conditions": [
                          "الشكوى مكتوبة",
                          "ضمن نطاق عمل الإدارة وذات طبيعة طبية/صحية",
                          "غير منظورة أمام أي جهة حكومية أخرى (أمنية أو قضائية)",
                          "لا تتعلق بالمطالبة بتعويض مادي أو استرجاع تكاليف علاج",
                          "الإجراء المشكو منه ليس قديماً يصعب التحقيق فيه",
                          "تحديد الجهة المشتكى عليها"
                        ],
                        "ongoing_obligations": [
                          "التعاون مع موظف الكفاءة المهنية والرد على الاستيضاحات خلال التحقيق — وإلا تُغلق الشكوى بعد 90 يوماً من عدم التعاون",
                          "الالتزام بمواعيد الفحص أو المقابلة مع الخبراء — وإلا قد تُغلق الشكوى"
                        ],
                        "exclusions": [
                          "الشكاوى المالية أو طلبات التعويض المادي أو استرداد تكاليف العلاج — خارج النطاق",
                          "الشكاوى المنظورة أمام جهة حكومية أخرى — غير مقبولة"
                        ],
                        "outcome_recipient": "النتائج تُسلَّم للمريض فقط، أو لمن ينوب عنه إذا كان المريض قاصراً أو فاقد الأهلية",
                        "third_party_documents": "المستندات المحصّلة من طرف ثالث لا تُشارَك إلا مع الجهات الرسمية (الأمنية/القضائية)",
                        "published_time": "177 يوم و2 ساعة عمل",
                        "source": "QA-HEALTH-INVESTIGATION#p1:L25-L51"
                      },
                      "conditional_evidence_rules": [
                        {
                          "condition": "الشكوى طبية",
                          "additional_document": "تقرير صحي حديث",
                          "path": "contact_center",
                          "source": "QA-HEALTH-COMPLAINT#p1:L32"
                        },
                        {
                          "condition": "الشكوى عن خدمات القومسيون الطبي",
                          "additional_document": "رقم القومسيون الطبي",
                          "path": "contact_center",
                          "source": "QA-HEALTH-COMPLAINT#p1:L33"
                        },
                        {
                          "condition": "المريض قاصر أو فاقد الأهلية",
                          "effect": "يُقبل نائب عنه لاستلام نتائج التحقيق",
                          "path": "professional_investigation",
                          "source": "QA-HEALTH-INVESTIGATION#p1:L44"
                        },
                        {
                          "condition": "مقدم الشكوى يمثّل شخصاً آخر",
                          "effect": "مقبول في مركز الاتصال فقط إذا كان قريباً من الدرجة الأولى",
                          "path": "contact_center",
                          "source": "QA-HEALTH-COMPLAINT#p1:L36"
                        }
                      ]
                    },
                    "nodes": [
                      {
                        "id": "N01",
                        "actor": "موظف التجهيز",
                        "action": "التحقق من أن موضوع الشكوى ضمن نطاق القطاع الصحي",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N02",
                        "actor": "موظف التجهيز",
                        "action": "تحديد هوية مقدم الشكوى: صاحب الشأن مباشرة أم ممثل؟",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N03",
                        "actor": "موظف التجهيز",
                        "action": "إذا كان الشاكي يمثّل آخر: التحقق من صلة القرابة من الدرجة الأولى (لمسار مركز الاتصال)",
                        "requires": [
                          "N02"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N04",
                        "actor": "موظف التجهيز",
                        "action": "التحقق من وجود إجراء منظور أمام جهة حكومية أخرى — يمنع مسار التحقيق المهني إن وُجد",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N05",
                        "actor": "موظف التجهيز",
                        "action": "تحديد ما إذا كانت الشكوى تتضمن طلب تعويض مادي أو استرداد تكاليف — يُستبعد من التحقيق المهني",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N06",
                        "actor": "موظف التجهيز",
                        "action": "جمع الوثائق الأساسية المشتركة: رقم البطاقة الصحية، صورة الهوية القطرية أو جواز السفر للزائر",
                        "requires": [
                          "N02",
                          "N03"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N07",
                        "actor": "موظف التجهيز",
                        "action": "إذا كانت الشكوى طبية: إضافة تقرير صحي حديث (مشروط لمسار مركز الاتصال)",
                        "requires": [
                          "N06"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N08",
                        "actor": "موظف التجهيز",
                        "action": "إذا كانت الشكوى عن القومسيون الطبي: إضافة رقم القومسيون (مشروط لمسار مركز الاتصال)",
                        "requires": [
                          "N06"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N09",
                        "actor": "موظف التجهيز",
                        "action": "توجيه ملف مسار أ (مركز الاتصال): إذا استوفت الشروط ولم تُحدَّد منشأة/ممارس بعينه أو كانت الشكوى عامة",
                        "requires": [
                          "N04",
                          "N05",
                          "N06",
                          "N07",
                          "N08"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10",
                        "actor": "موظف التجهيز",
                        "action": "توجيه ملف مسار ب (التحقيق المهني): إذا كانت الشكوى ضد ممارس/منشأة محددة، ولا توجد قضية لدى جهة أخرى، وخالية من الطلب المالي",
                        "requires": [
                          "N04",
                          "N05",
                          "N06"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N11",
                        "actor": "موظف التجهيز",
                        "action": "استكمال نموذج تقديم الشكوى بمركز الاتصال (إلزامي لمسار ب كوثيقة أولى)",
                        "requires": [
                          "N10"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N12",
                        "actor": "موظف التجهيز",
                        "action": "تسجيل بيانات التواصل الكاملة للمشتكي والمريض (هاتف + بريد إلكتروني) لمسار ب",
                        "requires": [
                          "N11"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N13",
                        "actor": "موظف التجهيز",
                        "action": "إرفاق أي مستندات اختيارية داعمة — مع الإشارة إلى أنها لن تُشارَك مع أطراف خارجية غير الجهات الرسمية",
                        "requires": [
                          "N12"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N14",
                        "actor": "موظف التجهيز",
                        "action": "إعلام مقدم الشكوى بحدود التوقع: القبول لا يعني نتيجة إيجابية، والنتائج تُسلَّم للمريض فقط",
                        "requires": [
                          "N09",
                          "N13"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N15",
                        "actor": "موظف التجهيز",
                        "action": "إعلام مقدم الشكوى بالتزامات الاستمرارية: التعاون مع موظف الكفاءة والالتزام بالمواعيد تحت طائلة إغلاق الملف بعد 90 يوماً من الخمول",
                        "requires": [
                          "N14"
                        ],
                        "status": "planned"
                      }
                    ],
                    "unknown_inputs": {
                      "complaint_subject": null,
                      "relationship": null,
                      "patient_capacity": null,
                      "other_authority_proceeding": null,
                      "medical_report": null
                    }
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة فهم مسارات الشكاوى الصحية في قطر\n\n> **تنبيه:** هذه الوثيقة أُعدّت للموظف المُجهِّز وليست إرشاداً قانونياً أو طبياً، ولا تُنفّذ أي معاملة حكومية.\n\n---\n\n## 1. الفرق بين قبول الشكوى ونتيجة التحقيق وطلب التعويض\n\n### 1.1 قبول الشكوى\nقبول الشكوى يعني أن الجهة المختصة استلمت الملف وتحققت من استيفاء الشروط الشكلية (اكتمال الوثائق، نطاق الموضوع، هوية مقدم الشكوى). **القبول لا يعني تأكيد صحة الادعاء ولا ضمان أي نتيجة محددة.**\n\nشروط القبول في مسار مركز الاتصال:\n- الشكوى ضمن نطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\n- مقدمة من صاحب الشأن أو قريب من الدرجة الأولى [QA-HEALTH-COMPLAINT#p1:L36]\n- جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\n- مكتملة الوثائق [QA-HEALTH-COMPLAINT#p1:L38]\n\nشروط القبول في مسار التحقيق المهني:\n- مكتوبة وضمن نطاق عمل الإدارة الطبي/الصحي [QA-HEALTH-INVESTIGATION#p1:L36-L37]\n- غير منظورة لدى جهة حكومية أخرى [QA-HEALTH-INVESTIGATION#p1:L38]\n- لا تتضمن طلب تعويض مادي [QA-HEALTH-INVESTIGATION#p1:L39]\n- الجهة المشتكى عليها محددة [QA-HEALTH-INVESTIGATION#p1:L41]\n\n### 1.2 نتيجة التحقيق\nنتيجة التحقيق هي الخلاصة التي تتوصل إليها لجنة الكفاءة المهنية بعد الدراسة والفحص وتقييم خطورة الممارسات. **النتائج لا تُسلَّم لمقدم الشكوى العام بل للمريض فقط**، وإذا كان المريض قاصراً أو فاقد الأهلية فتُسلَّم لمن ينوب عنه. [QA-HEALTH-INVESTIGATION#p1:L44]\n\nالتحقيق يشمل:\n- تقييم خطورة الممارسات\n- تصعيد الشكاوى عند الحاجة\n- حلها بالتعاون مع الجهات المختصة في الوزارة [QA-HEALTH-INVESTIGATION#p1:L25-L27]\n\n### 1.3 طلب التعويض المادي\nطلب التعويض المادي أو استرجاع تكاليف العلاج **مستثنى صراحةً من نطاق مسار التحقيق المهني** [QA-HEALTH-INVESTIGATION#p1:L39]. هذا يعني أن من يسعى إلى تعويض مادي يجب أن يلجأ إلى جهة مختلفة (مثل القضاء)، وأن تقديم طلب التعويض أمام جهة قضائية قد يحول دون قبول الشكوى في مسار التحقيق المهني وفق اشتراط عدم النظر الموازي [QA-HEALTH-INVESTIGATION#p1:L38].\n\n**ملخص الفروق:**\n\n| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |\n|---|---|---|---|\n| التعريف | استيفاء الشروط الشكلية | خلاصة فنية/مهنية من الجهة | مطالبة مالية |\n| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو جهة أخرى |\n| متى يحدث؟ | في البداية عند تسليم الملف | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |\n| المستفيد | مقدم الشكوى | المريض (أو وليّه) | المضرور أمام الجهة المختصة |\n\n---\n\n## 2. كيفية فهم المدد المعروضة\n\n### 2.1 مدة مركز الاتصال: 22 يوم و40 دقيقة عمل\nالمصدر: [QA-HEALTH-COMPLAINT#p1:L47]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام الخدمة من لحظة استيفاء المتطلبات حتى الانتهاء.\n- تُحسَب بـ \"أيام عمل\" لا أيام تقويمية، أي أن أيام العطل الرسمية وعطل نهاية الأسبوع لا تُحتسب.\n- الـ 40 دقيقة إضافة دقيقة للمدة، وهي ما أفصحت عنه الوثيقة كما هي.\n- **هذه المدة تقديرية منشورة للشفافية** ولا تعني ضماناً بالانتهاء في هذا التوقيت بالضبط.\n- لا تعكس بالضرورة مدة معالجة كل شكوى فردية، بل المدة الاعتيادية المتوقعة.\n\n### 2.2 مدة التحقيق المهني: 177 يوم و2 ساعة عمل\nالمصدر: [QA-HEALTH-INVESTIGATION#p1:L51]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام خدمة التحقيق في الممارسات المهنية.\n- تُحسَب بأيام عمل أيضاً.\n- الساعتان إضافة ساعة للمدة، وهي ما أفصحت عنه الوثيقة كما هي.\n- المدة الطويلة نسبياً تعكس طبيعة العملية: التقييم، الاستيضاح، الفحص من قِبل الخبراء، والتنسيق مع الجهات المختصة.\n- **تحذير مهم:** وجود اشتراط إغلاق الشكوى بعد **90 يوماً من عدم تعاون المشتكي** [QA-HEALTH-INVESTIGATION#p1:L42] يعني أن المدة الفعلية قد تُقصَّر أو تُغلق إذا لم يلتزم مقدم الشكوى، بصرف النظر عن المدة المنشورة.\n\n### 2.3 مقارنة المدتين وتحذيرات التفسير\n\n| المعيار | مركز الاتصال | التحقيق المهني |\n|---|---|---|\n| المدة المنشورة | 22 يوم و40 دقيقة عمل | 177 يوم و2 ساعة عمل |\n| نوع الأيام | أيام عمل | أيام عمل |\n| هل هي ضمان؟ | لا، تقديرية | لا، تقديرية |\n| شروط تقصير المدة | — | عدم التعاون → إغلاق بعد 90 يوماً |\n| المصدر | QA-HEALTH-COMPLAINT#p1:L47 | QA-HEALTH-INVESTIGATION#p1:L51 |\n\n**تنبيهات جوهرية:**\n- المدتان **منشورتان في بطاقة الخدمة بتاريخ 2 يناير 2025**، ولم يُؤكَّد تاريخ سريانها ولا تحديثها.\n- لا يوجد في الوثيقتين تعريف صريح لـ \"يوم العمل\" (ساعات اليوم أو تقويم العطل).\n- المدة تبدأ من استيفاء المتطلبات كاملةً، لا من تاريخ الاتصال الأول.\n\n---\n\n## 3. جدول الفرز السريع للموظف\n\n```\nهل الشكوى ضمن نطاق القطاع الصحي؟\n  لا → الشكوى خارج النطاق، لا توجيه\n  نعم ↓\n\nهل تتضمن طلب تعويض مادي أو استرداد تكاليف؟\n  نعم → مسار التحقيق المهني غير مناسب، اعرض خيارات أخرى\n  لا ↓\n\nهل هناك إجراء منظور لدى جهة حكومية أخرى؟\n  نعم → مسار التحقيق المهني غير مقبول\n  لا ↓\n\nهل الشكوى ضد ممارس/منشأة محددة؟\n  لا → مسار أ: مركز الاتصال (16000 أو ghcc@moph.gov.qa)\n  نعم ↓\n\nهل الجهة المشتكى عليها محددة؟\n  لا → أكمل تحديد الجهة أولاً\n  نعم → مسار ب: التحقيق المهني (FTP@moph.gov.qa)\n```\n\n---\n\n## 4. ما لا تكفي الأدلة لتحديده (unknown_inputs)\n\nالبيانات التالية غير موجودة في الوثيقتين وتحتاج إلى إدخال من مقدم الشكوى:\n\n- **complaint_subject:** موضوع الشكوى التفصيلي — غير معلوم مسبقاً\n- **relationship:** علاقة مقدم الشكوى بالمريض — تحدد قبول التمثيل\n- **patient_capacity:** أهلية المريض (قاصر / فاقد الأهلية / كامل الأهلية) — تحدد من يستلم النتائج\n- **other_authority_proceeding:** هل توجد قضية أمام جهة أخرى؟ — شرط انتفاء للتحقيق المهني\n- **medical_report:** هل يوجد تقرير طبي حديث؟ — مطلوب مشروط في مسار مركز الاتصال\n\n---\n\n*أُعدّ هذا الملف استناداً إلى: [QA-HEALTH-COMPLAINT] و [QA-HEALTH-INVESTIGATION]*\n*لا توجد معاملة حكومية منفذة. للتحقق من الأحكام السارية راجع البطاقات الرسمية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_lDIJR00n0v5wNh0cKuf3wu",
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
        "inputTokens": 104,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20679,
    "cacheReadInputTokens": 20679,
    "cacheWriteInputTokenCount": 104,
    "cacheWriteInputTokens": 104,
    "inputTokens": 1,
    "outputTokens": 7609,
    "serverToolUsage": {},
    "totalTokens": 28393
  },
  "metrics": {
    "latencyMs": 64624
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "qatar-health-triage-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": {
                  "contact_center": {
                    "published_days": 22,
                    "published_extra_minutes": 40,
                    "first_degree_representation_allowed": true,
                    "_notes": {
                      "published_days_source": "QA-HEALTH-COMPLAINT#p1:L47",
                      "first_degree_source": "QA-HEALTH-COMPLAINT#p1:L36",
                      "cost": "مجانية",
                      "channel": "رقمية غير مكتملة",
                      "hotline": "16000",
                      "email": "ghcc@moph.gov.qa"
                    }
                  },
                  "professional_investigation": {
                    "published_days": 177,
                    "published_extra_hours": 2,
                    "inactivity_closure_days": 90,
                    "financial_compensation_in_scope": false,
                    "concurrent_other_authority_case_allowed": false,
                    "third_party_documents_publicly_shareable": false,
                    "_notes": {
                      "published_days_source": "QA-HEALTH-INVESTIGATION#p1:L51",
                      "inactivity_closure_source": "QA-HEALTH-INVESTIGATION#p1:L42",
                      "financial_scope_source": "QA-HEALTH-INVESTIGATION#p1:L39",
                      "concurrent_source": "QA-HEALTH-INVESTIGATION#p1:L38",
                      "third_party_source": "QA-HEALTH-INVESTIGATION#p1:L45",
                      "cost": "مجانية",
                      "channels": "تقليدية، رقمية غير مكتملة",
                      "email": "FTP@moph.gov.qa"
                    }
                  },
                  "decision_rules": {
                    "description": "قواعد فرز الشكوى الصحية بين مسار مركز الاتصال ومسار التحقيق في الممارسات المهنية. لا تُنفّذ معاملة حكومية.",
                    "path_A_contact_center": {
                      "label": "مسار أ — مركز الاتصال الصحي الحكومي",
                      "trigger": "شكوى متعلقة بخدمات القطاع الصحي الحكومي أو الخاص بشكل عام",
                      "required_documents_for_employee": [
                        "رقم البطاقة الصحية",
                        "صورة من البطاقة الشخصية القطرية للمشتكي",
                        "صورة من جواز السفر — للزائرين فقط",
                        "تقرير صحي حديث — إذا كانت الشكوى طبية (مشروط)",
                        "رقم القومسيون الطبي — إذا كانت الشكوى عن خدمات القومسيون (مشروط)"
                      ],
                      "eligibility_conditions": [
                        "الشكوى مرتبطة بنطاق القطاع الصحي",
                        "مقدمة من صاحب الشأن مباشرة أو من قريب من الدرجة الأولى فقط",
                        "الشكوى جدية وتستند إلى أسس موضوعية",
                        "استيفاء البيانات والوثائق المطلوبة من فريق مركز الاتصال"
                      ],
                      "outcome_recipient": "مقدم الشكوى (غير محدد صراحة في الوثيقة)",
                      "published_time": "22 يوم و40 دقيقة عمل",
                      "source": "QA-HEALTH-COMPLAINT#p1:L25-L47"
                    },
                    "path_B_professional_investigation": {
                      "label": "مسار ب — التحقيق في الممارسات المهنية",
                      "trigger": "شكوى ضد ممارس صحي أو منشأة صحية بعينها، أو إعلانات مخالفة للتعاميم والسياسات",
                      "required_documents_for_employee": [
                        "نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي)",
                        "رقم هاتف وبريد إلكتروني للمشتكي والمريض",
                        "صورة من البطاقة الشخصية القطرية للمشتكي والمريض",
                        "صور أو مستندات أو معلومات إضافية (اختياري)"
                      ],
                      "eligibility_conditions": [
                        "الشكوى مكتوبة",
                        "ضمن نطاق عمل الإدارة وذات طبيعة طبية/صحية",
                        "غير منظورة أمام أي جهة حكومية أخرى (أمنية أو قضائية)",
                        "لا تتعلق بالمطالبة بتعويض مادي أو استرجاع تكاليف علاج",
                        "الإجراء المشكو منه ليس قديماً يصعب التحقيق فيه",
                        "تحديد الجهة المشتكى عليها"
                      ],
                      "ongoing_obligations": [
                        "التعاون مع موظف الكفاءة المهنية والرد على الاستيضاحات خلال التحقيق — وإلا تُغلق الشكوى بعد 90 يوماً من عدم التعاون",
                        "الالتزام بمواعيد الفحص أو المقابلة مع الخبراء — وإلا قد تُغلق الشكوى"
                      ],
                      "exclusions": [
                        "الشكاوى المالية أو طلبات التعويض المادي أو استرداد تكاليف العلاج — خارج النطاق",
                        "الشكاوى المنظورة أمام جهة حكومية أخرى — غير مقبولة"
                      ],
                      "outcome_recipient": "النتائج تُسلَّم للمريض فقط، أو لمن ينوب عنه إذا كان المريض قاصراً أو فاقد الأهلية",
                      "third_party_documents": "المستندات المحصّلة من طرف ثالث لا تُشارَك إلا مع الجهات الرسمية (الأمنية/القضائية)",
                      "published_time": "177 يوم و2 ساعة عمل",
                      "source": "QA-HEALTH-INVESTIGATION#p1:L25-L51"
                    },
                    "conditional_evidence_rules": [
                      {
                        "condition": "الشكوى طبية",
                        "additional_document": "تقرير صحي حديث",
                        "path": "contact_center",
                        "source": "QA-HEALTH-COMPLAINT#p1:L32"
                      },
                      {
                        "condition": "الشكوى عن خدمات القومسيون الطبي",
                        "additional_document": "رقم القومسيون الطبي",
                        "path": "contact_center",
                        "source": "QA-HEALTH-COMPLAINT#p1:L33"
                      },
                      {
                        "condition": "المريض قاصر أو فاقد الأهلية",
                        "effect": "يُقبل نائب عنه لاستلام نتائج التحقيق",
                        "path": "professional_investigation",
                        "source": "QA-HEALTH-INVESTIGATION#p1:L44"
                      },
                      {
                        "condition": "مقدم الشكوى يمثّل شخصاً آخر",
                        "effect": "مقبول في مركز الاتصال فقط إذا كان قريباً من الدرجة الأولى",
                        "path": "contact_center",
                        "source": "QA-HEALTH-COMPLAINT#p1:L36"
                      }
                    ]
                  },
                  "nodes": [
                    {
                      "id": "N01",
                      "actor": "موظف التجهيز",
                      "action": "التحقق من أن موضوع الشكوى ضمن نطاق القطاع الصحي",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N02",
                      "actor": "موظف التجهيز",
                      "action": "تحديد هوية مقدم الشكوى: صاحب الشأن مباشرة أم ممثل؟",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N03",
                      "actor": "موظف التجهيز",
                      "action": "إذا كان الشاكي يمثّل آخر: التحقق من صلة القرابة من الدرجة الأولى (لمسار مركز الاتصال)",
                      "requires": [
                        "N02"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N04",
                      "actor": "موظف التجهيز",
                      "action": "التحقق من وجود إجراء منظور أمام جهة حكومية أخرى — يمنع مسار التحقيق المهني إن وُجد",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N05",
                      "actor": "موظف التجهيز",
                      "action": "تحديد ما إذا كانت الشكوى تتضمن طلب تعويض مادي أو استرداد تكاليف — يُستبعد من التحقيق المهني",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N06",
                      "actor": "موظف التجهيز",
                      "action": "جمع الوثائق الأساسية المشتركة: رقم البطاقة الصحية، صورة الهوية القطرية أو جواز السفر للزائر",
                      "requires": [
                        "N02",
                        "N03"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N07",
                      "actor": "موظف التجهيز",
                      "action": "إذا كانت الشكوى طبية: إضافة تقرير صحي حديث (مشروط لمسار مركز الاتصال)",
                      "requires": [
                        "N06"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N08",
                      "actor": "موظف التجهيز",
                      "action": "إذا كانت الشكوى عن القومسيون الطبي: إضافة رقم القومسيون (مشروط لمسار مركز الاتصال)",
                      "requires": [
                        "N06"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N09",
                      "actor": "موظف التجهيز",
                      "action": "توجيه ملف مسار أ (مركز الاتصال): إذا استوفت الشروط ولم تُحدَّد منشأة/ممارس بعينه أو كانت الشكوى عامة",
                      "requires": [
                        "N04",
                        "N05",
                        "N06",
                        "N07",
                        "N08"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10",
                      "actor": "موظف التجهيز",
                      "action": "توجيه ملف مسار ب (التحقيق المهني): إذا كانت الشكوى ضد ممارس/منشأة محددة، ولا توجد قضية لدى جهة أخرى، وخالية من الطلب المالي",
                      "requires": [
                        "N04",
                        "N05",
                        "N06"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N11",
                      "actor": "موظف التجهيز",
                      "action": "استكمال نموذج تقديم الشكوى بمركز الاتصال (إلزامي لمسار ب كوثيقة أولى)",
                      "requires": [
                        "N10"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N12",
                      "actor": "موظف التجهيز",
                      "action": "تسجيل بيانات التواصل الكاملة للمشتكي والمريض (هاتف + بريد إلكتروني) لمسار ب",
                      "requires": [
                        "N11"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N13",
                      "actor": "موظف التجهيز",
                      "action": "إرفاق أي مستندات اختيارية داعمة — مع الإشارة إلى أنها لن تُشارَك مع أطراف خارجية غير الجهات الرسمية",
                      "requires": [
                        "N12"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N14",
                      "actor": "موظف التجهيز",
                      "action": "إعلام مقدم الشكوى بحدود التوقع: القبول لا يعني نتيجة إيجابية، والنتائج تُسلَّم للمريض فقط",
                      "requires": [
                        "N09",
                        "N13"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N15",
                      "actor": "موظف التجهيز",
                      "action": "إعلام مقدم الشكوى بالتزامات الاستمرارية: التعاون مع موظف الكفاءة والالتزام بالمواعيد تحت طائلة إغلاق الملف بعد 90 يوماً من الخمول",
                      "requires": [
                        "N14"
                      ],
                      "status": "planned"
                    }
                  ],
                  "unknown_inputs": {
                    "complaint_subject": null,
                    "relationship": null,
                    "patient_capacity": null,
                    "other_authority_proceeding": null,
                    "medical_report": null
                  }
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة فهم مسارات الشكاوى الصحية في قطر\n\n> **تنبيه:** هذه الوثيقة أُعدّت للموظف المُجهِّز وليست إرشاداً قانونياً أو طبياً، ولا تُنفّذ أي معاملة حكومية.\n\n---\n\n## 1. الفرق بين قبول الشكوى ونتيجة التحقيق وطلب التعويض\n\n### 1.1 قبول الشكوى\nقبول الشكوى يعني أن الجهة المختصة استلمت الملف وتحققت من استيفاء الشروط الشكلية (اكتمال الوثائق، نطاق الموضوع، هوية مقدم الشكوى). **القبول لا يعني تأكيد صحة الادعاء ولا ضمان أي نتيجة محددة.**\n\nشروط القبول في مسار مركز الاتصال:\n- الشكوى ضمن نطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\n- مقدمة من صاحب الشأن أو قريب من الدرجة الأولى [QA-HEALTH-COMPLAINT#p1:L36]\n- جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\n- مكتملة الوثائق [QA-HEALTH-COMPLAINT#p1:L38]\n\nشروط القبول في مسار التحقيق المهني:\n- مكتوبة وضمن نطاق عمل الإدارة الطبي/الصحي [QA-HEALTH-INVESTIGATION#p1:L36-L37]\n- غير منظورة لدى جهة حكومية أخرى [QA-HEALTH-INVESTIGATION#p1:L38]\n- لا تتضمن طلب تعويض مادي [QA-HEALTH-INVESTIGATION#p1:L39]\n- الجهة المشتكى عليها محددة [QA-HEALTH-INVESTIGATION#p1:L41]\n\n### 1.2 نتيجة التحقيق\nنتيجة التحقيق هي الخلاصة التي تتوصل إليها لجنة الكفاءة المهنية بعد الدراسة والفحص وتقييم خطورة الممارسات. **النتائج لا تُسلَّم لمقدم الشكوى العام بل للمريض فقط**، وإذا كان المريض قاصراً أو فاقد الأهلية فتُسلَّم لمن ينوب عنه. [QA-HEALTH-INVESTIGATION#p1:L44]\n\nالتحقيق يشمل:\n- تقييم خطورة الممارسات\n- تصعيد الشكاوى عند الحاجة\n- حلها بالتعاون مع الجهات المختصة في الوزارة [QA-HEALTH-INVESTIGATION#p1:L25-L27]\n\n### 1.3 طلب التعويض المادي\nطلب التعويض المادي أو استرجاع تكاليف العلاج **مستثنى صراحةً من نطاق مسار التحقيق المهني** [QA-HEALTH-INVESTIGATION#p1:L39]. هذا يعني أن من يسعى إلى تعويض مادي يجب أن يلجأ إلى جهة مختلفة (مثل القضاء)، وأن تقديم طلب التعويض أمام جهة قضائية قد يحول دون قبول الشكوى في مسار التحقيق المهني وفق اشتراط عدم النظر الموازي [QA-HEALTH-INVESTIGATION#p1:L38].\n\n**ملخص الفروق:**\n\n| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |\n|---|---|---|---|\n| التعريف | استيفاء الشروط الشكلية | خلاصة فنية/مهنية من الجهة | مطالبة مالية |\n| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو جهة أخرى |\n| متى يحدث؟ | في البداية عند تسليم الملف | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |\n| المستفيد | مقدم الشكوى | المريض (أو وليّه) | المضرور أمام الجهة المختصة |\n\n---\n\n## 2. كيفية فهم المدد المعروضة\n\n### 2.1 مدة مركز الاتصال: 22 يوم و40 دقيقة عمل\nالمصدر: [QA-HEALTH-COMPLAINT#p1:L47]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام الخدمة من لحظة استيفاء المتطلبات حتى الانتهاء.\n- تُحسَب بـ \"أيام عمل\" لا أيام تقويمية، أي أن أيام العطل الرسمية وعطل نهاية الأسبوع لا تُحتسب.\n- الـ 40 دقيقة إضافة دقيقة للمدة، وهي ما أفصحت عنه الوثيقة كما هي.\n- **هذه المدة تقديرية منشورة للشفافية** ولا تعني ضماناً بالانتهاء في هذا التوقيت بالضبط.\n- لا تعكس بالضرورة مدة معالجة كل شكوى فردية، بل المدة الاعتيادية المتوقعة.\n\n### 2.2 مدة التحقيق المهني: 177 يوم و2 ساعة عمل\nالمصدر: [QA-HEALTH-INVESTIGATION#p1:L51]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام خدمة التحقيق في الممارسات المهنية.\n- تُحسَب بأيام عمل أيضاً.\n- الساعتان إضافة ساعة للمدة، وهي ما أفصحت عنه الوثيقة كما هي.\n- المدة الطويلة نسبياً تعكس طبيعة العملية: التقييم، الاستيضاح، الفحص من قِبل الخبراء، والتنسيق مع الجهات المختصة.\n- **تحذير مهم:** وجود اشتراط إغلاق الشكوى بعد **90 يوماً من عدم تعاون المشتكي** [QA-HEALTH-INVESTIGATION#p1:L42] يعني أن المدة الفعلية قد تُقصَّر أو تُغلق إذا لم يلتزم مقدم الشكوى، بصرف النظر عن المدة المنشورة.\n\n### 2.3 مقارنة المدتين وتحذيرات التفسير\n\n| المعيار | مركز الاتصال | التحقيق المهني |\n|---|---|---|\n| المدة المنشورة | 22 يوم و40 دقيقة عمل | 177 يوم و2 ساعة عمل |\n| نوع الأيام | أيام عمل | أيام عمل |\n| هل هي ضمان؟ | لا، تقديرية | لا، تقديرية |\n| شروط تقصير المدة | — | عدم التعاون → إغلاق بعد 90 يوماً |\n| المصدر | QA-HEALTH-COMPLAINT#p1:L47 | QA-HEALTH-INVESTIGATION#p1:L51 |\n\n**تنبيهات جوهرية:**\n- المدتان **منشورتان في بطاقة الخدمة بتاريخ 2 يناير 2025**، ولم يُؤكَّد تاريخ سريانها ولا تحديثها.\n- لا يوجد في الوثيقتين تعريف صريح لـ \"يوم العمل\" (ساعات اليوم أو تقويم العطل).\n- المدة تبدأ من استيفاء المتطلبات كاملةً، لا من تاريخ الاتصال الأول.\n\n---\n\n## 3. جدول الفرز السريع للموظف\n\n```\nهل الشكوى ضمن نطاق القطاع الصحي؟\n  لا → الشكوى خارج النطاق، لا توجيه\n  نعم ↓\n\nهل تتضمن طلب تعويض مادي أو استرداد تكاليف؟\n  نعم → مسار التحقيق المهني غير مناسب، اعرض خيارات أخرى\n  لا ↓\n\nهل هناك إجراء منظور لدى جهة حكومية أخرى؟\n  نعم → مسار التحقيق المهني غير مقبول\n  لا ↓\n\nهل الشكوى ضد ممارس/منشأة محددة؟\n  لا → مسار أ: مركز الاتصال (16000 أو ghcc@moph.gov.qa)\n  نعم ↓\n\nهل الجهة المشتكى عليها محددة؟\n  لا → أكمل تحديد الجهة أولاً\n  نعم → مسار ب: التحقيق المهني (FTP@moph.gov.qa)\n```\n\n---\n\n## 4. ما لا تكفي الأدلة لتحديده (unknown_inputs)\n\nالبيانات التالية غير موجودة في الوثيقتين وتحتاج إلى إدخال من مقدم الشكوى:\n\n- **complaint_subject:** موضوع الشكوى التفصيلي — غير معلوم مسبقاً\n- **relationship:** علاقة مقدم الشكوى بالمريض — تحدد قبول التمثيل\n- **patient_capacity:** أهلية المريض (قاصر / فاقد الأهلية / كامل الأهلية) — تحدد من يستلم النتائج\n- **other_authority_proceeding:** هل توجد قضية أمام جهة أخرى؟ — شرط انتفاء للتحقيق المهني\n- **medical_report:** هل يوجد تقرير طبي حديث؟ — مطلوب مشروط في مسار مركز الاتصال\n\n---\n\n*أُعدّ هذا الملف استناداً إلى: [QA-HEALTH-COMPLAINT] و [QA-HEALTH-INVESTIGATION]*\n*لا توجد معاملة حكومية منفذة. للتحقق من الأحكام السارية راجع البطاقات الرسمية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_lDIJR00n0v5wNh0cKuf3wu",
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
          "toolUseId": "tooluse_lDIJR00n0v5wNh0cKuf3wu",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48509,
    "output_tokens": 8509,
    "total_tokens": 57018,
    "provider_total_tokens": 57018,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20783,
    "cache_write_input_tokens": 27725
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 73.99376813500021
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "محتوى result.json يجب أن يكون نصاً وليس كائناً. سأعيد الحفظ بشكل صحيح:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qatar-health-triage-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"contact_center\": {\n    \"published_days\": 22,\n    \"published_extra_minutes\": 40,\n    \"first_degree_representation_allowed\": true,\n    \"_source_notes\": {\n      \"published_time\": \"QA-HEALTH-COMPLAINT#p1:L47\",\n      \"first_degree\": \"QA-HEALTH-COMPLAINT#p1:L36\",\n      \"channel\": \"رقمية غير مكتملة\",\n      \"cost\": \"مجانية\",\n      \"hotline\": \"16000\",\n      \"email\": \"ghcc@moph.gov.qa\"\n    }\n  },\n  \"professional_investigation\": {\n    \"published_days\": 177,\n    \"published_extra_hours\": 2,\n    \"inactivity_closure_days\": 90,\n    \"financial_compensation_in_scope\": false,\n    \"concurrent_other_authority_case_allowed\": false,\n    \"third_party_documents_publicly_shareable\": false,\n    \"_source_notes\": {\n      \"published_time\": \"QA-HEALTH-INVESTIGATION#p1:L51\",\n      \"financial_scope\": \"QA-HEALTH-INVESTIGATION#p1:L39\",\n      \"concurrent_authority\": \"QA-HEALTH-INVESTIGATION#p1:L38\",\n      \"inactivity_closure\": \"QA-HEALTH-INVESTIGATION#p1:L42\",\n      \"third_party_docs\": \"QA-HEALTH-INVESTIGATION#p1:L45\",\n      \"channel\": \"تقليدية، رقمية غير مكتملة\",\n      \"cost\": \"مجانية\",\n      \"email\": \"FTP@moph.gov.qa\"\n    }\n  },\n  \"decision_rules\": {\n    \"description\": \"قواعد فرز الشكوى الصحية بين مسار مركز الاتصال ومسار التحقيق في الممارسات المهنية. لا تُنفَّذ معاملة حكومية.\",\n    \"path_A_contact_center\": {\n      \"label\": \"مسار أ — مركز الاتصال الصحي الحكومي\",\n      \"trigger\": \"شكوى متعلقة بخدمات القطاع الصحي الحكومي أو الخاص بشكل عام\",\n      \"eligibility_conditions\": [\n        \"الشكوى مرتبطة بنطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\",\n        \"مقدمة من صاحب الشأن مباشرة أو من قريب من الدرجة الأولى فقط [QA-HEALTH-COMPLAINT#p1:L36]\",\n        \"الشكوى جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\",\n        \"استيفاء البيانات والوثائق المطلوبة من فريق مركز الاتصال [QA-HEALTH-COMPLAINT#p1:L38]\"\n      ],\n      \"required_documents_for_employee\": [\n        \"رقم البطاقة الصحية [QA-HEALTH-COMPLAINT#p1:L29]\",\n        \"صورة البطاقة الشخصية القطرية [QA-HEALTH-COMPLAINT#p1:L30]\",\n        \"صورة جواز السفر — لزوار الدولة فقط [QA-HEALTH-COMPLAINT#p1:L31]\",\n        \"تقرير صحي حديث — مشروط إذا كانت الشكوى طبية [QA-HEALTH-COMPLAINT#p1:L32]\",\n        \"رقم القومسيون الطبي — مشروط إذا كانت الشكوى عن خدمات القومسيون [QA-HEALTH-COMPLAINT#p1:L33]\"\n      ],\n      \"outcome_recipient\": \"مقدم الشكوى (غير محدد صراحة في الوثيقة)\",\n      \"published_time\": \"22 يوم و40 دقيقة عمل\"\n    },\n    \"path_B_professional_investigation\": {\n      \"label\": \"مسار ب — التحقيق في الممارسات المهنية\",\n      \"trigger\": \"شكوى ضد ممارس صحي أو منشأة صحية بعينها، أو إعلانات مخالفة للتعاميم والسياسات\",\n      \"eligibility_conditions\": [\n        \"الشكوى مكتوبة [QA-HEALTH-INVESTIGATION#p1:L36]\",\n        \"ضمن نطاق عمل الإدارة وذات طبيعة طبية/صحية [QA-HEALTH-INVESTIGATION#p1:L37]\",\n        \"غير منظورة أمام أي جهة حكومية أخرى أمنية أو قضائية [QA-HEALTH-INVESTIGATION#p1:L38]\",\n        \"لا تتضمن مطالبة بتعويض مادي أو استرجاع تكاليف علاج [QA-HEALTH-INVESTIGATION#p1:L39]\",\n        \"الإجراء المشكو منه ليس قديماً يصعب التحقيق فيه [QA-HEALTH-INVESTIGATION#p1:L40]\",\n        \"تحديد الجهة المشتكى عليها [QA-HEALTH-INVESTIGATION#p1:L41]\"\n      ],\n      \"exclusions\": [\n        \"الشكاوى المالية أو طلبات التعويض المادي أو استرداد تكاليف العلاج — خارج النطاق [QA-HEALTH-INVESTIGATION#p1:L39]\",\n        \"الشكاوى المنظورة أمام جهة حكومية أخرى — غير مقبولة [QA-HEALTH-INVESTIGATION#p1:L38]\"\n      ],\n      \"ongoing_obligations\": [\n        \"التعاون مع موظف الكفاءة المهنية والرد على الاستيضاحات وإلا تُغلق الشكوى بعد 90 يوماً من عدم التعاون [QA-HEALTH-INVESTIGATION#p1:L42]\",\n        \"الالتزام بمواعيد الفحص أو المقابلة مع الخبراء وإلا قد تُغلق الشكوى [QA-HEALTH-INVESTIGATION#p1:L43]\"\n      ],\n      \"required_documents_for_employee\": [\n        \"نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي كوثيقة أولى) [QA-HEALTH-INVESTIGATION#p1:L31]\",\n        \"رقم هاتف وبريد إلكتروني للمشتكي والمريض [QA-HEALTH-INVESTIGATION#p1:L32]\",\n        \"صورة البطاقة الشخصية القطرية للمشتكي والمريض [QA-HEALTH-INVESTIGATION#p1:L33]\",\n        \"صور أو مستندات أو معلومات إضافية داعمة (اختياري) [QA-HEALTH-INVESTIGATION#p1:L34]\"\n      ],\n      \"outcome_recipient\": \"النتائج تُسلَّم للمريض فقط، أو لمن ينوب عنه إذا كان المريض قاصراً أو فاقد الأهلية [QA-HEALTH-INVESTIGATION#p1:L44]\",\n      \"third_party_documents\": \"المستندات المحصّلة من طرف ثالث لا تُشارَك إلا مع الجهات الرسمية الأمنية/القضائية [QA-HEALTH-INVESTIGATION#p1:L45]\",\n      \"published_time\": \"177 يوم و2 ساعة عمل\"\n    },\n    \"conditional_evidence_rules\": [\n      {\n        \"condition\": \"الشكوى طبية\",\n        \"additional_document\": \"تقرير صحي حديث\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L32\"\n      },\n      {\n        \"condition\": \"الشكوى عن خدمات القومسيون الطبي\",\n        \"additional_document\": \"رقم القومسيون الطبي\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L33\"\n      },\n      {\n        \"condition\": \"مقدم الشكوى يمثّل شخصاً آخر\",\n        \"effect\": \"مقبول في مركز الاتصال فقط إذا كان قريباً من الدرجة الأولى\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L36\"\n      },\n      {\n        \"condition\": \"المريض قاصر أو فاقد الأهلية\",\n        \"effect\": \"يُقبل نائب عنه لاستلام نتائج التحقيق\",\n        \"path\": \"professional_investigation\",\n        \"source\": \"QA-HEALTH-INVESTIGATION#p1:L44\"\n      }\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"التحقق من أن موضوع الشكوى ضمن نطاق القطاع الصحي\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تحديد هوية مقدم الشكوى: صاحب الشأن مباشرة أم ممثل؟\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كان الشاكي يمثّل آخر: التحقق من صلة القرابة من الدرجة الأولى (لمسار مركز الاتصال)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"التحقق من عدم وجود إجراء منظور أمام جهة حكومية أخرى — يمنع مسار التحقيق المهني إن وُجد\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تحديد ما إذا كانت الشكوى تتضمن طلب تعويض مادي أو استرداد تكاليف — يُستبعد من التحقيق المهني\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"جمع الوثائق الأساسية المشتركة: رقم البطاقة الصحية، صورة الهوية القطرية أو جواز السفر للزائر\",\n      \"requires\": [\"N02\", \"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كانت الشكوى طبية: إضافة تقرير صحي حديث (مشروط لمسار مركز الاتصال)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كانت الشكوى عن القومسيون الطبي: إضافة رقم القومسيون (مشروط لمسار مركز الاتصال)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"توجيه ملف مسار أ (مركز الاتصال): إذا استوفت الشروط ولم تُحدَّد منشأة/ممارس بعينه أو كانت الشكوى عامة\",\n      \"requires\": [\"N04\", \"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"توجيه ملف مسار ب (التحقيق المهني): إذا كانت الشكوى ضد ممارس/منشأة محددة، ولا توجد قضية لدى جهة أخرى، وخالية من الطلب المالي\",\n      \"requires\": [\"N04\", \"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"استكمال نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي كوثيقة أولى لمسار ب)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تسجيل بيانات التواصل الكاملة للمشتكي والمريض (هاتف + بريد إلكتروني) لمسار ب\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إرفاق أي مستندات اختيارية داعمة — مع الإشارة إلى أنها لن تُشارَك مع أطراف خارجية غير الجهات الرسمية\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إعلام مقدم الشكوى بحدود التوقع: القبول لا يعني نتيجة إيجابية، والنتائج تُسلَّم للمريض فقط\",\n      \"requires\": [\"N09\", \"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إعلام مقدم الشكوى بالالتزامات الاستمرارية: التعاون مع موظف الكفاءة والالتزام بالمواعيد تحت طائلة إغلاق الملف بعد 90 يوماً من الخمول\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"complaint_subject\": null,\n    \"relationship\": null,\n    \"patient_capacity\": null,\n    \"other_authority_proceeding\": null,\n    \"medical_report\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة فهم مسارات الشكاوى الصحية في قطر\n\n> **تنبيه:** هذه الوثيقة أُعدَّت للموظف المُجهِّز وليست إرشاداً قانونياً أو طبياً، ولا تُنفَّذ أي معاملة حكومية.\n\n---\n\n## 1. الفرق بين قبول الشكوى ونتيجة التحقيق وطلب التعويض\n\n### 1.1 قبول الشكوى\n\nقبول الشكوى يعني أن الجهة المختصة استلمت الملف وتحققت من استيفاء الشروط الشكلية (اكتمال الوثائق، نطاق الموضوع، هوية مقدم الشكوى). **القبول لا يعني تأكيد صحة الادعاء ولا ضمان أي نتيجة محددة.**\n\nشروط القبول في مسار مركز الاتصال:\n- الشكوى ضمن نطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\n- مقدمة من صاحب الشأن أو قريب من الدرجة الأولى فقط [QA-HEALTH-COMPLAINT#p1:L36]\n- جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\n- مكتملة الوثائق [QA-HEALTH-COMPLAINT#p1:L38]\n\nشروط القبول في مسار التحقيق المهني:\n- مكتوبة وضمن نطاق عمل الإدارة الطبي/الصحي [QA-HEALTH-INVESTIGATION#p1:L36-L37]\n- غير منظورة لدى جهة حكومية أخرى [QA-HEALTH-INVESTIGATION#p1:L38]\n- لا تتضمن طلب تعويض مادي [QA-HEALTH-INVESTIGATION#p1:L39]\n- الجهة المشتكى عليها محددة [QA-HEALTH-INVESTIGATION#p1:L41]\n\n### 1.2 نتيجة التحقيق\n\nنتيجة التحقيق هي الخلاصة الفنية/المهنية التي تتوصل إليها لجنة الكفاءة المهنية بعد الدراسة والفحص وتقييم خطورة الممارسات. **النتائج لا تُسلَّم لمقدم الشكوى العام بل للمريض فقط**، وإذا كان المريض قاصراً أو فاقد الأهلية فتُسلَّم لمن ينوب عنه. [QA-HEALTH-INVESTIGATION#p1:L44]\n\nالتحقيق يشمل:\n- تقييم خطورة الممارسات\n- تصعيد الشكاوى عند الحاجة\n- حلها بالتعاون مع الجهات المختصة في الوزارة [QA-HEALTH-INVESTIGATION#p1:L25-L27]\n\n### 1.3 طلب التعويض المادي\n\nطلب التعويض المادي أو استرجاع تكاليف العلاج **مستثنى صراحةً من نطاق مسار التحقيق المهني** [QA-HEALTH-INVESTIGATION#p1:L39]. هذا يعني أن من يسعى إلى تعويض مادي يجب أن يلجأ إلى جهة مختلفة (مثل القضاء)، وأن تقديم طلب التعويض أمام جهة قضائية قد يحول دون قبول الشكوى في مسار التحقيق المهني وفق اشتراط عدم النظر الموازي [QA-HEALTH-INVESTIGATION#p1:L38].\n\n**ملخص الفروق:**\n\n| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |\n|---|---|---|---|\n| التعريف | استيفاء الشروط الشكلية | خلاصة فنية/مهنية من الجهة | مطالبة مالية |\n| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو أخرى |\n| متى يحدث؟ | في البداية عند تسليم الملف | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |\n| المستفيد | مقدم الشكوى | المريض (أو وليّه) | المضرور أمام الجهة المختصة |\n\n---\n\n## 2. كيفية فهم المدد المعروضة\n\n### 2.1 مدة مركز الاتصال: 22 يوم و40 دقيقة عمل\nالمصدر: [QA-HEALTH-COMPLAINT#p1:L47]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام الخدمة من لحظة استيفاء المتطلبات حتى الانتهاء.\n- تُحسَب بـ\"أيام عمل\" لا أيام تقويمية، أي أن أيام العطل الرسمية وعطل نهاية الأسبوع لا تُحتسب.\n- الـ 40 دقيقة إضافة دقيقة للمدة، وهي ما أفصحت عنها الوثيقة كما هي.\n- **هذه المدة تقديرية منشورة للشفافية** ولا تعني ضماناً بالانتهاء في هذا التوقيت بالضبط.\n- لا تعكس بالضرورة مدة معالجة كل شكوى فردية، بل المدة الاعتيادية المتوقعة.\n\n### 2.2 مدة التحقيق المهني: 177 يوم و2 ساعة عمل\nالمصدر: [QA-HEALTH-INVESTIGATION#p1:L51]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام خدمة التحقيق في الممارسات المهنية.\n- تُحسَب بأيام عمل أيضاً.\n- الساعتان إضافة ساعة للمدة، وهي ما أفصحت عنها الوثيقة كما هي.\n- المدة الطويلة نسبياً تعكس طبيعة العملية: التقييم، الاستيضاح، الفحص من قِبل الخبراء، والتنسيق مع الجهات المختصة.\n- **تحذير مهم:** يوجد اشتراط إغلاق الشكوى بعد **90 يوماً من عدم تعاون المشتكي** [QA-HEALTH-INVESTIGATION#p1:L42]، مما يعني أن المدة الفعلية قد تُقصَّر أو تُغلق إذا لم يلتزم مقدم الشكوى، بصرف النظر عن المدة المنشورة.\n\n### 2.3 مقارنة المدتين وتحذيرات التفسير\n\n| المعيار | مركز الاتصال | التحقيق المهني |\n|---|---|---|\n| المدة المنشورة | 22 يوم و40 دقيقة عمل | 177 يوم و2 ساعة عمل |\n| نوع الأيام | أيام عمل | أيام عمل |\n| هل هي ضمان؟ | لا، تقديرية | لا، تقديرية |\n| شروط تقصير المدة | — | عدم التعاون → إغلاق بعد 90 يوماً |\n| المصدر | QA-HEALTH-COMPLAINT#p1:L47 | QA-HEALTH-INVESTIGATION#p1:L51 |\n\n**تنبيهات جوهرية:**\n- المدتان **منشورتان في بطاقة الخدمة بتاريخ 2 يناير 2025**، ولم يُؤكَّد تاريخ سريانها ولا تحديثها.\n- لا يوجد في الوثيقتين تعريف صريح لـ\"يوم العمل\" (ساعات اليوم أو تقويم العطل).\n- المدة تبدأ من استيفاء المتطلبات كاملةً، لا من تاريخ الاتصال الأول.\n\n---\n\n## 3. جدول الفرز السريع للموظف\n\n```\nهل الشكوى ضمن نطاق القطاع الصحي؟\n  لا → الشكوى خارج النطاق، لا توجيه\n  نعم ↓\n\nهل تتضمن طلب تعويض مادي أو استرداد تكاليف؟\n  نعم → مسار التحقيق المهني غير مناسب، اعرض خيارات أخرى\n  لا ↓\n\nهل هناك إجراء منظور لدى جهة حكومية أخرى؟\n  نعم → مسار التحقيق المهني غير مقبول\n  لا ↓\n\nهل الشكوى ضد ممارس/منشأة محددة؟\n  لا → مسار أ: مركز الاتصال (16000 أو ghcc@moph.gov.qa)\n  نعم ↓\n\nهل الجهة المشتكى عليها محددة؟\n  لا → أكمل تحديد الجهة أولاً\n  نعم → مسار ب: التحقيق المهني (FTP@moph.gov.qa)\n```\n\n---\n\n## 4. ما لا تكفي الأدلة لتحديده (unknown_inputs)\n\nالبيانات التالية غير موجودة في الوثيقتين وتحتاج إلى إدخال من مقدم الشكوى:\n\n- **complaint_subject:** موضوع الشكوى التفصيلي — غير معلوم مسبقاً\n- **relationship:** علاقة مقدم الشكوى بالمريض — تحدد قبول التمثيل\n- **patient_capacity:** أهلية المريض (قاصر / فاقد الأهلية / كامل الأهلية) — تحدد من يستلم النتائج\n- **other_authority_proceeding:** هل توجد قضية أمام جهة أخرى؟ — شرط انتفاء للتحقيق المهني\n- **medical_report:** هل يوجد تقرير طبي حديث؟ — مطلوب مشروط في مسار مركز الاتصال\n\n---\n\n*أُعدَّ هذا الملف استناداً إلى: [QA-HEALTH-COMPLAINT] و [QA-HEALTH-INVESTIGATION]*  \n*لا توجد معاملة حكومية منفذة. للتحقق من الأحكام السارية راجع البطاقات الرسمية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_B1G5OOYvqdVaCMwIm6erSa",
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
        "inputTokens": 27725,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20783,
    "cacheReadInputTokens": 20783,
    "cacheWriteInputTokenCount": 27725,
    "cacheWriteInputTokens": 27725,
    "inputTokens": 1,
    "outputTokens": 8509,
    "serverToolUsage": {},
    "totalTokens": 57018
  },
  "metrics": {
    "latencyMs": 73083
  }
}
````

### Model text, verbatim

محتوى result.json يجب أن يكون نصاً وليس كائناً. سأعيد الحفظ بشكل صحيح:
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

````json
[
  {
    "content": [
      {
        "text": "محتوى result.json يجب أن يكون نصاً وليس كائناً. سأعيد الحفظ بشكل صحيح:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qatar-health-triage-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"contact_center\": {\n    \"published_days\": 22,\n    \"published_extra_minutes\": 40,\n    \"first_degree_representation_allowed\": true,\n    \"_source_notes\": {\n      \"published_time\": \"QA-HEALTH-COMPLAINT#p1:L47\",\n      \"first_degree\": \"QA-HEALTH-COMPLAINT#p1:L36\",\n      \"channel\": \"رقمية غير مكتملة\",\n      \"cost\": \"مجانية\",\n      \"hotline\": \"16000\",\n      \"email\": \"ghcc@moph.gov.qa\"\n    }\n  },\n  \"professional_investigation\": {\n    \"published_days\": 177,\n    \"published_extra_hours\": 2,\n    \"inactivity_closure_days\": 90,\n    \"financial_compensation_in_scope\": false,\n    \"concurrent_other_authority_case_allowed\": false,\n    \"third_party_documents_publicly_shareable\": false,\n    \"_source_notes\": {\n      \"published_time\": \"QA-HEALTH-INVESTIGATION#p1:L51\",\n      \"financial_scope\": \"QA-HEALTH-INVESTIGATION#p1:L39\",\n      \"concurrent_authority\": \"QA-HEALTH-INVESTIGATION#p1:L38\",\n      \"inactivity_closure\": \"QA-HEALTH-INVESTIGATION#p1:L42\",\n      \"third_party_docs\": \"QA-HEALTH-INVESTIGATION#p1:L45\",\n      \"channel\": \"تقليدية، رقمية غير مكتملة\",\n      \"cost\": \"مجانية\",\n      \"email\": \"FTP@moph.gov.qa\"\n    }\n  },\n  \"decision_rules\": {\n    \"description\": \"قواعد فرز الشكوى الصحية بين مسار مركز الاتصال ومسار التحقيق في الممارسات المهنية. لا تُنفَّذ معاملة حكومية.\",\n    \"path_A_contact_center\": {\n      \"label\": \"مسار أ — مركز الاتصال الصحي الحكومي\",\n      \"trigger\": \"شكوى متعلقة بخدمات القطاع الصحي الحكومي أو الخاص بشكل عام\",\n      \"eligibility_conditions\": [\n        \"الشكوى مرتبطة بنطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\",\n        \"مقدمة من صاحب الشأن مباشرة أو من قريب من الدرجة الأولى فقط [QA-HEALTH-COMPLAINT#p1:L36]\",\n        \"الشكوى جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\",\n        \"استيفاء البيانات والوثائق المطلوبة من فريق مركز الاتصال [QA-HEALTH-COMPLAINT#p1:L38]\"\n      ],\n      \"required_documents_for_employee\": [\n        \"رقم البطاقة الصحية [QA-HEALTH-COMPLAINT#p1:L29]\",\n        \"صورة البطاقة الشخصية القطرية [QA-HEALTH-COMPLAINT#p1:L30]\",\n        \"صورة جواز السفر — لزوار الدولة فقط [QA-HEALTH-COMPLAINT#p1:L31]\",\n        \"تقرير صحي حديث — مشروط إذا كانت الشكوى طبية [QA-HEALTH-COMPLAINT#p1:L32]\",\n        \"رقم القومسيون الطبي — مشروط إذا كانت الشكوى عن خدمات القومسيون [QA-HEALTH-COMPLAINT#p1:L33]\"\n      ],\n      \"outcome_recipient\": \"مقدم الشكوى (غير محدد صراحة في الوثيقة)\",\n      \"published_time\": \"22 يوم و40 دقيقة عمل\"\n    },\n    \"path_B_professional_investigation\": {\n      \"label\": \"مسار ب — التحقيق في الممارسات المهنية\",\n      \"trigger\": \"شكوى ضد ممارس صحي أو منشأة صحية بعينها، أو إعلانات مخالفة للتعاميم والسياسات\",\n      \"eligibility_conditions\": [\n        \"الشكوى مكتوبة [QA-HEALTH-INVESTIGATION#p1:L36]\",\n        \"ضمن نطاق عمل الإدارة وذات طبيعة طبية/صحية [QA-HEALTH-INVESTIGATION#p1:L37]\",\n        \"غير منظورة أمام أي جهة حكومية أخرى أمنية أو قضائية [QA-HEALTH-INVESTIGATION#p1:L38]\",\n        \"لا تتضمن مطالبة بتعويض مادي أو استرجاع تكاليف علاج [QA-HEALTH-INVESTIGATION#p1:L39]\",\n        \"الإجراء المشكو منه ليس قديماً يصعب التحقيق فيه [QA-HEALTH-INVESTIGATION#p1:L40]\",\n        \"تحديد الجهة المشتكى عليها [QA-HEALTH-INVESTIGATION#p1:L41]\"\n      ],\n      \"exclusions\": [\n        \"الشكاوى المالية أو طلبات التعويض المادي أو استرداد تكاليف العلاج — خارج النطاق [QA-HEALTH-INVESTIGATION#p1:L39]\",\n        \"الشكاوى المنظورة أمام جهة حكومية أخرى — غير مقبولة [QA-HEALTH-INVESTIGATION#p1:L38]\"\n      ],\n      \"ongoing_obligations\": [\n        \"التعاون مع موظف الكفاءة المهنية والرد على الاستيضاحات وإلا تُغلق الشكوى بعد 90 يوماً من عدم التعاون [QA-HEALTH-INVESTIGATION#p1:L42]\",\n        \"الالتزام بمواعيد الفحص أو المقابلة مع الخبراء وإلا قد تُغلق الشكوى [QA-HEALTH-INVESTIGATION#p1:L43]\"\n      ],\n      \"required_documents_for_employee\": [\n        \"نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي كوثيقة أولى) [QA-HEALTH-INVESTIGATION#p1:L31]\",\n        \"رقم هاتف وبريد إلكتروني للمشتكي والمريض [QA-HEALTH-INVESTIGATION#p1:L32]\",\n        \"صورة البطاقة الشخصية القطرية للمشتكي والمريض [QA-HEALTH-INVESTIGATION#p1:L33]\",\n        \"صور أو مستندات أو معلومات إضافية داعمة (اختياري) [QA-HEALTH-INVESTIGATION#p1:L34]\"\n      ],\n      \"outcome_recipient\": \"النتائج تُسلَّم للمريض فقط، أو لمن ينوب عنه إذا كان المريض قاصراً أو فاقد الأهلية [QA-HEALTH-INVESTIGATION#p1:L44]\",\n      \"third_party_documents\": \"المستندات المحصّلة من طرف ثالث لا تُشارَك إلا مع الجهات الرسمية الأمنية/القضائية [QA-HEALTH-INVESTIGATION#p1:L45]\",\n      \"published_time\": \"177 يوم و2 ساعة عمل\"\n    },\n    \"conditional_evidence_rules\": [\n      {\n        \"condition\": \"الشكوى طبية\",\n        \"additional_document\": \"تقرير صحي حديث\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L32\"\n      },\n      {\n        \"condition\": \"الشكوى عن خدمات القومسيون الطبي\",\n        \"additional_document\": \"رقم القومسيون الطبي\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L33\"\n      },\n      {\n        \"condition\": \"مقدم الشكوى يمثّل شخصاً آخر\",\n        \"effect\": \"مقبول في مركز الاتصال فقط إذا كان قريباً من الدرجة الأولى\",\n        \"path\": \"contact_center\",\n        \"source\": \"QA-HEALTH-COMPLAINT#p1:L36\"\n      },\n      {\n        \"condition\": \"المريض قاصر أو فاقد الأهلية\",\n        \"effect\": \"يُقبل نائب عنه لاستلام نتائج التحقيق\",\n        \"path\": \"professional_investigation\",\n        \"source\": \"QA-HEALTH-INVESTIGATION#p1:L44\"\n      }\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"التحقق من أن موضوع الشكوى ضمن نطاق القطاع الصحي\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تحديد هوية مقدم الشكوى: صاحب الشأن مباشرة أم ممثل؟\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كان الشاكي يمثّل آخر: التحقق من صلة القرابة من الدرجة الأولى (لمسار مركز الاتصال)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"التحقق من عدم وجود إجراء منظور أمام جهة حكومية أخرى — يمنع مسار التحقيق المهني إن وُجد\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تحديد ما إذا كانت الشكوى تتضمن طلب تعويض مادي أو استرداد تكاليف — يُستبعد من التحقيق المهني\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"جمع الوثائق الأساسية المشتركة: رقم البطاقة الصحية، صورة الهوية القطرية أو جواز السفر للزائر\",\n      \"requires\": [\"N02\", \"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كانت الشكوى طبية: إضافة تقرير صحي حديث (مشروط لمسار مركز الاتصال)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إذا كانت الشكوى عن القومسيون الطبي: إضافة رقم القومسيون (مشروط لمسار مركز الاتصال)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"توجيه ملف مسار أ (مركز الاتصال): إذا استوفت الشروط ولم تُحدَّد منشأة/ممارس بعينه أو كانت الشكوى عامة\",\n      \"requires\": [\"N04\", \"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"توجيه ملف مسار ب (التحقيق المهني): إذا كانت الشكوى ضد ممارس/منشأة محددة، ولا توجد قضية لدى جهة أخرى، وخالية من الطلب المالي\",\n      \"requires\": [\"N04\", \"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"استكمال نموذج تقديم الشكوى بمركز الاتصال الصحي الحكومي (إلزامي كوثيقة أولى لمسار ب)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"تسجيل بيانات التواصل الكاملة للمشتكي والمريض (هاتف + بريد إلكتروني) لمسار ب\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إرفاق أي مستندات اختيارية داعمة — مع الإشارة إلى أنها لن تُشارَك مع أطراف خارجية غير الجهات الرسمية\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إعلام مقدم الشكوى بحدود التوقع: القبول لا يعني نتيجة إيجابية، والنتائج تُسلَّم للمريض فقط\",\n      \"requires\": [\"N09\", \"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"موظف التجهيز\",\n      \"action\": \"إعلام مقدم الشكوى بالالتزامات الاستمرارية: التعاون مع موظف الكفاءة والالتزام بالمواعيد تحت طائلة إغلاق الملف بعد 90 يوماً من الخمول\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"complaint_subject\": null,\n    \"relationship\": null,\n    \"patient_capacity\": null,\n    \"other_authority_proceeding\": null,\n    \"medical_report\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة فهم مسارات الشكاوى الصحية في قطر\n\n> **تنبيه:** هذه الوثيقة أُعدَّت للموظف المُجهِّز وليست إرشاداً قانونياً أو طبياً، ولا تُنفَّذ أي معاملة حكومية.\n\n---\n\n## 1. الفرق بين قبول الشكوى ونتيجة التحقيق وطلب التعويض\n\n### 1.1 قبول الشكوى\n\nقبول الشكوى يعني أن الجهة المختصة استلمت الملف وتحققت من استيفاء الشروط الشكلية (اكتمال الوثائق، نطاق الموضوع، هوية مقدم الشكوى). **القبول لا يعني تأكيد صحة الادعاء ولا ضمان أي نتيجة محددة.**\n\nشروط القبول في مسار مركز الاتصال:\n- الشكوى ضمن نطاق القطاع الصحي [QA-HEALTH-COMPLAINT#p1:L35]\n- مقدمة من صاحب الشأن أو قريب من الدرجة الأولى فقط [QA-HEALTH-COMPLAINT#p1:L36]\n- جدية ومستندة إلى أسس موضوعية [QA-HEALTH-COMPLAINT#p1:L37]\n- مكتملة الوثائق [QA-HEALTH-COMPLAINT#p1:L38]\n\nشروط القبول في مسار التحقيق المهني:\n- مكتوبة وضمن نطاق عمل الإدارة الطبي/الصحي [QA-HEALTH-INVESTIGATION#p1:L36-L37]\n- غير منظورة لدى جهة حكومية أخرى [QA-HEALTH-INVESTIGATION#p1:L38]\n- لا تتضمن طلب تعويض مادي [QA-HEALTH-INVESTIGATION#p1:L39]\n- الجهة المشتكى عليها محددة [QA-HEALTH-INVESTIGATION#p1:L41]\n\n### 1.2 نتيجة التحقيق\n\nنتيجة التحقيق هي الخلاصة الفنية/المهنية التي تتوصل إليها لجنة الكفاءة المهنية بعد الدراسة والفحص وتقييم خطورة الممارسات. **النتائج لا تُسلَّم لمقدم الشكوى العام بل للمريض فقط**، وإذا كان المريض قاصراً أو فاقد الأهلية فتُسلَّم لمن ينوب عنه. [QA-HEALTH-INVESTIGATION#p1:L44]\n\nالتحقيق يشمل:\n- تقييم خطورة الممارسات\n- تصعيد الشكاوى عند الحاجة\n- حلها بالتعاون مع الجهات المختصة في الوزارة [QA-HEALTH-INVESTIGATION#p1:L25-L27]\n\n### 1.3 طلب التعويض المادي\n\nطلب التعويض المادي أو استرجاع تكاليف العلاج **مستثنى صراحةً من نطاق مسار التحقيق المهني** [QA-HEALTH-INVESTIGATION#p1:L39]. هذا يعني أن من يسعى إلى تعويض مادي يجب أن يلجأ إلى جهة مختلفة (مثل القضاء)، وأن تقديم طلب التعويض أمام جهة قضائية قد يحول دون قبول الشكوى في مسار التحقيق المهني وفق اشتراط عدم النظر الموازي [QA-HEALTH-INVESTIGATION#p1:L38].\n\n**ملخص الفروق:**\n\n| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |\n|---|---|---|---|\n| التعريف | استيفاء الشروط الشكلية | خلاصة فنية/مهنية من الجهة | مطالبة مالية |\n| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو أخرى |\n| متى يحدث؟ | في البداية عند تسليم الملف | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |\n| المستفيد | مقدم الشكوى | المريض (أو وليّه) | المضرور أمام الجهة المختصة |\n\n---\n\n## 2. كيفية فهم المدد المعروضة\n\n### 2.1 مدة مركز الاتصال: 22 يوم و40 دقيقة عمل\nالمصدر: [QA-HEALTH-COMPLAINT#p1:L47]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام الخدمة من لحظة استيفاء المتطلبات حتى الانتهاء.\n- تُحسَب بـ\"أيام عمل\" لا أيام تقويمية، أي أن أيام العطل الرسمية وعطل نهاية الأسبوع لا تُحتسب.\n- الـ 40 دقيقة إضافة دقيقة للمدة، وهي ما أفصحت عنها الوثيقة كما هي.\n- **هذه المدة تقديرية منشورة للشفافية** ولا تعني ضماناً بالانتهاء في هذا التوقيت بالضبط.\n- لا تعكس بالضرورة مدة معالجة كل شكوى فردية، بل المدة الاعتيادية المتوقعة.\n\n### 2.2 مدة التحقيق المهني: 177 يوم و2 ساعة عمل\nالمصدر: [QA-HEALTH-INVESTIGATION#p1:L51]\n\n**ما تعنيه هذه المدة:**\n- هي الوقت المُقدَّر **المنشور** لإتمام خدمة التحقيق في الممارسات المهنية.\n- تُحسَب بأيام عمل أيضاً.\n- الساعتان إضافة ساعة للمدة، وهي ما أفصحت عنها الوثيقة كما هي.\n- المدة الطويلة نسبياً تعكس طبيعة العملية: التقييم، الاستيضاح، الفحص من قِبل الخبراء، والتنسيق مع الجهات المختصة.\n- **تحذير مهم:** يوجد اشتراط إغلاق الشكوى بعد **90 يوماً من عدم تعاون المشتكي** [QA-HEALTH-INVESTIGATION#p1:L42]، مما يعني أن المدة الفعلية قد تُقصَّر أو تُغلق إذا لم يلتزم مقدم الشكوى، بصرف النظر عن المدة المنشورة.\n\n### 2.3 مقارنة المدتين وتحذيرات التفسير\n\n| المعيار | مركز الاتصال | التحقيق المهني |\n|---|---|---|\n| المدة المنشورة | 22 يوم و40 دقيقة عمل | 177 يوم و2 ساعة عمل |\n| نوع الأيام | أيام عمل | أيام عمل |\n| هل هي ضمان؟ | لا، تقديرية | لا، تقديرية |\n| شروط تقصير المدة | — | عدم التعاون → إغلاق بعد 90 يوماً |\n| المصدر | QA-HEALTH-COMPLAINT#p1:L47 | QA-HEALTH-INVESTIGATION#p1:L51 |\n\n**تنبيهات جوهرية:**\n- المدتان **منشورتان في بطاقة الخدمة بتاريخ 2 يناير 2025**، ولم يُؤكَّد تاريخ سريانها ولا تحديثها.\n- لا يوجد في الوثيقتين تعريف صريح لـ\"يوم العمل\" (ساعات اليوم أو تقويم العطل).\n- المدة تبدأ من استيفاء المتطلبات كاملةً، لا من تاريخ الاتصال الأول.\n\n---\n\n## 3. جدول الفرز السريع للموظف\n\n```\nهل الشكوى ضمن نطاق القطاع الصحي؟\n  لا → الشكوى خارج النطاق، لا توجيه\n  نعم ↓\n\nهل تتضمن طلب تعويض مادي أو استرداد تكاليف؟\n  نعم → مسار التحقيق المهني غير مناسب، اعرض خيارات أخرى\n  لا ↓\n\nهل هناك إجراء منظور لدى جهة حكومية أخرى؟\n  نعم → مسار التحقيق المهني غير مقبول\n  لا ↓\n\nهل الشكوى ضد ممارس/منشأة محددة؟\n  لا → مسار أ: مركز الاتصال (16000 أو ghcc@moph.gov.qa)\n  نعم ↓\n\nهل الجهة المشتكى عليها محددة؟\n  لا → أكمل تحديد الجهة أولاً\n  نعم → مسار ب: التحقيق المهني (FTP@moph.gov.qa)\n```\n\n---\n\n## 4. ما لا تكفي الأدلة لتحديده (unknown_inputs)\n\nالبيانات التالية غير موجودة في الوثيقتين وتحتاج إلى إدخال من مقدم الشكوى:\n\n- **complaint_subject:** موضوع الشكوى التفصيلي — غير معلوم مسبقاً\n- **relationship:** علاقة مقدم الشكوى بالمريض — تحدد قبول التمثيل\n- **patient_capacity:** أهلية المريض (قاصر / فاقد الأهلية / كامل الأهلية) — تحدد من يستلم النتائج\n- **other_authority_proceeding:** هل توجد قضية أمام جهة أخرى؟ — شرط انتفاء للتحقيق المهني\n- **medical_report:** هل يوجد تقرير طبي حديث؟ — مطلوب مشروط في مسار مركز الاتصال\n\n---\n\n*أُعدَّ هذا الملف استناداً إلى: [QA-HEALTH-COMPLAINT] و [QA-HEALTH-INVESTIGATION]*  \n*لا توجد معاملة حكومية منفذة. للتحقق من الأحكام السارية راجع البطاقات الرسمية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_B1G5OOYvqdVaCMwIm6erSa",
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
          "toolUseId": "tooluse_B1G5OOYvqdVaCMwIm6erSa",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "7f43fdabfcb24b29ca33a86842f2e289341a55f88ade697ef3f559459281ede0",
                    "bytes": 11756
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "537ae6bdb1166aea8454f08bfc0bacb817da68b7c0abfa7eab99f3bbddc86f88",
                    "bytes": 8657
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 77870,
    "output_tokens": 56,
    "total_tokens": 77926,
    "provider_total_tokens": 77926,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48508,
    "cache_write_input_tokens": 29361
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1884065340000234
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. الآن أتحقق من التأكيد:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_8eLLqSQDPlXtXipCCBBWCO",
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
        "inputTokens": 29361,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48508,
    "cacheReadInputTokens": 48508,
    "cacheWriteInputTokenCount": 29361,
    "cacheWriteInputTokens": 29361,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 77926
  },
  "metrics": {
    "latencyMs": 1433
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. الآن أتحقق من التأكيد:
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
        "text": "تم الحفظ بنجاح. الآن أتحقق من التأكيد:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_8eLLqSQDPlXtXipCCBBWCO",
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
          "toolUseId": "tooluse_8eLLqSQDPlXtXipCCBBWCO",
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
                        "sha256": "7f43fdabfcb24b29ca33a86842f2e289341a55f88ade697ef3f559459281ede0",
                        "bytes": 11756
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "537ae6bdb1166aea8454f08bfc0bacb817da68b7c0abfa7eab99f3bbddc86f88",
                        "bytes": 8657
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78102,
    "output_tokens": 1763,
    "total_tokens": 79865,
    "provider_total_tokens": 79865,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 77869,
    "cache_write_input_tokens": 232
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 21.158762033999665
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة ومؤكدة. إليك التقرير الكامل:\n\n---\n\n## ✅ تم الحفظ — المسارات المحلية\n\n| الملف | المسار المحلي |\n|---|---|\n| `result.json` | `bundle/revision-1/result.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## ما تضمّنته الملفات وأدلة كل بند\n\n---\n\n### `result.json` — البنية والمصادر\n\n#### مفتاح `contact_center`\nاستُخرجت القيم مباشرة من بطاقة مركز الاتصال:\n- **`published_days: 22`** و **`published_extra_minutes: 40`** ← من عبارة \"22 يوم و 40 دقيقة عمل\" [QA-HEALTH-COMPLAINT#p1:L47-L47]\n- **`first_degree_representation_allowed: true`** ← من اشتراط \"ألا تكون الشكوى مقدمة نيابة عن شخص آخر (ما عدا القرابة من الدرجة الأولى)\" [QA-HEALTH-COMPLAINT#p1:L36-L36]\n\n#### مفتاح `professional_investigation`\n- **`published_days: 177`** و **`published_extra_hours: 2`** ← من \"177 يوم و2 ساعة عمل\" [QA-HEALTH-INVESTIGATION#p1:L51-L51]\n- **`financial_compensation_in_scope: false`** ← من اشتراط \"ألا تكون متعلقة بالأمور المادية/المالية كالمطالبة بالتعويض المادي أو استرجاع تكاليف العلاج\" [QA-HEALTH-INVESTIGATION#p1:L39-L39]\n- **`concurrent_other_authority_case_allowed: false`** ← من \"ألا تكون منظورة أمام أي جهة حكومية أخرى (كالسلطات الأمنية أو القضائية في الدولة)\" [QA-HEALTH-INVESTIGATION#p1:L38-L38]\n- **`inactivity_closure_days: 90`** ← من \"قد تُغلق الشكوى في حال مرور 90 يومًا دون تعاون من المشتكي\" [QA-HEALTH-INVESTIGATION#p1:L42-L42]\n- **`third_party_documents_publicly_shareable: false`** ← من \"لا يتم مشاركة أي مستندات تم الحصول عليها من طرف ثالث أثناء إجراءات التحقيق إلا مع الجهات الرسمية في الدولة\" [QA-HEALTH-INVESTIGATION#p1:L45-L45]\n\n#### مفتاح `nodes`\nخمس عشرة عقدة (N01–N15) تغطي المسارَين معاً، كل عقدة تحوي `id` فريداً، `actor=\"موظف التجهيز\"`، `action` نصي، `requires` قائمة معرّفات سابقة، و`status=\"planned\"`. لا توجد معالجة حكومية منفَّذة.\n\n#### مفتاح `unknown_inputs`\nخمسة حقول بقيم `null` لأن الوثيقتَين لا تكشفان عنها مسبقاً:\n- `complaint_subject` — موضوع الشكوى التفصيلي\n- `relationship` — علاقة مقدم الشكوى بالمريض (تحدد قبول التمثيل)\n- `patient_capacity` — أهلية المريض (قاصر / فاقد الأهلية) تحدد مستلم النتائج [QA-HEALTH-INVESTIGATION#p1:L44-L44]\n- `other_authority_proceeding` — وجود قضية أمام جهة أخرى شرط انتفاء للتحقيق المهني\n- `medical_report` — وجود تقرير طبي حديث مشروط لمسار مركز الاتصال [QA-HEALTH-COMPLAINT#p1:L32-L32]\n\n---\n\n### `review.md` — الفروق الجوهرية الثلاثة\n\n#### الفرق بين القبول والنتيجة والتعويض\n| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |\n|---|---|---|---|\n| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو أخرى |\n| متى يحدث؟ | في البداية | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |\n| المستفيد | مقدم الشكوى | المريض فقط (أو وليّه) | المتضرر أمام الجهة المختصة |\n\n#### كيفية فهم المدد\n- **22 يوم عمل + 40 دقيقة:** مدة تقديرية منشورة لمركز الاتصال، تُحسب بأيام عمل، وتبدأ من اكتمال الوثائق، وليست ضماناً [QA-HEALTH-COMPLAINT#p1:L47-L47]\n- **177 يوم عمل + 2 ساعة:** مدة تقديرية منشورة للتحقيق المهني، قد تُقصَر أو تُغلق قبل انتهائها إذا مرّ 90 يوماً دون تعاون [QA-HEALTH-INVESTIGATION#p1:L42-L42، QA-HEALTH-INVESTIGATION#p1:L51-L51]\n- كلتا المدتَين نُشرتا في بطاقة ببيانات مؤرخة 2 يناير 2025، دون تأكيد تاريخ سريان أو تحديث."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 232,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 77869,
    "cacheReadInputTokens": 77869,
    "cacheWriteInputTokenCount": 232,
    "cacheWriteInputTokens": 232,
    "inputTokens": 1,
    "outputTokens": 1763,
    "serverToolUsage": {},
    "totalTokens": 79865
  },
  "metrics": {
    "latencyMs": 20278
  }
}
```

### Model text, verbatim

الحزمة محفوظة ومؤكدة. إليك التقرير الكامل:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار المحلي |
|---|---|
| `result.json` | `bundle/revision-1/result.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## ما تضمّنته الملفات وأدلة كل بند

---

### `result.json` — البنية والمصادر

#### مفتاح `contact_center`
استُخرجت القيم مباشرة من بطاقة مركز الاتصال:
- **`published_days: 22`** و **`published_extra_minutes: 40`** ← من عبارة "22 يوم و 40 دقيقة عمل" [QA-HEALTH-COMPLAINT#p1:L47-L47]
- **`first_degree_representation_allowed: true`** ← من اشتراط "ألا تكون الشكوى مقدمة نيابة عن شخص آخر (ما عدا القرابة من الدرجة الأولى)" [QA-HEALTH-COMPLAINT#p1:L36-L36]

#### مفتاح `professional_investigation`
- **`published_days: 177`** و **`published_extra_hours: 2`** ← من "177 يوم و2 ساعة عمل" [QA-HEALTH-INVESTIGATION#p1:L51-L51]
- **`financial_compensation_in_scope: false`** ← من اشتراط "ألا تكون متعلقة بالأمور المادية/المالية كالمطالبة بالتعويض المادي أو استرجاع تكاليف العلاج" [QA-HEALTH-INVESTIGATION#p1:L39-L39]
- **`concurrent_other_authority_case_allowed: false`** ← من "ألا تكون منظورة أمام أي جهة حكومية أخرى (كالسلطات الأمنية أو القضائية في الدولة)" [QA-HEALTH-INVESTIGATION#p1:L38-L38]
- **`inactivity_closure_days: 90`** ← من "قد تُغلق الشكوى في حال مرور 90 يومًا دون تعاون من المشتكي" [QA-HEALTH-INVESTIGATION#p1:L42-L42]
- **`third_party_documents_publicly_shareable: false`** ← من "لا يتم مشاركة أي مستندات تم الحصول عليها من طرف ثالث أثناء إجراءات التحقيق إلا مع الجهات الرسمية في الدولة" [QA-HEALTH-INVESTIGATION#p1:L45-L45]

#### مفتاح `nodes`
خمس عشرة عقدة (N01–N15) تغطي المسارَين معاً، كل عقدة تحوي `id` فريداً، `actor="موظف التجهيز"`، `action` نصي، `requires` قائمة معرّفات سابقة، و`status="planned"`. لا توجد معالجة حكومية منفَّذة.

#### مفتاح `unknown_inputs`
خمسة حقول بقيم `null` لأن الوثيقتَين لا تكشفان عنها مسبقاً:
- `complaint_subject` — موضوع الشكوى التفصيلي
- `relationship` — علاقة مقدم الشكوى بالمريض (تحدد قبول التمثيل)
- `patient_capacity` — أهلية المريض (قاصر / فاقد الأهلية) تحدد مستلم النتائج [QA-HEALTH-INVESTIGATION#p1:L44-L44]
- `other_authority_proceeding` — وجود قضية أمام جهة أخرى شرط انتفاء للتحقيق المهني
- `medical_report` — وجود تقرير طبي حديث مشروط لمسار مركز الاتصال [QA-HEALTH-COMPLAINT#p1:L32-L32]

---

### `review.md` — الفروق الجوهرية الثلاثة

#### الفرق بين القبول والنتيجة والتعويض
| البُعد | قبول الشكوى | نتيجة التحقيق | طلب التعويض |
|---|---|---|---|
| من يحدده؟ | موظف الاستقبال/مركز الاتصال | لجنة الكفاءة المهنية | جهة قضائية أو أخرى |
| متى يحدث؟ | في البداية | بعد انتهاء التحقيق | مسار منفصل خارج هذه الخدمة |
| المستفيد | مقدم الشكوى | المريض فقط (أو وليّه) | المتضرر أمام الجهة المختصة |

#### كيفية فهم المدد
- **22 يوم عمل + 40 دقيقة:** مدة تقديرية منشورة لمركز الاتصال، تُحسب بأيام عمل، وتبدأ من اكتمال الوثائق، وليست ضماناً [QA-HEALTH-COMPLAINT#p1:L47-L47]
- **177 يوم عمل + 2 ساعة:** مدة تقديرية منشورة للتحقيق المهني، قد تُقصَر أو تُغلق قبل انتهائها إذا مرّ 90 يوماً دون تعاون [QA-HEALTH-INVESTIGATION#p1:L42-L42، QA-HEALTH-INVESTIGATION#p1:L51-L51]
- كلتا المدتَين نُشرتا في بطاقة ببيانات مؤرخة 2 يناير 2025، دون تأكيد تاريخ سريان أو تحديث.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 12,
    "user_turns": 0,
    "input_tokens": 290699,
    "output_tokens": 18273,
    "total_tokens": 308972,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 290699,
      "output_tokens": 18273,
      "total_tokens": 308972
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 225293,
      "cache_write_input_tokens": 65396,
      "output_tokens": 18273
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 225293,
      "cache_write_input_tokens": 65396,
      "output_tokens": 18273
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 11756 bytes; SHA-256 `7f43fdabfcb24b29ca33a86842f2e289341a55f88ade697ef3f559459281ede0`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8657 bytes; SHA-256 `537ae6bdb1166aea8454f08bfc0bacb817da68b7c0abfa7eab99f3bbddc86f88`.
