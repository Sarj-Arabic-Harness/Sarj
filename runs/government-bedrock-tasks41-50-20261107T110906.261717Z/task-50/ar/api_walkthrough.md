# Exact Bedrock Converse walkthrough — GOV-TA-QA-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-006-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": false,
  "timeout_seconds": 180,
  "max_output_tokens": 16384,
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
    "conditions_sha256": "078debf5a33b1d71d5e653328ffa444b768706df6963bb8542b68bf87891e7c8",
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
    "maxTokens": 16384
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
        "text": "أعد حزمة تحضير لضم مبنى مجاور لمنشأة تعليمية خاصة، وميّزها عن بناء فصول إضافية في خدمة توسعة المبنى. احفظ result.json بمفاتيح scope,service_fee_qar,conditional_renewal_fee_qar,civil_defence_certificate_listed,duration,submission_documents,in_process_documents,conditions,unknown_inputs. scope هو building أو land حسب النطاق. حقلا الرسوم أعداد، civil_defence_certificate_listed يعني أن البطاقة النشطة تسرد هذه الشهادة صراحة، وليس حكماً بإعفاء قانوني. duration يحتوي work_months,days عدديْن كما طبع المصدر دون تحويل الشهر إلى أيام. قوائم الوثائق تميز عند تقديم الطلب وأثناء الخدمة، وconditions قائمة القيود. unknown_inputs يحتوي school,license_expiry,inspection_valid,approvals بقيم null. اكتب review.md يبين اختلاف القنوات والمدة عن التوسعة، والفرق بين الخدمة المجانية والتجديد المشروط. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13324,
    "output_tokens": 28,
    "total_tokens": 13352,
    "provider_total_tokens": 13352,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 599
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.752226437999525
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
            "toolUseId": "tooluse_BuslfUq4KL3zqTdVWfJ6zx",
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
        "inputTokens": 599,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 599,
    "cacheWriteInputTokens": 599,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13352
  },
  "metrics": {
    "latencyMs": 1025
  }
}
```

## API call 2

[Full submitted request](api_calls/002.request.json) · [Native provider response](api_calls/002.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
          "toolUseId": "tooluse_BuslfUq4KL3zqTdVWfJ6zx",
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
          "toolUseId": "tooluse_BuslfUq4KL3zqTdVWfJ6zx",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-SCHOOL-EXTENSION",
                    "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                    "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-LAND",
                    "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                    "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      56
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-BUILDING",
                    "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                    "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      57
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
    "input_tokens": 14455,
    "output_tokens": 132,
    "total_tokens": 14587,
    "provider_total_tokens": 14587,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13321,
    "cache_write_input_tokens": 1133
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4101341460000185
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لدي ثلاث وثائق. سأقرأ وثيقة الخدمة المطلوبة (ضم مبنى مجاور) أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-SCHOOL-BUILDING",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_04eROI2OJeCtK8eOTArN0Y",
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
        "inputTokens": 1133,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13321,
    "cacheReadInputTokens": 13321,
    "cacheWriteInputTokenCount": 1133,
    "cacheWriteInputTokens": 1133,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 14587
  },
  "metrics": {
    "latencyMs": 1689
  }
}
```

### Model text, verbatim

ممتاز، لدي ثلاث وثائق. سأقرأ وثيقة الخدمة المطلوبة (ضم مبنى مجاور) أولاً:
## API call 3

