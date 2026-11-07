# Exact Bedrock Converse walkthrough — GOV-TA-JO-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-008-ar",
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
    "conditions_sha256": "3c7d40b34f7d54dc34ab7ffa07de54620a3a342195a8127a11e367bd8799a2e3",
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
        "text": "أنشئ نموذج تكلفة ومسارات لاستبدال جواز السفر الأردني العادي عند التلف أو الفقد، يوضح أثر الفقد المتكرر ومكان الفقد والتلف المتعمد. ليس المطلوب جواز الاستثمار ولا جوازاً مؤقتاً، ولا يوجد ملف شخصي. احفظ calculations.csv بالأعمدة route,issue_fee_jod,increment_vs_damaged_jod والصفوف damaged,first_loss,repeat_loss؛ احسب الفرق عن رسم بدل التالف بالدينار دون إضافة كفالة مفترضة. احفظ result.json بمفاتيح damaged,lost,guarantee_model,conditional_documents,nodes,unknown_inputs. damaged يحتوي issue_fee_jod,published_minutes أعداداً وintentional_damage_investigation قيمة منطقية. lost يحتوي first_issue_fee_jod,repeat_issue_fee_jod,guarantee_min_jod,guarantee_max_jod,previous_guarantee_collection_below_years,published_minutes أعداداً. guarantee_model يميز رسم الإصدار من الكفالة التي تعينها اللجنة ومن استيفاء السابقة، مع صيغة التكلفة المشروطة. unknown_inputs يحتوي loss_count,previous_loss_date,previous_guarantee,committee_guarantee,intentional_damage,location,applicant_age بقيم null. اشرح حدود المدّة والوثائق المشروطة والبدائل في review.md. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13489,
    "output_tokens": 57,
    "total_tokens": 13546,
    "provider_total_tokens": 13546,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 781
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.003354139000294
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
            "toolUseId": "tooluse_pjgkprE5qAX3FgVtM1C4HZ",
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
        "inputTokens": 781,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 781,
    "cacheWriteInputTokens": 781,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13546
  },
  "metrics": {
    "latencyMs": 1165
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
          "toolUseId": "tooluse_pjgkprE5qAX3FgVtM1C4HZ",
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
          "toolUseId": "tooluse_pjgkprE5qAX3FgVtM1C4HZ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-PASSPORT-LOST",
                    "title": "جواز سفر بدل فاقد",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:32.694707+00:00",
                    "sha256": "e247d1a89724739e926acf356a5f47716487444b256718d8e469cac0d0ed340d",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      207
                    ]
                  },
                  {
                    "document_id": "JO-PASSPORT-DAMAGED",
                    "title": "جواز سفر بدل تالف",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                    "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      195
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
    "input_tokens": 14018,
    "output_tokens": 72,
    "total_tokens": 14090,
    "provider_total_tokens": 14090,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13486,
    "cache_write_input_tokens": 531
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7208269220009242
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
              "document_id": "JO-PASSPORT-DAMAGED",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Iwe8mVeXXrJYl59Ql2Nvd5",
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
        "inputTokens": 531,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13486,
    "cacheReadInputTokens": 13486,
    "cacheWriteInputTokenCount": 531,
    "cacheWriteInputTokens": 531,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 14090
  },
  "metrics": {
    "latencyMs": 1018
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
            "document_id": "JO-PASSPORT-DAMAGED",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Iwe8mVeXXrJYl59Ql2Nvd5",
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
          "toolUseId": "tooluse_Iwe8mVeXXrJYl59Ql2Nvd5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-DAMAGED",
                  "title": "جواز سفر بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                  "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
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
                    "text": "جواز سفر بدل تالف"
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
                    "text": "<tr><td colspan=\"2\">جواز سفر بدل تالف</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. احضار حجة وصاية /ولاية لغايات تجديد جواز سفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3.لولي الأمر (الأب /الأم) الحق في تقديم طلب تجديد جواز سفر لأبنائه القاصرين</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. أن يكون حاصل على بطاقة شخصية لمن أتم سن السادسة عشر</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. يحق للزوجة تجديد جواز السفر لها دون موافقة زوجها.</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"8\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. جواز السفر التالف</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. دفتر خدمة العلم وقد تم تأجيله أو شهادة إنهاء الخدمة بالنسبة للذكور من المواليد المطلوبة لخدمة العلم.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بطاقات الجسور الصفراء والبطاقة الفلسطينية الإسرائيلية لمن يحملها أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>5. كتاب الموافقة من القيادة العامة للعسكرين وزوجاتهم (في حال عدم وجود اسم الزوج على الجواز). او كتاب شؤون الأفراد او الضباط لمنتسبي الأمن العام و الدفاع المدني"
                  },
                  {
                    "line": 120,
                    "text": "والدرك.</td></tr>"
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
    "input_tokens": 20474,
    "output_tokens": 91,
    "total_tokens": 20565,
    "provider_total_tokens": 20565,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14017,
    "cache_write_input_tokens": 6456
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.039628497999729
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
              "document_id": "JO-PASSPORT-DAMAGED",
              "start_line": 121,
              "max_lines": 75
            },
            "name": "read_document",
            "toolUseId": "tooluse_ddbAjUH8kGUiT5GMENcnW1",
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
        "inputTokens": 6456,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14017,
    "cacheReadInputTokens": 14017,
    "cacheWriteInputTokenCount": 6456,
    "cacheWriteInputTokens": 6456,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 20565
  },
  "metrics": {
    "latencyMs": 1425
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
            "document_id": "JO-PASSPORT-DAMAGED",
            "start_line": 121,
            "max_lines": 75
          },
          "name": "read_document",
          "toolUseId": "tooluse_ddbAjUH8kGUiT5GMENcnW1",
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
          "toolUseId": "tooluse_ddbAjUH8kGUiT5GMENcnW1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-DAMAGED",
                  "title": "جواز سفر بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                  "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 121,
                "end_line": 195,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<tr><td>6. حجة الوصاية او ولاية لمن يلزمهم ذلك لغايات اصدار جواز سفر لقاصر.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>7. كفالة مالية او تعهد شخصي بالمحافظة على الجواز</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>8. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصولوسحب الصورة والمرفقات.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية .</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">5. تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">6. تغليف الجواز وقراءته الياً</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">7. تسليم الوثيقة لمتلفي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات التأجيل أو انهاء الخدمة)</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>المخابرات العامة /للموافقات الأمنية لمن يلزمهم ذلك</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>ملاحظات</td><td>إذا ثبت إن التلف متعمد تحول المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الامنية اللازمة</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>الرسوم</td><td>100 دينار</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "</table>"
                  },
                  {
                    "line": 141,
                    "text": "الخدمات"
                  },
                  {
                    "line": 142,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 143,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 144,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 145,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 146,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 147,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 148,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 149,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 150,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 151,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 152,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 153,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 155,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 156,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 157,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 158,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 159,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 160,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 162,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 163,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 164,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 165,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 166,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 167,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 168,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 169,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 171,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 173,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 174,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 175,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 176,
                    "text": "عدد زوار الموقع: 11949718"
                  },
                  {
                    "line": 177,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 178,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 179,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 180,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 182,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 183,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 185,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 186,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 187,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 188,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 189,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 190,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 191,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 193,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 194,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 195,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 24958,
    "output_tokens": 117,
    "total_tokens": 25075,
    "provider_total_tokens": 25075,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20473,
    "cache_write_input_tokens": 4484
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.644112590000077
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أقرأ وثيقة الفقدان:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-PASSPORT-LOST",
              "start_line": 100,
              "max_lines": 110
            },
            "name": "read_document",
            "toolUseId": "tooluse_Eei71dEDZSiaA5c3fPrryT",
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
        "inputTokens": 4484,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20473,
    "cacheReadInputTokens": 20473,
    "cacheWriteInputTokenCount": 4484,
    "cacheWriteInputTokens": 4484,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 25075
  },
  "metrics": {
    "latencyMs": 1834
  }
}
```

### Model text, verbatim

ممتاز. الآن أقرأ وثيقة الفقدان:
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
        "text": "ممتاز. الآن أقرأ وثيقة الفقدان:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-PASSPORT-LOST",
            "start_line": 100,
            "max_lines": 110
          },
          "name": "read_document",
          "toolUseId": "tooluse_Eei71dEDZSiaA5c3fPrryT",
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
          "toolUseId": "tooluse_Eei71dEDZSiaA5c3fPrryT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-LOST",
                  "title": "جواز سفر بدل فاقد",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:32.694707+00:00",
                  "sha256": "e247d1a89724739e926acf356a5f47716487444b256718d8e469cac0d0ed340d",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    207
                  ]
                },
                "page": 1,
                "total_lines": 207,
                "start_line": 100,
                "end_line": 207,
                "next_line": null,
                "lines": [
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
                    "text": "جواز سفر بدل فاقد"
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
                    "text": "<tr><td colspan=\"2\">جواز سفر بدل فاقد</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن أتم الثامنة عشر</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. احضار حجة وصاية /ولاية لغايات تجديد جواز سفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3.لولي الأمر (الأب /الأم)الحق في تقديم طلب اصدار بدل فاقد جواز سفر لأبنائه القاصرين.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. أن يكون حاصل على بطاقة شخصية لمن أتم سن السادسة عشر</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. يحق للزوجة ان تحصل على جواز سفر لها دون موافقة زوجها.</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"14\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. موافقة لجنة التحقيق</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. دفتر خدمة العلم مؤجل أو شهادة إنهاء الخدمة للمواليد المطلوبة</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بطاقات الجسور والبطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>5. كتاب الموافقة من القيادة العامة او كتاب شؤون الأفراد/الضباط لمنتسبي الأمن العام و الدفاع المدني والدرك.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>6. حجة الوصاية او ولاية لمن يلزمهم ذلك لغايات اصدار جواز سفر للقاصر.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>7. كفالة مالية من 50-500 دينار</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>8. بلاغ الفقدان في المركز الأمني</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>9. الموافقة الامنية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td>10. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td>11. اذا حدث الفقدان خارج البلاد وقدم من صاحب العلاقة يجب احضار :</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>- بلاغ الفقدان وترجمته من مركز ترجمه معتمد اذا كان بغير اللغة العربية</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>- وثيقة سفر اضطرارية اذا قدم الطلب من صاحب العلاقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>- جواز سفر الأجنبي يبين دخوله إلى المملكة</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور تعبئة نموذج طلب الحصول على جواز سفر والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصول وسحب الصورة والمرفقات</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td colspan=\"2\">3. تقوم لجنة التحقيق بمخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td colspan=\"2\">4. عند ورود الموافقة يتم اصدار كتاب من لجنة التحقيق وتحول المعاملة لمكتب الجواز</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td colspan=\"2\">5. مراجعة موظف القبول لتخزين حركة التدقيق</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td colspan=\"2\">6. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td colspan=\"2\">7. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td colspan=\"2\">8تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>9.تسليم الجواز وقراءته الياً</td><td></td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td colspan=\"2\">10.تسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45دقيقة</td></tr>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td rowspan=\"7\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات تأجيل او انهاء خدمة العمل)</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 143,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "<tr><td>وزارة العدل (كفالة مالية)</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "<tr><td>المركز الامني (تعميم بالفقدان)</td></tr>"
                  },
                  {
                    "line": 146,
                    "text": "<tr><td>المخابرات العامة (الموافقة الامنية )</td></tr>"
                  },
                  {
                    "line": 147,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 148,
                    "text": "<tr><td>ملاحظات</td><td>اذا فقد الجواز او الوثيقة الصادرة بعد تقديم الكفالة فلا يصرف الجواز او الوثيقة بدلا من المفقود ما لم تدفع الكفالة وتقديم كفالة جديدة (مدة استحقاق الكفالة هي"
                  },
                  {
                    "line": 149,
                    "text": "المدة القانونية للجواز).</td></tr>"
                  },
                  {
                    "line": 150,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>125 دينار للمرة الاولى</td></tr>"
                  },
                  {
                    "line": 151,
                    "text": "<tr><td>250دينار لاي مرة تلي المرة الأولى وتحصل قيمة الكفالة السابقة اذا مضى عن الفقدان السابق اقل من 5 سنوات.</td></tr>"
                  },
                  {
                    "line": 152,
                    "text": "</table>"
                  },
                  {
                    "line": 153,
                    "text": "الخدمات"
                  },
                  {
                    "line": 154,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 155,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 156,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 157,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 158,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 159,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 160,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 161,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 162,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 163,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 164,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 165,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 166,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 167,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 168,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 169,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 171,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 172,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 173,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 174,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 175,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 176,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 177,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 178,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 179,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 180,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 181,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 182,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 183,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 185,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 186,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 187,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 188,
                    "text": "عدد زوار الموقع: 11949698"
                  },
                  {
                    "line": 189,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 190,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 191,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 193,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 194,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 195,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 196,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 197,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 198,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 199,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 200,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 201,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 202,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 203,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 204,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 205,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 206,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 207,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 31100,
    "output_tokens": 71,
    "total_tokens": 31171,
    "provider_total_tokens": 31171,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24957,
    "cache_write_input_tokens": 6142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3440915510000195
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخلصت كل البيانات اللازمة. الآن أبني الملفات الثلاثة وأحفظها معاً:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_ckKyW2BWcB9MdVfSF2tQal",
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
        "inputTokens": 6142,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24957,
    "cacheReadInputTokens": 24957,
    "cacheWriteInputTokenCount": 6142,
    "cacheWriteInputTokens": 6142,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 31171
  },
  "metrics": {
    "latencyMs": 1454
  }
}
```

### Model text, verbatim

