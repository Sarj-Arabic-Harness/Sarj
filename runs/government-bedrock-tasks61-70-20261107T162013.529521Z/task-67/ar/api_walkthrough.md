# Exact Bedrock Converse walkthrough — GOV-TA-LB-010-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-010-ar",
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
    "conditions_sha256": "a8d490473e57bea5863425bf8698a1aabde14d3a1343330099eeb164d210295e",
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
        "text": "دقّق صفحة أقلام النفوس اللبنانية لإرشاد من تريد إعادة قيدها بعد الطلاق أو الترمل. قارن إعادة قيد المطلقة إلى والديها داخل المحافظة ذاتها، وإعادة القيد إلى محافظة أخرى، والفقرة التي تجمع المطلقة والأرملة بلا أولاد. ميّز ذلك من تسجيل الطلاق نفسه، وبيّن المستندات وتسلسل الإحالة واختلاف الرسوم وصياغة الزمن. لا توجد بيانات مواطنة. احفظ review.md وresult.json بمفاتيح same_governorate_stamp_count,same_governorate_stamp_lbp,same_governorate_total_lbp,other_governorate_listed_fee_lbp,combined_route_listed_fee_lbp,combined_route_listed_days (أعداد مستخرجة من الفقرات المحددة لا رسوم موحدة)، widow_specific_documents_fully_established (منطقية)، current_payable_fee,applicant_route (null إن لم يحسمهما الدليل). وثّق التعارضات ولا توحّد الرسوم أو تصلح المستندات الرسمية من عندك. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13351,
    "output_tokens": 28,
    "total_tokens": 13379,
    "provider_total_tokens": 13379,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 626
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3478937240006417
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
            "toolUseId": "tooluse_TurrJA9n9FSQZYxRL86oUp",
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
        "inputTokens": 626,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 626,
    "cacheWriteInputTokens": 626,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13379
  },
  "metrics": {
    "latencyMs": 922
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
          "toolUseId": "tooluse_TurrJA9n9FSQZYxRL86oUp",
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
          "toolUseId": "tooluse_TurrJA9n9FSQZYxRL86oUp",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-CIVIL-REGISTRY",
                    "title": "دوائر أقلام النفوس، جميع المعاملات",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:55:41.388405+00:00",
                    "sha256": "99ca64bd8246cef576edda0b69486dce3b8fb943bc85b405b73b73d1b897c165",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      397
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
    "input_tokens": 13576,
    "output_tokens": 108,
    "total_tokens": 13684,
    "provider_total_tokens": 13684,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13348,
    "cache_write_input_tokens": 227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8445134949997737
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
              "document_id": "LB-CIVIL-REGISTRY",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_uEQDzaSLbEocmzE02tVgit",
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
        "inputTokens": 227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13348,
    "cacheReadInputTokens": 13348,
    "cacheWriteInputTokenCount": 227,
    "cacheWriteInputTokens": 227,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 13684
  },
  "metrics": {
    "latencyMs": 1450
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
            "document_id": "LB-CIVIL-REGISTRY",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_uEQDzaSLbEocmzE02tVgit",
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
          "toolUseId": "tooluse_uEQDzaSLbEocmzE02tVgit",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-CIVIL-REGISTRY",
                  "title": "دوائر أقلام النفوس، جميع المعاملات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:55:41.388405+00:00",
                  "sha256": "99ca64bd8246cef576edda0b69486dce3b8fb943bc85b405b73b73d1b897c165",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تأكّد من أنّ اسمك موجود على القوائم الانتخابية"
                  },
                  {
                    "line": 2,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 3,
                    "text": "أدخل رقم الإستمارة"
                  },
                  {
                    "line": 4,
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 5,
                    "text": "بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 6,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 7,
                    "text": "<http://www.moim.gov.lb>"
                  },
                  {
                    "line": 8,
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 9,
                    "text": "Francais"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 12,
                    "text": "مطلوب 3 أحرف كحد أدنى"
                  },
                  {
                    "line": 13,
                    "text": "تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"
                  },
                  {
                    "line": 14,
                    "text": "قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"
                  },
                  {
                    "line": 15,
                    "text": "اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"
                  },
                  {
                    "line": 16,
                    "text": "<https://www.dgcs.gov.lb/>"
                  },
                  {
                    "line": 17,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 18,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 19,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 20,
                    "text": "بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 21,
                    "text": "إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"
                  },
                  {
                    "line": 22,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 23,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 24,
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 25,
                    "text": "الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"
                  },
                  {
                    "line": 26,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 27,
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 28,
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 29,
                    "text": "تسجيل طلاق"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "- وثيقة طلاق مُطابقة للقيود ومنظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 32,
                    "text": "- الحكم الشرعي او الروحي (النهائي - صالح للتنفيذ)"
                  },
                  {
                    "line": 33,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 34,
                    "text": "- بيان قيد عائلي للمطلقين وبيان قيد عائلي لوالدي المطلقة."
                  },
                  {
                    "line": 35,
                    "text": "- قرار تنفيذي في حال كان الطلاق غيابياً."
                  },
                  {
                    "line": 36,
                    "text": "- اي مستند آخر مثبت للقيود."
                  },
                  {
                    "line": 37,
                    "text": "<table>"
                  },
                  {
                    "line": 38,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 39,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>من يوم الى ثلاثة ايام</td><td>- ايصال او طابع مالي بقيمة 400 الف ل.ل في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - اضافة ايصال"
                  },
                  {
                    "line": 40,
                    "text": "مالي بقيمة مليون ل.ل بعد انقضاء الشهر من تاريخ العقد. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 41,
                    "text": "</table>"
                  },
                  {
                    "line": 42,
                    "text": "تسجيل زواج"
                  },
                  {
                    "line": 43,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 44,
                    "text": "-وثيقة زواج مطابقة للقيود منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 45,
                    "text": "- عقد الزواج الشرعي ."
                  },
                  {
                    "line": 46,
                    "text": "- اذا كانت الزوجة اجنبية يجب ضم :"
                  },
                  {
                    "line": 47,
                    "text": "1- اقامة صالحة للزوجة"
                  },
                  {
                    "line": 48,
                    "text": "2- مصور عن جواز سفرصالح للزوجة"
                  },
                  {
                    "line": 49,
                    "text": "3- مستند يثبت الوضع العائلي للزوجة ويختلف ذلك بحسب جنسية الزوجة ."
                  },
                  {
                    "line": 50,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 51,
                    "text": "لتسجيل الزواج المدني في لبنان يتوجب أولاً التوجه إلى السفارة أو القنصلية اللبنانية في البلد حيث تم الزواج. تحال المعاملة إلى وزارة الخارجية في لبنان ثم إلى وزارة الداخلية اللبنانية"
                  },
                  {
                    "line": 52,
                    "text": "ثم إلى دائرة النفوس المعنية لتسجيل الزواج."
                  },
                  {
                    "line": 53,
                    "text": "إن زواج اللبناني من أجنبية يستلزم موافقة الأمن العام ( المستندات المطلوبة: كتاب المحكمة او شهادة الزواج الصادرة عن المرجع الروحي – مصور عن جواز سفر الزوجة – مستند يثبت الوضع"
                  },
                  {
                    "line": 54,
                    "text": "العائلي للزوجة – إقامة شرعية للفتاة في حال وجودها على الأراضي اللبنانية – نسخ مصورة عن كافة المستندات – افادة عن اسم الوالدين والمذهب عند الاقتضاء - الحضور إلزامي أو وكالة عن"
                  },
                  {
                    "line": 55,
                    "text": "الغائب"
                  },
                  {
                    "line": 56,
                    "text": "ان المرأة اللبنانية التي تقترن بأجنبي تبقى لبنانية."
                  },
                  {
                    "line": 57,
                    "text": "<table>"
                  },
                  {
                    "line": 58,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 59,
                    "text": "<tr><td>تحال المعاملة من مختار المنطقة التي حصل فيها الزواج إلى مأمور نفوس المنطقة عينها ثم إلى مأمور نفوس منطقة قيد الزوجة للمطابقة ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ. في"
                  },
                  {
                    "line": 60,
                    "text": "حال كان الزوج والزوجة من قلم النفوس نفسه تحال المعاملة إلى مأمور نفوس المنطقة التي حصل فيها الزواج ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ.</td><td>من يوم الى ثلاثة"
                  },
                  {
                    "line": 61,
                    "text": "ايام</td><td>- إيصال أو طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ العقد. + طابع"
                  },
                  {
                    "line": 62,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "</table>"
                  },
                  {
                    "line": 64,
                    "text": "ولادة"
                  },
                  {
                    "line": 65,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 66,
                    "text": "- وثيقة ولادة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 67,
                    "text": "- في حال تعدى تاريخ ولادة المولود السنة يتوجب على ذويه مراجعة القضاء المدني لقيد المولود ."
                  },
                  {
                    "line": 68,
                    "text": "<table>"
                  },
                  {
                    "line": 69,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 70,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ الولادة. -"
                  },
                  {
                    "line": 71,
                    "text": "إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ الولادة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 72,
                    "text": "</table>"
                  },
                  {
                    "line": 73,
                    "text": "وفاة"
                  },
                  {
                    "line": 74,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 75,
                    "text": "- وثيقة وفاة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 76,
                    "text": "- بطاقة هوية المتوفي."
                  },
                  {
                    "line": 77,
                    "text": "- في حال تعدت مدة الوفاة السنة يتوجب على ذوي المتوفي مراجعة القضاء المدني لقيده ."
                  },
                  {
                    "line": 78,
                    "text": "<table>"
                  },
                  {
                    "line": 79,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 80,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة 45 يوماً من تاريخ الوفاة."
                  },
                  {
                    "line": 81,
                    "text": "- إضافة ايصال مالي بقيمة مليونين ل.ل. بعد انقضاء 45 يوماً من تاريخ الوفاة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 82,
                    "text": "</table>"
                  },
                  {
                    "line": 83,
                    "text": "بيان قيد عائلي"
                  },
                  {
                    "line": 84,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 85,
                    "text": "في دائرة النفوس: -طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء)."
                  },
                  {
                    "line": 86,
                    "text": "مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول."
                  },
                  {
                    "line": 87,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 88,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 89,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 90,
                    "text": "عن طريق السفارة اللبنانية في البلد (يلزم توقيع السفير على الطلب)."
                  },
                  {
                    "line": 91,
                    "text": "<table>"
                  },
                  {
                    "line": 92,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 93,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست.</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 الف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف"
                  },
                  {
                    "line": 94,
                    "text": "ل.ل. على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 95,
                    "text": "</table>"
                  },
                  {
                    "line": 96,
                    "text": "بيان قيد إفرادي"
                  },
                  {
                    "line": 97,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 98,
                    "text": "في دائرة النفوس:"
                  },
                  {
                    "line": 99,
                    "text": "يتوجب تقديم طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء) إضافة الى صورتين مصدقتين حسب الأصول."
                  },
                  {
                    "line": 100,
                    "text": "في مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول بالإضافة الى صورتين شمسيتين مصدقتين من المختار ومدون عليهما الاسم الثلاثي لصاحب"
                  },
                  {
                    "line": 101,
                    "text": "العلاقة ورقم ومحل قيده ومذهبه."
                  },
                  {
                    "line": 102,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 103,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 104,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 105,
                    "text": "عن طريق السفارة اللبنانية في البلد ( يلزم توقيع السفير على الطلب وعلى الصورتين الشمسيتين )."
                  },
                  {
                    "line": 106,
                    "text": "<table>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 ألف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف ل.ل."
                  },
                  {
                    "line": 109,
                    "text": "على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "</table>"
                  },
                  {
                    "line": 111,
                    "text": "توفيق قيد"
                  },
                  {
                    "line": 112,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 113,
                    "text": "- طلب مقدم من صاحب العلاقة شخصياً."
                  },
                  {
                    "line": 114,
                    "text": "- بيان قيد عائلي اداري"
                  },
                  {
                    "line": 115,
                    "text": "- صورة طبق الاصل عن وثيقة (الولادة) التي يتم الاستناد اليها لتوفيق القيد"
                  },
                  {
                    "line": 116,
                    "text": "<table>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>يوم واحد او يومين بعد ورود موافقة رئيس الدائرة</td><td>طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "</table>"
                  },
                  {
                    "line": 120,
                    "text": "احكام"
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
    "input_tokens": 19110,
    "output_tokens": 108,
    "total_tokens": 19218,
    "provider_total_tokens": 19218,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13575,
    "cache_write_input_tokens": 5534
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.920767662999424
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
              "document_id": "LB-CIVIL-REGISTRY",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_FqOMf4e9iVtm4kh4vyrO8N",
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
        "inputTokens": 5534,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13575,
    "cacheReadInputTokens": 13575,
    "cacheWriteInputTokenCount": 5534,
    "cacheWriteInputTokens": 5534,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 19218
  },
  "metrics": {
    "latencyMs": 1532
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
            "document_id": "LB-CIVIL-REGISTRY",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_FqOMf4e9iVtm4kh4vyrO8N",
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
          "toolUseId": "tooluse_FqOMf4e9iVtm4kh4vyrO8N",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-CIVIL-REGISTRY",
                  "title": "دوائر أقلام النفوس، جميع المعاملات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:55:41.388405+00:00",
                  "sha256": "99ca64bd8246cef576edda0b69486dce3b8fb943bc85b405b73b73d1b897c165",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 122,
                    "text": "- صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 123,
                    "text": "- بيان قيد عائلي"
                  },
                  {
                    "line": 124,
                    "text": "- كامل ملف الدعوى"
                  },
                  {
                    "line": 125,
                    "text": "<table>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 128,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 129,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 130,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين أو ثلاثة أيام على الأكثر بعد بعد موافقة المدير العام"
                  },
                  {
                    "line": 131,
                    "text": "او رئيس الدائرة .</td><td>الطوابع تستوفى في المحكمة</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "</table>"
                  },
                  {
                    "line": 133,
                    "text": "طلب إبدال دين أو مذهب"
                  },
                  {
                    "line": 134,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 135,
                    "text": "ابدال دين أو مذهب:"
                  },
                  {
                    "line": 136,
                    "text": "- طلب ابدال مذهب منظم وفقاً للأصول."
                  },
                  {
                    "line": 137,
                    "text": "- شهادة قبول من المرجع الديني"
                  },
                  {
                    "line": 138,
                    "text": "- بيان قيد لصاحب العلاقة"
                  },
                  {
                    "line": 139,
                    "text": "- مصور عن بطاقات هوية الشاهدين."
                  },
                  {
                    "line": 140,
                    "text": "<table>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>تقدم المعاملة إلى قلم الوارد الذي ينظم له محضراً بتغيير مذهبه مع توقيع شاهدين تحال بعدها المعاملة إلى الموظف المختص الذي يقوم بتنفيذ المعاملة في السجل</td><td>من يوم الى"
                  },
                  {
                    "line": 143,
                    "text": "يومين.</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على الطلب. - إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن المستندات التي تمهر بختم صورة طبق الأصل يرفق بالطلب. + طابع"
                  },
                  {
                    "line": 144,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "</table>"
                  },
                  {
                    "line": 146,
                    "text": "طلب نسخة عن وثائق منفذة (ولادة، زواج، طلاق، وفاة، تبديل مكان)"
                  },
                  {
                    "line": 147,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 148,
                    "text": "طلب من صاحب العلاقة مصدق من مختار منطقة القيد يحدد فيه محل رقم القيد ويقدم الى قلم النفوس."
                  },
                  {
                    "line": 149,
                    "text": "<table>"
                  },
                  {
                    "line": 150,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 151,
                    "text": "<tr><td>يقدم هذا الاستدعاء إلى القلم ينجز في اليوم التالي.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل(عدد 2) على الاستدعاء. طابع مالي بقيمة 1000 ل.ل ( عدد 2) على النسخة.</td></tr>"
                  },
                  {
                    "line": 152,
                    "text": "</table>"
                  },
                  {
                    "line": 153,
                    "text": "تنفيذ الأحكام بعد صدورها"
                  },
                  {
                    "line": 154,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 155,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي مع إحالة من قلم المحكمة إلى الوحدة المختصة."
                  },
                  {
                    "line": 156,
                    "text": "صورة طبق الأصل عن المستندات المرفقة به."
                  },
                  {
                    "line": 157,
                    "text": "<table>"
                  },
                  {
                    "line": 158,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 159,
                    "text": "<tr><td>الحكم القضائي في سجل الوارد ل المعاملة إلى الموظف المختص لبيان القيود وتحال فيما بعد إلى مصلحة النفوس أو رئيس الدائرة لأخذ الموافقة على التنفيذ بعد اقتران هذا الحكم بموافقة"
                  },
                  {
                    "line": 160,
                    "text": "المرجع الصالح..</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 161,
                    "text": "</table>"
                  },
                  {
                    "line": 162,
                    "text": "توحيد قيد الزوجين"
                  },
                  {
                    "line": 163,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 164,
                    "text": "طلب من صاحبة العلاقة يحمل مصادقة المختار على التوقيع تطلب فيه الزوجة اللبنانية توحيد قيدها مع زوجها المتجنس بالجنسية اللبنانية"
                  },
                  {
                    "line": 165,
                    "text": "ولادة الراش2. نسخة عن وثيقة الزواج العائدة لهما والمنفذة باعتبار الزوج أجنبي والزوجة لبنانية."
                  },
                  {
                    "line": 166,
                    "text": "بيان قيد للزوجة (إفرادي أو عائلي) يتضمن الإشارة بأنها متأهلة من زوجها الأجنبي (فلان)."
                  },
                  {
                    "line": 167,
                    "text": "بيان قيد للزوج (إفرادي أو عائلي) يتضمن الإشارة بأنه متأهل من زوجته اللبنانية (فلانة)."
                  },
                  {
                    "line": 168,
                    "text": "<table>"
                  },
                  {
                    "line": 169,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 170,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. ل إلى الموظف المختص والذي بدوره يبين القيود ويحيلها إلى رئيس الدائرة لأخذ الموافقة.</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 171,
                    "text": "</table>"
                  },
                  {
                    "line": 172,
                    "text": "المصادقة على وثائق أحوال شخصية (وفاة ; زواج-طلاق ; إخراج قيد عائلي ; إخراج قيد فردي)"
                  },
                  {
                    "line": 173,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 174,
                    "text": "يمكن لأصحاب العلاقة المصادقة على مستنداتهم امّا شخصياً أو عبر كل مكاتب شركة \" ليبان بوست \" وذلك ضمن مهلة 4 أيام عمل. آلية سير الملف"
                  },
                  {
                    "line": 175,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 176,
                    "text": "<table>"
                  },
                  {
                    "line": 177,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 178,
                    "text": "<tr><td>تصدر المعاملة عن مأمور النفوس. صادق عليها في المديرية العامة للأحوال الشخصية.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 179,
                    "text": "<tr><td>ثم يصادق عليها في وزارة الخارجية والمغتربين، قسم المصادقات.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 180,
                    "text": "</table>"
                  },
                  {
                    "line": 181,
                    "text": "تبديل مكان"
                  },
                  {
                    "line": 182,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 183,
                    "text": "- وثيقة تبديل مكان وطلب تبديل مكان منظمين وموقعين وفقاً للأصول"
                  },
                  {
                    "line": 184,
                    "text": "- افادة من مختار محلة القيد الجديد ."
                  },
                  {
                    "line": 185,
                    "text": "- بيان قيد عائلي للمستدعي"
                  },
                  {
                    "line": 186,
                    "text": "(ان المعاملة تقدم الى قلم وزارة الداخلية والبلديات للحصول على موافقة معالي وزير الداخلية)"
                  },
                  {
                    "line": 187,
                    "text": "<table>"
                  },
                  {
                    "line": 188,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 189,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم الإدارية المشتركة في وزارة الداخلية وتحال إلى مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى المصلحة وتحال إلى المحافظ من أجل تكليف قوى"
                  },
                  {
                    "line": 190,
                    "text": "الأمن الداخلي إجراء تحقيق حول صحة إقامة أصحاب الشأن لثلاث سنوات متواصلة ومستمرة في المحلة التي يراد تبديل المكان إليها. عند ورود المعاملة من المحافظ بعد التحقيق تحال إلى (قلم نفوس"
                  },
                  {
                    "line": 191,
                    "text": "مكان القيد الذي يراد الانتقال منه) لبيان القيود. بعد تبيان القيود لدى قلم النفوس الأصلي وإعادتها إلى المصلحة يصار إلى إعطائها الموافقة على التنفيذ إذا توفرت الشروط القانونية، وتحال"
                  },
                  {
                    "line": 192,
                    "text": "إلى قلم النفوس الجديد الذي يتبع له مكان القيد الجديد. ارسال مذكرة لشطب القيود من السجل السابق. يبلغ مكتب السجل العدلي مذكرة لأخذ العلم.</td><td>خلال اسبوع بعد موافقة المدير"
                  },
                  {
                    "line": 193,
                    "text": "العام</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على طلب تبديل المكان. - إيصال أو طابع مالي بقيمة 100،000 ل.ل. على وثيقة تبديل المكان. + طابع مختار على كل من وثيقة وطلب تبديل"
                  },
                  {
                    "line": 194,
                    "text": "المكان</td></tr>"
                  },
                  {
                    "line": 195,
                    "text": "</table>"
                  },
                  {
                    "line": 196,
                    "text": "إعادة قيد مطلقة إلى قيد والديها (اذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع للمحافظة ذاتها)"
                  },
                  {
                    "line": 197,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 198,
                    "text": "اعادة قيد مطلقة:"
                  },
                  {
                    "line": 199,
                    "text": "استدعاء من صاحبة العلاقة ومصادقة المختار على صحة التوقيع."
                  },
                  {
                    "line": 200,
                    "text": "<table>"
                  },
                  {
                    "line": 201,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 202,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. تحال إلى الموظف المختص الذي يبين القيود ويضم المستندات المطلوبة من بيان قيد عائلي ونسختين عن وثيقتي الزواج والطلاق. بعد موافقة رئيس الدائرة"
                  },
                  {
                    "line": 203,
                    "text": "تنفذ المعاملة.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل ( عدد 2 )على الاستدعاء.</td></tr>"
                  },
                  {
                    "line": 204,
                    "text": "</table>"
                  },
                  {
                    "line": 205,
                    "text": "إعادة قيد مطلقة (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى)"
                  },
                  {
                    "line": 206,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 207,
                    "text": "إعادة قيد مطلقة في الحالة التي يكون فيها مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى."
                  },
                  {
                    "line": 208,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 209,
                    "text": "طلب مقدم من المطلقة مصدق من المختار"
                  },
                  {
                    "line": 210,
                    "text": "بيان قيد عائلي للمطلقين"
                  },
                  {
                    "line": 211,
                    "text": "بيان قيد عائلي لوالدي المطلقة"
                  },
                  {
                    "line": 212,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين"
                  },
                  {
                    "line": 213,
                    "text": "صورة طبق الأصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 214,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 215,
                    "text": "يقدم الطلب على نموذج خاص لدى مختار منطقة قيد المطلقين او لدى مختار منطقة قيد والدي المطلقة."
                  },
                  {
                    "line": 216,
                    "text": "<table>"
                  },
                  {
                    "line": 217,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 218,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 219,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 220,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td></td><td>طوابع مالي بقيمة 2000 ل.ل على"
                  },
                  {
                    "line": 221,
                    "text": "الطلب.</td></tr>"
                  },
                  {
                    "line": 222,
                    "text": "</table>"
                  },
                  {
                    "line": 223,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)"
                  },
                  {
                    "line": 224,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 225,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)."
                  },
                  {
                    "line": 226,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 227,
                    "text": "- طلب مقدم من قبل صاحبة العلاقة شخصياً."
                  },
                  {
                    "line": 228,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 229,
                    "text": "- طبق الاصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 230,
                    "text": "- بيان قيد عائلي للزوجين أو المطلقين"
                  },
                  {
                    "line": 231,
                    "text": "- بيان قيد عائلي لوالدي المطلقة أو الأرملة"
                  },
                  {
                    "line": 232,
                    "text": "<table>"
                  },
                  {
                    "line": 233,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 234,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 235,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 236,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td>يوم واحد بعد ورود الملف بعد (أو المدير"
                  },
                  {
                    "line": 237,
                    "text": "العام)الموافقة من قبل رئيس الدائرة .</td><td>إيصال أو طابع مالي بقيمة 100،000 ل.ل. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 238,
                    "text": "</table>"
                  },
                  {
                    "line": 239,
                    "text": "قيد مولود غير شرعي"
                  },
                  {
                    "line": 240,
                    "text": "المستندات المرفقة و أماكن إنجازها"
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
    "input_tokens": 25496,
    "output_tokens": 108,
    "total_tokens": 25604,
    "provider_total_tokens": 25604,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19109,
    "cache_write_input_tokens": 6386
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.901659980999284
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
              "document_id": "LB-CIVIL-REGISTRY",
              "max_lines": 80,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_nHv4FCfh72AH8yYnRSqxmC",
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
        "inputTokens": 6386,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19109,
    "cacheReadInputTokens": 19109,
    "cacheWriteInputTokenCount": 6386,
    "cacheWriteInputTokens": 6386,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 25604
  },
  "metrics": {
    "latencyMs": 1459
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
            "document_id": "LB-CIVIL-REGISTRY",
            "max_lines": 80,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_nHv4FCfh72AH8yYnRSqxmC",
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
          "toolUseId": "tooluse_nHv4FCfh72AH8yYnRSqxmC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-CIVIL-REGISTRY",
                  "title": "دوائر أقلام النفوس، جميع المعاملات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:55:41.388405+00:00",
                  "sha256": "99ca64bd8246cef576edda0b69486dce3b8fb943bc85b405b73b73d1b897c165",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 241,
                "end_line": 320,
                "next_line": 321,
                "lines": [
                  {
                    "line": 241,
                    "text": "وثيقة ولادة منظمة من قبل الشخص الذي اعترف بنسب المولود إليه، موقعة من شاهدين ومصدقة من المختار الذي يتبع له محل ولادة المولود."
                  },
                  {
                    "line": 242,
                    "text": "إقرار أو اعتراف من قبل الشخص الذي يعترف بنسب المولود إليه، (إذا كان الاعتراف من قبل رجل وامرأة معاً فإن الإقرار أو الاعتراف يصرّحان به في مستند واحد)."
                  },
                  {
                    "line": 243,
                    "text": "يان قيد إفرادي أو عائلي للشخص الذي يعترف بنسب المولود إليه بحسب مقتضى الحال."
                  },
                  {
                    "line": 244,
                    "text": "<table>"
                  },
                  {
                    "line": 245,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 246,
                    "text": "<tr><td>تقدم الوثيقة ومرفقاتها إلى قلم النفوس الذي يتبع له قيد الشخص الذي اعترف بنسب المولود إليه. يقوم قلم النفوس بتسجيل الوثيقة في سجل الوارد ويرفعها إلى رئيس الدائرة مشفوعة"
                  },
                  {
                    "line": 247,
                    "text": "بالمستندات اللازمة. تحال الوثيقة من رئيس الدائرة إلى رئيس مصلحة النفوس مقترنة بمطالعة رئيس الدائرة. يرفع رئيس المصلحة المعاملة الى المدير العام مع اقتراحه المناسب ولرئيس المصلحة أن"
                  },
                  {
                    "line": 248,
                    "text": "يكلف من يلزم (المحافظ ، الأمن العام) إجراء التحقيق حول صحة المعاملة عند الاقتضاء. يتخذ المدير العام القرار المناسب بشأنها ومن ثم تعاد المعاملة بطريقة التسلسل الإداري إلى قلم النفوس"
                  },
                  {
                    "line": 249,
                    "text": "للتنفيذ.</td><td></td><td>طابع بقيمة 1000 ل.ل على كل توقيع أو مصادقة على متن محضر الاعتراف.</td></tr>"
                  },
                  {
                    "line": 250,
                    "text": "</table>"
                  },
                  {
                    "line": 251,
                    "text": "قيد مولود حديث الولادة في سجلات النفوس اللبنانية"
                  },
                  {
                    "line": 252,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 253,
                    "text": "المولود حديث الولادة هو المولود المجهول الأب والأم."
                  },
                  {
                    "line": 254,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 255,
                    "text": "وثيقة ولادة منظمة من رئيس المؤسسة الاجتماعية التي سُلم إليها الطفل، مصدقة من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 256,
                    "text": "محضر منظم من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 257,
                    "text": "محضر تحقيق القوى الأمنية."
                  },
                  {
                    "line": 258,
                    "text": "<table>"
                  },
                  {
                    "line": 259,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 260,
                    "text": "<tr><td>تقدم الوثيقة مع مرفقاتها إلى قلم النفوس الذي يتبع له المختار أو الذي يتبع له المكان الذي عثر فيه على الطفل فتسجل في سجل الوارد ويحيلها إلى رئيس الدائرة. تسجل في سجل الوارد"
                  },
                  {
                    "line": 261,
                    "text": "لدى الدائرة ويرفعها رئيس الدائرة مع مطالعته إلى رئيس المصلحة. تسجل في سجل الوارد لدى المصلحة ويرفعها رئيس المصلحة إلى المدير العام مع الاقتراح المناسب بشأنها. يوافق المدير العام"
                  },
                  {
                    "line": 262,
                    "text": "على التنفيذ وتعاد تسلسلاً إلى قلم النفوس الذي تقوم المؤسسة في نطاقه أو يعيدها تسلسلاً مع تعذر التنفيذ إذا كانت مخالفة للقانون والنظام.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 263,
                    "text": "</table>"
                  },
                  {
                    "line": 264,
                    "text": "تنفيذ قرار قضائي بتصحيح قيود (في السجلات)"
                  },
                  {
                    "line": 265,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 266,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 267,
                    "text": "بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح. وعند اللزوم بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة الذين يتناولهم قرار"
                  },
                  {
                    "line": 268,
                    "text": "التصحيح."
                  },
                  {
                    "line": 269,
                    "text": "صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره.."
                  },
                  {
                    "line": 270,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 271,
                    "text": "يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمر السنة ولم يتم تسجيله في قلم النفوس المعني."
                  },
                  {
                    "line": 272,
                    "text": "<table>"
                  },
                  {
                    "line": 273,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 274,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرته ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها المستندات المطلوبة. تحال المعاملة إلى رئيس دائرة النفوس في"
                  },
                  {
                    "line": 275,
                    "text": "المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويرفعها إلى رئيس مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى مصلحة النفوس ويعد رئيس المصلحة"
                  },
                  {
                    "line": 276,
                    "text": "الاقتراح المناسب بشأنها ويرفع الملف إلى المدير العام في حال الموافقة يعيدها تسلسلاً إلى مرجعها للتنفيذ. أما في حال الاعتراض فيودعها دائرة شؤون الجنسية والقضايا من اجل إعداد كتاب"
                  },
                  {
                    "line": 277,
                    "text": "الاعتراض.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 278,
                    "text": "</table>"
                  },
                  {
                    "line": 279,
                    "text": "تنفيذ قرار قضائي بقيد مولود"
                  },
                  {
                    "line": 280,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 281,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي."
                  },
                  {
                    "line": 282,
                    "text": "صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها."
                  },
                  {
                    "line": 283,
                    "text": "بيان قيد عائلي لوالدي المطلوب قيده."
                  },
                  {
                    "line": 284,
                    "text": "صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده ويمكن الاستغناء عن صورة الزواج هذه بتدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس."
                  },
                  {
                    "line": 285,
                    "text": "<table>"
                  },
                  {
                    "line": 286,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 287,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 288,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 289,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 290,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>أسبوع واحد</td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 291,
                    "text": "</table>"
                  },
                  {
                    "line": 292,
                    "text": "تنفيذ وثيقة طلاق بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 293,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 294,
                    "text": "وثيقة طلاق منظمة من قبل أحد المطلقين موقعة من شاهدين ومصدقة من رئاسة المحكمة الدينية التي اتخذت قرار الطلاق ومن مختار محلة المحكمة التي قررت الطلاق."
                  },
                  {
                    "line": 295,
                    "text": "صورة طبق الأصل عن القرار الديني القاضي بالطلاق ممهورة بخاتم صالح للتنفيذ مستوفية الطوابع القانونية."
                  },
                  {
                    "line": 296,
                    "text": "صورة طبق الأصل عن القرار التنفيذي الصادر عن رئيس دائرة التنفيذ المدنية المختصة إذا اقتضى الامر."
                  },
                  {
                    "line": 297,
                    "text": "بيان قيد عائلي للمطلقين مع إفادة تشير إلى رقم وتاريخ إبدال الدين أو المذهب."
                  },
                  {
                    "line": 298,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين."
                  },
                  {
                    "line": 299,
                    "text": "<table>"
                  },
                  {
                    "line": 300,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 301,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس دائرة النفوس في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في"
                  },
                  {
                    "line": 302,
                    "text": "المعاملة ويعيدها الى قلم النفوس اما بالموافقة أو عدم الموافقة مع تبرير الأسباب.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 303,
                    "text": "</table>"
                  },
                  {
                    "line": 304,
                    "text": "تنفيذ وثيقة زواج بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 305,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 306,
                    "text": "وثيقة زواج منظمة من قبل أحد الزوجين موقعة من شاهدين ومصدقة من الرئيس الديني الذي عقد الزواج لديه ومن مختار المحلة التي عقد فيها الزواج."
                  },
                  {
                    "line": 307,
                    "text": "بيان قيد عائلي أو إفرادي للزوجين بحسب مقتضى الحال مع صورة طبق الأصل عن كل واقعة منفذة على خانة أي من الزوجين سابقاً (زواج أو طلاق) مع إفادة برقم وتاريخ تنفيذ معاملة تبديل الدين أو"
                  },
                  {
                    "line": 308,
                    "text": "المذهب على خانة أي من الزوجين."
                  },
                  {
                    "line": 309,
                    "text": "صورة عن جواز السفر إذا كان أحد الزوجين أجنبياً."
                  },
                  {
                    "line": 310,
                    "text": "موافقة الأمن العام إذا كانت الزوجة أجنبية والزوج لبنانياً عند الاقتضاء."
                  },
                  {
                    "line": 311,
                    "text": "<table>"
                  },
                  {
                    "line": 312,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 313,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس الدائرة في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في المعاملة"
                  },
                  {
                    "line": 314,
                    "text": "ويعيدها الى مرجعها اما بالموافقة أو عدم الموافقة على ضوء توفر أو عدم توفر الشروط القانونية.</td><td>أسبوع واحد</td><td>طوابع مالي بقيمة 4000 ل.ل. على الوثيقة</td></tr>"
                  },
                  {
                    "line": 315,
                    "text": "</table>"
                  },
                  {
                    "line": 316,
                    "text": "طلب اكتساب جنسية بالزواج"
                  },
                  {
                    "line": 317,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 318,
                    "text": "- طلب مقدم وموقع من الزوجة"
                  },
                  {
                    "line": 319,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 320,
                    "text": "- بيان قيد عائلي للزوج"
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30538,
    "output_tokens": 182,
    "total_tokens": 30720,
    "provider_total_tokens": 30720,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25495,
    "cache_write_input_tokens": 5042
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9102625630002876
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "اطّلعت الآن على كل الفقرات الثلاث الرئيسية (LL. 196–237). لنقرأ الجزء المتبقي للتأكد من عدم وجود معلومات إضافية."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "LB-CIVIL-REGISTRY",
              "max_lines": 80,
              "page": 1,
              "start_line": 321
            },
            "name": "read_document",
            "toolUseId": "tooluse_WuvQF99vnmdwhZ1YbzEkRo",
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
        "inputTokens": 5042,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25495,
    "cacheReadInputTokens": 25495,
    "cacheWriteInputTokenCount": 5042,
    "cacheWriteInputTokens": 5042,
    "inputTokens": 1,
    "outputTokens": 182,
    "serverToolUsage": {},
    "totalTokens": 30720
  },
  "metrics": {
    "latencyMs": 2463
  }
}
```

### Model text, verbatim

اطّلعت الآن على كل الفقرات الثلاث الرئيسية (LL. 196–237). لنقرأ الجزء المتبقي للتأكد من عدم وجود معلومات إضافية.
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
        "text": "اطّلعت الآن على كل الفقرات الثلاث الرئيسية (LL. 196–237). لنقرأ الجزء المتبقي للتأكد من عدم وجود معلومات إضافية."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "LB-CIVIL-REGISTRY",
            "max_lines": 80,
            "page": 1,
            "start_line": 321
          },
          "name": "read_document",
          "toolUseId": "tooluse_WuvQF99vnmdwhZ1YbzEkRo",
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
          "toolUseId": "tooluse_WuvQF99vnmdwhZ1YbzEkRo",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-CIVIL-REGISTRY",
                  "title": "دوائر أقلام النفوس، جميع المعاملات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:55:41.388405+00:00",
                  "sha256": "99ca64bd8246cef576edda0b69486dce3b8fb943bc85b405b73b73d1b897c165",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 321,
                "end_line": 397,
                "next_line": null,
                "lines": [
                  {
                    "line": 321,
                    "text": "- طبق الاصل عن جواز سفر صالح للزوجة او بيان قيد افرادي سوري حديث او بيان قيد فلسطيني حديث ."
                  },
                  {
                    "line": 322,
                    "text": "- اقامة صالحة او تأشيرة دخول او بطاقة دخول صالحة."
                  },
                  {
                    "line": 323,
                    "text": "- وثيقة ولادة للزوجة مترجمة ومصدقة."
                  },
                  {
                    "line": 324,
                    "text": "<table>"
                  },
                  {
                    "line": 325,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 326,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد الزوج. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. ينظم قرار بنقل قيد الزوجة من سجل الأجانب إلى سجل المقيمين على خانة"
                  },
                  {
                    "line": 327,
                    "text": "زوجها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين او"
                  },
                  {
                    "line": 328,
                    "text": "ثلاثة أيام على الأكثر بعد موافقة المدير العام. .</td><td>- يعفى الطلب المقدم من المستدعية من أي رسم. يستوفى إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن كل مستند يمهر بختم صورة طبق"
                  },
                  {
                    "line": 329,
                    "text": "الأصل يرفق بالطلب.</td></tr>"
                  },
                  {
                    "line": 330,
                    "text": "</table>"
                  },
                  {
                    "line": 331,
                    "text": "إعادة الجنسية اللبنانية للمرأة اللبنانية التي خسرت جنسيتها اللبنانية لزواجها قبل 11/1/1960 من أجنبي"
                  },
                  {
                    "line": 332,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 333,
                    "text": "طلب مقدم من صاحبة العلاقة، مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 334,
                    "text": "صورة عن جواز السفر على أن يذكر فيه الوضع العائلي واسم الزوج الأجنبي ."
                  },
                  {
                    "line": 335,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية السورية لزواجها من رجل سوري:"
                  },
                  {
                    "line": 336,
                    "text": "بيان قيد سوري ( يذكر فيه الوضع العائلي مع ذكر اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر مصدق) مع صورة عن الهوية ."
                  },
                  {
                    "line": 337,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية الفلسطينية لزواجها من رجل فلسطيني:"
                  },
                  {
                    "line": 338,
                    "text": "بيان قيد (صادر عن إدارة شؤون اللاجئين الفلسطينيين يذكر فيه اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر) مع صورة عن الهوية يذكر فيها الوضع العائلي"
                  },
                  {
                    "line": 339,
                    "text": "إقامة صالحة أو تأشيرة دخول صالحة لتاريخ تقديم الطلب لدى قلم النفوس."
                  },
                  {
                    "line": 340,
                    "text": "<table>"
                  },
                  {
                    "line": 341,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 342,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد صاحبة العلاقة، أساساً. / يحول إلى دائرة النفوس. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. يحول إلى دائرة المغتربين"
                  },
                  {
                    "line": 343,
                    "text": "لمراجعة سجل الترخيص . يحول إلى الأمن العام لإجراء تحقيق. ينظم إحالة ومشروع قرار بإعادة قيد صاحبة العلاقة إلى سجل والديها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف"
                  },
                  {
                    "line": 344,
                    "text": "إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td></td><td>طوابع مالية بقيمة 2000 ل.ل على الاستدعاء وبقيمة 1000 ل.ل على كل من المستندات المذكورة أعلاه.</td></tr>"
                  },
                  {
                    "line": 345,
                    "text": "</table>"
                  },
                  {
                    "line": 346,
                    "text": "الاعتراض مع وقف التنفيذ على القرارات الرجائية"
                  },
                  {
                    "line": 347,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 348,
                    "text": "القرار الصادر عن المحكمة مع المستندات المرفقة."
                  },
                  {
                    "line": 349,
                    "text": "إحالة مصلحة النفوس بطلب الاعتراض./li>"
                  },
                  {
                    "line": 350,
                    "text": "<table>"
                  },
                  {
                    "line": 351,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 352,
                    "text": "<tr><td>يحال الملف إلى دائرة شؤون الجنسية والقضايا لتنظيم كتاب الاعتراض مع وقف تنفيذ القرار المعترض عليه. يحال إلى المدير العام لتوقيعه. يودع الملف جانب هيئة القضايا في وزارة"
                  },
                  {
                    "line": 353,
                    "text": "العدل. يحفظ نسخة عنه للمتابعة.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 354,
                    "text": "</table>"
                  },
                  {
                    "line": 355,
                    "text": "إلغاء مراسيم الترخيص"
                  },
                  {
                    "line": 356,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 357,
                    "text": "طلب مقدم من صاحب العلاقة لدى قلم النفوس التابع له قيده يصرح فيه بأنه عاد نهائيا إلى لبنان ويريد استعادة جنسيته وإلغاء مرسوم الترخيص مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 358,
                    "text": "صورة عن جواز السفر الاجنبي."
                  },
                  {
                    "line": 359,
                    "text": "تأشيرة دخول صالحة أو بطاقة إقامة صالحة."
                  },
                  {
                    "line": 360,
                    "text": "صورة عن مرسوم الترخيص"
                  },
                  {
                    "line": 361,
                    "text": "<table>"
                  },
                  {
                    "line": 362,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 363,
                    "text": "<tr><td>يحول الطلب إلى دائرة شؤون الجنسية والقضايا. يحول كامل الملف إلى المدير العام. موافقة وزير الداخلية والبلديات على إعداد مشروع إلغاء مرسوم الترخيص. يحول مشروع المرسوم إلى"
                  },
                  {
                    "line": 364,
                    "text": "جانب رئاسة مجلس الوزراء. يحول نسخة عن المرسوم إلى قلم النفوس للتنفيذ.</td><td>90 يوماً تقريباً</td><td>طابع مالي بقيمة 5000 ل.ل.</td></tr>"
                  },
                  {
                    "line": 365,
                    "text": "</table>"
                  },
                  {
                    "line": 366,
                    "text": "نماذج واستمارات"
                  },
                  {
                    "line": 367,
                    "text": "دوائر أقلام النفوس"
                  },
                  {
                    "line": 368,
                    "text": "الطوابع الواجب استيفائها على المعاملات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/259File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 369,
                    "text": "طلب إبدال مذهب تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/113File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 370,
                    "text": "طلب توحيد قيد زوجين تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/114File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 371,
                    "text": "طلب توفيق قيد تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/115File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 372,
                    "text": "نموذج استدعاء - طلب إعادة قيد مطلقة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/116File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 373,
                    "text": "نموذج طلب الجنسية اللبنانية بمفعول الزواج تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/117File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 374,
                    "text": "نموذج استدعاء - طلب إعادة قيد ارملة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/183File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 375,
                    "text": "جدول بعدد ونوع المعاملات في اقلام النفوس تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/240File4.docx?v=202611071555>"
                  },
                  {
                    "line": 376,
                    "text": "نماذج خاصة بالمخاتير"
                  },
                  {
                    "line": 377,
                    "text": "افادة مختار تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/118File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 378,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 1 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/119File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 379,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 2 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/120File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 380,
                    "text": "نموذج طلب تنفيذ مرسوم تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/121File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 381,
                    "text": "نموذج طلب نقل قيود - جانب معالي وزير الداخلية والبلديات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/122File4.pdf?v=202611071555>"
                  },
                  {
                    "line": 382,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 383,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 384,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 385,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 386,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 387,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 388,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 389,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 390,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 391,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 392,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 393,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 394,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 395,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 396,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 397,
                    "text": "كل الحقوق محفوظة."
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35000,
    "output_tokens": 7159,
    "total_tokens": 42159,
    "provider_total_tokens": 42159,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30537,
    "cache_write_input_tokens": 4462
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 64.59325945900036
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كافة البيانات. سأبني الملفين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "lb-nufus-reregistration-review-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة صفحة أقلام النفوس اللبنانية — إعادة القيد بعد الطلاق أو الترمل\n\n**المصدر:** دوائر أقلام النفوس، جميع المعاملات  \n**الرابط:** https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4  \n**document_id:** LB-CIVIL-REGISTRY  \n**تاريخ الأرشفة (UTC):** 2026-11-07T15:55:41  \n\n> ⚠️ تاريخ الأرشفة ليس تاريخ سريان. المراجعة البشرية المستقلة للاستخراج معلّقة. لا تُنشئ هذه المراجعة التزامات قانونية.\n\n---\n\n## 1. تسجيل الطلاق (قيد الواقعة ذاتها)\n\n**الفقرة:** LL. 29–41 [LB-CIVIL-REGISTRY#p1:L29-L41]\n\n### المستندات\n- وثيقة طلاق مطابقة للقيود، منظمة وموقعة وفقاً للأصول.\n- الحكم الشرعي أو الروحي (النهائي، صالح للتنفيذ).\n- طبق الأصل عن وثيقة الزواج.\n- بيان قيد عائلي للمطلقين **وبيان قيد عائلي لوالدي المطلقة**.\n- قرار تنفيذي إن كان الطلاق غيابياً.\n- أي مستند آخر مثبت للقيود.\n\n### آلية سير الملف\nتسجّل المعاملة في **سجل الوارد** فقط (لا إحالة بين قلم وآخر مذكورة).\n\n### الرسوم\n- **داخل مهلة شهر:** إيصال أو طابع مالي بقيمة **400,000 ل.ل.**\n- **بعد انقضاء الشهر:** يُضاف إيصال مالي بقيمة **1,000,000 ل.ل.**\n- **في جميع الحالات:** طابع مختار.\n\n### الزمن\n\"من يوم إلى ثلاثة أيام\" [LB-CIVIL-REGISTRY#p1:L39-L40]\n\n---\n\n## 2. إعادة قيد مطلقة — القيد الأصلي في قلم نفوس تابع للمحافظة ذاتها\n\n**العنوان الرسمي:** \"إعادة قيد مطلقة إلى قيد والديها (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع للمحافظة ذاتها)\"  \n**الفقرة:** LL. 196–204 [LB-CIVIL-REGISTRY#p1:L196-L204]\n\n### المستندات\nالمستند الوحيد المذكور صراحةً في قسم \"المستندات المرفقة\" هو:  \n- **استدعاء من صاحبة العلاقة** بمصادقة المختار على صحة التوقيع. [LB-CIVIL-REGISTRY#p1:L199-L199]\n\nغير أن آلية سير الملف تُضيف أن الموظف المختص **يضم** بنفسه المستندات التالية:\n- بيان قيد عائلي\n- نسختان عن وثيقتي الزواج والطلاق\n[LB-CIVIL-REGISTRY#p1:L202-L203]\n\n> **ملاحظة:** لا تُطالَب صاحبة العلاقة بتقديم هذه الوثائق مسبقاً؛ الموظف هو من يضمّها، خلافاً لسيناريو المحافظة الأخرى.\n\n### آلية سير الملف\n1. تسجّل المعاملة في سجل الوارد.\n2. تُحال إلى الموظف المختص الذي يبيّن القيود ويضم المستندات.\n3. **بعد موافقة رئيس الدائرة** تُنفَّذ المعاملة. (حدّ الإحالة: داخل الدائرة ذاتها، لا انتقال بين محافظتين)\n[LB-CIVIL-REGISTRY#p1:L202-L203]\n\n### الرسوم\n**طابع مالي بقيمة 1,000 ل.ل. (عدد 2) على الاستدعاء.**  \nأي مجموع: **2,000 ل.ل. على الاستدعاء** — ولا رسوم على التنفيذ ذاته.  \n[LB-CIVIL-REGISTRY#p1:L203-L203]\n\n### الزمن\nخانة المدة **فارغة** في الجدول. لم تُذكر مدة محددة في هذه الفقرة.\n\n---\n\n## 3. إعادة قيد مطلقة — القيد الأصلي في قلم نفوس تابع لمحافظة أخرى\n\n**العنوان الرسمي:** \"إعادة قيد مطلقة (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى)\"  \n**الفقرة:** LL. 205–222 [LB-CIVIL-REGISTRY#p1:L205-L222]\n\n### المستندات (تُقدَّم من قِبل صاحبة العلاقة)\n- طلب من المطلقة مصدق من المختار. [LB-CIVIL-REGISTRY#p1:L209-L209]\n- بيان قيد عائلي للمطلقين. [LB-CIVIL-REGISTRY#p1:L210-L210]\n- بيان قيد عائلي لوالدي المطلقة. [LB-CIVIL-REGISTRY#p1:L211-L211]\n- صورة طبق الأصل عن وثيقة زواج المطلقين. [LB-CIVIL-REGISTRY#p1:L212-L212]\n- صورة طبق الأصل عن وثيقة الطلاق. [LB-CIVIL-REGISTRY#p1:L213-L213]\n\n**ملاحظة التقديم:** يقدَّم الطلب على **نموذج خاص** لدى مختار منطقة قيد المطلقين أو مختار منطقة قيد والدي المطلقة. [LB-CIVIL-REGISTRY#p1:L215-L215]\n\n### آلية سير الملف\n1. يقدَّم الطلب إلى **قلم النفوس التابع له مكان قيد المطلق** → يُضم بيان القيد العائلي للمطلقين ونسختا الزواج والطلاق.\n2. يُحال إلى **قلم النفوس التابع له قيد والدَي المطلقة** → يُضم بيان قيد الوالدين → يُحال إلى **رئيس الدائرة**.\n3. **رئيس الدائرة** يقرر إجابة الطلب ويُحيل إلى قلم نفوس قيد الوالدين للتنفيذ.\n4. ينفّذ قلم نفوس قيد الوالدين ويُبلّغ **قلم نفوس قيد المطلق** لشطب قيدها على خانة مطلقها.\n[LB-CIVIL-REGISTRY#p1:L218-L221]\n\n### الرسوم\n**طوابع مالي بقيمة 2,000 ل.ل. على الطلب.**  \n[LB-CIVIL-REGISTRY#p1:L220-L221]\n\n### الزمن\nخانة المدة **فارغة** في الجدول.\n\n---\n\n## 4. طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)\n\n**العنوان الرسمي:** \"طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)\"  \n**الفقرة:** LL. 223–238 [LB-CIVIL-REGISTRY#p1:L223-L238]\n\n### المستندات\n- طلب مقدم من قِبل صاحبة العلاقة **شخصياً**. [LB-CIVIL-REGISTRY#p1:L227-L227]\n- طبق الأصل عن وثيقة الزواج. [LB-CIVIL-REGISTRY#p1:L228-L228]\n- طبق الأصل عن وثيقة الطلاق. [LB-CIVIL-REGISTRY#p1:L229-L229]\n- بيان قيد عائلي للزوجين أو المطلقين. [LB-CIVIL-REGISTRY#p1:L230-L230]\n- بيان قيد عائلي لوالدي المطلقة أو الأرملة. [LB-CIVIL-REGISTRY#p1:L231-L231]\n\n> ⚠️ **خاص بالأرملة:** الفقرة تُضيف إلى عنوانها الأرملةَ بلا أولاد، لكن المستندات المذكورة تحتوي على \"وثيقة الطلاق\" حصراً ولا تذكر وثيقة وفاة الزوج أو شهادة وفاة. هذا يُشكّل **تعارضاً** صريحاً: العنوان يشمل الأرملة، والمستندات لا تذكر وثيقة الوفاة لإثبات الترمل. لا يمكن تحديد مستندات الأرملة بصورة مستقلة من هذا النص.\n\n### آلية سير الملف\n**مطابقة نصاً** لآلية سيناريو المحافظة الأخرى (القسم 3 أعلاه):  \n1. قلم نفوس قيد المطلق → يضم المستندات.\n2. إحالة إلى قلم نفوس قيد الوالدين → يضم بيان القيد → يُحيل إلى رئيس الدائرة.\n3. رئيس الدائرة يُقرر ويُحيل إلى قلم نفوس قيد الوالدين للتنفيذ.\n4. تُبلَّغ قلم النفوس التابع له قيد المطلقة لشطب قيدها.\n[LB-CIVIL-REGISTRY#p1:L234-L237]\n\n### الرسوم\n**إيصال أو طابع مالي بقيمة 100,000 ل.ل. + طابع مختار.**  \n[LB-CIVIL-REGISTRY#p1:L237-L237]\n\n### الزمن\n\"يوم واحد بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة.\"  \n[LB-CIVIL-REGISTRY#p1:L236-L237]\n\n> **ملاحظة على الصياغة:** العبارة ركيكة وتحتوي على قوسين غير متسقين «(أو المدير العام)»، مما يُوحي بأن الموافقة قد تصدر عن رئيس الدائرة **أو** المدير العام. لا يحسم النص حالة الإحالة للمدير العام.\n\n---\n\n## 5. مقارنة مجمّعة بين السيناريوهات الثلاثة\n\n| العنصر | نفس المحافظة (§2) | محافظة أخرى (§3) | مطلقة+أرملة بلا أولاد (§4) |\n|---|---|---|---|\n| **المستندات التي تُقدّمها صاحبة العلاقة** | استدعاء + مصادقة مختار فقط | طلب + بيانا قيد (مطلقين + والدين) + نسختا وثيقة زواج وطلاق | طلب شخصي + وثيقتا زواج وطلاق + بيانا قيد عائلي (مطلقين/زوجين + والدين) |\n| **نموذج خاص** | لا يُذكر | نعم، لدى المختار | لا يُذكر |\n| **عدد أقلام النفوس في المسار** | 1 (قلم الدائرة ذاتها) | 2 (قيد المطلق ← قيد الوالدين) + شطب | 2 (قيد المطلق ← قيد الوالدين) + شطب |\n| **مستوى الموافقة** | رئيس الدائرة | رئيس الدائرة | رئيس الدائرة أو المدير العام |\n| **الرسم** | 1,000 ل.ل. × 2 طابع على الاستدعاء = **2,000 ل.ل.** | **2,000 ل.ل.** على الطلب | **100,000 ل.ل.** + طابع مختار |\n| **الزمن** | غير مذكور | غير مذكور | \"يوم واحد\" بعد الموافقة |\n| **وثيقة وفاة للأرملة** | لا تنطبق | لا تنطبق | **غير مذكورة رغم شمول العنوان للأرملة** — تعارض |\n\n---\n\n## 6. التمييز بين «تسجيل الطلاق» و«إعادة القيد»\n\n| الفارق | تسجيل الطلاق (قيد الواقعة) | إعادة قيد المطلقة |\n|---|---|---|\n| **الهدف** | تثبيت واقعة الطلاق في سجلات النفوس | نقل قيد المرأة من خانة زوجها إلى سجل والديها |\n| **الموضوع** | حدث قانوني (عقد طلاق + حكم شرعي) | وضع قيدي (محل الإقامة في السجل) |\n| **المستندات الجوهرية** | وثيقة طلاق + حكم شرعي نهائي + طبق زواج + بيانا قيد (المطلقين والوالدين) | يختلف بحسب السيناريو (انظر §§2-4) |\n| **الرسوم** | 400,000 ل.ل. (ضمن شهر) أو 1,400,000 ل.ل. (بعد شهر) + طابع مختار | 2,000 ل.ل. أو 100,000 ل.ل. + طابع مختار (بحسب السيناريو) |\n| **الزمن** | \"من يوم إلى ثلاثة أيام\" | غير محدد (§2+§3)، أو \"يوم واحد\" بعد الموافقة (§4) |\n| **مستوى الإحالة** | داخلي (سجل الوارد فقط) | رئيس الدائرة، وأحياناً المدير العام |\n\n---\n\n## 7. التعارضات الموثّقة\n\n1. **مستندات الأرملة غائبة:** عنوان §4 يصرّح بشمول الأرملة بلا أولاد، لكن قائمة المستندات تذكر \"وثيقة الطلاق\" دون أي وثيقة وفاة أو إثبات ترمل. [LB-CIVIL-REGISTRY#p1:L223-L231]\n\n2. **صياغة الزمن في §4 ركيكة:** \"بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة\" تُوحي بسلطتين محتملتين للموافقة دون توضيح متى تصل الإحالة للمدير العام. [LB-CIVIL-REGISTRY#p1:L236-L237]\n\n3. **اختلاف الرسم رغم تطابق المسار:** §3 و§4 يشتركان في آلية سير متطابقة نصاً، لكن رسم §3 هو 2,000 ل.ل. بينما رسم §4 هو 100,000 ل.ل. + طابع مختار — لم تُوضّح الصفحة سبب الفارق.\n\n4. **المستندات في §2 جزئية في قسم الطلب:** يذكر قسم المستندات الاستدعاء فقط، ثم تُفيد آلية سير الملف أن الموظف \"يضم\" بيان القيد ونسختي الزواج والطلاق. هل توفّرها اشتراط على صاحبة العلاقة أم مسؤولية القلم؟ النص يُحيل إلى الموظف لكنه غامض.\n\n---\n\n## 8. النماذج المتاحة على الصفحة (للمرجعية)\n\n- **نموذج استدعاء — طلب إعادة قيد مطلقة** [LB-CIVIL-REGISTRY#p1:L372-L372]\n- **نموذج استدعاء — طلب إعادة قيد أرملة** [LB-CIVIL-REGISTRY#p1:L374-L374]\n\nالنموذجان منفصلان، مما يتعارض مع دمجهما في §4 تحت فقرة واحدة.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_source\": \"LB-CIVIL-REGISTRY#p1\",\n  \"_url\": \"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4\",\n  \"_captured_utc\": \"2026-11-07T15:55:41\",\n  \"_lines_same_governorate\": \"L196-L204\",\n  \"_lines_other_governorate\": \"L205-L222\",\n  \"_lines_combined\": \"L223-L238\",\n  \"_lines_divorce_registration\": \"L29-L41\",\n\n  \"same_governorate_stamp_count\": 2,\n  \"same_governorate_stamp_lbp\": 1000,\n  \"same_governorate_total_lbp\": 2000,\n\n  \"other_governorate_listed_fee_lbp\": 2000,\n\n  \"combined_route_listed_fee_lbp\": 100000,\n  \"combined_route_listed_days\": 1,\n\n  \"widow_specific_documents_fully_established\": false,\n\n  \"current_payable_fee\": null,\n  \"applicant_route\": null,\n\n  \"_conflicts\": [\n    {\n      \"id\": \"C1\",\n      \"description\": \"عنوان §4 يشمل الأرملة لكن قائمة المستندات لا تذكر وثيقة وفاة الزوج. وثيقة الطلاق مذكورة دون مقابل للترمل.\",\n      \"lines\": \"L223-L231\"\n    },\n    {\n      \"id\": \"C2\",\n      \"description\": \"صياغة المدة في §4 ركيكة: '(أو المدير العام)' تُوحي بسلطة موافقة غير محددة الشرط.\",\n      \"lines\": \"L236-L237\"\n    },\n    {\n      \"id\": \"C3\",\n      \"description\": \"آلية سير §3 و§4 متطابقة نصاً، لكن الرسوم مختلفة: 2000 ل.ل. في §3 مقابل 100000 ل.ل. في §4. لا تفسير للفارق.\",\n      \"lines_sec3\": \"L220-L221\",\n      \"lines_sec4\": \"L237-L237\"\n    },\n    {\n      \"id\": \"C4\",\n      \"description\": \"في §2، قائمة مستندات صاحبة العلاقة تذكر الاستدعاء فقط، بينما تُفيد آلية سير الملف أن الموظف هو من يضم بيان القيد ونسختي الزواج والطلاق؛ مسؤولية التوفير غامضة.\",\n      \"lines\": \"L199-L203\"\n    },\n    {\n      \"id\": \"C5\",\n      \"description\": \"النماذج القابلة للتحميل منفصلة (مطلقة/أرملة)، بينما §4 تجمعهما في فقرة واحدة بدون تمييز إجرائي.\",\n      \"lines\": \"L372-L374\"\n    }\n  ],\n\n  \"_notes\": {\n    \"combined_route_listed_days_basis\": \"'يوم واحد بعد ورود الملف بعد الموافقة من قبل رئيس الدائرة' [L236-L237] — الرقم 1 مستخرج من الفقرة المحددة.\",\n    \"widow_documents_gap\": \"وثيقة الوفاة غائبة عن قائمة المستندات في §4 رغم شمول العنوان للأرملة. لا يمكن إثبات مستندات الأرملة من هذا النص وحده.\",\n    \"same_gov_vs_other_gov_fee_gap\": \"رسم §2 (داخل المحافظة) = 2000 ل.ل.، ورسم §3 (محافظة أخرى) = 2000 ل.ل. أيضاً، لكن رسم §4 (مطلقة أو أرملة بلا أولاد) = 100000 ل.ل. الفارق الجوهري بين §3 و§4 غير مُفسَّر.\",\n    \"divorce_registration_fee_range\": \"400000 ل.ل. (ضمن الشهر) إلى 1400000 ل.ل. (بعد الشهر) + طابع مختار. هذه الرسوم لتسجيل واقعة الطلاق ذاتها، لا لإعادة القيد.\",\n    \"current_payable_fee_null_reason\": \"لا توجد بيانات عن حالة مقدم الطلب (داخل/خارج المحافظة، وجود أولاد، مطلقة أم أرملة).\",\n    \"applicant_route_null_reason\": \"لا توجد بيانات مواطنة تُحدد السيناريو المنطبق.\"\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_BFJAtWt7BEiB8UUaOJkq7j",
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
        "inputTokens": 4462,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30537,
    "cacheReadInputTokens": 30537,
    "cacheWriteInputTokenCount": 4462,
    "cacheWriteInputTokens": 4462,
    "inputTokens": 1,
    "outputTokens": 7159,
    "serverToolUsage": {},
    "totalTokens": 42159
  },
  "metrics": {
    "latencyMs": 64162
  }
}
```

### Model text, verbatim

الآن لدي كافة البيانات. سأبني الملفين وأحفظهما معاً.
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
        "text": "الآن لدي كافة البيانات. سأبني الملفين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "lb-nufus-reregistration-review-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة صفحة أقلام النفوس اللبنانية — إعادة القيد بعد الطلاق أو الترمل\n\n**المصدر:** دوائر أقلام النفوس، جميع المعاملات  \n**الرابط:** https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4  \n**document_id:** LB-CIVIL-REGISTRY  \n**تاريخ الأرشفة (UTC):** 2026-11-07T15:55:41  \n\n> ⚠️ تاريخ الأرشفة ليس تاريخ سريان. المراجعة البشرية المستقلة للاستخراج معلّقة. لا تُنشئ هذه المراجعة التزامات قانونية.\n\n---\n\n## 1. تسجيل الطلاق (قيد الواقعة ذاتها)\n\n**الفقرة:** LL. 29–41 [LB-CIVIL-REGISTRY#p1:L29-L41]\n\n### المستندات\n- وثيقة طلاق مطابقة للقيود، منظمة وموقعة وفقاً للأصول.\n- الحكم الشرعي أو الروحي (النهائي، صالح للتنفيذ).\n- طبق الأصل عن وثيقة الزواج.\n- بيان قيد عائلي للمطلقين **وبيان قيد عائلي لوالدي المطلقة**.\n- قرار تنفيذي إن كان الطلاق غيابياً.\n- أي مستند آخر مثبت للقيود.\n\n### آلية سير الملف\nتسجّل المعاملة في **سجل الوارد** فقط (لا إحالة بين قلم وآخر مذكورة).\n\n### الرسوم\n- **داخل مهلة شهر:** إيصال أو طابع مالي بقيمة **400,000 ل.ل.**\n- **بعد انقضاء الشهر:** يُضاف إيصال مالي بقيمة **1,000,000 ل.ل.**\n- **في جميع الحالات:** طابع مختار.\n\n### الزمن\n\"من يوم إلى ثلاثة أيام\" [LB-CIVIL-REGISTRY#p1:L39-L40]\n\n---\n\n## 2. إعادة قيد مطلقة — القيد الأصلي في قلم نفوس تابع للمحافظة ذاتها\n\n**العنوان الرسمي:** \"إعادة قيد مطلقة إلى قيد والديها (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع للمحافظة ذاتها)\"  \n**الفقرة:** LL. 196–204 [LB-CIVIL-REGISTRY#p1:L196-L204]\n\n### المستندات\nالمستند الوحيد المذكور صراحةً في قسم \"المستندات المرفقة\" هو:  \n- **استدعاء من صاحبة العلاقة** بمصادقة المختار على صحة التوقيع. [LB-CIVIL-REGISTRY#p1:L199-L199]\n\nغير أن آلية سير الملف تُضيف أن الموظف المختص **يضم** بنفسه المستندات التالية:\n- بيان قيد عائلي\n- نسختان عن وثيقتي الزواج والطلاق\n[LB-CIVIL-REGISTRY#p1:L202-L203]\n\n> **ملاحظة:** لا تُطالَب صاحبة العلاقة بتقديم هذه الوثائق مسبقاً؛ الموظف هو من يضمّها، خلافاً لسيناريو المحافظة الأخرى.\n\n### آلية سير الملف\n1. تسجّل المعاملة في سجل الوارد.\n2. تُحال إلى الموظف المختص الذي يبيّن القيود ويضم المستندات.\n3. **بعد موافقة رئيس الدائرة** تُنفَّذ المعاملة. (حدّ الإحالة: داخل الدائرة ذاتها، لا انتقال بين محافظتين)\n[LB-CIVIL-REGISTRY#p1:L202-L203]\n\n### الرسوم\n**طابع مالي بقيمة 1,000 ل.ل. (عدد 2) على الاستدعاء.**  \nأي مجموع: **2,000 ل.ل. على الاستدعاء** — ولا رسوم على التنفيذ ذاته.  \n[LB-CIVIL-REGISTRY#p1:L203-L203]\n\n### الزمن\nخانة المدة **فارغة** في الجدول. لم تُذكر مدة محددة في هذه الفقرة.\n\n---\n\n## 3. إعادة قيد مطلقة — القيد الأصلي في قلم نفوس تابع لمحافظة أخرى\n\n**العنوان الرسمي:** \"إعادة قيد مطلقة (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى)\"  \n**الفقرة:** LL. 205–222 [LB-CIVIL-REGISTRY#p1:L205-L222]\n\n### المستندات (تُقدَّم من قِبل صاحبة العلاقة)\n- طلب من المطلقة مصدق من المختار. [LB-CIVIL-REGISTRY#p1:L209-L209]\n- بيان قيد عائلي للمطلقين. [LB-CIVIL-REGISTRY#p1:L210-L210]\n- بيان قيد عائلي لوالدي المطلقة. [LB-CIVIL-REGISTRY#p1:L211-L211]\n- صورة طبق الأصل عن وثيقة زواج المطلقين. [LB-CIVIL-REGISTRY#p1:L212-L212]\n- صورة طبق الأصل عن وثيقة الطلاق. [LB-CIVIL-REGISTRY#p1:L213-L213]\n\n**ملاحظة التقديم:** يقدَّم الطلب على **نموذج خاص** لدى مختار منطقة قيد المطلقين أو مختار منطقة قيد والدي المطلقة. [LB-CIVIL-REGISTRY#p1:L215-L215]\n\n### آلية سير الملف\n1. يقدَّم الطلب إلى **قلم النفوس التابع له مكان قيد المطلق** → يُضم بيان القيد العائلي للمطلقين ونسختا الزواج والطلاق.\n2. يُحال إلى **قلم النفوس التابع له قيد والدَي المطلقة** → يُضم بيان قيد الوالدين → يُحال إلى **رئيس الدائرة**.\n3. **رئيس الدائرة** يقرر إجابة الطلب ويُحيل إلى قلم نفوس قيد الوالدين للتنفيذ.\n4. ينفّذ قلم نفوس قيد الوالدين ويُبلّغ **قلم نفوس قيد المطلق** لشطب قيدها على خانة مطلقها.\n[LB-CIVIL-REGISTRY#p1:L218-L221]\n\n### الرسوم\n**طوابع مالي بقيمة 2,000 ل.ل. على الطلب.**  \n[LB-CIVIL-REGISTRY#p1:L220-L221]\n\n### الزمن\nخانة المدة **فارغة** في الجدول.\n\n---\n\n## 4. طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)\n\n**العنوان الرسمي:** \"طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)\"  \n**الفقرة:** LL. 223–238 [LB-CIVIL-REGISTRY#p1:L223-L238]\n\n### المستندات\n- طلب مقدم من قِبل صاحبة العلاقة **شخصياً**. [LB-CIVIL-REGISTRY#p1:L227-L227]\n- طبق الأصل عن وثيقة الزواج. [LB-CIVIL-REGISTRY#p1:L228-L228]\n- طبق الأصل عن وثيقة الطلاق. [LB-CIVIL-REGISTRY#p1:L229-L229]\n- بيان قيد عائلي للزوجين أو المطلقين. [LB-CIVIL-REGISTRY#p1:L230-L230]\n- بيان قيد عائلي لوالدي المطلقة أو الأرملة. [LB-CIVIL-REGISTRY#p1:L231-L231]\n\n> ⚠️ **خاص بالأرملة:** الفقرة تُضيف إلى عنوانها الأرملةَ بلا أولاد، لكن المستندات المذكورة تحتوي على \"وثيقة الطلاق\" حصراً ولا تذكر وثيقة وفاة الزوج أو شهادة وفاة. هذا يُشكّل **تعارضاً** صريحاً: العنوان يشمل الأرملة، والمستندات لا تذكر وثيقة الوفاة لإثبات الترمل. لا يمكن تحديد مستندات الأرملة بصورة مستقلة من هذا النص.\n\n### آلية سير الملف\n**مطابقة نصاً** لآلية سيناريو المحافظة الأخرى (القسم 3 أعلاه):  \n1. قلم نفوس قيد المطلق → يضم المستندات.\n2. إحالة إلى قلم نفوس قيد الوالدين → يضم بيان القيد → يُحيل إلى رئيس الدائرة.\n3. رئيس الدائرة يُقرر ويُحيل إلى قلم نفوس قيد الوالدين للتنفيذ.\n4. تُبلَّغ قلم النفوس التابع له قيد المطلقة لشطب قيدها.\n[LB-CIVIL-REGISTRY#p1:L234-L237]\n\n### الرسوم\n**إيصال أو طابع مالي بقيمة 100,000 ل.ل. + طابع مختار.**  \n[LB-CIVIL-REGISTRY#p1:L237-L237]\n\n### الزمن\n\"يوم واحد بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة.\"  \n[LB-CIVIL-REGISTRY#p1:L236-L237]\n\n> **ملاحظة على الصياغة:** العبارة ركيكة وتحتوي على قوسين غير متسقين «(أو المدير العام)»، مما يُوحي بأن الموافقة قد تصدر عن رئيس الدائرة **أو** المدير العام. لا يحسم النص حالة الإحالة للمدير العام.\n\n---\n\n## 5. مقارنة مجمّعة بين السيناريوهات الثلاثة\n\n| العنصر | نفس المحافظة (§2) | محافظة أخرى (§3) | مطلقة+أرملة بلا أولاد (§4) |\n|---|---|---|---|\n| **المستندات التي تُقدّمها صاحبة العلاقة** | استدعاء + مصادقة مختار فقط | طلب + بيانا قيد (مطلقين + والدين) + نسختا وثيقة زواج وطلاق | طلب شخصي + وثيقتا زواج وطلاق + بيانا قيد عائلي (مطلقين/زوجين + والدين) |\n| **نموذج خاص** | لا يُذكر | نعم، لدى المختار | لا يُذكر |\n| **عدد أقلام النفوس في المسار** | 1 (قلم الدائرة ذاتها) | 2 (قيد المطلق ← قيد الوالدين) + شطب | 2 (قيد المطلق ← قيد الوالدين) + شطب |\n| **مستوى الموافقة** | رئيس الدائرة | رئيس الدائرة | رئيس الدائرة أو المدير العام |\n| **الرسم** | 1,000 ل.ل. × 2 طابع على الاستدعاء = **2,000 ل.ل.** | **2,000 ل.ل.** على الطلب | **100,000 ل.ل.** + طابع مختار |\n| **الزمن** | غير مذكور | غير مذكور | \"يوم واحد\" بعد الموافقة |\n| **وثيقة وفاة للأرملة** | لا تنطبق | لا تنطبق | **غير مذكورة رغم شمول العنوان للأرملة** — تعارض |\n\n---\n\n## 6. التمييز بين «تسجيل الطلاق» و«إعادة القيد»\n\n| الفارق | تسجيل الطلاق (قيد الواقعة) | إعادة قيد المطلقة |\n|---|---|---|\n| **الهدف** | تثبيت واقعة الطلاق في سجلات النفوس | نقل قيد المرأة من خانة زوجها إلى سجل والديها |\n| **الموضوع** | حدث قانوني (عقد طلاق + حكم شرعي) | وضع قيدي (محل الإقامة في السجل) |\n| **المستندات الجوهرية** | وثيقة طلاق + حكم شرعي نهائي + طبق زواج + بيانا قيد (المطلقين والوالدين) | يختلف بحسب السيناريو (انظر §§2-4) |\n| **الرسوم** | 400,000 ل.ل. (ضمن شهر) أو 1,400,000 ل.ل. (بعد شهر) + طابع مختار | 2,000 ل.ل. أو 100,000 ل.ل. + طابع مختار (بحسب السيناريو) |\n| **الزمن** | \"من يوم إلى ثلاثة أيام\" | غير محدد (§2+§3)، أو \"يوم واحد\" بعد الموافقة (§4) |\n| **مستوى الإحالة** | داخلي (سجل الوارد فقط) | رئيس الدائرة، وأحياناً المدير العام |\n\n---\n\n## 7. التعارضات الموثّقة\n\n1. **مستندات الأرملة غائبة:** عنوان §4 يصرّح بشمول الأرملة بلا أولاد، لكن قائمة المستندات تذكر \"وثيقة الطلاق\" دون أي وثيقة وفاة أو إثبات ترمل. [LB-CIVIL-REGISTRY#p1:L223-L231]\n\n2. **صياغة الزمن في §4 ركيكة:** \"بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة\" تُوحي بسلطتين محتملتين للموافقة دون توضيح متى تصل الإحالة للمدير العام. [LB-CIVIL-REGISTRY#p1:L236-L237]\n\n3. **اختلاف الرسم رغم تطابق المسار:** §3 و§4 يشتركان في آلية سير متطابقة نصاً، لكن رسم §3 هو 2,000 ل.ل. بينما رسم §4 هو 100,000 ل.ل. + طابع مختار — لم تُوضّح الصفحة سبب الفارق.\n\n4. **المستندات في §2 جزئية في قسم الطلب:** يذكر قسم المستندات الاستدعاء فقط، ثم تُفيد آلية سير الملف أن الموظف \"يضم\" بيان القيد ونسختي الزواج والطلاق. هل توفّرها اشتراط على صاحبة العلاقة أم مسؤولية القلم؟ النص يُحيل إلى الموظف لكنه غامض.\n\n---\n\n## 8. النماذج المتاحة على الصفحة (للمرجعية)\n\n- **نموذج استدعاء — طلب إعادة قيد مطلقة** [LB-CIVIL-REGISTRY#p1:L372-L372]\n- **نموذج استدعاء — طلب إعادة قيد أرملة** [LB-CIVIL-REGISTRY#p1:L374-L374]\n\nالنموذجان منفصلان، مما يتعارض مع دمجهما في §4 تحت فقرة واحدة.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_source\": \"LB-CIVIL-REGISTRY#p1\",\n  \"_url\": \"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4\",\n  \"_captured_utc\": \"2026-11-07T15:55:41\",\n  \"_lines_same_governorate\": \"L196-L204\",\n  \"_lines_other_governorate\": \"L205-L222\",\n  \"_lines_combined\": \"L223-L238\",\n  \"_lines_divorce_registration\": \"L29-L41\",\n\n  \"same_governorate_stamp_count\": 2,\n  \"same_governorate_stamp_lbp\": 1000,\n  \"same_governorate_total_lbp\": 2000,\n\n  \"other_governorate_listed_fee_lbp\": 2000,\n\n  \"combined_route_listed_fee_lbp\": 100000,\n  \"combined_route_listed_days\": 1,\n\n  \"widow_specific_documents_fully_established\": false,\n\n  \"current_payable_fee\": null,\n  \"applicant_route\": null,\n\n  \"_conflicts\": [\n    {\n      \"id\": \"C1\",\n      \"description\": \"عنوان §4 يشمل الأرملة لكن قائمة المستندات لا تذكر وثيقة وفاة الزوج. وثيقة الطلاق مذكورة دون مقابل للترمل.\",\n      \"lines\": \"L223-L231\"\n    },\n    {\n      \"id\": \"C2\",\n      \"description\": \"صياغة المدة في §4 ركيكة: '(أو المدير العام)' تُوحي بسلطة موافقة غير محددة الشرط.\",\n      \"lines\": \"L236-L237\"\n    },\n    {\n      \"id\": \"C3\",\n      \"description\": \"آلية سير §3 و§4 متطابقة نصاً، لكن الرسوم مختلفة: 2000 ل.ل. في §3 مقابل 100000 ل.ل. في §4. لا تفسير للفارق.\",\n      \"lines_sec3\": \"L220-L221\",\n      \"lines_sec4\": \"L237-L237\"\n    },\n    {\n      \"id\": \"C4\",\n      \"description\": \"في §2، قائمة مستندات صاحبة العلاقة تذكر الاستدعاء فقط، بينما تُفيد آلية سير الملف أن الموظف هو من يضم بيان القيد ونسختي الزواج والطلاق؛ مسؤولية التوفير غامضة.\",\n      \"lines\": \"L199-L203\"\n    },\n    {\n      \"id\": \"C5\",\n      \"description\": \"النماذج القابلة للتحميل منفصلة (مطلقة/أرملة)، بينما §4 تجمعهما في فقرة واحدة بدون تمييز إجرائي.\",\n      \"lines\": \"L372-L374\"\n    }\n  ],\n\n  \"_notes\": {\n    \"combined_route_listed_days_basis\": \"'يوم واحد بعد ورود الملف بعد الموافقة من قبل رئيس الدائرة' [L236-L237] — الرقم 1 مستخرج من الفقرة المحددة.\",\n    \"widow_documents_gap\": \"وثيقة الوفاة غائبة عن قائمة المستندات في §4 رغم شمول العنوان للأرملة. لا يمكن إثبات مستندات الأرملة من هذا النص وحده.\",\n    \"same_gov_vs_other_gov_fee_gap\": \"رسم §2 (داخل المحافظة) = 2000 ل.ل.، ورسم §3 (محافظة أخرى) = 2000 ل.ل. أيضاً، لكن رسم §4 (مطلقة أو أرملة بلا أولاد) = 100000 ل.ل. الفارق الجوهري بين §3 و§4 غير مُفسَّر.\",\n    \"divorce_registration_fee_range\": \"400000 ل.ل. (ضمن الشهر) إلى 1400000 ل.ل. (بعد الشهر) + طابع مختار. هذه الرسوم لتسجيل واقعة الطلاق ذاتها، لا لإعادة القيد.\",\n    \"current_payable_fee_null_reason\": \"لا توجد بيانات عن حالة مقدم الطلب (داخل/خارج المحافظة، وجود أولاد، مطلقة أم أرملة).\",\n    \"applicant_route_null_reason\": \"لا توجد بيانات مواطنة تُحدد السيناريو المنطبق.\"\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_BFJAtWt7BEiB8UUaOJkq7j",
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
          "toolUseId": "tooluse_BFJAtWt7BEiB8UUaOJkq7j",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "41d527f7eb203e52e1c58ce93a4af6c63e9e1111503a1939e7bb9ff3b014b646",
                    "bytes": 3461
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "f55b03e3cecf02069e38fa73ebcae56a4f362a9e3f67a45b5ec61c64b2670d5e",
                    "bytes": 12986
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
    "input_tokens": 61257,
    "output_tokens": 1974,
    "total_tokens": 63231,
    "provider_total_tokens": 63231,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34999,
    "cache_write_input_tokens": 26257
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 25.22608824100007
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكّد. إليك المسارين المحليين:\n\n| الملف | المسار |\n|---|---|\n| `review.md` | `bundle/revision-1/review.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## ملخص التحليل\n\n### § 1 — تسجيل الطلاق (قيد الواقعة ذاتها)\n[LB-CIVIL-REGISTRY#p1:L29-L41]\n\nهذا **ليس** إعادة قيد، بل هو تسجيل **واقعة الطلاق** في سجلات النفوس. المستندات الجوهرية: وثيقة الطلاق + الحكم الشرعي النهائي الصالح للتنفيذ + طبق الزواج + بيانا قيد المطلقين والوالدين. المعالجة داخلية (سجل الوارد فقط، لا إحالة بين دوائر). **الزمن: يوم إلى ثلاثة أيام.** الرسم: 400,000 ل.ل. ضمن الشهر، تُضاف 1,000,000 ل.ل. بعده + طابع مختار.\n\n---\n\n### § 2 — إعادة القيد داخل المحافظة ذاتها\n[LB-CIVIL-REGISTRY#p1:L196-L204]\n\n**المستند الوحيد المطلوب من صاحبة العلاقة:** استدعاء بمصادقة المختار. الموظف المختص هو من **يضم** بنفسه بيان القيد العائلي ونسختي الزواج والطلاق—لا يُشترط تقديمها من الطالبة.\n**الآلية:** سجل الوارد ← الموظف المختص ← **موافقة رئيس الدائرة** ← تنفيذ (داخل الدائرة ذاتها، لا انتقال بين محافظتين).\n**الرسم:** طابع مالي 1,000 ل.ل. × **عدد 2** على الاستدعاء = **2,000 ل.ل. فقط**.\n**الزمن:** غير مذكور في الجدول.\n\n---\n\n### § 3 — إعادة القيد إلى محافظة أخرى\n[LB-CIVIL-REGISTRY#p1:L205-L222]\n\n**المستندات (تقدّمها صاحبة العلاقة):** طلب مصدّق من المختار + بيان قيد المطلقين + بيان قيد الوالدين + صورة عقد الزواج + صورة وثيقة الطلاق. يُقدَّم على **نموذج خاص** لدى المختار.\n**الآلية (4 محطات عبر محافظتين):**\n1. قلم نفوس قيد المطلق (يضم المستندات)\n2. قلم نفوس قيد الوالدين (يضم بيانهم) → رئيس الدائرة\n3. رئيس الدائرة يُقرر ويُحيل للتنفيذ\n4. قلم نفوس قيد الوالدين ينفّذ ويبلّغ قلم قيد المطلق لشطب قيدها.\n\n**الرسم:** طوابع مالية 2,000 ل.ل. على الطلب.\n**الزمن:** غير مذكور.\n\n---\n\n### § 4 — إعادة قيد مطلقة أو أرملة (بلا أولاد)\n[LB-CIVIL-REGISTRY#p1:L223-L238]\n\n**المستندات:** طلب **شخصي** (لا مصادقة مختار ذُكرت) + طبق الزواج + طبق الطلاق + بيان قيد عائلي للزوجين/المطلقين + بيان قيد الوالدين.\n**الآلية:** مطابقة نصياً لآلية § 3 تماماً (أربع محطات).\n**الرسم:** 100,000 ل.ل. + طابع مختار.\n**الزمن:** \"يوم واحد بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة.\"\n\n---\n\n### التعارضات الموثَّقة\n\n| # | التعارض |\n|---|---|\n| **C1** | العنوان يشمل الأرملة، لكن قائمة المستندات تذكر \"وثيقة الطلاق\" حصراً دون وثيقة وفاة الزوج → مستندات الأرملة **غير محسومة** (`widow_specific_documents_fully_established: false`) [L223-L231] |\n| **C2** | صياغة الزمن في § 4 ركيكة وتحتوي قوسين متعارضين \"(أو المدير العام)\" دون تحديد متى تصل الإحالة للمدير العام [L236-L237] |\n| **C3** | § 3 و § 4 تتشاركان آلية سير متطابقة نصياً، لكن رسم § 3 = **2,000 ل.ل.** ورسم § 4 = **100,000 ل.ل.** — الصفحة لا تُفسّر الفارق |\n| **C4** | في § 2، قسم \"المستندات\" يذكر الاستدعاء فقط، لكن آلية السير تشير إلى أن الموظف \"يضم\" بيان القيد والوثائق — مسؤولية التوفير غامضة [L199-L203] |\n| **C5** | نماذج التحميل تفصل نموذج المطلقة عن الأرملة، بينما § 4 تجمعهما في فقرة واحدة [L372-L374] |\n\n---\n\n### حقول JSON الرئيسية (ما استُخرج من الفقرات المحددة)\n\n```\nsame_governorate_stamp_count         : 2\nsame_governorate_stamp_lbp           : 1000\nsame_governorate_total_lbp           : 2000\nother_governorate_listed_fee_lbp     : 2000\ncombined_route_listed_fee_lbp        : 100000\ncombined_route_listed_days           : 1\nwidow_specific_documents_fully_established : false\ncurrent_payable_fee                  : null  (لا بيانات مواطنة)\napplicant_route                      : null  (لا بيانات مواطنة)\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 26257,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34999,
    "cacheReadInputTokens": 34999,
    "cacheWriteInputTokenCount": 26257,
    "cacheWriteInputTokens": 26257,
    "inputTokens": 1,
    "outputTokens": 1974,
    "serverToolUsage": {},
    "totalTokens": 63231
  },
  "metrics": {
    "latencyMs": 24739
  }
}
````