[Full submitted request](api_calls/003.request.json) · [Native provider response](api_calls/003.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "ممتاز، لدي ثلاث وثائق. سأقرأ وثيقة الخدمة المطلوبة (ضم مبنى مجاور) أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-SCHOOL-BUILDING",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_04eROI2OJeCtK8eOTArN0Y",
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
          "toolUseId": "tooluse_04eROI2OJeCtK8eOTArN0Y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-BUILDING",
                  "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                  "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404#mainContent>"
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
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم مبنى مجاور لمنشأة تعليمي..."
                  },
                  {
                    "line": 20,
                    "text": "ضم مبنى مجاور لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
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
                    "text": "عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على المبنى المضاف."
                  },
                  {
                    "line": 34,
                    "text": "3. شهادة الدفاع المدني"
                  },
                  {
                    "line": 35,
                    "text": "4. الرخصة المرورية."
                  },
                  {
                    "line": 36,
                    "text": "5. السجل التجاري."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 39,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "مجانية"
                  },
                  {
                    "line": 42,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 43,
                    "text": "44044444"
                  },
                  {
                    "line": 44,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 45,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 46,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 47,
                    "text": "5 أشهر عمل و13 يوم"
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
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 17025,
    "output_tokens": 99,
    "total_tokens": 17124,
    "provider_total_tokens": 17124,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14454,
    "cache_write_input_tokens": 2570
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.303464067999812
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة التوسعة (للمقارنة):"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-SCHOOL-EXTENSION",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_qq8OzALdYI0QrGL8ccbaL0",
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
        "inputTokens": 2570,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14454,
    "cacheReadInputTokens": 14454,
    "cacheWriteInputTokenCount": 2570,
    "cacheWriteInputTokens": 2570,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 17124
  },
  "metrics": {
    "latencyMs": 1552
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة التوسعة (للمقارنة):
## API call 4

[Full submitted request](api_calls/004.request.json) · [Native provider response](api_calls/004.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ وثيقة التوسعة (للمقارنة):"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-SCHOOL-EXTENSION",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_qq8OzALdYI0QrGL8ccbaL0",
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
          "toolUseId": "tooluse_qq8OzALdYI0QrGL8ccbaL0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-EXTENSION",
                  "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                  "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    50
                  ]
                },
                "page": 1,
                "total_lines": 50,
                "start_line": 1,
                "end_line": 50,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434#mainContent>"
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
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 20,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى توسعة مبنى لمنشأة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "تقليدية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. خرائط المبنى."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب توسعة مبنى لمنشأة تعليمية خاصة."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "44044444"
                  },
                  {
                    "line": 37,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 38,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل"
                  },
                  {
                    "line": 41,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 42,
                    "text": "لا"
                  },
                  {
                    "line": 43,
                    "text": "نعم"
                  },
                  {
                    "line": 44,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 45,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 46,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 47,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 48,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 49,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 50,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 19260,
    "output_tokens": 2145,
    "total_tokens": 21405,
    "provider_total_tokens": 21405,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17024,
    "cache_write_input_tokens": 2235
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 21.4068869799994
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل البيانات. الآن أحفظ الملفين معاً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "building-annex-package-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"building\",\n  \"service_fee_qar\": 0,\n  \"conditional_renewal_fee_qar\": 3000,\n  \"civil_defence_certificate_listed\": true,\n  \"duration\": {\n    \"work_months\": 5,\n    \"days\": 13\n  },\n  \"submission_documents\": [\n    \"طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية\"\n  ],\n  \"in_process_documents\": [\n    \"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى\",\n    \"موافقة من وزارة التجارة والصناعة على المبنى المضاف\",\n    \"شهادة الدفاع المدني\",\n    \"الرخصة المرورية\",\n    \"السجل التجاري\"\n  ],\n  \"conditions\": [\n    \"أن يكون تقرير المعاينة ساري المفعول\",\n    \"في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري\"\n  ],\n  \"unknown_inputs\": {\n    \"school\": null,\n    \"license_expiry\": null,\n    \"inspection_valid\": null,\n    \"approvals\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: ضم مبنى مجاور مقابل توسعة المبنى\n\n## 1. قنوات تقديم الخدمة\n\n| الخدمة | القناة |\n|---|---|\n| ضم مبنى مجاور | **رقمية (غير مكتملة)** |\n| توسعة مبنى (بناء فصول) | **تقليدية** |\n\nالفارق الجوهري: خدمة الضم تُقدَّم عبر القناة الرقمية (وإن كانت غير مكتملة بعد)، بينما تستلزم توسعة المبنى الحضور الشخصي عبر القناة التقليدية. هذا يعني أن إجراءات التتبع والتوثيق تختلف اختلافاً كاملاً بين الخدمتين.\n\n## 2. المدة الزمنية\n\n| الخدمة | المدة |\n|---|---|\n| ضم مبنى مجاور | **5 أشهر عمل و13 يوم** |\n| توسعة مبنى (بناء فصول) | **19 أيام عمل** |\n\nخدمة ضم المبنى أطول بكثير؛ فهي تمتد لأشهر بسبب تعدد الجهات المشاركة (وزارة التجارة والصناعة، الدفاع المدني، المرور)، في حين تنجز توسعة المبنى في أيام عمل معدودة لاشتراطاتها الأبسط.\n\n## 3. الرسوم: الخدمة المجانية مقابل التجديد المشروط\n\nكلتا الخدمتين **مجانيتان** فيما يخص رسوم تقديم الطلب الأساسي.\n\nغير أن خدمة **ضم المبنى المجاور** تنفرد بشرط مالي مشروط:\n- إذا كانت رخصة المنشأة منتهية الصلاحية وقت تقديم الطلب، **يجب تجديدها** مع تعديل البيانات، **ويُستوفى رسم قدره 3,000 ريال قطري**.\n- هذا الرسم ليس رسم الخدمة نفسها، بل هو تكلفة مشروطة بحالة الرخصة وقت تقديم الطلب.\n\nخدمة **توسعة المبنى** لا تتضمن أي اشتراطات مالية إضافية من أي نوع.\n\n## 4. متطلبات الوثائق\n\n### ضم المبنى المجاور\n- **عند التقديم:** وثيقة واحدة فقط (طلب الضم).\n- **أثناء سير الخدمة:** 5 وثائق تُجمع لاحقاً تشمل تقرير المعاينة، موافقة وزارة التجارة، شهادة الدفاع المدني، الرخصة المرورية، والسجل التجاري.\n\n### توسعة المبنى (بناء فصول)\n- لا يوجد تمييز بين مرحلة التقديم ومرحلة السير؛ الوثيقتان المطلوبتان (خرائط المبنى وكتاب التوسعة) تُقدَّمان معاً.\n- **لا اشتراطات** إضافية مذكورة.\n\n## 5. ملاحظة حول civil_defence_certificate_listed\n\nشهادة الدفاع المدني **مدرجة صراحةً** في قائمة الوثائق المطلوبة أثناء سير خدمة ضم المبنى المجاور. القيمة `true` في الحقل تعكس هذا الإدراج الصريح في نص المصدر، ولا تمثل أي حكم بإعفاء أو التزام قانوني مستقل.\n\n## 6. المدخلات غير المحددة\n\nأربعة مدخلات لا يمكن تحديدها من المصدر وحده، وتُترك `null` ريثما يُزوِّد مقدم الطلب بالمعلومات:\n- `school`: هوية المنشأة التعليمية المعنية.\n- `license_expiry`: تاريخ انتهاء الرخصة (يحدد ما إذا كانت الـ 3,000 ر.ق مستحقة).\n- `inspection_valid`: سريان تقرير المعاينة (شرط إلزامي للقبول).\n- `approvals`: وضع موافقة وزارة التجارة والصناعة على المبنى المضاف.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_UYLGBY6EgoIx9lKrBJoCwj",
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
        "inputTokens": 2235,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17024,
    "cacheReadInputTokens": 17024,
    "cacheWriteInputTokenCount": 2235,
    "cacheWriteInputTokens": 2235,
    "inputTokens": 1,
    "outputTokens": 2145,
    "serverToolUsage": {},
    "totalTokens": 21405
  },
  "metrics": {
    "latencyMs": 20551
  }
}
```

### Model text, verbatim

لديّ الآن كل البيانات. الآن أحفظ الملفين معاً:
## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "لديّ الآن كل البيانات. الآن أحفظ الملفين معاً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "building-annex-package-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"building\",\n  \"service_fee_qar\": 0,\n  \"conditional_renewal_fee_qar\": 3000,\n  \"civil_defence_certificate_listed\": true,\n  \"duration\": {\n    \"work_months\": 5,\n    \"days\": 13\n  },\n  \"submission_documents\": [\n    \"طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية\"\n  ],\n  \"in_process_documents\": [\n    \"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى\",\n    \"موافقة من وزارة التجارة والصناعة على المبنى المضاف\",\n    \"شهادة الدفاع المدني\",\n    \"الرخصة المرورية\",\n    \"السجل التجاري\"\n  ],\n  \"conditions\": [\n    \"أن يكون تقرير المعاينة ساري المفعول\",\n    \"في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري\"\n  ],\n  \"unknown_inputs\": {\n    \"school\": null,\n    \"license_expiry\": null,\n    \"inspection_valid\": null,\n    \"approvals\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: ضم مبنى مجاور مقابل توسعة المبنى\n\n## 1. قنوات تقديم الخدمة\n\n| الخدمة | القناة |\n|---|---|\n| ضم مبنى مجاور | **رقمية (غير مكتملة)** |\n| توسعة مبنى (بناء فصول) | **تقليدية** |\n\nالفارق الجوهري: خدمة الضم تُقدَّم عبر القناة الرقمية (وإن كانت غير مكتملة بعد)، بينما تستلزم توسعة المبنى الحضور الشخصي عبر القناة التقليدية. هذا يعني أن إجراءات التتبع والتوثيق تختلف اختلافاً كاملاً بين الخدمتين.\n\n## 2. المدة الزمنية\n\n| الخدمة | المدة |\n|---|---|\n| ضم مبنى مجاور | **5 أشهر عمل و13 يوم** |\n| توسعة مبنى (بناء فصول) | **19 أيام عمل** |\n\nخدمة ضم المبنى أطول بكثير؛ فهي تمتد لأشهر بسبب تعدد الجهات المشاركة (وزارة التجارة والصناعة، الدفاع المدني، المرور)، في حين تنجز توسعة المبنى في أيام عمل معدودة لاشتراطاتها الأبسط.\n\n## 3. الرسوم: الخدمة المجانية مقابل التجديد المشروط\n\nكلتا الخدمتين **مجانيتان** فيما يخص رسوم تقديم الطلب الأساسي.\n\nغير أن خدمة **ضم المبنى المجاور** تنفرد بشرط مالي مشروط:\n- إذا كانت رخصة المنشأة منتهية الصلاحية وقت تقديم الطلب، **يجب تجديدها** مع تعديل البيانات، **ويُستوفى رسم قدره 3,000 ريال قطري**.\n- هذا الرسم ليس رسم الخدمة نفسها، بل هو تكلفة مشروطة بحالة الرخصة وقت تقديم الطلب.\n\nخدمة **توسعة المبنى** لا تتضمن أي اشتراطات مالية إضافية من أي نوع.\n\n## 4. متطلبات الوثائق\n\n### ضم المبنى المجاور\n- **عند التقديم:** وثيقة واحدة فقط (طلب الضم).\n- **أثناء سير الخدمة:** 5 وثائق تُجمع لاحقاً تشمل تقرير المعاينة، موافقة وزارة التجارة، شهادة الدفاع المدني، الرخصة المرورية، والسجل التجاري.\n\n### توسعة المبنى (بناء فصول)\n- لا يوجد تمييز بين مرحلة التقديم ومرحلة السير؛ الوثيقتان المطلوبتان (خرائط المبنى وكتاب التوسعة) تُقدَّمان معاً.\n- **لا اشتراطات** إضافية مذكورة.\n\n## 5. ملاحظة حول civil_defence_certificate_listed\n\nشهادة الدفاع المدني **مدرجة صراحةً** في قائمة الوثائق المطلوبة أثناء سير خدمة ضم المبنى المجاور. القيمة `true` في الحقل تعكس هذا الإدراج الصريح في نص المصدر، ولا تمثل أي حكم بإعفاء أو التزام قانوني مستقل.\n\n## 6. المدخلات غير المحددة\n\nأربعة مدخلات لا يمكن تحديدها من المصدر وحده، وتُترك `null` ريثما يُزوِّد مقدم الطلب بالمعلومات:\n- `school`: هوية المنشأة التعليمية المعنية.\n- `license_expiry`: تاريخ انتهاء الرخصة (يحدد ما إذا كانت الـ 3,000 ر.ق مستحقة).\n- `inspection_valid`: سريان تقرير المعاينة (شرط إلزامي للقبول).\n- `approvals`: وضع موافقة وزارة التجارة والصناعة على المبنى المضاف.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_UYLGBY6EgoIx9lKrBJoCwj",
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
          "toolUseId": "tooluse_UYLGBY6EgoIx9lKrBJoCwj",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "429f86d9f01ad350e2f75c15dc5d1e63c8b376d4314d2bfb07cb8ea50c71291f",
                    "bytes": 1114
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "520780df702654ef0eeab7f9b87f3cad1c26b72b78c8616e85dfd17645bcb9a3",
                    "bytes": 3780
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "بدّل النطاق إلى ضم قطعة أرض مجاورة بدلاً من مبنى. حدّث الحزمة وفق بطاقة الأرض، وبيّن أي اختلاف بين عنوانها ووصفها ووثائقها. لا تحوّل غياب مستند من البطاقة إلى إعفاء قانوني، ولا تخترع بيانات عن المدرسة أو صلاحية الرخصة."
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
    "input_tokens": 27916,
    "output_tokens": 73,
    "total_tokens": 27989,
    "provider_total_tokens": 27989,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 19259,
    "cache_write_input_tokens": 8654
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1370113249995484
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
              "document_id": "QA-SCHOOL-LAND",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_woeM6a41Y8yEo8cfL5W7qH",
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
        "inputTokens": 8654,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19259,
    "cacheReadInputTokens": 19259,
    "cacheWriteInputTokenCount": 8654,
    "cacheWriteInputTokens": 8654,
    "inputTokens": 3,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 27989
  },
  "metrics": {
    "latencyMs": 1412
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-SCHOOL-LAND",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_woeM6a41Y8yEo8cfL5W7qH",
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
          "toolUseId": "tooluse_woeM6a41Y8yEo8cfL5W7qH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-LAND",
                  "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                  "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    56
                  ]
                },
                "page": 1,
                "total_lines": 56,
                "start_line": 1,
                "end_line": 56,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686#mainContent>"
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
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم قطعة أرض مجاورة لمنشأة ت..."
                  },
                  {
                    "line": 20,
                    "text": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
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
                    "text": "\"عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على قطعة أرض المضافة."
                  },
                  {
                    "line": 34,
                    "text": "3. الرخصة المرورية."
                  },
                  {
                    "line": 35,
                    "text": "4. السجل التجاري.\""
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 38,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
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
                    "text": "44044444"
                  },
                  {
                    "line": 43,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 44,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 45,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 46,
                    "text": "5 أشهر عمل و13 يوم"
                  },
                  {
                    "line": 47,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 48,
                    "text": "لا"
                  },
                  {
                    "line": 49,
                    "text": "نعم"
                  },
                  {
                    "line": 50,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 51,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 52,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 53,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 54,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 55,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 56,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 30482,
    "output_tokens": 2548,
    "total_tokens": 33030,
    "provider_total_tokens": 33030,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27913,
    "cache_write_input_tokens": 2568
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 21.845684365000125
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت البطاقة كاملة. الآن أحفظ المراجعة الثانية:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "land-annex-package-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"land\",\n  \"service_fee_qar\": 0,\n  \"conditional_renewal_fee_qar\": 3000,\n  \"civil_defence_certificate_listed\": false,\n  \"duration\": {\n    \"work_months\": 5,\n    \"days\": 13\n  },\n  \"submission_documents\": [\n    \"طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية\"\n  ],\n  \"in_process_documents\": [\n    \"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض\",\n    \"موافقة من وزارة التجارة والصناعة على قطعة أرض المضافة\",\n    \"الرخصة المرورية\",\n    \"السجل التجاري\"\n  ],\n  \"conditions\": [\n    \"أن يكون تقرير المعاينة ساري المفعول\",\n    \"في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري\"\n  ],\n  \"unknown_inputs\": {\n    \"school\": null,\n    \"license_expiry\": null,\n    \"inspection_valid\": null,\n    \"approvals\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: ضم قطعة أرض مجاورة — مقارنة مع ضم مبنى مجاور وتوسعة المبنى\n\n> المصادر: بطاقة QA-SCHOOL-LAND (ضم قطعة أرض)، QA-SCHOOL-BUILDING (ضم مبنى)، QA-SCHOOL-EXTENSION (توسعة مبنى/بناء فصول).\n\n---\n\n## 1. تناقض داخلي في بطاقة قطعة الأرض\n\nعنوان البطاقة: **\"ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة\"**  \nوصف الخدمة (السطر 25 من المصدر): **\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\"**\n\nبعبارة أخرى: الوصف النصي للخدمة يذكر «مبنى» لا «قطعة أرض»، بينما العنوان والوثيقة الأولى للتقديم ووثائق سير الخدمة تتحدث جميعها عن «قطعة أرض». هذا التناقض موجود في المصدر نفسه وليس تفسيراً منّا.\n\n---\n\n## 2. قنوات التقديم والمدة\n\n| الخدمة | القناة | المدة |\n|---|---|---|\n| ضم قطعة أرض مجاورة | رقمية غير مكتملة | 5 أشهر عمل و13 يوم |\n| ضم مبنى مجاور | رقمية غير مكتملة | 5 أشهر عمل و13 يوم |\n| توسعة مبنى (بناء فصول) | **تقليدية** | **19 أيام عمل** |\n\nخدمتا الضم (أرض ومبنى) متطابقتان في القناة والمدة، وكلتاهما أطول بكثير من التوسعة. توسعة الفصول تنجز في 19 يوم عمل فقط عبر القناة التقليدية، دون أي اشتراطات مذكورة.\n\n---\n\n## 3. الوثائق: أرض مقابل مبنى\n\n### عند تقديم الطلب\n\n| الخدمة | الوثيقة |\n|---|---|\n| ضم قطعة أرض | طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية |\n| ضم مبنى | طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية |\n\n### أثناء سير الخدمة\n\n| # | ضم قطعة أرض | ضم مبنى |\n|---|---|---|\n| 1 | تقرير معاينة (بعد ضم **قطعة أرض**) | تقرير معاينة (بعد ضم **المبنى**) |\n| 2 | موافقة وزارة التجارة على **قطعة الأرض** المضافة | موافقة وزارة التجارة على **المبنى** المضاف |\n| 3 | الرخصة المرورية | **شهادة الدفاع المدني** ← غائبة عن بطاقة الأرض |\n| 4 | السجل التجاري | الرخصة المرورية |\n| 5 | — | السجل التجاري |\n\n**الفارق الجوهري:** بطاقة ضم المبنى تُدرج شهادة الدفاع المدني صراحةً (البند 3 أثناء سير الخدمة)، بينما بطاقة ضم الأرض لا تذكرها. هذا الغياب يُسجَّل كما هو في المصدر؛ لا يُعدّ إعفاءً قانونياً ولا تأكيداً بعدم الحاجة إليها، إذ قد يكون فارقاً في طبيعة النطاق أو سهواً في التوثيق.\n\n---\n\n## 4. الرسوم: مجانية أو مشروطة\n\nكلتا خدمتَي الضم وخدمة التوسعة **مجانية** من حيث رسوم تقديم الطلب الأساسية.\n\nغير أن خدمتَي الضم (أرض ومبنى) تنفردان باشتراط مالي مشروط:\n- إذا كانت رخصة المنشأة **منتهية الصلاحية** وقت التقديم → يجب تجديدها مع تعديل البيانات، مقابل **3,000 ريال قطري**.\n- هذا الرسم ليس رسم الخدمة نفسها، بل تكلفة تجديد الرخصة الملازمة لحالة بعينها.\n- خدمة توسعة الفصول لا تحتوي أي اشتراطات مذكورة ولا رسوماً مشروطة.\n\n---\n\n## 5. المدخلات غير المحددة (unknown_inputs)\n\nأربعة مدخلات تظل `null` إلى أن يزوّد مقدم الطلب بالمعلومات:\n- `school`: هوية المنشأة التعليمية.\n- `license_expiry`: تاريخ انتهاء الرخصة (يحدد ما إذا كانت الـ 3,000 ر.ق مستحقة).\n- `inspection_valid`: سريان تقرير المعاينة (شرط إلزامي للقبول).\n- `approvals`: وضع موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Ln64Q0VKJsYKvngOYmWJr9",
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
        "inputTokens": 2568,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27913,
    "cacheReadInputTokens": 27913,
    "cacheWriteInputTokenCount": 2568,
    "cacheWriteInputTokens": 2568,
    "inputTokens": 1,
    "outputTokens": 2548,
    "serverToolUsage": {},
    "totalTokens": 33030
  },
  "metrics": {
    "latencyMs": 21109
  }
}
```