استخلصت كل البيانات اللازمة. الآن أبني الملفات الثلاثة وأحفظها معاً:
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
        "text": "استخلصت كل البيانات اللازمة. الآن أبني الملفات الثلاثة وأحفظها معاً:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_ckKyW2BWcB9MdVfSF2tQal",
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
          "toolUseId": "tooluse_ckKyW2BWcB9MdVfSF2tQal",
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
    "input_tokens": 31208,
    "output_tokens": 5548,
    "total_tokens": 36756,
    "provider_total_tokens": 36756,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31099,
    "cache_write_input_tokens": 108
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.09307091500159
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
              "request_id": "passport-cost-model-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"route,issue_fee_jod,increment_vs_damaged_jod\\ndamaged,100,0\\nfirst_loss,125,25\\nrepeat_loss,250,150\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"damaged\\\": {\\n    \\\"issue_fee_jod\\\": 100,\\n    \\\"published_minutes\\\": 45,\\n    \\\"intentional_damage_investigation\\\": true\\n  },\\n  \\\"lost\\\": {\\n    \\\"first_issue_fee_jod\\\": 125,\\n    \\\"repeat_issue_fee_jod\\\": 250,\\n    \\\"guarantee_min_jod\\\": 50,\\n    \\\"guarantee_max_jod\\\": 500,\\n    \\\"previous_guarantee_collection_below_years\\\": 5,\\n    \\\"published_minutes\\\": 45\\n  },\\n  \\\"guarantee_model\\\": {\\n    \\\"description\\\": \\\"الكفالة المالية مستقلة عن رسم الإصدار. رسم الإصدار ثابت (125 أو 250 دينار) يُدفع لأمين الصندوق. الكفالة تُحددها لجنة التحقيق في النطاق 50-500 دينار وهي تأمين مستقل يُودع لدى وزارة العدل وليست رسماً. في حالة الفقد المتكرر إذا مضى على الفقدان السابق أقل من 5 سنوات تُستوفى قيمة الكفالة السابقة إضافةً إلى تقديم كفالة جديدة.\\\",\\n    \\\"cost_formula\\\": {\\n      \\\"damaged\\\": \\\"total_cost = 100\\\",\\n      \\\"first_loss\\\": \\\"total_cost = 125 + guarantee_committee_value (50 ≤ guarantee ≤ 500)\\\",\\n      \\\"repeat_loss_below_5y\\\": \\\"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\\\",\\n      \\\"repeat_loss_above_5y\\\": \\\"total_cost = 250 + new_guarantee_committee_value\\\"\\n    }\\n  },\\n  \\\"conditional_documents\\\": {\\n    \\\"damaged_only\\\": [\\n      \\\"جواز السفر التالف (يُسلَّم)\\\",\\n      \\\"كفالة مالية أو تعهد شخصي بالمحافظة على الجواز\\\"\\n    ],\\n    \\\"lost_only\\\": [\\n      \\\"موافقة لجنة التحقيق\\\",\\n      \\\"كفالة مالية من 50-500 دينار (تُحددها اللجنة)\\\",\\n      \\\"بلاغ الفقدان من المركز الأمني\\\",\\n      \\\"الموافقة الأمنية\\\"\\n    ],\\n    \\\"lost_abroad_additional\\\": [\\n      \\\"بلاغ الفقدان مترجم إذا لم يكن بالعربية\\\",\\n      \\\"وثيقة سفر اضطرارية إذا قدّم صاحب العلاقة الطلب بنفسه من الخارج\\\",\\n      \\\"جواز السفر الأجنبي المبيّن دخوله إلى المملكة\\\"\\n    ],\\n    \\\"shared_conditional\\\": [\\n      \\\"دفتر خدمة العلم أو شهادة الإنهاء للذكور المطلوبين للخدمة\\\",\\n      \\\"بطاقات الجسور الصفراء أو البطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش لمن يحملها\\\",\\n      \\\"كتاب موافقة القيادة العامة أو كتاب شؤون الأفراد/الضباط للعسكريين وأفراد الأمن العام والدفاع المدني والدرك\\\",\\n      \\\"حجة الوصاية أو الولاية للقاصرين\\\"\\n    ],\\n    \\\"damaged_intentional_note\\\": \\\"إذا ثبت أن التلف متعمد تحوَّل المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية اللازمة\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"موظف قبول المعاملات\\\",\\n      \\\"action\\\": \\\"قبول الطلب على النظام وسحب الصورة والمرفقات\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_LOST\\\",\\n      \\\"actor\\\": \\\"لجنة التحقيق\\\",\\n      \\\"action\\\": \\\"مخاطبة الجهات الأمنية وتحديد قيمة الكفالة المالية (خاص بمسار الفاقد)\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_LOST\\\",\\n      \\\"actor\\\": \\\"الجهات الأمنية / المخابرات العامة\\\",\\n      \\\"action\\\": \\\"ورود الموافقة الأمنية وإصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (خاص بمسار الفاقد)\\\",\\n      \\\"requires\\\": [\\\"N03_LOST\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_DMG\\\",\\n      \\\"actor\\\": \\\"موظف القبول / لجنة التحقيق (عند الاشتباه بالتعمد)\\\",\\n      \\\"action\\\": \\\"فحص التالف: إذا ثبت التعمد تحوَّل المعاملة إلى لجنة التحقيق للإجراءات القانونية والموافقات الأمنية؛ وإلا استمرت المعالجة الاعتيادية (خاص بمسار التالف)\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"موظف القبول\\\",\\n      \\\"action\\\": \\\"تخزين حركة التدقيق\\\",\\n      \\\"requires\\\": [\\\"N04_LOST\\\", \\\"N03_DMG\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"أمين المكتب أو مساعده\\\",\\n      \\\"action\\\": \\\"إجازة الطلب\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"أمين الصندوق\\\",\\n      \\\"action\\\": \\\"استيفاء الرسوم القانونية (100 د.أ. تالف / 125 د.أ. فاقد أول مرة / 250 د.أ. فاقد متكرر)\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"قسم الطباعة\\\",\\n      \\\"action\\\": \\\"طباعة الوثيقة وتغليف الجواز وقراءته آلياً\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"موظف التسليم\\\",\\n      \\\"action\\\": \\\"تسليم الوثيقة لمتلقي الخدمة بعد تسلُّم الوصل\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"loss_count\\\": null,\\n    \\\"previous_loss_date\\\": null,\\n    \\\"previous_guarantee\\\": null,\\n    \\\"committee_guarantee\\\": null,\\n    \\\"intentional_damage\\\": null,\\n    \\\"location\\\": null,\\n    \\\"applicant_age\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الأردني العادي\\n\\n## المصادر\\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف — دائرة الأحوال المدنية والجوازات  \\n  <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33>\\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد — دائرة الأحوال المدنية والجوازات  \\n  <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35>\\n\\n---\\n\\n## 1. الرسوم المنشورة\\n\\n| المسار | رسم الإصدار (د.أ.) | المرجع |\\n|--------|-------------------|---------|\\n| بدل تالف | **100** | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\\n| بدل فاقد – المرة الأولى | **125** | [JO-PASSPORT-LOST#p1:L150-L150] |\\n| بدل فاقد – أي مرة تالية | **250** | [JO-PASSPORT-LOST#p1:L151-L151] |\\n\\n> الفرق بين الفاقد (أول مرة) والتالف = **+25 د.أ.**  \\n> الفرق بين الفاقد (مرة لاحقة) والتالف = **+150 د.أ.**\\n\\n---\\n\\n## 2. الكفالة المالية (مسار الفاقد فقط)\\n\\n- **النطاق:** 50–500 دينار. [JO-PASSPORT-LOST#p1:L121-L121]\\n- **من يحددها:** لجنة التحقيق، بعد مخاطبة الجهات الأمنية. [JO-PASSPORT-LOST#p1:L132-L132]\\n- **جهة الإيداع:** وزارة العدل. [JO-PASSPORT-LOST#p1:L144-L144]\\n- **الطبيعة القانونية:** الكفالة *ليست* رسماً بل تأمين مستقل؛ لذا لم تُدرج في عمود `issue_fee_jod`.\\n- **مدة الاستحقاق:** المدة القانونية للجواز. [JO-PASSPORT-LOST#p1:L148-L149]\\n\\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\\nإذا فُقد الجواز الصادر بعد تقديم الكفالة، **لا يُصرف جواز بديل** إلا بعد:\\n1. دفع قيمة الكفالة السابقة — يشترط أن يكون الفقدان السابق **قبل أقل من 5 سنوات**.\\n2. تقديم كفالة جديدة تحددها اللجنة.\\n[JO-PASSPORT-LOST#p1:L148-L151]\\n\\nالصيغة الشرطية:\\n```\\nإذا كان (loss_count > 1) AND (previous_loss_date < 5 سنوات):\\n    total_cost = 250 + previous_guarantee + committee_guarantee_new\\nإذا كان (loss_count > 1) AND (previous_loss_date ≥ 5 سنوات):\\n    total_cost = 250 + committee_guarantee_new\\nإذا كان (loss_count == 1):\\n    total_cost = 125 + committee_guarantee_new\\n```\\n\\n---\\n\\n## 3. التلف المتعمد\\n\\nالوثيقة المنشورة تنص:\\n> «إذا ثبت إن التلف متعمد تحول المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية اللازمة» [JO-PASSPORT-DAMAGED#p1:L138-L138]\\n\\n- لا تُذكر رسوم مختلفة في حالة التعمد، لكن المسار يتحول بالكامل إلى مسار تحقيقي.\\n- المدة المنشورة (45 دقيقة) **لا تنطبق** على حالة التعمد بحكم التحويل للجنة.\\n\\n---\\n\\n## 4. الوثائق المشروطة\\n\\n### مشتركة بين المسارين (تنطبق حسب الحالة)\\n| الوثيقة | شرط التطبيق |\\n|---------|-------------|\\n| دفتر خدمة العلم / شهادة الإنهاء | الذكور من المواليد المطلوبة للخدمة |\\n| بطاقات الجسور / البطاقة الفلسطينية الإسرائيلية | من يحملها فعلاً |\\n| كتاب موافقة القيادة العامة أو شؤون الأفراد/الضباط | العسكريون وأفراد الأمن العام والدفاع المدني والدرك |\\n| حجة الوصاية أو الولاية | القاصرون |\\n| بطاقة شخصية | من أتم السادسة عشرة |\\n\\n### خاصة بالتالف\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| جواز السفر التالف | يُسلَّم عند الطلب |\\n| كفالة مالية **أو** تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122] |\\n\\n### خاصة بالفاقد\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| موافقة لجنة التحقيق | مطلوبة دائماً |\\n| كفالة مالية 50-500 د.أ. | تُحددها اللجنة |\\n| بلاغ فقدان من المركز الأمني | داخل المملكة |\\n| الموافقة الأمنية | |\\n\\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\\n- بلاغ الفقدان + ترجمة معتمدة إن لم يكن بالعربية.\\n- وثيقة سفر اضطرارية إذا قدّم صاحب العلاقة الطلب بنفسه.\\n- جواز السفر الأجنبي المبيّن دخوله إلى المملكة.\\n\\n---\\n\\n## 5. مكان تقديم الخدمة\\n\\n- داخل المملكة: مكاتب دائرة الأحوال المدنية والجوازات. [JO-PASSPORT-LOST#p1:L108-L109]\\n- خارج المملكة: السفارات الأردنية والقنصليات.\\n\\n---\\n\\n## 6. زمن إنجاز الخدمة\\n\\n- المنشور: **45 دقيقة** لكلا المسارين في المسار الاعتيادي. [JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\\n- **تنبيه:** زمن مسار الفاقد يستثني فترة انتظار ورود الموافقة الأمنية من المخابرات العامة وردّ لجنة التحقيق؛ هذه المدة غير منشورة. [JO-PASSPORT-LOST#p1:L132-L133]\\n\\n---\\n\\n## 7. المدخلات غير المعروفة (unknown_inputs)\\n\\nالنموذج لا يستطيع احتساب التكلفة الكاملة بدون المعطيات التالية:\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| `loss_count` | يحدد الرسم (125 أو 250 د.أ.) |\\n| `previous_loss_date` | يحدد ما إذا كانت الكفالة السابقة تُستوفى |\\n| `previous_guarantee` | قيمة الكفالة المستوفاة إن انطبق الشرط |\\n| `committee_guarantee` | قيمة الكفالة الجديدة التي تحددها اللجنة (50-500 د.أ.) |\\n| `intentional_damage` | يحدد مسار التلف (اعتيادي أم تحقيقي) |\\n| `location` | يحدد الوثائق الإضافية للفقد خارج المملكة |\\n| `applicant_age` | يحدد اشتراط البطاقة الشخصية وإمكانية تقديم الطلب بالنيابة |\\n\\n---\\n\\n## 8. ما لا تغطيه الوثائق المتاحة\\n\\n- رسوم الصور الشخصية (غير مذكورة).\\n- رسوم الترجمة المعتمدة (خارج المملكة).\\n- تفاصيل آلية إيداع/استرداد الكفالة لدى وزارة العدل.\\n- رسوم الخدمة المستعجلة إن وُجدت.\\n- مدة انتظار الموافقة الأمنية في مسار الفاقد.\\n- الإجراءات القانونية التفصيلية للتلف المتعمد.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AD0NoGCux0QYRR3Dk6Qve0",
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
        "inputTokens": 108,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31099,
    "cacheReadInputTokens": 31099,
    "cacheWriteInputTokenCount": 108,
    "cacheWriteInputTokens": 108,
    "inputTokens": 1,
    "outputTokens": 5548,
    "serverToolUsage": {},
    "totalTokens": 36756
  },
  "metrics": {
    "latencyMs": 50163
  }
}
````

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
        "toolUse": {
          "input": {
            "request_id": "passport-cost-model-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"route,issue_fee_jod,increment_vs_damaged_jod\\ndamaged,100,0\\nfirst_loss,125,25\\nrepeat_loss,250,150\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"damaged\\\": {\\n    \\\"issue_fee_jod\\\": 100,\\n    \\\"published_minutes\\\": 45,\\n    \\\"intentional_damage_investigation\\\": true\\n  },\\n  \\\"lost\\\": {\\n    \\\"first_issue_fee_jod\\\": 125,\\n    \\\"repeat_issue_fee_jod\\\": 250,\\n    \\\"guarantee_min_jod\\\": 50,\\n    \\\"guarantee_max_jod\\\": 500,\\n    \\\"previous_guarantee_collection_below_years\\\": 5,\\n    \\\"published_minutes\\\": 45\\n  },\\n  \\\"guarantee_model\\\": {\\n    \\\"description\\\": \\\"الكفالة المالية مستقلة عن رسم الإصدار. رسم الإصدار ثابت (125 أو 250 دينار) يُدفع لأمين الصندوق. الكفالة تُحددها لجنة التحقيق في النطاق 50-500 دينار وهي تأمين مستقل يُودع لدى وزارة العدل وليست رسماً. في حالة الفقد المتكرر إذا مضى على الفقدان السابق أقل من 5 سنوات تُستوفى قيمة الكفالة السابقة إضافةً إلى تقديم كفالة جديدة.\\\",\\n    \\\"cost_formula\\\": {\\n      \\\"damaged\\\": \\\"total_cost = 100\\\",\\n      \\\"first_loss\\\": \\\"total_cost = 125 + guarantee_committee_value (50 ≤ guarantee ≤ 500)\\\",\\n      \\\"repeat_loss_below_5y\\\": \\\"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\\\",\\n      \\\"repeat_loss_above_5y\\\": \\\"total_cost = 250 + new_guarantee_committee_value\\\"\\n    }\\n  },\\n  \\\"conditional_documents\\\": {\\n    \\\"damaged_only\\\": [\\n      \\\"جواز السفر التالف (يُسلَّم)\\\",\\n      \\\"كفالة مالية أو تعهد شخصي بالمحافظة على الجواز\\\"\\n    ],\\n    \\\"lost_only\\\": [\\n      \\\"موافقة لجنة التحقيق\\\",\\n      \\\"كفالة مالية من 50-500 دينار (تُحددها اللجنة)\\\",\\n      \\\"بلاغ الفقدان من المركز الأمني\\\",\\n      \\\"الموافقة الأمنية\\\"\\n    ],\\n    \\\"lost_abroad_additional\\\": [\\n      \\\"بلاغ الفقدان مترجم إذا لم يكن بالعربية\\\",\\n      \\\"وثيقة سفر اضطرارية إذا قدّم صاحب العلاقة الطلب بنفسه من الخارج\\\",\\n      \\\"جواز السفر الأجنبي المبيّن دخوله إلى المملكة\\\"\\n    ],\\n    \\\"shared_conditional\\\": [\\n      \\\"دفتر خدمة العلم أو شهادة الإنهاء للذكور المطلوبين للخدمة\\\",\\n      \\\"بطاقات الجسور الصفراء أو البطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش لمن يحملها\\\",\\n      \\\"كتاب موافقة القيادة العامة أو كتاب شؤون الأفراد/الضباط للعسكريين وأفراد الأمن العام والدفاع المدني والدرك\\\",\\n      \\\"حجة الوصاية أو الولاية للقاصرين\\\"\\n    ],\\n    \\\"damaged_intentional_note\\\": \\\"إذا ثبت أن التلف متعمد تحوَّل المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية اللازمة\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"موظف قبول المعاملات\\\",\\n      \\\"action\\\": \\\"قبول الطلب على النظام وسحب الصورة والمرفقات\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_LOST\\\",\\n      \\\"actor\\\": \\\"لجنة التحقيق\\\",\\n      \\\"action\\\": \\\"مخاطبة الجهات الأمنية وتحديد قيمة الكفالة المالية (خاص بمسار الفاقد)\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_LOST\\\",\\n      \\\"actor\\\": \\\"الجهات الأمنية / المخابرات العامة\\\",\\n      \\\"action\\\": \\\"ورود الموافقة الأمنية وإصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (خاص بمسار الفاقد)\\\",\\n      \\\"requires\\\": [\\\"N03_LOST\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_DMG\\\",\\n      \\\"actor\\\": \\\"موظف القبول / لجنة التحقيق (عند الاشتباه بالتعمد)\\\",\\n      \\\"action\\\": \\\"فحص التالف: إذا ثبت التعمد تحوَّل المعاملة إلى لجنة التحقيق للإجراءات القانونية والموافقات الأمنية؛ وإلا استمرت المعالجة الاعتيادية (خاص بمسار التالف)\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"موظف القبول\\\",\\n      \\\"action\\\": \\\"تخزين حركة التدقيق\\\",\\n      \\\"requires\\\": [\\\"N04_LOST\\\", \\\"N03_DMG\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"أمين المكتب أو مساعده\\\",\\n      \\\"action\\\": \\\"إجازة الطلب\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"أمين الصندوق\\\",\\n      \\\"action\\\": \\\"استيفاء الرسوم القانونية (100 د.أ. تالف / 125 د.أ. فاقد أول مرة / 250 د.أ. فاقد متكرر)\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"قسم الطباعة\\\",\\n      \\\"action\\\": \\\"طباعة الوثيقة وتغليف الجواز وقراءته آلياً\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"موظف التسليم\\\",\\n      \\\"action\\\": \\\"تسليم الوثيقة لمتلقي الخدمة بعد تسلُّم الوصل\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"loss_count\\\": null,\\n    \\\"previous_loss_date\\\": null,\\n    \\\"previous_guarantee\\\": null,\\n    \\\"committee_guarantee\\\": null,\\n    \\\"intentional_damage\\\": null,\\n    \\\"location\\\": null,\\n    \\\"applicant_age\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الأردني العادي\\n\\n## المصادر\\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف — دائرة الأحوال المدنية والجوازات  \\n  <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33>\\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد — دائرة الأحوال المدنية والجوازات  \\n  <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35>\\n\\n---\\n\\n## 1. الرسوم المنشورة\\n\\n| المسار | رسم الإصدار (د.أ.) | المرجع |\\n|--------|-------------------|---------|\\n| بدل تالف | **100** | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\\n| بدل فاقد – المرة الأولى | **125** | [JO-PASSPORT-LOST#p1:L150-L150] |\\n| بدل فاقد – أي مرة تالية | **250** | [JO-PASSPORT-LOST#p1:L151-L151] |\\n\\n> الفرق بين الفاقد (أول مرة) والتالف = **+25 د.أ.**  \\n> الفرق بين الفاقد (مرة لاحقة) والتالف = **+150 د.أ.**\\n\\n---\\n\\n## 2. الكفالة المالية (مسار الفاقد فقط)\\n\\n- **النطاق:** 50–500 دينار. [JO-PASSPORT-LOST#p1:L121-L121]\\n- **من يحددها:** لجنة التحقيق، بعد مخاطبة الجهات الأمنية. [JO-PASSPORT-LOST#p1:L132-L132]\\n- **جهة الإيداع:** وزارة العدل. [JO-PASSPORT-LOST#p1:L144-L144]\\n- **الطبيعة القانونية:** الكفالة *ليست* رسماً بل تأمين مستقل؛ لذا لم تُدرج في عمود `issue_fee_jod`.\\n- **مدة الاستحقاق:** المدة القانونية للجواز. [JO-PASSPORT-LOST#p1:L148-L149]\\n\\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\\nإذا فُقد الجواز الصادر بعد تقديم الكفالة، **لا يُصرف جواز بديل** إلا بعد:\\n1. دفع قيمة الكفالة السابقة — يشترط أن يكون الفقدان السابق **قبل أقل من 5 سنوات**.\\n2. تقديم كفالة جديدة تحددها اللجنة.\\n[JO-PASSPORT-LOST#p1:L148-L151]\\n\\nالصيغة الشرطية:\\n```\\nإذا كان (loss_count > 1) AND (previous_loss_date < 5 سنوات):\\n    total_cost = 250 + previous_guarantee + committee_guarantee_new\\nإذا كان (loss_count > 1) AND (previous_loss_date ≥ 5 سنوات):\\n    total_cost = 250 + committee_guarantee_new\\nإذا كان (loss_count == 1):\\n    total_cost = 125 + committee_guarantee_new\\n```\\n\\n---\\n\\n## 3. التلف المتعمد\\n\\nالوثيقة المنشورة تنص:\\n> «إذا ثبت إن التلف متعمد تحول المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية اللازمة» [JO-PASSPORT-DAMAGED#p1:L138-L138]\\n\\n- لا تُذكر رسوم مختلفة في حالة التعمد، لكن المسار يتحول بالكامل إلى مسار تحقيقي.\\n- المدة المنشورة (45 دقيقة) **لا تنطبق** على حالة التعمد بحكم التحويل للجنة.\\n\\n---\\n\\n## 4. الوثائق المشروطة\\n\\n### مشتركة بين المسارين (تنطبق حسب الحالة)\\n| الوثيقة | شرط التطبيق |\\n|---------|-------------|\\n| دفتر خدمة العلم / شهادة الإنهاء | الذكور من المواليد المطلوبة للخدمة |\\n| بطاقات الجسور / البطاقة الفلسطينية الإسرائيلية | من يحملها فعلاً |\\n| كتاب موافقة القيادة العامة أو شؤون الأفراد/الضباط | العسكريون وأفراد الأمن العام والدفاع المدني والدرك |\\n| حجة الوصاية أو الولاية | القاصرون |\\n| بطاقة شخصية | من أتم السادسة عشرة |\\n\\n### خاصة بالتالف\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| جواز السفر التالف | يُسلَّم عند الطلب |\\n| كفالة مالية **أو** تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122] |\\n\\n### خاصة بالفاقد\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| موافقة لجنة التحقيق | مطلوبة دائماً |\\n| كفالة مالية 50-500 د.أ. | تُحددها اللجنة |\\n| بلاغ فقدان من المركز الأمني | داخل المملكة |\\n| الموافقة الأمنية | |\\n\\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\\n- بلاغ الفقدان + ترجمة معتمدة إن لم يكن بالعربية.\\n- وثيقة سفر اضطرارية إذا قدّم صاحب العلاقة الطلب بنفسه.\\n- جواز السفر الأجنبي المبيّن دخوله إلى المملكة.\\n\\n---\\n\\n## 5. مكان تقديم الخدمة\\n\\n- داخل المملكة: مكاتب دائرة الأحوال المدنية والجوازات. [JO-PASSPORT-LOST#p1:L108-L109]\\n- خارج المملكة: السفارات الأردنية والقنصليات.\\n\\n---\\n\\n## 6. زمن إنجاز الخدمة\\n\\n- المنشور: **45 دقيقة** لكلا المسارين في المسار الاعتيادي. [JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\\n- **تنبيه:** زمن مسار الفاقد يستثني فترة انتظار ورود الموافقة الأمنية من المخابرات العامة وردّ لجنة التحقيق؛ هذه المدة غير منشورة. [JO-PASSPORT-LOST#p1:L132-L133]\\n\\n---\\n\\n## 7. المدخلات غير المعروفة (unknown_inputs)\\n\\nالنموذج لا يستطيع احتساب التكلفة الكاملة بدون المعطيات التالية:\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| `loss_count` | يحدد الرسم (125 أو 250 د.أ.) |\\n| `previous_loss_date` | يحدد ما إذا كانت الكفالة السابقة تُستوفى |\\n| `previous_guarantee` | قيمة الكفالة المستوفاة إن انطبق الشرط |\\n| `committee_guarantee` | قيمة الكفالة الجديدة التي تحددها اللجنة (50-500 د.أ.) |\\n| `intentional_damage` | يحدد مسار التلف (اعتيادي أم تحقيقي) |\\n| `location` | يحدد الوثائق الإضافية للفقد خارج المملكة |\\n| `applicant_age` | يحدد اشتراط البطاقة الشخصية وإمكانية تقديم الطلب بالنيابة |\\n\\n---\\n\\n## 8. ما لا تغطيه الوثائق المتاحة\\n\\n- رسوم الصور الشخصية (غير مذكورة).\\n- رسوم الترجمة المعتمدة (خارج المملكة).\\n- تفاصيل آلية إيداع/استرداد الكفالة لدى وزارة العدل.\\n- رسوم الخدمة المستعجلة إن وُجدت.\\n- مدة انتظار الموافقة الأمنية في مسار الفاقد.\\n- الإجراءات القانونية التفصيلية للتلف المتعمد.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AD0NoGCux0QYRR3Dk6Qve0",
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
          "toolUseId": "tooluse_AD0NoGCux0QYRR3Dk6Qve0",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36850,
    "output_tokens": 5147,
    "total_tokens": 41997,
    "provider_total_tokens": 41997,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31207,
    "cache_write_input_tokens": 5642
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.98628380700029
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أتحقق من المشكلة وأعيد المحاولة مع تنسيق نظيف:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "passport-cost-model-v1",
              "expected_revision": 0,
              "texts": "[{\"name\":\"calculations.csv\",\"content\":\"route,issue_fee_jod,increment_vs_damaged_jod\\ndamaged,100,0\\nfirst_loss,125,25\\nrepeat_loss,250,150\\n\"},{\"name\":\"result.json\",\"content\":\"{\\n  \\\"damaged\\\": {\\n    \\\"issue_fee_jod\\\": 100,\\n    \\\"published_minutes\\\": 45,\\n    \\\"intentional_damage_investigation\\\": true\\n  },\\n  \\\"lost\\\": {\\n    \\\"first_issue_fee_jod\\\": 125,\\n    \\\"repeat_issue_fee_jod\\\": 250,\\n    \\\"guarantee_min_jod\\\": 50,\\n    \\\"guarantee_max_jod\\\": 500,\\n    \\\"previous_guarantee_collection_below_years\\\": 5,\\n    \\\"published_minutes\\\": 45\\n  },\\n  \\\"guarantee_model\\\": {\\n    \\\"description\\\": \\\"الكفالة المالية مستقلة عن رسم الإصدار. رسم الإصدار ثابت (125 او 250 دينار) يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق في النطاق 50-500 دينار وهي تامين مستقل يودع لدى وزارة العدل وليست رسما. في حالة الفقد المتكرر اذا مضى على الفقدان السابق اقل من 5 سنوات تستوفى قيمة الكفالة السابقة اضافة الى تقديم كفالة جديدة.\\\",\\n    \\\"cost_formula\\\": {\\n      \\\"damaged\\\": \\\"total_cost = 100\\\",\\n      \\\"first_loss\\\": \\\"total_cost = 125 + guarantee_committee_value (50 <= guarantee <= 500)\\\",\\n      \\\"repeat_loss_below_5y\\\": \\\"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\\\",\\n      \\\"repeat_loss_above_5y\\\": \\\"total_cost = 250 + new_guarantee_committee_value\\\"\\n    }\\n  },\\n  \\\"conditional_documents\\\": {\\n    \\\"damaged_only\\\": [\\n      \\\"جواز السفر التالف (يسلم)\\\",\\n      \\\"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\\\"\\n    ],\\n    \\\"lost_only\\\": [\\n      \\\"موافقة لجنة التحقيق\\\",\\n      \\\"كفالة مالية من 50-500 دينار (تحددها اللجنة)\\\",\\n      \\\"بلاغ الفقدان من المركز الامني\\\",\\n      \\\"الموافقة الامنية\\\"\\n    ],\\n    \\\"lost_abroad_additional\\\": [\\n      \\\"بلاغ الفقدان مترجم اذا لم يكن بالعربية\\\",\\n      \\\"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه من الخارج\\\",\\n      \\\"جواز السفر الاجنبي المبين دخوله الى المملكة\\\"\\n    ],\\n    \\\"shared_conditional\\\": [\\n      \\\"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\\\",\\n      \\\"بطاقات الجسور الصفراء او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش لمن يحملها\\\",\\n      \\\"كتاب موافقة القيادة العامة او كتاب شؤون الافراد للعسكريين وافراد الامن العام والدفاع المدني والدرك\\\",\\n      \\\"حجة الوصاية او الولاية للقاصرين\\\"\\n    ],\\n    \\\"damaged_intentional_note\\\": \\\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\\"id\\\": \\\"N01\\\", \\\"actor\\\": \\\"مقدم الطلب\\\", \\\"action\\\": \\\"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\\\", \\\"requires\\\": [], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N02\\\", \\\"actor\\\": \\\"موظف قبول المعاملات\\\", \\\"action\\\": \\\"قبول الطلب على النظام وسحب الصورة والمرفقات\\\", \\\"requires\\\": [\\\"N01\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N03_LOST\\\", \\\"actor\\\": \\\"لجنة التحقيق\\\", \\\"action\\\": \\\"مخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية (مسار الفاقد)\\\", \\\"requires\\\": [\\\"N02\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N04_LOST\\\", \\\"actor\\\": \\\"الجهات الامنية والمخابرات العامة\\\", \\\"action\\\": \\\"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\\\", \\\"requires\\\": [\\\"N03_LOST\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N03_DMG\\\", \\\"actor\\\": \\\"موظف القبول ولجنة التحقيق عند الاشتباه بالتعمد\\\", \\\"action\\\": \\\"فحص التالف: اذا ثبت التعمد تحول المعاملة الى لجنة التحقيق؛ والا استمرت المعالجة الاعتيادية (مسار التالف)\\\", \\\"requires\\\": [\\\"N02\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N05\\\", \\\"actor\\\": \\\"موظف القبول\\\", \\\"action\\\": \\\"تخزين حركة التدقيق\\\", \\\"requires\\\": [\\\"N04_LOST\\\", \\\"N03_DMG\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N06\\\", \\\"actor\\\": \\\"امين المكتب او مساعده\\\", \\\"action\\\": \\\"اجازة الطلب\\\", \\\"requires\\\": [\\\"N05\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N07\\\", \\\"actor\\\": \\\"امين الصندوق\\\", \\\"action\\\": \\\"استيفاء الرسوم القانونية (100 تالف / 125 فاقد اول مرة / 250 فاقد متكرر)\\\", \\\"requires\\\": [\\\"N06\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N08\\\", \\\"actor\\\": \\\"قسم الطباعة\\\", \\\"action\\\": \\\"طباعة الوثيقة وتغليف الجواز وقراءته اليا\\\", \\\"requires\\\": [\\\"N07\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N09\\\", \\\"actor\\\": \\\"موظف التسليم\\\", \\\"action\\\": \\\"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\\\", \\\"requires\\\": [\\\"N08\\\"], \\\"status\\\": \\\"planned\\\"}\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"loss_count\\\": null,\\n    \\\"previous_loss_date\\\": null,\\n    \\\"previous_guarantee\\\": null,\\n    \\\"committee_guarantee\\\": null,\\n    \\\"intentional_damage\\\": null,\\n    \\\"location\\\": null,\\n    \\\"applicant_age\\\": null\\n  }\\n}\\n\"},{\"name\":\"review.md\",\"content\":\"# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\\n\\n## المصادر\\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات  \\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات  \\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\\n\\n---\\n\\n## 1. الرسوم المنشورة\\n\\n| المسار | رسم الاصدار (د.ا.) | المرجع |\\n|--------|--------------------|---------|\\n| بدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\\n| بدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150] |\\n| بدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151] |\\n\\nالفرق بين الفاقد (اول مرة) والتالف = +25 د.ا.  \\nالفرق بين الفاقد (مرة لاحقة) والتالف = +150 د.ا.\\n\\n---\\n\\n## 2. الكفالة المالية (مسار الفاقد فقط)\\n\\n- النطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\\n- من يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\\n- جهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\\n- الطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل؛ لذا لم تدرج في عمود issue_fee_jod\\n- مدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\\n\\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\\n1. دفع قيمة الكفالة السابقة - يشترط ان يكون الفقدان السابق قبل اقل من 5 سنوات\\n2. تقديم كفالة جديدة تحددها اللجنة\\n[JO-PASSPORT-LOST#p1:L148-L151]\\n\\nالصيغة الشرطية:\\n\\n    اذا كان (loss_count > 1) AND (previous_loss_date < 5 سنوات):\\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\\n    اذا كان (loss_count > 1) AND (previous_loss_date >= 5 سنوات):\\n        total_cost = 250 + committee_guarantee_new\\n    اذا كان (loss_count == 1):\\n        total_cost = 125 + committee_guarantee_new\\n\\n---\\n\\n## 3. التلف المتعمد\\n\\nالوثيقة المنشورة تنص:\\n\\\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\\\"\\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\\n\\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول بالكامل الى مسار تحقيقي\\n- المدة المنشورة (45 دقيقة) لا تنطبق على حالة التعمد بحكم التحويل للجنة\\n\\n---\\n\\n## 4. الوثائق المشروطة\\n\\n### مشتركة بين المسارين (تنطبق حسب الحالة)\\n| الوثيقة | شرط التطبيق |\\n|---------|-------------|\\n| دفتر خدمة العلم / شهادة الانهاء | الذكور من المواليد المطلوبة للخدمة |\\n| بطاقات الجسور / البطاقة الفلسطينية الاسرائيلية | من يحملها فعلا |\\n| كتاب موافقة القيادة العامة او شؤون الافراد | العسكريون وافراد الامن العام والدفاع المدني والدرك |\\n| حجة الوصاية او الولاية | القاصرون |\\n| بطاقة شخصية | من اتم السادسة عشرة |\\n\\n### خاصة بالتالف\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| جواز السفر التالف | يسلم عند الطلب |\\n| كفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122] |\\n\\n### خاصة بالفاقد\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| موافقة لجنة التحقيق | مطلوبة دائما |\\n| كفالة مالية 50-500 د.ا. | تحددها اللجنة |\\n| بلاغ فقدان من المركز الامني | داخل المملكة |\\n| الموافقة الامنية | |\\n\\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\\n- جواز السفر الاجنبي المبين دخوله الى المملكة\\n\\n---\\n\\n## 5. مكان تقديم الخدمة\\n\\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\\n- خارج المملكة: السفارات الاردنية والقنصليات\\n\\n---\\n\\n## 6. زمن انجاز الخدمة\\n\\n- المنشور: 45 دقيقة لكلا المسارين في المسار الاعتيادي\\n  [JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\\n- تنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات العامة\\n  ورد لجنة التحقيق؛ هذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\\n\\n---\\n\\n## 7. المدخلات غير المعروفة (unknown_inputs)\\n\\nالنموذج لا يستطيع احتساب التكلفة الكاملة بدون:\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| loss_count | يحدد الرسم (125 او 250 د.ا.) |\\n| previous_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى |\\n| previous_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط |\\n| committee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة (50-500 د.ا.) |\\n| intentional_damage | يحدد مسار التلف (اعتيادي ام تحقيقي) |\\n| location | يحدد الوثائق الاضافية للفقد خارج المملكة |\\n| applicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة |\\n\\n---\\n\\n## 8. ما لا تغطيه الوثائق المتاحة\\n\\n- رسوم الصور الشخصية (غير مذكورة)\\n- رسوم الترجمة المعتمدة (خارج المملكة)\\n- تفاصيل الية ايداع/استرداد الكفالة لدى وزارة العدل\\n- رسوم الخدمة المستعجلة ان وجدت\\n- مدة انتظار الموافقة الامنية في مسار الفاقد\\n- الاجراءات القانونية التفصيلية للتلف المتعمد\\n\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_oyI3LpgnDfpBkhzacu3Lm3",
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
        "inputTokens": 5642,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31207,
    "cacheReadInputTokens": 31207,
    "cacheWriteInputTokenCount": 5642,
    "cacheWriteInputTokens": 5642,
    "inputTokens": 1,
    "outputTokens": 5147,
    "serverToolUsage": {},
    "totalTokens": 41997
  },
  "metrics": {
    "latencyMs": 38083
  }
}
```

### Model text, verbatim

أتحقق من المشكلة وأعيد المحاولة مع تنسيق نظيف:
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
        "text": "أتحقق من المشكلة وأعيد المحاولة مع تنسيق نظيف:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "passport-cost-model-v1",
            "expected_revision": 0,
            "texts": "[{\"name\":\"calculations.csv\",\"content\":\"route,issue_fee_jod,increment_vs_damaged_jod\\ndamaged,100,0\\nfirst_loss,125,25\\nrepeat_loss,250,150\\n\"},{\"name\":\"result.json\",\"content\":\"{\\n  \\\"damaged\\\": {\\n    \\\"issue_fee_jod\\\": 100,\\n    \\\"published_minutes\\\": 45,\\n    \\\"intentional_damage_investigation\\\": true\\n  },\\n  \\\"lost\\\": {\\n    \\\"first_issue_fee_jod\\\": 125,\\n    \\\"repeat_issue_fee_jod\\\": 250,\\n    \\\"guarantee_min_jod\\\": 50,\\n    \\\"guarantee_max_jod\\\": 500,\\n    \\\"previous_guarantee_collection_below_years\\\": 5,\\n    \\\"published_minutes\\\": 45\\n  },\\n  \\\"guarantee_model\\\": {\\n    \\\"description\\\": \\\"الكفالة المالية مستقلة عن رسم الإصدار. رسم الإصدار ثابت (125 او 250 دينار) يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق في النطاق 50-500 دينار وهي تامين مستقل يودع لدى وزارة العدل وليست رسما. في حالة الفقد المتكرر اذا مضى على الفقدان السابق اقل من 5 سنوات تستوفى قيمة الكفالة السابقة اضافة الى تقديم كفالة جديدة.\\\",\\n    \\\"cost_formula\\\": {\\n      \\\"damaged\\\": \\\"total_cost = 100\\\",\\n      \\\"first_loss\\\": \\\"total_cost = 125 + guarantee_committee_value (50 <= guarantee <= 500)\\\",\\n      \\\"repeat_loss_below_5y\\\": \\\"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\\\",\\n      \\\"repeat_loss_above_5y\\\": \\\"total_cost = 250 + new_guarantee_committee_value\\\"\\n    }\\n  },\\n  \\\"conditional_documents\\\": {\\n    \\\"damaged_only\\\": [\\n      \\\"جواز السفر التالف (يسلم)\\\",\\n      \\\"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\\\"\\n    ],\\n    \\\"lost_only\\\": [\\n      \\\"موافقة لجنة التحقيق\\\",\\n      \\\"كفالة مالية من 50-500 دينار (تحددها اللجنة)\\\",\\n      \\\"بلاغ الفقدان من المركز الامني\\\",\\n      \\\"الموافقة الامنية\\\"\\n    ],\\n    \\\"lost_abroad_additional\\\": [\\n      \\\"بلاغ الفقدان مترجم اذا لم يكن بالعربية\\\",\\n      \\\"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه من الخارج\\\",\\n      \\\"جواز السفر الاجنبي المبين دخوله الى المملكة\\\"\\n    ],\\n    \\\"shared_conditional\\\": [\\n      \\\"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\\\",\\n      \\\"بطاقات الجسور الصفراء او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش لمن يحملها\\\",\\n      \\\"كتاب موافقة القيادة العامة او كتاب شؤون الافراد للعسكريين وافراد الامن العام والدفاع المدني والدرك\\\",\\n      \\\"حجة الوصاية او الولاية للقاصرين\\\"\\n    ],\\n    \\\"damaged_intentional_note\\\": \\\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\\"id\\\": \\\"N01\\\", \\\"actor\\\": \\\"مقدم الطلب\\\", \\\"action\\\": \\\"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\\\", \\\"requires\\\": [], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N02\\\", \\\"actor\\\": \\\"موظف قبول المعاملات\\\", \\\"action\\\": \\\"قبول الطلب على النظام وسحب الصورة والمرفقات\\\", \\\"requires\\\": [\\\"N01\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N03_LOST\\\", \\\"actor\\\": \\\"لجنة التحقيق\\\", \\\"action\\\": \\\"مخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية (مسار الفاقد)\\\", \\\"requires\\\": [\\\"N02\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N04_LOST\\\", \\\"actor\\\": \\\"الجهات الامنية والمخابرات العامة\\\", \\\"action\\\": \\\"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\\\", \\\"requires\\\": [\\\"N03_LOST\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N03_DMG\\\", \\\"actor\\\": \\\"موظف القبول ولجنة التحقيق عند الاشتباه بالتعمد\\\", \\\"action\\\": \\\"فحص التالف: اذا ثبت التعمد تحول المعاملة الى لجنة التحقيق؛ والا استمرت المعالجة الاعتيادية (مسار التالف)\\\", \\\"requires\\\": [\\\"N02\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N05\\\", \\\"actor\\\": \\\"موظف القبول\\\", \\\"action\\\": \\\"تخزين حركة التدقيق\\\", \\\"requires\\\": [\\\"N04_LOST\\\", \\\"N03_DMG\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N06\\\", \\\"actor\\\": \\\"امين المكتب او مساعده\\\", \\\"action\\\": \\\"اجازة الطلب\\\", \\\"requires\\\": [\\\"N05\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N07\\\", \\\"actor\\\": \\\"امين الصندوق\\\", \\\"action\\\": \\\"استيفاء الرسوم القانونية (100 تالف / 125 فاقد اول مرة / 250 فاقد متكرر)\\\", \\\"requires\\\": [\\\"N06\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N08\\\", \\\"actor\\\": \\\"قسم الطباعة\\\", \\\"action\\\": \\\"طباعة الوثيقة وتغليف الجواز وقراءته اليا\\\", \\\"requires\\\": [\\\"N07\\\"], \\\"status\\\": \\\"planned\\\"},\\n    {\\\"id\\\": \\\"N09\\\", \\\"actor\\\": \\\"موظف التسليم\\\", \\\"action\\\": \\\"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\\\", \\\"requires\\\": [\\\"N08\\\"], \\\"status\\\": \\\"planned\\\"}\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"loss_count\\\": null,\\n    \\\"previous_loss_date\\\": null,\\n    \\\"previous_guarantee\\\": null,\\n    \\\"committee_guarantee\\\": null,\\n    \\\"intentional_damage\\\": null,\\n    \\\"location\\\": null,\\n    \\\"applicant_age\\\": null\\n  }\\n}\\n\"},{\"name\":\"review.md\",\"content\":\"# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\\n\\n## المصادر\\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات  \\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات  \\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\\n\\n---\\n\\n## 1. الرسوم المنشورة\\n\\n| المسار | رسم الاصدار (د.ا.) | المرجع |\\n|--------|--------------------|---------|\\n| بدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\\n| بدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150] |\\n| بدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151] |\\n\\nالفرق بين الفاقد (اول مرة) والتالف = +25 د.ا.  \\nالفرق بين الفاقد (مرة لاحقة) والتالف = +150 د.ا.\\n\\n---\\n\\n## 2. الكفالة المالية (مسار الفاقد فقط)\\n\\n- النطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\\n- من يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\\n- جهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\\n- الطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل؛ لذا لم تدرج في عمود issue_fee_jod\\n- مدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\\n\\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\\n1. دفع قيمة الكفالة السابقة - يشترط ان يكون الفقدان السابق قبل اقل من 5 سنوات\\n2. تقديم كفالة جديدة تحددها اللجنة\\n[JO-PASSPORT-LOST#p1:L148-L151]\\n\\nالصيغة الشرطية:\\n\\n    اذا كان (loss_count > 1) AND (previous_loss_date < 5 سنوات):\\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\\n    اذا كان (loss_count > 1) AND (previous_loss_date >= 5 سنوات):\\n        total_cost = 250 + committee_guarantee_new\\n    اذا كان (loss_count == 1):\\n        total_cost = 125 + committee_guarantee_new\\n\\n---\\n\\n## 3. التلف المتعمد\\n\\nالوثيقة المنشورة تنص:\\n\\\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\\\"\\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\\n\\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول بالكامل الى مسار تحقيقي\\n- المدة المنشورة (45 دقيقة) لا تنطبق على حالة التعمد بحكم التحويل للجنة\\n\\n---\\n\\n## 4. الوثائق المشروطة\\n\\n### مشتركة بين المسارين (تنطبق حسب الحالة)\\n| الوثيقة | شرط التطبيق |\\n|---------|-------------|\\n| دفتر خدمة العلم / شهادة الانهاء | الذكور من المواليد المطلوبة للخدمة |\\n| بطاقات الجسور / البطاقة الفلسطينية الاسرائيلية | من يحملها فعلا |\\n| كتاب موافقة القيادة العامة او شؤون الافراد | العسكريون وافراد الامن العام والدفاع المدني والدرك |\\n| حجة الوصاية او الولاية | القاصرون |\\n| بطاقة شخصية | من اتم السادسة عشرة |\\n\\n### خاصة بالتالف\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| جواز السفر التالف | يسلم عند الطلب |\\n| كفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122] |\\n\\n### خاصة بالفاقد\\n| الوثيقة | ملاحظة |\\n|---------|--------|\\n| موافقة لجنة التحقيق | مطلوبة دائما |\\n| كفالة مالية 50-500 د.ا. | تحددها اللجنة |\\n| بلاغ فقدان من المركز الامني | داخل المملكة |\\n| الموافقة الامنية | |\\n\\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\\n- جواز السفر الاجنبي المبين دخوله الى المملكة\\n\\n---\\n\\n## 5. مكان تقديم الخدمة\\n\\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\\n- خارج المملكة: السفارات الاردنية والقنصليات\\n\\n---\\n\\n## 6. زمن انجاز الخدمة\\n\\n- المنشور: 45 دقيقة لكلا المسارين في المسار الاعتيادي\\n  [JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\\n- تنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات العامة\\n  ورد لجنة التحقيق؛ هذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\\n\\n---\\n\\n## 7. المدخلات غير المعروفة (unknown_inputs)\\n\\nالنموذج لا يستطيع احتساب التكلفة الكاملة بدون:\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| loss_count | يحدد الرسم (125 او 250 د.ا.) |\\n| previous_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى |\\n| previous_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط |\\n| committee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة (50-500 د.ا.) |\\n| intentional_damage | يحدد مسار التلف (اعتيادي ام تحقيقي) |\\n| location | يحدد الوثائق الاضافية للفقد خارج المملكة |\\n| applicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة |\\n\\n---\\n\\n## 8. ما لا تغطيه الوثائق المتاحة\\n\\n- رسوم الصور الشخصية (غير مذكورة)\\n- رسوم الترجمة المعتمدة (خارج المملكة)\\n- تفاصيل الية ايداع/استرداد الكفالة لدى وزارة العدل\\n- رسوم الخدمة المستعجلة ان وجدت\\n- مدة انتظار الموافقة الامنية في مسار الفاقد\\n- الاجراءات القانونية التفصيلية للتلف المتعمد\\n\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_oyI3LpgnDfpBkhzacu3Lm3",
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
          "toolUseId": "tooluse_oyI3LpgnDfpBkhzacu3Lm3",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42091,
    "output_tokens": 211,
    "total_tokens": 42302,
    "provider_total_tokens": 42302,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36849,
    "cache_write_input_tokens": 5241
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.625507324000864
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أجرّب حفظ ملف واحد أولاً لتشخيص المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "passport-csv-only",
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_YiNVV53zSl1OhdyU43DKXA",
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
        "inputTokens": 5241,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36849,
    "cacheReadInputTokens": 36849,
    "cacheWriteInputTokenCount": 5241,
    "cacheWriteInputTokens": 5241,
    "inputTokens": 1,
    "outputTokens": 211,
    "serverToolUsage": {},
    "totalTokens": 42302
  },
  "metrics": {
    "latencyMs": 2794
  }
}
```