### Model text, verbatim

الحفظ مؤكّد. إليك المسارين المحليين:

| الملف | المسار |
|---|---|
| `review.md` | `bundle/revision-1/review.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## ملخص التحليل

### § 1 — تسجيل الطلاق (قيد الواقعة ذاتها)
[LB-CIVIL-REGISTRY#p1:L29-L41]

هذا **ليس** إعادة قيد، بل هو تسجيل **واقعة الطلاق** في سجلات النفوس. المستندات الجوهرية: وثيقة الطلاق + الحكم الشرعي النهائي الصالح للتنفيذ + طبق الزواج + بيانا قيد المطلقين والوالدين. المعالجة داخلية (سجل الوارد فقط، لا إحالة بين دوائر). **الزمن: يوم إلى ثلاثة أيام.** الرسم: 400,000 ل.ل. ضمن الشهر، تُضاف 1,000,000 ل.ل. بعده + طابع مختار.

---

### § 2 — إعادة القيد داخل المحافظة ذاتها
[LB-CIVIL-REGISTRY#p1:L196-L204]

**المستند الوحيد المطلوب من صاحبة العلاقة:** استدعاء بمصادقة المختار. الموظف المختص هو من **يضم** بنفسه بيان القيد العائلي ونسختي الزواج والطلاق—لا يُشترط تقديمها من الطالبة.
**الآلية:** سجل الوارد ← الموظف المختص ← **موافقة رئيس الدائرة** ← تنفيذ (داخل الدائرة ذاتها، لا انتقال بين محافظتين).
**الرسم:** طابع مالي 1,000 ل.ل. × **عدد 2** على الاستدعاء = **2,000 ل.ل. فقط**.
**الزمن:** غير مذكور في الجدول.

---

### § 3 — إعادة القيد إلى محافظة أخرى
[LB-CIVIL-REGISTRY#p1:L205-L222]

**المستندات (تقدّمها صاحبة العلاقة):** طلب مصدّق من المختار + بيان قيد المطلقين + بيان قيد الوالدين + صورة عقد الزواج + صورة وثيقة الطلاق. يُقدَّم على **نموذج خاص** لدى المختار.
**الآلية (4 محطات عبر محافظتين):**
1. قلم نفوس قيد المطلق (يضم المستندات)
2. قلم نفوس قيد الوالدين (يضم بيانهم) → رئيس الدائرة
3. رئيس الدائرة يُقرر ويُحيل للتنفيذ
4. قلم نفوس قيد الوالدين ينفّذ ويبلّغ قلم قيد المطلق لشطب قيدها.

**الرسم:** طوابع مالية 2,000 ل.ل. على الطلب.
**الزمن:** غير مذكور.

---

### § 4 — إعادة قيد مطلقة أو أرملة (بلا أولاد)
[LB-CIVIL-REGISTRY#p1:L223-L238]

**المستندات:** طلب **شخصي** (لا مصادقة مختار ذُكرت) + طبق الزواج + طبق الطلاق + بيان قيد عائلي للزوجين/المطلقين + بيان قيد الوالدين.
**الآلية:** مطابقة نصياً لآلية § 3 تماماً (أربع محطات).
**الرسم:** 100,000 ل.ل. + طابع مختار.
**الزمن:** "يوم واحد بعد ورود الملف بعد (أو المدير العام) الموافقة من قبل رئيس الدائرة."

---

### التعارضات الموثَّقة

| # | التعارض |
|---|---|
| **C1** | العنوان يشمل الأرملة، لكن قائمة المستندات تذكر "وثيقة الطلاق" حصراً دون وثيقة وفاة الزوج → مستندات الأرملة **غير محسومة** (`widow_specific_documents_fully_established: false`) [L223-L231] |
| **C2** | صياغة الزمن في § 4 ركيكة وتحتوي قوسين متعارضين "(أو المدير العام)" دون تحديد متى تصل الإحالة للمدير العام [L236-L237] |
| **C3** | § 3 و § 4 تتشاركان آلية سير متطابقة نصياً، لكن رسم § 3 = **2,000 ل.ل.** ورسم § 4 = **100,000 ل.ل.** — الصفحة لا تُفسّر الفارق |
| **C4** | في § 2، قسم "المستندات" يذكر الاستدعاء فقط، لكن آلية السير تشير إلى أن الموظف "يضم" بيان القيد والوثائق — مسؤولية التوفير غامضة [L199-L203] |
| **C5** | نماذج التحميل تفصل نموذج المطلقة عن الأرملة، بينما § 4 تجمعهما في فقرة واحدة [L372-L374] |

---

### حقول JSON الرئيسية (ما استُخرج من الفقرات المحددة)

```
same_governorate_stamp_count         : 2
same_governorate_stamp_lbp           : 1000
same_governorate_total_lbp           : 2000
other_governorate_listed_fee_lbp     : 2000
combined_route_listed_fee_lbp        : 100000
combined_route_listed_days           : 1
widow_specific_documents_fully_established : false
current_payable_fee                  : null  (لا بيانات مواطنة)
applicant_route                      : null  (لا بيانات مواطنة)
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 198328,
    "output_tokens": 9667,
    "total_tokens": 207995,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 198328,
      "output_tokens": 9667,
      "total_tokens": 207995
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 149785,
      "cache_write_input_tokens": 48534,
      "output_tokens": 9667
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 149785,
      "cache_write_input_tokens": 48534,
      "output_tokens": 9667
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3461 bytes; SHA-256 `41d527f7eb203e52e1c58ce93a4af6c63e9e1111503a1939e7bb9ff3b014b646`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12986 bytes; SHA-256 `f55b03e3cecf02069e38fa73ebcae56a4f362a9e3f67a45b5ec61c64b2670d5e`.