### Model text, verbatim

قرأت البطاقة كاملة. الآن أحفظ المراجعة الثانية:
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "قرأت البطاقة كاملة. الآن أحفظ المراجعة الثانية:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "land-annex-package-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"land\",\n  \"service_fee_qar\": 0,\n  \"conditional_renewal_fee_qar\": 3000,\n  \"civil_defence_certificate_listed\": false,\n  \"duration\": {\n    \"work_months\": 5,\n    \"days\": 13\n  },\n  \"submission_documents\": [\n    \"طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية\"\n  ],\n  \"in_process_documents\": [\n    \"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض\",\n    \"موافقة من وزارة التجارة والصناعة على قطعة أرض المضافة\",\n    \"الرخصة المرورية\",\n    \"السجل التجاري\"\n  ],\n  \"conditions\": [\n    \"أن يكون تقرير المعاينة ساري المفعول\",\n    \"في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري\"\n  ],\n  \"unknown_inputs\": {\n    \"school\": null,\n    \"license_expiry\": null,\n    \"inspection_valid\": null,\n    \"approvals\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: ضم قطعة أرض مجاورة — مقارنة مع ضم مبنى مجاور وتوسعة المبنى\n\n> المصادر: بطاقة QA-SCHOOL-LAND (ضم قطعة أرض)، QA-SCHOOL-BUILDING (ضم مبنى)، QA-SCHOOL-EXTENSION (توسعة مبنى/بناء فصول).\n\n---\n\n## 1. تناقض داخلي في بطاقة قطعة الأرض\n\nعنوان البطاقة: **\"ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة\"**  \nوصف الخدمة (السطر 25 من المصدر): **\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\"**\n\nبعبارة أخرى: الوصف النصي للخدمة يذكر «مبنى» لا «قطعة أرض»، بينما العنوان والوثيقة الأولى للتقديم ووثائق سير الخدمة تتحدث جميعها عن «قطعة أرض». هذا التناقض موجود في المصدر نفسه وليس تفسيراً منّا.\n\n---\n\n## 2. قنوات التقديم والمدة\n\n| الخدمة | القناة | المدة |\n|---|---|---|\n| ضم قطعة أرض مجاورة | رقمية غير مكتملة | 5 أشهر عمل و13 يوم |\n| ضم مبنى مجاور | رقمية غير مكتملة | 5 أشهر عمل و13 يوم |\n| توسعة مبنى (بناء فصول) | **تقليدية** | **19 أيام عمل** |\n\nخدمتا الضم (أرض ومبنى) متطابقتان في القناة والمدة، وكلتاهما أطول بكثير من التوسعة. توسعة الفصول تنجز في 19 يوم عمل فقط عبر القناة التقليدية، دون أي اشتراطات مذكورة.\n\n---\n\n## 3. الوثائق: أرض مقابل مبنى\n\n### عند تقديم الطلب\n\n| الخدمة | الوثيقة |\n|---|---|\n| ضم قطعة أرض | طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية |\n| ضم مبنى | طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية |\n\n### أثناء سير الخدمة\n\n| # | ضم قطعة أرض | ضم مبنى |\n|---|---|---|\n| 1 | تقرير معاينة (بعد ضم **قطعة أرض**) | تقرير معاينة (بعد ضم **المبنى**) |\n| 2 | موافقة وزارة التجارة على **قطعة الأرض** المضافة | موافقة وزارة التجارة على **المبنى** المضاف |\n| 3 | الرخصة المرورية | **شهادة الدفاع المدني** ← غائبة عن بطاقة الأرض |\n| 4 | السجل التجاري | الرخصة المرورية |\n| 5 | — | السجل التجاري |\n\n**الفارق الجوهري:** بطاقة ضم المبنى تُدرج شهادة الدفاع المدني صراحةً (البند 3 أثناء سير الخدمة)، بينما بطاقة ضم الأرض لا تذكرها. هذا الغياب يُسجَّل كما هو في المصدر؛ لا يُعدّ إعفاءً قانونياً ولا تأكيداً بعدم الحاجة إليها، إذ قد يكون فارقاً في طبيعة النطاق أو سهواً في التوثيق.\n\n---\n\n## 4. الرسوم: مجانية أو مشروطة\n\nكلتا خدمتَي الضم وخدمة التوسعة **مجانية** من حيث رسوم تقديم الطلب الأساسية.\n\nغير أن خدمتَي الضم (أرض ومبنى) تنفردان باشتراط مالي مشروط:\n- إذا كانت رخصة المنشأة **منتهية الصلاحية** وقت التقديم → يجب تجديدها مع تعديل البيانات، مقابل **3,000 ريال قطري**.\n- هذا الرسم ليس رسم الخدمة نفسها، بل تكلفة تجديد الرخصة الملازمة لحالة بعينها.\n- خدمة توسعة الفصول لا تحتوي أي اشتراطات مذكورة ولا رسوماً مشروطة.\n\n---\n\n## 5. المدخلات غير المحددة (unknown_inputs)\n\nأربعة مدخلات تظل `null` إلى أن يزوّد مقدم الطلب بالمعلومات:\n- `school`: هوية المنشأة التعليمية.\n- `license_expiry`: تاريخ انتهاء الرخصة (يحدد ما إذا كانت الـ 3,000 ر.ق مستحقة).\n- `inspection_valid`: سريان تقرير المعاينة (شرط إلزامي للقبول).\n- `approvals`: وضع موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Ln64Q0VKJsYKvngOYmWJr9",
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
          "toolUseId": "tooluse_Ln64Q0VKJsYKvngOYmWJr9",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "983c581124f328496a322cfb67c83fd52480fe15e8825f23f68474178e2cc91e",
                    "bytes": 1084
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "dfa7e9db3a8040c50dd86c266a8fe9892610730c2c1719d66f12b64e2a26a189",
                    "bytes": 4598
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
    "input_tokens": 40277,
    "output_tokens": 1102,
    "total_tokens": 41379,
    "provider_total_tokens": 41379,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30481,
    "cache_write_input_tokens": 9795
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.8777601769998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. إليك التفاصيل الكاملة:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر في result.json (مراجعة 1 → 2)\n\n### التغييرات المبنية على المصدر\n\n**`scope`**: `\"building\"` → `\"land\"`\nالأساس: عنوان بطاقة QA-SCHOOL-LAND [QA-SCHOOL-LAND#p1:L20-L20].\n\n**`civil_defence_certificate_listed`**: `true` → `false`\nبطاقة المبنى تُدرج شهادة الدفاع المدني صراحةً في وثائق سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34]، أما بطاقة الأرض فلا تذكرها البتة — الوثائق أثناء السير فيها: تقرير المعاينة، موافقة وزارة التجارة على قطعة الأرض، الرخصة المرورية، السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]. الغياب مُسجَّل كما ورد في المصدر؛ لا يُعدّ إعفاءً قانونياً.\n\n**`in_process_documents`**: حُذف بند شهادة الدفاع المدني، وتغيّر صياغة تقرير المعاينة من \"بعد ضم المبنى\" إلى \"بعد ضم قطعة أرض\" [QA-SCHOOL-LAND#p1:L32-L32]، وصياغة موافقة وزارة التجارة من \"على المبنى المضاف\" إلى \"على قطعة أرض المضافة\" [QA-SCHOOL-LAND#p1:L33-L33].\n\n**`submission_documents`**: تغيّرت صياغة الطلب ليحمل اسم الخدمة الصحيح [QA-SCHOOL-LAND#p1:L30-L30].\n\n---\n\n## ما بقي ثابتاً (أرض = مبنى)\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `service_fee_qar` | 0 (مجانية) | [QA-SCHOOL-LAND#p1:L39-L40] |\n| `conditional_renewal_fee_qar` | 3000 | [QA-SCHOOL-LAND#p1:L38-L38] |\n| `duration` | 5 أشهر عمل و13 يوم | [QA-SCHOOL-LAND#p1:L46-L46] |\n| القناة | رقمية غير مكتملة | [QA-SCHOOL-LAND#p1:L27-L27] |\n| الاشتراطان | سريان تقرير المعاينة + تجديد الرخصة المنتهية بـ3000 ر.ق | [QA-SCHOOL-LAND#p1:L37-L38] |\n\n---\n\n## تنبيه: تناقض داخلي في بطاقة الأرض\n\nعنوان البطاقة وجميع وثائقها تقول «قطعة أرض»، لكن وصف الخدمة النصي يقول: «تهدف هذه الخدمة إلى ضم **مبنى** مجاور» [QA-SCHOOL-LAND#p1:L25-L25]. هذا التناقض موجود في المصدر نفسه؛ وقد أُثبت في review.md دون تفسير من عندنا."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 9795,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30481,
    "cacheReadInputTokens": 30481,
    "cacheWriteInputTokenCount": 9795,
    "cacheWriteInputTokens": 9795,
    "inputTokens": 1,
    "outputTokens": 1102,
    "serverToolUsage": {},
    "totalTokens": 41379
  },
  "metrics": {
    "latencyMs": 13001
  }
}
```

### Model text, verbatim

الحزمة محفوظة. إليك التفاصيل الكاملة:

---

## المسارات المحلية

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في result.json (مراجعة 1 → 2)

### التغييرات المبنية على المصدر

**`scope`**: `"building"` → `"land"`
الأساس: عنوان بطاقة QA-SCHOOL-LAND [QA-SCHOOL-LAND#p1:L20-L20].

**`civil_defence_certificate_listed`**: `true` → `false`
بطاقة المبنى تُدرج شهادة الدفاع المدني صراحةً في وثائق سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34]، أما بطاقة الأرض فلا تذكرها البتة — الوثائق أثناء السير فيها: تقرير المعاينة، موافقة وزارة التجارة على قطعة الأرض، الرخصة المرورية، السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]. الغياب مُسجَّل كما ورد في المصدر؛ لا يُعدّ إعفاءً قانونياً.

**`in_process_documents`**: حُذف بند شهادة الدفاع المدني، وتغيّر صياغة تقرير المعاينة من "بعد ضم المبنى" إلى "بعد ضم قطعة أرض" [QA-SCHOOL-LAND#p1:L32-L32]، وصياغة موافقة وزارة التجارة من "على المبنى المضاف" إلى "على قطعة أرض المضافة" [QA-SCHOOL-LAND#p1:L33-L33].

**`submission_documents`**: تغيّرت صياغة الطلب ليحمل اسم الخدمة الصحيح [QA-SCHOOL-LAND#p1:L30-L30].

---

## ما بقي ثابتاً (أرض = مبنى)

| الحقل | القيمة | المصدر |
|---|---|---|
| `service_fee_qar` | 0 (مجانية) | [QA-SCHOOL-LAND#p1:L39-L40] |
| `conditional_renewal_fee_qar` | 3000 | [QA-SCHOOL-LAND#p1:L38-L38] |
| `duration` | 5 أشهر عمل و13 يوم | [QA-SCHOOL-LAND#p1:L46-L46] |
| القناة | رقمية غير مكتملة | [QA-SCHOOL-LAND#p1:L27-L27] |
| الاشتراطان | سريان تقرير المعاينة + تجديد الرخصة المنتهية بـ3000 ر.ق | [QA-SCHOOL-LAND#p1:L37-L38] |

---

## تنبيه: تناقض داخلي في بطاقة الأرض

عنوان البطاقة وجميع وثائقها تقول «قطعة أرض»، لكن وصف الخدمة النصي يقول: «تهدف هذه الخدمة إلى ضم **مبنى** مجاور» [QA-SCHOOL-LAND#p1:L25-L25]. هذا التناقض موجود في المصدر نفسه؛ وقد أُثبت في review.md دون تفسير من عندنا.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 11,
    "user_turns": 1,
    "input_tokens": 162739,
    "output_tokens": 6127,
    "total_tokens": 168866,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 162739,
      "output_tokens": 6127,
      "total_tokens": 168866
    },
    "bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 135174,
      "cache_write_input_tokens": 27554,
      "output_tokens": 6127
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 135174,
      "cache_write_input_tokens": 27554,
      "output_tokens": 6127
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1114 bytes; SHA-256 `429f86d9f01ad350e2f75c15dc5d1e63c8b376d4314d2bfb07cb8ea50c71291f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 3780 bytes; SHA-256 `520780df702654ef0eeab7f9b87f3cad1c26b72b78c8616e85dfd17645bcb9a3`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1084 bytes; SHA-256 `983c581124f328496a322cfb67c83fd52480fe15e8825f23f68474178e2cc91e`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 4598 bytes; SHA-256 `dfa7e9db3a8040c50dd86c266a8fe9892610730c2c1719d66f12b64e2a26a189`.