### Model text, verbatim

أجرّب حفظ ملف واحد أولاً لتشخيص المشكلة:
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
        "text": "أجرّب حفظ ملف واحد أولاً لتشخيص المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "passport-csv-only",
            "texts": [
              {
                "name": "calculations.csv",
                "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_YiNVV53zSl1OhdyU43DKXA",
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
          "toolUseId": "tooluse_YiNVV53zSl1OhdyU43DKXA",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/calculations.csv",
                    "sha256": "b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53",
                    "bytes": 97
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42408,
    "output_tokens": 2262,
    "total_tokens": 44670,
    "provider_total_tokens": 44670,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42090,
    "cache_write_input_tokens": 317
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 20.10676444800083
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف الأول نجح. أحفظ الآن result.json:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "passport-json-only",
              "texts": [
                {
                  "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة المالية مستقلة عن رسم الاصدار. رسم الاصدار ثابت يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق في النطاق 50-500 دينار وهي تامين مستقل يودع لدى وزارة العدل. في حالة الفقد المتكرر اذا مضى على الفقدان السابق اقل من 5 سنوات تستوفى قيمة الكفالة السابقة اضافة الى تقديم كفالة جديدة.\",\n    \"cost_formula\": {\n      \"damaged\": \"total_cost = 100\",\n      \"first_loss\": \"total_cost = 125 + guarantee_committee_value (50 <= g <= 500)\",\n      \"repeat_loss_below_5y\": \"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\",\n      \"repeat_loss_above_5y\": \"total_cost = 250 + new_guarantee_committee_value\"\n    }\n  },\n  \"conditional_documents\": {\n    \"damaged_only\": [\n      \"جواز السفر التالف يسلم\",\n      \"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\"\n    ],\n    \"lost_only\": [\n      \"موافقة لجنة التحقيق\",\n      \"كفالة مالية من 50-500 دينار تحددها اللجنة\",\n      \"بلاغ الفقدان من المركز الامني\",\n      \"الموافقة الامنية\"\n    ],\n    \"lost_abroad_additional\": [\n      \"بلاغ الفقدان مترجم اذا لم يكن بالعربية\",\n      \"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه من الخارج\",\n      \"جواز السفر الاجنبي المبين دخوله الى المملكة\"\n    ],\n    \"shared_conditional\": [\n      \"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\",\n      \"بطاقات الجسور الصفراء او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش\",\n      \"كتاب موافقة القيادة العامة او شؤون الافراد للعسكريين وافراد الامن العام والدفاع المدني والدرك\",\n      \"حجة الوصاية او الولاية للقاصرين\"\n    ],\n    \"damaged_intentional_note\": \"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n  },\n  \"nodes\": [\n    {\"id\": \"N01\", \"actor\": \"مقدم الطلب\", \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\", \"requires\": [], \"status\": \"planned\"},\n    {\"id\": \"N02\", \"actor\": \"موظف قبول المعاملات\", \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\", \"requires\": [\"N01\"], \"status\": \"planned\"},\n    {\"id\": \"N03_LOST\", \"actor\": \"لجنة التحقيق\", \"action\": \"مخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية (مسار الفاقد)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N04_LOST\", \"actor\": \"الجهات الامنية والمخابرات العامة\", \"action\": \"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\", \"requires\": [\"N03_LOST\"], \"status\": \"planned\"},\n    {\"id\": \"N03_DMG\", \"actor\": \"موظف القبول ولجنة التحقيق عند الاشتباه\", \"action\": \"فحص التالف: اذا ثبت التعمد تحول للجنة التحقيق والا استمرت المعالجة الاعتيادية (مسار التالف)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N05\", \"actor\": \"موظف القبول\", \"action\": \"تخزين حركة التدقيق\", \"requires\": [\"N04_LOST\", \"N03_DMG\"], \"status\": \"planned\"},\n    {\"id\": \"N06\", \"actor\": \"امين المكتب او مساعده\", \"action\": \"اجازة الطلب\", \"requires\": [\"N05\"], \"status\": \"planned\"},\n    {\"id\": \"N07\", \"actor\": \"امين الصندوق\", \"action\": \"استيفاء الرسوم القانونية 100 تالف او 125 فاقد اول مرة او 250 فاقد متكرر\", \"requires\": [\"N06\"], \"status\": \"planned\"},\n    {\"id\": \"N08\", \"actor\": \"قسم الطباعة\", \"action\": \"طباعة الوثيقة وتغليف الجواز وقراءته اليا\", \"requires\": [\"N07\"], \"status\": \"planned\"},\n    {\"id\": \"N09\", \"actor\": \"موظف التسليم\", \"action\": \"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\", \"requires\": [\"N08\"], \"status\": \"planned\"}\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n",
                  "name": "result.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_dA7WTroWTjfuEhfPUTqKHZ",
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
        "inputTokens": 317,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42090,
    "cacheReadInputTokens": 42090,
    "cacheWriteInputTokenCount": 317,
    "cacheWriteInputTokens": 317,
    "inputTokens": 1,
    "outputTokens": 2262,
    "serverToolUsage": {},
    "totalTokens": 44670
  },
  "metrics": {
    "latencyMs": 19202
  }
}
```

### Model text, verbatim

الملف الأول نجح. أحفظ الآن result.json:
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
        "text": "الملف الأول نجح. أحفظ الآن result.json:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "passport-json-only",
            "texts": [
              {
                "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة المالية مستقلة عن رسم الاصدار. رسم الاصدار ثابت يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق في النطاق 50-500 دينار وهي تامين مستقل يودع لدى وزارة العدل. في حالة الفقد المتكرر اذا مضى على الفقدان السابق اقل من 5 سنوات تستوفى قيمة الكفالة السابقة اضافة الى تقديم كفالة جديدة.\",\n    \"cost_formula\": {\n      \"damaged\": \"total_cost = 100\",\n      \"first_loss\": \"total_cost = 125 + guarantee_committee_value (50 <= g <= 500)\",\n      \"repeat_loss_below_5y\": \"total_cost = 250 + previous_guarantee_collected + new_guarantee_committee_value\",\n      \"repeat_loss_above_5y\": \"total_cost = 250 + new_guarantee_committee_value\"\n    }\n  },\n  \"conditional_documents\": {\n    \"damaged_only\": [\n      \"جواز السفر التالف يسلم\",\n      \"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\"\n    ],\n    \"lost_only\": [\n      \"موافقة لجنة التحقيق\",\n      \"كفالة مالية من 50-500 دينار تحددها اللجنة\",\n      \"بلاغ الفقدان من المركز الامني\",\n      \"الموافقة الامنية\"\n    ],\n    \"lost_abroad_additional\": [\n      \"بلاغ الفقدان مترجم اذا لم يكن بالعربية\",\n      \"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه من الخارج\",\n      \"جواز السفر الاجنبي المبين دخوله الى المملكة\"\n    ],\n    \"shared_conditional\": [\n      \"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\",\n      \"بطاقات الجسور الصفراء او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش\",\n      \"كتاب موافقة القيادة العامة او شؤون الافراد للعسكريين وافراد الامن العام والدفاع المدني والدرك\",\n      \"حجة الوصاية او الولاية للقاصرين\"\n    ],\n    \"damaged_intentional_note\": \"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n  },\n  \"nodes\": [\n    {\"id\": \"N01\", \"actor\": \"مقدم الطلب\", \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\", \"requires\": [], \"status\": \"planned\"},\n    {\"id\": \"N02\", \"actor\": \"موظف قبول المعاملات\", \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\", \"requires\": [\"N01\"], \"status\": \"planned\"},\n    {\"id\": \"N03_LOST\", \"actor\": \"لجنة التحقيق\", \"action\": \"مخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية (مسار الفاقد)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N04_LOST\", \"actor\": \"الجهات الامنية والمخابرات العامة\", \"action\": \"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\", \"requires\": [\"N03_LOST\"], \"status\": \"planned\"},\n    {\"id\": \"N03_DMG\", \"actor\": \"موظف القبول ولجنة التحقيق عند الاشتباه\", \"action\": \"فحص التالف: اذا ثبت التعمد تحول للجنة التحقيق والا استمرت المعالجة الاعتيادية (مسار التالف)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N05\", \"actor\": \"موظف القبول\", \"action\": \"تخزين حركة التدقيق\", \"requires\": [\"N04_LOST\", \"N03_DMG\"], \"status\": \"planned\"},\n    {\"id\": \"N06\", \"actor\": \"امين المكتب او مساعده\", \"action\": \"اجازة الطلب\", \"requires\": [\"N05\"], \"status\": \"planned\"},\n    {\"id\": \"N07\", \"actor\": \"امين الصندوق\", \"action\": \"استيفاء الرسوم القانونية 100 تالف او 125 فاقد اول مرة او 250 فاقد متكرر\", \"requires\": [\"N06\"], \"status\": \"planned\"},\n    {\"id\": \"N08\", \"actor\": \"قسم الطباعة\", \"action\": \"طباعة الوثيقة وتغليف الجواز وقراءته اليا\", \"requires\": [\"N07\"], \"status\": \"planned\"},\n    {\"id\": \"N09\", \"actor\": \"موظف التسليم\", \"action\": \"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\", \"requires\": [\"N08\"], \"status\": \"planned\"}\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n",
                "name": "result.json"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_dA7WTroWTjfuEhfPUTqKHZ",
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
          "toolUseId": "tooluse_dA7WTroWTjfuEhfPUTqKHZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "cce5ef51683d22d314e487e52819f0137e80b09ddb1c6d18b0aea880d3003da6",
                    "bytes": 5318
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
    "input_tokens": 49592,
    "output_tokens": 2763,
    "total_tokens": 52355,
    "provider_total_tokens": 52355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42407,
    "cache_write_input_tokens": 7184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.5827386760011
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
              "copies": [],
              "expected_revision": 2,
              "request_id": "passport-review-md",
              "texts": [
                {
                  "content": "# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\n\n## المصادر\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\n\n---\n\n## 1. الرسوم المنشورة\n\nالمسار | رسم الاصدار (د.ا.) | المرجع\n--- | --- | ---\nبدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139]\nبدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150]\nبدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151]\n\nالفرق بين الفاقد اول مرة والتالف = +25 د.ا.\nالفرق بين الفاقد مرة لاحقة والتالف = +150 د.ا.\n\n---\n\n## 2. الكفالة المالية (مسار الفاقد فقط)\n\nالنطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\nمن يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\nجهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\nالطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل لذا لم تدرج في issue_fee_jod\nمدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\n\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\n1. دفع قيمة الكفالة السابقة - يشترط الفقدان السابق قبل اقل من 5 سنوات\n2. تقديم كفالة جديدة تحددها اللجنة\n\n[JO-PASSPORT-LOST#p1:L148-L151]\n\nالصيغة الشرطية:\n\n    اذا كان loss_count > 1 AND previous_loss_date < 5 سنوات:\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\n    اذا كان loss_count > 1 AND previous_loss_date >= 5 سنوات:\n        total_cost = 250 + committee_guarantee_new\n    اذا كان loss_count == 1:\n        total_cost = 125 + committee_guarantee_new\n\n---\n\n## 3. التلف المتعمد\n\nالوثيقة المنشورة تنص:\n\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\n\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول بالكامل الى مسار تحقيقي\n- المدة المنشورة 45 دقيقة لا تنطبق على حالة التعمد\n\n---\n\n## 4. الوثائق المشروطة\n\n### مشتركة بين المسارين\n\nالوثيقة | شرط التطبيق\n--- | ---\nدفتر خدمة العلم او شهادة الانهاء | الذكور من المواليد المطلوبة للخدمة\nبطاقات الجسور او البطاقة الفلسطينية الاسرائيلية | من يحملها فعلا\nكتاب موافقة القيادة العامة او شؤون الافراد | العسكريون وافراد الامن والدفاع المدني والدرك\nحجة الوصاية او الولاية | القاصرون\nبطاقة شخصية | من اتم السادسة عشرة\n\n### خاصة بالتالف\n\nالوثيقة | ملاحظة\n--- | ---\nجواز السفر التالف | يسلم عند الطلب\nكفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122]\n\n### خاصة بالفاقد\n\nالوثيقة | ملاحظة\n--- | ---\nموافقة لجنة التحقيق | مطلوبة دائما\nكفالة مالية 50-500 د.ا. | تحددها اللجنة\nبلاغ فقدان من المركز الامني | داخل المملكة\nالموافقة الامنية | من المخابرات العامة\n\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\n\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\n- جواز السفر الاجنبي المبين دخوله الى المملكة\n\n---\n\n## 5. مكان تقديم الخدمة\n\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\n- خارج المملكة: السفارات الاردنية والقنصليات\n\n---\n\n## 6. زمن انجاز الخدمة\n\nالمنشور: 45 دقيقة للمسار الاعتيادي في كلا الحالتين\n[JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\n\nتنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات\nورد لجنة التحقيق وهذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\n\n---\n\n## 7. المدخلات غير المعروفة (unknown_inputs)\n\nالحقل | السبب\n--- | ---\nloss_count | يحدد الرسم 125 او 250 د.ا.\nprevious_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى\nprevious_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط\ncommittee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة 50-500 د.ا.\nintentional_damage | يحدد مسار التلف اعتيادي ام تحقيقي\nlocation | يحدد الوثائق الاضافية للفقد خارج المملكة\napplicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة\n\n---\n\n## 8. ما لا تغطيه الوثائق المتاحة\n\n- رسوم الصور الشخصية غير مذكورة\n- رسوم الترجمة المعتمدة خارج المملكة\n- تفاصيل الية ايداع واسترداد الكفالة لدى وزارة العدل\n- رسوم الخدمة المستعجلة ان وجدت\n- مدة انتظار الموافقة الامنية في مسار الفاقد\n- الاجراءات القانونية التفصيلية للتلف المتعمد\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_y09bhbpEP3re4EdYNIyv2T",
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
        "inputTokens": 7184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42407,
    "cacheReadInputTokens": 42407,
    "cacheWriteInputTokenCount": 7184,
    "cacheWriteInputTokens": 7184,
    "inputTokens": 1,
    "outputTokens": 2763,
    "serverToolUsage": {},
    "totalTokens": 52355
  },
  "metrics": {
    "latencyMs": 30694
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
            "copies": [],
            "expected_revision": 2,
            "request_id": "passport-review-md",
            "texts": [
              {
                "content": "# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\n\n## المصادر\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\n\n---\n\n## 1. الرسوم المنشورة\n\nالمسار | رسم الاصدار (د.ا.) | المرجع\n--- | --- | ---\nبدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139]\nبدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150]\nبدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151]\n\nالفرق بين الفاقد اول مرة والتالف = +25 د.ا.\nالفرق بين الفاقد مرة لاحقة والتالف = +150 د.ا.\n\n---\n\n## 2. الكفالة المالية (مسار الفاقد فقط)\n\nالنطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\nمن يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\nجهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\nالطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل لذا لم تدرج في issue_fee_jod\nمدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\n\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\n1. دفع قيمة الكفالة السابقة - يشترط الفقدان السابق قبل اقل من 5 سنوات\n2. تقديم كفالة جديدة تحددها اللجنة\n\n[JO-PASSPORT-LOST#p1:L148-L151]\n\nالصيغة الشرطية:\n\n    اذا كان loss_count > 1 AND previous_loss_date < 5 سنوات:\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\n    اذا كان loss_count > 1 AND previous_loss_date >= 5 سنوات:\n        total_cost = 250 + committee_guarantee_new\n    اذا كان loss_count == 1:\n        total_cost = 125 + committee_guarantee_new\n\n---\n\n## 3. التلف المتعمد\n\nالوثيقة المنشورة تنص:\n\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\n\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول بالكامل الى مسار تحقيقي\n- المدة المنشورة 45 دقيقة لا تنطبق على حالة التعمد\n\n---\n\n## 4. الوثائق المشروطة\n\n### مشتركة بين المسارين\n\nالوثيقة | شرط التطبيق\n--- | ---\nدفتر خدمة العلم او شهادة الانهاء | الذكور من المواليد المطلوبة للخدمة\nبطاقات الجسور او البطاقة الفلسطينية الاسرائيلية | من يحملها فعلا\nكتاب موافقة القيادة العامة او شؤون الافراد | العسكريون وافراد الامن والدفاع المدني والدرك\nحجة الوصاية او الولاية | القاصرون\nبطاقة شخصية | من اتم السادسة عشرة\n\n### خاصة بالتالف\n\nالوثيقة | ملاحظة\n--- | ---\nجواز السفر التالف | يسلم عند الطلب\nكفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122]\n\n### خاصة بالفاقد\n\nالوثيقة | ملاحظة\n--- | ---\nموافقة لجنة التحقيق | مطلوبة دائما\nكفالة مالية 50-500 د.ا. | تحددها اللجنة\nبلاغ فقدان من المركز الامني | داخل المملكة\nالموافقة الامنية | من المخابرات العامة\n\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\n\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\n- جواز السفر الاجنبي المبين دخوله الى المملكة\n\n---\n\n## 5. مكان تقديم الخدمة\n\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\n- خارج المملكة: السفارات الاردنية والقنصليات\n\n---\n\n## 6. زمن انجاز الخدمة\n\nالمنشور: 45 دقيقة للمسار الاعتيادي في كلا الحالتين\n[JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\n\nتنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات\nورد لجنة التحقيق وهذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\n\n---\n\n## 7. المدخلات غير المعروفة (unknown_inputs)\n\nالحقل | السبب\n--- | ---\nloss_count | يحدد الرسم 125 او 250 د.ا.\nprevious_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى\nprevious_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط\ncommittee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة 50-500 د.ا.\nintentional_damage | يحدد مسار التلف اعتيادي ام تحقيقي\nlocation | يحدد الوثائق الاضافية للفقد خارج المملكة\napplicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة\n\n---\n\n## 8. ما لا تغطيه الوثائق المتاحة\n\n- رسوم الصور الشخصية غير مذكورة\n- رسوم الترجمة المعتمدة خارج المملكة\n- تفاصيل الية ايداع واسترداد الكفالة لدى وزارة العدل\n- رسوم الخدمة المستعجلة ان وجدت\n- مدة انتظار الموافقة الامنية في مسار الفاقد\n- الاجراءات القانونية التفصيلية للتلف المتعمد\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_y09bhbpEP3re4EdYNIyv2T",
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
          "toolUseId": "tooluse_y09bhbpEP3re4EdYNIyv2T",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "589b440d6989fff411c69d74d7691ccab7e983b638e6ccd908522c0d37a61046",
                    "bytes": 6494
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60219,
    "output_tokens": 9364,
    "total_tokens": 69583,
    "provider_total_tokens": 69583,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49591,
    "cache_write_input_tokens": 10627
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 73.89411295299942
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفات الثلاثة محفوظة بشكل منفصل. الآن أحفظها جميعاً معاً في حزمة مكتملة واحدة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "request_id": "passport-full-bundle-v1",
              "texts": [
                {
                  "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n",
                  "name": "calculations.csv"
                },
                {
                  "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة مستقلة عن رسم الاصدار. رسم الاصدار ثابت يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق 50-500 د. وتودع لدى وزارة العدل. في الفقد المتكرر اذا مضى اقل من 5 سنوات تستوفى الكفالة السابقة اضافة الى كفالة جديدة.\",\n    \"cost_formula\": {\n      \"damaged\": \"total_cost = 100\",\n      \"first_loss\": \"total_cost = 125 + committee_guarantee (50 <= g <= 500)\",\n      \"repeat_loss_below_5y\": \"total_cost = 250 + previous_guarantee_collected + committee_guarantee_new\",\n      \"repeat_loss_above_5y\": \"total_cost = 250 + committee_guarantee_new\"\n    }\n  },\n  \"conditional_documents\": {\n    \"damaged_only\": [\n      \"جواز السفر التالف يسلم\",\n      \"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\"\n    ],\n    \"lost_only\": [\n      \"موافقة لجنة التحقيق\",\n      \"كفالة مالية 50-500 د.ا. تحددها اللجنة\",\n      \"بلاغ فقدان من المركز الامني\",\n      \"الموافقة الامنية\"\n    ],\n    \"lost_abroad_additional\": [\n      \"بلاغ الفقدان مترجم ان لم يكن بالعربية\",\n      \"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\",\n      \"جواز السفر الاجنبي المبين دخوله الى المملكة\"\n    ],\n    \"shared_conditional\": [\n      \"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\",\n      \"بطاقات الجسور او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش\",\n      \"كتاب موافقة القيادة العامة او شؤون الافراد للعسكريين وافراد الامن والدفاع المدني والدرك\",\n      \"حجة الوصاية او الولاية للقاصرين\"\n    ],\n    \"damaged_intentional_note\": \"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n  },\n  \"nodes\": [\n    {\"id\": \"N01\", \"actor\": \"مقدم الطلب\", \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\", \"requires\": [], \"status\": \"planned\"},\n    {\"id\": \"N02\", \"actor\": \"موظف قبول المعاملات\", \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\", \"requires\": [\"N01\"], \"status\": \"planned\"},\n    {\"id\": \"N03_LOST\", \"actor\": \"لجنة التحقيق\", \"action\": \"مخاطبة الجهات الامنية وتحديد قيمة الكفالة (50-500 د.) (مسار الفاقد)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N04_LOST\", \"actor\": \"الجهات الامنية والمخابرات العامة\", \"action\": \"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\", \"requires\": [\"N03_LOST\"], \"status\": \"planned\"},\n    {\"id\": \"N03_DMG\", \"actor\": \"موظف القبول ولجنة التحقيق عند الاشتباه\", \"action\": \"فحص التالف: اذا ثبت التعمد تحول للجنة والا استمرت المعالجة الاعتيادية (مسار التالف)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N05\", \"actor\": \"موظف القبول\", \"action\": \"تخزين حركة التدقيق\", \"requires\": [\"N04_LOST\", \"N03_DMG\"], \"status\": \"planned\"},\n    {\"id\": \"N06\", \"actor\": \"امين المكتب او مساعده\", \"action\": \"اجازة الطلب\", \"requires\": [\"N05\"], \"status\": \"planned\"},\n    {\"id\": \"N07\", \"actor\": \"امين الصندوق\", \"action\": \"استيفاء الرسوم القانونية 100 تالف / 125 فاقد اول مرة / 250 فاقد متكرر\", \"requires\": [\"N06\"], \"status\": \"planned\"},\n    {\"id\": \"N08\", \"actor\": \"قسم الطباعة\", \"action\": \"طباعة الوثيقة وتغليف الجواز وقراءته اليا\", \"requires\": [\"N07\"], \"status\": \"planned\"},\n    {\"id\": \"N09\", \"actor\": \"موظف التسليم\", \"action\": \"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\", \"requires\": [\"N08\"], \"status\": \"planned\"}\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n",
                  "name": "result.json"
                },
                {
                  "content": "# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\n\n## المصادر\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\n\n---\n\n## 1. الرسوم المنشورة\n\nالمسار | رسم الاصدار (د.ا.) | المرجع\n--- | --- | ---\nبدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139]\nبدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150]\nبدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151]\n\nالفرق بين الفاقد اول مرة والتالف = +25 د.ا.\nالفرق بين الفاقد مرة لاحقة والتالف = +150 د.ا.\n\n---\n\n## 2. الكفالة المالية (مسار الفاقد فقط)\n\nالنطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\nمن يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\nجهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\nالطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل لذا لم تدرج في issue_fee_jod\nمدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\n\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\n1. دفع قيمة الكفالة السابقة - يشترط الفقدان السابق قبل اقل من 5 سنوات\n2. تقديم كفالة جديدة تحددها اللجنة\n\n[JO-PASSPORT-LOST#p1:L148-L151]\n\nالصيغة الشرطية:\n\n    اذا كان loss_count > 1 AND previous_loss_date < 5 سنوات:\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\n    اذا كان loss_count > 1 AND previous_loss_date >= 5 سنوات:\n        total_cost = 250 + committee_guarantee_new\n    اذا كان loss_count == 1:\n        total_cost = 125 + committee_guarantee_new\n\n---\n\n## 3. التلف المتعمد\n\nالوثيقة المنشورة تنص:\n\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\n\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول للجنة التحقيق\n- المدة المنشورة 45 دقيقة لا تنطبق على حالة التعمد\n\n---\n\n## 4. الوثائق المشروطة\n\n### مشتركة بين المسارين\n\nالوثيقة | شرط التطبيق\n--- | ---\nدفتر خدمة العلم او شهادة الانهاء | الذكور المطلوبون للخدمة\nبطاقات الجسور او الفلسطينية الاسرائيلية | من يحملها\nكتاب موافقة القيادة العامة او شؤون الافراد | العسكريون والامن والدفاع المدني والدرك\nحجة الوصاية او الولاية | القاصرون\nبطاقة شخصية | من اتم السادسة عشرة\n\n### خاصة بالتالف\n\nالوثيقة | ملاحظة\n--- | ---\nجواز السفر التالف | يسلم عند الطلب\nكفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122]\n\n### خاصة بالفاقد\n\nالوثيقة | ملاحظة\n--- | ---\nموافقة لجنة التحقيق | مطلوبة دائما\nكفالة مالية 50-500 د.ا. | تحددها اللجنة\nبلاغ فقدان من المركز الامني | داخل المملكة\nالموافقة الامنية | من المخابرات العامة\n\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\n\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\n- جواز السفر الاجنبي المبين دخوله الى المملكة\n\n---\n\n## 5. مكان تقديم الخدمة\n\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\n- خارج المملكة: السفارات الاردنية والقنصليات\n\n---\n\n## 6. زمن انجاز الخدمة\n\nالمنشور: 45 دقيقة للمسار الاعتيادي في كلا الحالتين\n[JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\n\nتنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات\nورد لجنة التحقيق وهذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\n\n---\n\n## 7. المدخلات غير المعروفة (unknown_inputs)\n\nالحقل | السبب\n--- | ---\nloss_count | يحدد الرسم 125 او 250 د.ا.\nprevious_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى\nprevious_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط\ncommittee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة 50-500 د.ا.\nintentional_damage | يحدد مسار التلف اعتيادي ام تحقيقي\nlocation | يحدد الوثائق الاضافية للفقد خارج المملكة\napplicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة\n\n---\n\n## 8. ما لا تغطيه الوثائق المتاحة\n\n- رسوم الصور الشخصية غير مذكورة\n- رسوم الترجمة المعتمدة خارج المملكة\n- تفاصيل الية ايداع واسترداد الكفالة لدى وزارة العدل\n- رسوم الخدمة المستعجلة ان وجدت\n- مدة انتظار الموافقة الامنية في مسار الفاقد\n- الاجراءات القانونية التفصيلية للتلف المتعمد\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_bnPI5xiqAnKAf4lSrKR2jp",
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
        "inputTokens": 10627,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49591,
    "cacheReadInputTokens": 49591,
    "cacheWriteInputTokenCount": 10627,
    "cacheWriteInputTokens": 10627,
    "inputTokens": 1,
    "outputTokens": 9364,
    "serverToolUsage": {},
    "totalTokens": 69583
  },
  "metrics": {
    "latencyMs": 72969
  }
}
```

### Model text, verbatim

الملفات الثلاثة محفوظة بشكل منفصل. الآن أحفظها جميعاً معاً في حزمة مكتملة واحدة:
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
        "text": "الملفات الثلاثة محفوظة بشكل منفصل. الآن أحفظها جميعاً معاً في حزمة مكتملة واحدة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "passport-full-bundle-v1",
            "texts": [
              {
                "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n",
                "name": "calculations.csv"
              },
              {
                "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة مستقلة عن رسم الاصدار. رسم الاصدار ثابت يدفع لامين الصندوق. الكفالة تحددها لجنة التحقيق 50-500 د. وتودع لدى وزارة العدل. في الفقد المتكرر اذا مضى اقل من 5 سنوات تستوفى الكفالة السابقة اضافة الى كفالة جديدة.\",\n    \"cost_formula\": {\n      \"damaged\": \"total_cost = 100\",\n      \"first_loss\": \"total_cost = 125 + committee_guarantee (50 <= g <= 500)\",\n      \"repeat_loss_below_5y\": \"total_cost = 250 + previous_guarantee_collected + committee_guarantee_new\",\n      \"repeat_loss_above_5y\": \"total_cost = 250 + committee_guarantee_new\"\n    }\n  },\n  \"conditional_documents\": {\n    \"damaged_only\": [\n      \"جواز السفر التالف يسلم\",\n      \"كفالة مالية او تعهد شخصي بالمحافظة على الجواز\"\n    ],\n    \"lost_only\": [\n      \"موافقة لجنة التحقيق\",\n      \"كفالة مالية 50-500 د.ا. تحددها اللجنة\",\n      \"بلاغ فقدان من المركز الامني\",\n      \"الموافقة الامنية\"\n    ],\n    \"lost_abroad_additional\": [\n      \"بلاغ الفقدان مترجم ان لم يكن بالعربية\",\n      \"وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\",\n      \"جواز السفر الاجنبي المبين دخوله الى المملكة\"\n    ],\n    \"shared_conditional\": [\n      \"دفتر خدمة العلم او شهادة الانهاء للذكور المطلوبين للخدمة\",\n      \"بطاقات الجسور او البطاقة الفلسطينية الاسرائيلية او مشروحات المتابعة والتفتيش\",\n      \"كتاب موافقة القيادة العامة او شؤون الافراد للعسكريين وافراد الامن والدفاع المدني والدرك\",\n      \"حجة الوصاية او الولاية للقاصرين\"\n    ],\n    \"damaged_intentional_note\": \"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n  },\n  \"nodes\": [\n    {\"id\": \"N01\", \"actor\": \"مقدم الطلب\", \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\", \"requires\": [], \"status\": \"planned\"},\n    {\"id\": \"N02\", \"actor\": \"موظف قبول المعاملات\", \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\", \"requires\": [\"N01\"], \"status\": \"planned\"},\n    {\"id\": \"N03_LOST\", \"actor\": \"لجنة التحقيق\", \"action\": \"مخاطبة الجهات الامنية وتحديد قيمة الكفالة (50-500 د.) (مسار الفاقد)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N04_LOST\", \"actor\": \"الجهات الامنية والمخابرات العامة\", \"action\": \"ورود الموافقة الامنية واصدار كتاب اللجنة وتحويل المعاملة لمكتب الجواز (مسار الفاقد)\", \"requires\": [\"N03_LOST\"], \"status\": \"planned\"},\n    {\"id\": \"N03_DMG\", \"actor\": \"موظف القبول ولجنة التحقيق عند الاشتباه\", \"action\": \"فحص التالف: اذا ثبت التعمد تحول للجنة والا استمرت المعالجة الاعتيادية (مسار التالف)\", \"requires\": [\"N02\"], \"status\": \"planned\"},\n    {\"id\": \"N05\", \"actor\": \"موظف القبول\", \"action\": \"تخزين حركة التدقيق\", \"requires\": [\"N04_LOST\", \"N03_DMG\"], \"status\": \"planned\"},\n    {\"id\": \"N06\", \"actor\": \"امين المكتب او مساعده\", \"action\": \"اجازة الطلب\", \"requires\": [\"N05\"], \"status\": \"planned\"},\n    {\"id\": \"N07\", \"actor\": \"امين الصندوق\", \"action\": \"استيفاء الرسوم القانونية 100 تالف / 125 فاقد اول مرة / 250 فاقد متكرر\", \"requires\": [\"N06\"], \"status\": \"planned\"},\n    {\"id\": \"N08\", \"actor\": \"قسم الطباعة\", \"action\": \"طباعة الوثيقة وتغليف الجواز وقراءته اليا\", \"requires\": [\"N07\"], \"status\": \"planned\"},\n    {\"id\": \"N09\", \"actor\": \"موظف التسليم\", \"action\": \"تسليم الوثيقة لمتلقي الخدمة بعد تسلم الوصل\", \"requires\": [\"N08\"], \"status\": \"planned\"}\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n",
                "name": "result.json"
              },
              {
                "content": "# مراجعة نموذج تكلفة ومسارات استبدال جواز السفر الاردني العادي\n\n## المصادر\n- [JO-PASSPORT-DAMAGED] جواز سفر بدل تالف - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/33\n- [JO-PASSPORT-LOST] جواز سفر بدل فاقد - دائرة الاحوال المدنية والجوازات\n  https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/35\n\n---\n\n## 1. الرسوم المنشورة\n\nالمسار | رسم الاصدار (د.ا.) | المرجع\n--- | --- | ---\nبدل تالف | 100 | [JO-PASSPORT-DAMAGED#p1:L139-L139]\nبدل فاقد - المرة الاولى | 125 | [JO-PASSPORT-LOST#p1:L150-L150]\nبدل فاقد - اي مرة تالية | 250 | [JO-PASSPORT-LOST#p1:L151-L151]\n\nالفرق بين الفاقد اول مرة والتالف = +25 د.ا.\nالفرق بين الفاقد مرة لاحقة والتالف = +150 د.ا.\n\n---\n\n## 2. الكفالة المالية (مسار الفاقد فقط)\n\nالنطاق: 50-500 دينار [JO-PASSPORT-LOST#p1:L121-L121]\nمن يحددها: لجنة التحقيق بعد مخاطبة الجهات الامنية [JO-PASSPORT-LOST#p1:L132-L132]\nجهة الايداع: وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\nالطبيعة القانونية: الكفالة ليست رسما بل تامين مستقل لذا لم تدرج في issue_fee_jod\nمدة الاستحقاق: المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n\n### قاعدة الفقد المتكرر مع استيفاء الكفالة السابقة\n\nاذا فقد الجواز الصادر بعد تقديم الكفالة لا يصرف جواز بديل الا بعد:\n1. دفع قيمة الكفالة السابقة - يشترط الفقدان السابق قبل اقل من 5 سنوات\n2. تقديم كفالة جديدة تحددها اللجنة\n\n[JO-PASSPORT-LOST#p1:L148-L151]\n\nالصيغة الشرطية:\n\n    اذا كان loss_count > 1 AND previous_loss_date < 5 سنوات:\n        total_cost = 250 + previous_guarantee + committee_guarantee_new\n    اذا كان loss_count > 1 AND previous_loss_date >= 5 سنوات:\n        total_cost = 250 + committee_guarantee_new\n    اذا كان loss_count == 1:\n        total_cost = 125 + committee_guarantee_new\n\n---\n\n## 3. التلف المتعمد\n\nالوثيقة المنشورة تنص:\n\"اذا ثبت ان التلف متعمد تحول المعاملة الى لجنة التحقيق لاتخاذ الاجراءات القانونية والحصول على الموافقات الامنية اللازمة\"\n[JO-PASSPORT-DAMAGED#p1:L138-L138]\n\n- لا تذكر الوثيقة رسوما مختلفة عند التعمد لكن المسار يتحول للجنة التحقيق\n- المدة المنشورة 45 دقيقة لا تنطبق على حالة التعمد\n\n---\n\n## 4. الوثائق المشروطة\n\n### مشتركة بين المسارين\n\nالوثيقة | شرط التطبيق\n--- | ---\nدفتر خدمة العلم او شهادة الانهاء | الذكور المطلوبون للخدمة\nبطاقات الجسور او الفلسطينية الاسرائيلية | من يحملها\nكتاب موافقة القيادة العامة او شؤون الافراد | العسكريون والامن والدفاع المدني والدرك\nحجة الوصاية او الولاية | القاصرون\nبطاقة شخصية | من اتم السادسة عشرة\n\n### خاصة بالتالف\n\nالوثيقة | ملاحظة\n--- | ---\nجواز السفر التالف | يسلم عند الطلب\nكفالة مالية او تعهد شخصي | [JO-PASSPORT-DAMAGED#p1:L122-L122]\n\n### خاصة بالفاقد\n\nالوثيقة | ملاحظة\n--- | ---\nموافقة لجنة التحقيق | مطلوبة دائما\nكفالة مالية 50-500 د.ا. | تحددها اللجنة\nبلاغ فقدان من المركز الامني | داخل المملكة\nالموافقة الامنية | من المخابرات العامة\n\n### خاصة بالفقد خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]\n\n- بلاغ الفقدان مع ترجمة معتمدة ان لم يكن بالعربية\n- وثيقة سفر اضطرارية اذا قدم صاحب العلاقة الطلب بنفسه\n- جواز السفر الاجنبي المبين دخوله الى المملكة\n\n---\n\n## 5. مكان تقديم الخدمة\n\n- داخل المملكة: مكاتب دائرة الاحوال المدنية والجوازات [JO-PASSPORT-LOST#p1:L108-L109]\n- خارج المملكة: السفارات الاردنية والقنصليات\n\n---\n\n## 6. زمن انجاز الخدمة\n\nالمنشور: 45 دقيقة للمسار الاعتيادي في كلا الحالتين\n[JO-PASSPORT-DAMAGED#p1:L132-L132] [JO-PASSPORT-LOST#p1:L140-L140]\n\nتنبيه: زمن مسار الفاقد يستثني فترة انتظار الموافقة الامنية من المخابرات\nورد لجنة التحقيق وهذه المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\n\n---\n\n## 7. المدخلات غير المعروفة (unknown_inputs)\n\nالحقل | السبب\n--- | ---\nloss_count | يحدد الرسم 125 او 250 د.ا.\nprevious_loss_date | يحدد ما اذا كانت الكفالة السابقة تستوفى\nprevious_guarantee | قيمة الكفالة المستوفاة ان انطبق الشرط\ncommittee_guarantee | قيمة الكفالة الجديدة التي تحددها اللجنة 50-500 د.ا.\nintentional_damage | يحدد مسار التلف اعتيادي ام تحقيقي\nlocation | يحدد الوثائق الاضافية للفقد خارج المملكة\napplicant_age | يحدد اشتراط البطاقة الشخصية وامكانية التقديم بالنيابة\n\n---\n\n## 8. ما لا تغطيه الوثائق المتاحة\n\n- رسوم الصور الشخصية غير مذكورة\n- رسوم الترجمة المعتمدة خارج المملكة\n- تفاصيل الية ايداع واسترداد الكفالة لدى وزارة العدل\n- رسوم الخدمة المستعجلة ان وجدت\n- مدة انتظار الموافقة الامنية في مسار الفاقد\n- الاجراءات القانونية التفصيلية للتلف المتعمد\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_bnPI5xiqAnKAf4lSrKR2jp",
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
          "toolUseId": "tooluse_bnPI5xiqAnKAf4lSrKR2jp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/calculations.csv",
                    "sha256": "b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53",
                    "bytes": 97
                  },
                  {
                    "path": "bundle/revision-4/result.json",
                    "sha256": "cfa07e38638c3013dd363b429ba02e59f9da8fa359e4dd0a7f404549c291fe2a",
                    "bytes": 5087
                  },
                  {
                    "path": "bundle/revision-4/review.md",
                    "sha256": "88c37d8e0c2eacb76689801f06d42341d28e9654c700c27a5bf4c8abd26fc6cf",
                    "bytes": 6421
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 77454,
    "output_tokens": 1242,
    "total_tokens": 78696,
    "provider_total_tokens": 78696,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60218,
    "cache_write_input_tokens": 17235
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 15.404873901001338
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة المكتملة محفوظة بنجاح. إليك الملخص الكامل:\n\n---\n\n## ✅ تأكيد الحفظ — المراجعة 4\n\nالمسارات المحلية للحزمة المكتملة:\n\n| الملف | المسار المحلي |\n|-------|--------------|\n| `calculations.csv` | `bundle/revision-4/calculations.csv` |\n| `result.json` | `bundle/revision-4/result.json` |\n| `review.md` | `bundle/revision-4/review.md` |\n\n---\n\n## شرح ما تم بناؤه\n\n### `calculations.csv` — جدول الرسوم والفروق\n\n| route | issue_fee_jod | increment_vs_damaged_jod |\n|-------|--------------|--------------------------|\n| damaged | **100** | 0 |\n| first_loss | **125** | **+25** |\n| repeat_loss | **250** | **+150** |\n\n- رسم التالف **100 د.أ.** [JO-PASSPORT-DAMAGED#p1:L139-L139]\n- رسم الفاقد أول مرة **125 د.أ.** [JO-PASSPORT-LOST#p1:L150-L150]\n- رسم الفاقد متكرر **250 د.أ.** [JO-PASSPORT-LOST#p1:L151-L151]\n- الفرق محسوب بالطرح من رسم التالف بدون إضافة كفالة\n\n---\n\n### `result.json` — البنية التحليلية الكاملة\n\n**`damaged`:** رسم 100 د.أ.، 45 دقيقة، والحقل `intentional_damage_investigation: true` لأن الوثيقة تنص صراحةً على التحويل للجنة التحقيق عند ثبوت التعمد [JO-PASSPORT-DAMAGED#p1:L138-L138].\n\n**`lost`:** أول مرة 125، متكرر 250، الكفالة 50–500 من اللجنة [JO-PASSPORT-LOST#p1:L121-L121]، وحد استيفاء الكفالة السابقة هو أقل من 5 سنوات [JO-PASSPORT-LOST#p1:L148-L151].\n\n**`guarantee_model`:** يوضح أن الكفالة **مستقلة** عن رسم الإصدار — تحددها لجنة التحقيق وتودع لدى وزارة العدل [JO-PASSPORT-LOST#p1:L132-L132] [JO-PASSPORT-LOST#p1:L144-L144]. الصيغة الشرطية مثلثة الفروع (أول مرة / متكرر < 5 سنوات / متكرر ≥ 5 سنوات).\n\n**`nodes`:** 9 عقد مخططة (N01–N09) تضم فرعين: N03_LOST لمسار الفاقد وN03_DMG لمسار التالف، يتلاقيان في N05.\n\n**`unknown_inputs`:** 7 مدخلات بقيمة null لأن النموذج لا يستطيع تحديد التكلفة النهائية بدونها.\n\n---\n\n### `review.md` — حدود الشروح والبدائل\n\nيوضح ثلاثة محاور رئيسية لا تكفي الوثائق لتحديدها:\n1. **مدة الإنجاز الفعلية** في مسار الفاقد تتجاوز 45 دقيقة بسبب انتظار الموافقة الأمنية — المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]\n2. **التلف المتعمد** يحوّل المسار كاملاً للجنة التحقيق دون ذكر رسم مختلف [JO-PASSPORT-DAMAGED#p1:L138-L138]\n3. **6 بنود** لا تغطيها الوثائق: رسوم الصور، الترجمة، آلية الكفالة، الخدمة المستعجلة، مدة الموافقة الأمنية، تفاصيل الإجراءات القانونية للتعمد"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 17235,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60218,
    "cacheReadInputTokens": 60218,
    "cacheWriteInputTokenCount": 17235,
    "cacheWriteInputTokens": 17235,
    "inputTokens": 1,
    "outputTokens": 1242,
    "serverToolUsage": {},
    "totalTokens": 78696
  },
  "metrics": {
    "latencyMs": 14609
  }
}
```

### Model text, verbatim

الحزمة المكتملة محفوظة بنجاح. إليك الملخص الكامل:

---

## ✅ تأكيد الحفظ — المراجعة 4

المسارات المحلية للحزمة المكتملة:

| الملف | المسار المحلي |
|-------|--------------|
| `calculations.csv` | `bundle/revision-4/calculations.csv` |
| `result.json` | `bundle/revision-4/result.json` |
| `review.md` | `bundle/revision-4/review.md` |

---

## شرح ما تم بناؤه

### `calculations.csv` — جدول الرسوم والفروق

| route | issue_fee_jod | increment_vs_damaged_jod |
|-------|--------------|--------------------------|
| damaged | **100** | 0 |
| first_loss | **125** | **+25** |
| repeat_loss | **250** | **+150** |

- رسم التالف **100 د.أ.** [JO-PASSPORT-DAMAGED#p1:L139-L139]
- رسم الفاقد أول مرة **125 د.أ.** [JO-PASSPORT-LOST#p1:L150-L150]
- رسم الفاقد متكرر **250 د.أ.** [JO-PASSPORT-LOST#p1:L151-L151]
- الفرق محسوب بالطرح من رسم التالف بدون إضافة كفالة

---

### `result.json` — البنية التحليلية الكاملة

**`damaged`:** رسم 100 د.أ.، 45 دقيقة، والحقل `intentional_damage_investigation: true` لأن الوثيقة تنص صراحةً على التحويل للجنة التحقيق عند ثبوت التعمد [JO-PASSPORT-DAMAGED#p1:L138-L138].

**`lost`:** أول مرة 125، متكرر 250، الكفالة 50–500 من اللجنة [JO-PASSPORT-LOST#p1:L121-L121]، وحد استيفاء الكفالة السابقة هو أقل من 5 سنوات [JO-PASSPORT-LOST#p1:L148-L151].

**`guarantee_model`:** يوضح أن الكفالة **مستقلة** عن رسم الإصدار — تحددها لجنة التحقيق وتودع لدى وزارة العدل [JO-PASSPORT-LOST#p1:L132-L132] [JO-PASSPORT-LOST#p1:L144-L144]. الصيغة الشرطية مثلثة الفروع (أول مرة / متكرر < 5 سنوات / متكرر ≥ 5 سنوات).

**`nodes`:** 9 عقد مخططة (N01–N09) تضم فرعين: N03_LOST لمسار الفاقد وN03_DMG لمسار التالف، يتلاقيان في N05.

**`unknown_inputs`:** 7 مدخلات بقيمة null لأن النموذج لا يستطيع تحديد التكلفة النهائية بدونها.

---

### `review.md` — حدود الشروح والبدائل

يوضح ثلاثة محاور رئيسية لا تكفي الوثائق لتحديدها:
1. **مدة الإنجاز الفعلية** في مسار الفاقد تتجاوز 45 دقيقة بسبب انتظار الموافقة الأمنية — المدة غير منشورة [JO-PASSPORT-LOST#p1:L132-L133]
2. **التلف المتعمد** يحوّل المسار كاملاً للجنة التحقيق دون ذكر رسم مختلف [JO-PASSPORT-DAMAGED#p1:L138-L138]
3. **6 بنود** لا تغطيها الوثائق: رسوم الصور، الترجمة، آلية الكفالة، الخدمة المستعجلة، مدة الموافقة الأمنية، تفاصيل الإجراءات القانونية للتعمد
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 19,
    "user_turns": 0,
    "input_tokens": 443861,
    "output_tokens": 26945,
    "total_tokens": 470806,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 443861,
      "output_tokens": 26945,
      "total_tokens": 470806
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 379099,
      "cache_write_input_tokens": 64748,
      "output_tokens": 26945
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 379099,
      "cache_write_input_tokens": 64748,
      "output_tokens": 26945
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv) — 97 bytes; SHA-256 `b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 5318 bytes; SHA-256 `cce5ef51683d22d314e487e52819f0137e80b09ddb1c6d18b0aea880d3003da6`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 6494 bytes; SHA-256 `589b440d6989fff411c69d74d7691ccab7e983b638e6ccd908522c0d37a61046`.

- [bundle/revision-4/calculations.csv](artifacts/bundle/revision-4/calculations.csv) — 97 bytes; SHA-256 `b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53`.

- [bundle/revision-4/result.json](artifacts/bundle/revision-4/result.json) — 5087 bytes; SHA-256 `cfa07e38638c3013dd363b429ba02e59f9da8fa359e4dd0a7f404549c291fe2a`.

- [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md) — 6421 bytes; SHA-256 `88c37d8e0c2eacb76689801f06d42341d28e9654c700c27a5bf4c8abd26fc6cf`.
