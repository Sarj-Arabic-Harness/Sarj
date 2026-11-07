# Exact Bedrock Converse walkthrough — GOV-TA-SA-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-008-ar",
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
    "conditions_sha256": "aa865be9efef097b3321d1df90c81b903ad8cf11b6c7afa5feacf654349f459f",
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
        "text": "أعد إرشاداً لمتبرع يريد فهم استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية، مع مقارنة التنفيذ بواسطة طرف ثالث والتنفيذ الذاتي للشخص الاعتباري. لا توجد هوية متبرع أو فواتير أو مشروع مقدم فعلياً. بيّن شروط المشروع وأهلية التسجيل، والفرق بين اعتماد الشخص وطلب رد مبلغ عن مشروع، ومتى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار. استعمل النص المكتوب للقواعد وتعليمات الدليل، ولا تستخرج قيماً لحساب افتراضي من صور الشاشة. احفظ guide.md وresult.json بمفاتيح executive_article,registration_condition_count (عددان)، authority_approval_needed,self_executing_legal_person_contract_exception,multiple_projects_allowed,ordinary_input_deduction_can_be_combined (منطقيات)، specified_refund_deadline_days (عدد أو null إذا لم يحدده المصدران)، unknown_inputs بمفاتيح donor_status,project_contract,vat_paid,eligibility_approval,claim_amount وقيم null عند غيابها. اشرح تسلسل التقديم والمستندات والمبالغ الخاطئة وما يلزم للتحقق دون تنفيذ تقديم حكومي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13427,
    "output_tokens": 57,
    "total_tokens": 13484,
    "provider_total_tokens": 13484,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 702
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.52485265300038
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
            "toolUseId": "tooluse_DhU8LUvil78x3OwZaPsWNB",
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
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 702,
    "cacheWriteInputTokens": 702,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13484
  },
  "metrics": {
    "latencyMs": 1095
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
          "toolUseId": "tooluse_DhU8LUvil78x3OwZaPsWNB",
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
          "toolUseId": "tooluse_DhU8LUvil78x3OwZaPsWNB",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-DONOR-RULES",
                    "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                    "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                    "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 3,
                    "page_line_counts": [
                      4,
                      15,
                      15
                    ]
                  },
                  {
                    "document_id": "SA-DONOR-GUIDE",
                    "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                    "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                    "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 23,
                    "page_line_counts": [
                      5,
                      4,
                      5,
                      3,
                      3,
                      3,
                      3,
                      9,
                      3,
                      7,
                      4,
                      3,
                      3,
                      3,
                      3,
                      3,
                      3,
                      5,
                      3,
                      3,
                      3,
                      2,
                      1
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
    "input_tokens": 14024,
    "output_tokens": 69,
    "total_tokens": 14093,
    "provider_total_tokens": 14093,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13424,
    "cache_write_input_tokens": 599
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4052255080005125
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
              "document_id": "SA-DONOR-RULES",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_oUfNLo6rcTaTF2rAImpG1y",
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
    "cacheReadInputTokenCount": 13424,
    "cacheReadInputTokens": 13424,
    "cacheWriteInputTokenCount": 599,
    "cacheWriteInputTokens": 599,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 14093
  },
  "metrics": {
    "latencyMs": 966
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
            "document_id": "SA-DONOR-RULES",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_oUfNLo6rcTaTF2rAImpG1y",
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
          "toolUseId": "tooluse_oUfNLo6rcTaTF2rAImpG1y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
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
                    "text": "هيئة الزكاة والضريبة والجمارك"
                  },
                  {
                    "line": 2,
                    "text": "Zakat, Tax and Customs Authority"
                  },
                  {
                    "line": 3,
                    "text": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام"
                  },
                  {
                    "line": 4,
                    "text": "الصادرة بموجب قرار معالي محافظ هيئة الزكاة والضريبة والجمارك رقم (26097) وتاريخ (1445/05/10هـ)"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 14686,
    "output_tokens": 69,
    "total_tokens": 14755,
    "provider_total_tokens": 14755,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14023,
    "cache_write_input_tokens": 662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3856691080000019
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
              "document_id": "SA-DONOR-RULES",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_XfailY3A0YTAyejg0Wc6GA",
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
        "inputTokens": 662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14023,
    "cacheReadInputTokens": 14023,
    "cacheWriteInputTokenCount": 662,
    "cacheWriteInputTokens": 662,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 14755
  },
  "metrics": {
    "latencyMs": 969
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
            "document_id": "SA-DONOR-RULES",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_XfailY3A0YTAyejg0Wc6GA",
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
          "toolUseId": "tooluse_XfailY3A0YTAyejg0Wc6GA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
                  ]
                },
                "page": 2,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "أولاً: التعريفات"
                  },
                  {
                    "line": 2,
                    "text": "يُقصد بالألفاظ والعبارات الآتية - أينما وردت في الضوابط - المعاني المبينة أمام كل منها، مالم يقتض السياق خلاف ذلك:"
                  },
                  {
                    "line": 3,
                    "text": "المشروع ذي النفع العام: المشروع المنحصر على إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يعد بأنه مبنى نفع عام"
                  },
                  {
                    "line": 4,
                    "text": "بهدف تسليمه إلى الجهة المختصة في المملكة عند الانتهاء من تنفيذه، وذلك على سبيل التبرع ودون أن يكون هناك أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد تسليم المشروع ذي النفع"
                  },
                  {
                    "line": 5,
                    "text": "العام من الجهة المختصة أو من أي شخص أو جهة أخرى."
                  },
                  {
                    "line": 6,
                    "text": "الجهة المختصة: هي الجهة الحكومية المستفيدة من المشروع ذي النفع العام بصفتها سلطة عامة، والمسؤولة عن تسليمه واستلامه لصالحها."
                  },
                  {
                    "line": 7,
                    "text": "الجهات الحكومية: هي الوزارات والأجهزة الحكومية والهيئات والمصالح والمؤسسات العامة والأجهزة ذات الشخصية المعنوية العامة المستقلة."
                  },
                  {
                    "line": 8,
                    "text": "المتبرع: هو الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ المشروع أو المشاريع ذات النفع العام."
                  },
                  {
                    "line": 9,
                    "text": "الشخص المؤهل: هو المتبرع الذي صدرت له موافقة من الهيئة بقبول طلب تسجيله كشخص مؤهل للاسترداد."
                  },
                  {
                    "line": 10,
                    "text": "الطرف الثالث: أي شخص يتعاقد معه المتبرع لغرض تنفيذ مشروع أو أكثر من المشاريع ذات النفع العام."
                  },
                  {
                    "line": 11,
                    "text": "ثانياً: نطاق الضوابط"
                  },
                  {
                    "line": 12,
                    "text": "تسري أحكام هذه الضوابط على المتبرعين الذين سيتم اعتبارهم أشخاص مؤهلين وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "ثالثاً: شروط التسجيل كشخص مؤهل للاسترداد"
                  },
                  {
                    "line": 14,
                    "text": "للمتبرع الذي يتكبد ويسدد ضريبة القيمة المضافة في سياق المشروع ذي النفع العام التقدم إلى الهيئة بطلب التسجيل كشخص مؤهل للاسترداد وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة"
                  },
                  {
                    "line": 15,
                    "text": "القيمة المضافة، وذلك عند استيفاء جميع الشروط الآتية:"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 16227,
    "output_tokens": 69,
    "total_tokens": 16296,
    "provider_total_tokens": 16296,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14685,
    "cache_write_input_tokens": 1541
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3446489560001282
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
              "document_id": "SA-DONOR-RULES",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_wz4MLASr4Q1S5PTqIrw4RI",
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
        "inputTokens": 1541,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14685,
    "cacheReadInputTokens": 14685,
    "cacheWriteInputTokenCount": 1541,
    "cacheWriteInputTokens": 1541,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 16296
  },
  "metrics": {
    "latencyMs": 953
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
            "document_id": "SA-DONOR-RULES",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_wz4MLASr4Q1S5PTqIrw4RI",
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
          "toolUseId": "tooluse_wz4MLASr4Q1S5PTqIrw4RI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
                  ]
                },
                "page": 3,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1. موافقة الجهة المختصة على المشروع ذي النفع العام، على أن يقوم المتبرع بتقديم عقد أو اتفاقية بينه وبين الجهة المختصة تفيد بأن المشروع مقدم على سبيل التبرع وبغرض النفع العام، على"
                  },
                  {
                    "line": 2,
                    "text": "أن تشمل الاتفاقية جميع البيانات والمعلومات التي تتعلق بأطراف الاتفاقية والمشروع محل التبرع."
                  },
                  {
                    "line": 3,
                    "text": "2. أن يقدم المتبرع عقد أو اتفاقية تنفيذ المشروع بينه وبين أي طرف ثالث، مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع."
                  },
                  {
                    "line": 4,
                    "text": "3. أن يقدم المتبرع التراخيص الإنشائية الخاصة بالمشروع ذي النفع العام الصادرة من الجهة أو الجهات ذات العلاقة."
                  },
                  {
                    "line": 5,
                    "text": "4. ألا يترتب على تسليم المشروع المزمع تنفيذه إلى الجهة المختصة توريداً خاضعاً للضريبة، وألا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع ذي النفع العام بصفته شخص خاضع"
                  },
                  {
                    "line": 6,
                    "text": "للضريبة وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية."
                  },
                  {
                    "line": 7,
                    "text": "5. ألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة المتكبدة على تنفيذ المشروع بصفته مطور عقاري مؤهل للاسترداد أو غيره من الأشخاص المؤهلين وفق أحكام نظام ضريبة القيمة"
                  },
                  {
                    "line": 8,
                    "text": "المضافة أو لائحته التنفيذية."
                  },
                  {
                    "line": 9,
                    "text": "6. ألا يكون المشروع محل التبرع مخالفاً للأنظمة واللوائح والقرارات وما في حكمها النافذة في المملكة."
                  },
                  {
                    "line": 10,
                    "text": "رابعاً: إجراءات تقديم طلب الاسترداد"
                  },
                  {
                    "line": 11,
                    "text": "يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام بعد استيفاء المتطلبات الواردة في البند ثالثاً من هذه الضوابط لكل مشروع، وتطبق الأحكام الخاصة بإجراءات الاسترداد التي تتعلق بشكل"
                  },
                  {
                    "line": 12,
                    "text": "حصري بمشاريع النفع العام والمتبعة لدى الهيئة وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "خامساً: أحكام ختامية"
                  },
                  {
                    "line": 14,
                    "text": "في حال قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق، يجب عليه أن يقوم من تلقاء نفسه وعلى الفور بسداد مبلغ يساوي ذلك المبلغ للهيئة، وفي حال ثبت ذلك للهيئة في أي وقت"
                  },
                  {
                    "line": 15,
                    "text": "فلها أن تصدر للمتبرع تقييماً بالمبالغ التي تم استردادها من قبلها بالخطأ أو دون وجه حق."
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 17879,
    "output_tokens": 94,
    "total_tokens": 17973,
    "provider_total_tokens": 17973,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16226,
    "cache_write_input_tokens": 1652
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.537487401999897
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، الآن أقرأ الدليل كاملاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-DONOR-GUIDE",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_KuSSdEmzYZiISdfaiHGn1F",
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
        "inputTokens": 1652,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16226,
    "cacheReadInputTokens": 16226,
    "cacheWriteInputTokenCount": 1652,
    "cacheWriteInputTokens": 1652,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 17973
  },
  "metrics": {
    "latencyMs": 1136
  }
}
```

### Model text, verbatim

ممتاز، الآن أقرأ الدليل كاملاً.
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
        "text": "ممتاز، الآن أقرأ الدليل كاملاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_KuSSdEmzYZiISdfaiHGn1F",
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
          "toolUseId": "tooluse_KuSSdEmzYZiISdfaiHGn1F",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 1,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "دليل المستخدم"
                  },
                  {
                    "line": 2,
                    "text": "للتسجيل واسترداد ضريبة القيمة"
                  },
                  {
                    "line": 3,
                    "text": "المضافة للمتبرعين لتنفيذ مشاريع النفع"
                  },
                  {
                    "line": 4,
                    "text": "العام"
                  },
                  {
                    "line": 5,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 18554,
    "output_tokens": 69,
    "total_tokens": 18623,
    "provider_total_tokens": 18623,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17878,
    "cache_write_input_tokens": 675
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3624311710000256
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_4Vq6bsbqfm3MO4Gcs7UJZk",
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
        "inputTokens": 675,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17878,
    "cacheReadInputTokens": 17878,
    "cacheWriteInputTokenCount": 675,
    "cacheWriteInputTokens": 675,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 18623
  },
  "metrics": {
    "latencyMs": 968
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_4Vq6bsbqfm3MO4Gcs7UJZk",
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
          "toolUseId": "tooluse_4Vq6bsbqfm3MO4Gcs7UJZk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 2,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "عن الدليل"
                  },
                  {
                    "line": 2,
                    "text": "هذا الدليل لتوضيح كيفية تسجيل المتبرعين كشخص مؤهل السترداد ضريبة القيمة المضافة"
                  },
                  {
                    "line": 3,
                    "text": "المتكبدة على تنفيذ مشاريع النفع العام"
                  },
                  {
                    "line": 4,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 19223,
    "output_tokens": 69,
    "total_tokens": 19292,
    "provider_total_tokens": 19292,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18553,
    "cache_write_input_tokens": 669
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3689672760001486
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_FlddW8TzYDV3NultGmmrpn",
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
        "inputTokens": 669,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18553,
    "cacheReadInputTokens": 18553,
    "cacheWriteInputTokenCount": 669,
    "cacheWriteInputTokens": 669,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 19292
  },
  "metrics": {
    "latencyMs": 955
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_FlddW8TzYDV3NultGmmrpn",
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
          "toolUseId": "tooluse_FlddW8TzYDV3NultGmmrpn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 3,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "أواًل :خطوات التسجيل بالخدمة"
                  },
                  {
                    "line": 2,
                    "text": "- 1تسجيل الدخول إلى موقع هيئة الزكاة والضريبة والجمارك بالرقم المميز عبر الرابطwww.zatca.gov.sa :"
                  },
                  {
                    "line": 3,
                    "text": "- 2الضغط على «إدارة الزكاة والضرائب» من أعلى الصفحة الرئيسية ،ثم «األشخاص المؤهلين"
                  },
                  {
                    "line": 4,
                    "text": "لالسترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 5,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 19977,
    "output_tokens": 69,
    "total_tokens": 20046,
    "provider_total_tokens": 20046,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19222,
    "cache_write_input_tokens": 754
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.370175842000208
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_jCSY2ppT35wTltO6STJFOD",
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
        "inputTokens": 754,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19222,
    "cacheReadInputTokens": 19222,
    "cacheWriteInputTokenCount": 754,
    "cacheWriteInputTokens": 754,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 20046
  },
  "metrics": {
    "latencyMs": 969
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_jCSY2ppT35wTltO6STJFOD",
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
          "toolUseId": "tooluse_jCSY2ppT35wTltO6STJFOD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 4,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 3الضغط على «التسجيل كشخص مؤهل السترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 2,
                    "text": "- 4الضغط على «إنشاء طلب جديد»."
                  },
                  {
                    "line": 3,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 20617,
    "output_tokens": 69,
    "total_tokens": 20686,
    "provider_total_tokens": 20686,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19976,
    "cache_write_input_tokens": 640
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3711838280005395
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_mtYwl7qBFdwNAd31slpkHe",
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
        "inputTokens": 640,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19976,
    "cacheReadInputTokens": 19976,
    "cacheWriteInputTokenCount": 640,
    "cacheWriteInputTokens": 640,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 20686
  },
  "metrics": {
    "latencyMs": 997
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_mtYwl7qBFdwNAd31slpkHe",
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
          "toolUseId": "tooluse_mtYwl7qBFdwNAd31slpkHe",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 5,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 5يتم اختيار نوع طلب التسجيل «التسجيل في طلبات استرداد أغراض النفع العام »."
                  },
                  {
                    "line": 2,
                    "text": "- 6تعبئة البيانات المطلوبة ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 21276,
    "output_tokens": 69,
    "total_tokens": 21345,
    "provider_total_tokens": 21345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20616,
    "cache_write_input_tokens": 659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4890821550006876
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_0ySbu22fOnNTcA55hQVDLc",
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
        "inputTokens": 659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20616,
    "cacheReadInputTokens": 20616,
    "cacheWriteInputTokenCount": 659,
    "cacheWriteInputTokens": 659,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 21345
  },
  "metrics": {
    "latencyMs": 1036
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_0ySbu22fOnNTcA55hQVDLc",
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
          "toolUseId": "tooluse_0ySbu22fOnNTcA55hQVDLc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 6,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 7أواًل إ ضافة «إضافة مشروع جديد» ،ثم إضافة المرفقات ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 8إضافة المرفقات اإللزامية في خانة المرفقات."
                  },
                  {
                    "line": 3,
                    "text": "6"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 21936,
    "output_tokens": 69,
    "total_tokens": 22005,
    "provider_total_tokens": 22005,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21275,
    "cache_write_input_tokens": 660
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4439871519998633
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_iclTXsI9rIdsyEEffFXYyw",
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
        "inputTokens": 660,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21275,
    "cacheReadInputTokens": 21275,
    "cacheWriteInputTokenCount": 660,
    "cacheWriteInputTokens": 660,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 22005
  },
  "metrics": {
    "latencyMs": 1018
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_iclTXsI9rIdsyEEffFXYyw",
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
          "toolUseId": "tooluse_iclTXsI9rIdsyEEffFXYyw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 7,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 9تعبئة بيانات «عنوان الجهة» ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx           xxxxxxxx     xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "7"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 22563,
    "output_tokens": 69,
    "total_tokens": 22632,
    "provider_total_tokens": 22632,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21935,
    "cache_write_input_tokens": 627
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3444588709999152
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_X2wD1TBQpUIvfOy09rvECq",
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
        "inputTokens": 627,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21935,
    "cacheReadInputTokens": 21935,
    "cacheWriteInputTokenCount": 627,
    "cacheWriteInputTokens": 627,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 22632
  },
  "metrics": {
    "latencyMs": 924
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_X2wD1TBQpUIvfOy09rvECq",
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
          "toolUseId": "tooluse_X2wD1TBQpUIvfOy09rvECq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 8,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".» ثم الضغط على «متابعة،» تعبئة بيانات «الشخص الذي يمكن االتصال به- 10"
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 4,
                    "text": "xxxxxxxx    xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 5,
                    "text": "xxxxxxxx    xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 6,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 7,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 8,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 9,
                    "text": "8"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 23276,
    "output_tokens": 69,
    "total_tokens": 23345,
    "provider_total_tokens": 23345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22562,
    "cache_write_input_tokens": 713
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.380904749000365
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_ggq9EfY5gA9jMSOkrwl4wD",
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
        "inputTokens": 713,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22562,
    "cacheReadInputTokens": 22562,
    "cacheWriteInputTokenCount": 713,
    "cacheWriteInputTokens": 713,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 23345
  },
  "metrics": {
    "latencyMs": 971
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_ggq9EfY5gA9jMSOkrwl4wD",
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
          "toolUseId": "tooluse_ggq9EfY5gA9jMSOkrwl4wD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 9,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 11تعبئة بيانات «عنوان المنزل» ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 12إرفاق المرفقات االختيارية ،ثم الضغط على «تقديم»."
                  },
                  {
                    "line": 3,
                    "text": "9"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 23926,
    "output_tokens": 69,
    "total_tokens": 23995,
    "provider_total_tokens": 23995,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23275,
    "cache_write_input_tokens": 650
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.436869041999671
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_9oolFZKgaY7omK4zBUCfOi",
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
        "inputTokens": 650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23275,
    "cacheReadInputTokens": 23275,
    "cacheWriteInputTokenCount": 650,
    "cacheWriteInputTokens": 650,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 23995
  },
  "metrics": {
    "latencyMs": 990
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_9oolFZKgaY7omK4zBUCfOi",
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
          "toolUseId": "tooluse_9oolFZKgaY7omK4zBUCfOi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 10,
                "total_lines": 7,
                "start_line": 1,
                "end_line": 7,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 13سيظهر إشعار بإقرار الهيئة باستالم طلب التسجيل الخاص بك."
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 4,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 5,
                    "text": "بعد دراسة الطلب من قبل الهيئة والتحقق من اكتمال المتطلبات سيتم إشعارك بالتسجيل كشخص"
                  },
                  {
                    "line": 6,
                    "text": "مؤهل السترداد الضريبة."
                  },
                  {
                    "line": 7,
                    "text": "10"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 24658,
    "output_tokens": 69,
    "total_tokens": 24727,
    "provider_total_tokens": 24727,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23925,
    "cache_write_input_tokens": 732
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5072941620001075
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_5WZVGUAOZhzpIwxTBpuQEV",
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
        "inputTokens": 732,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23925,
    "cacheReadInputTokens": 23925,
    "cacheWriteInputTokenCount": 732,
    "cacheWriteInputTokens": 732,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 24727
  },
  "metrics": {
    "latencyMs": 1031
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_5WZVGUAOZhzpIwxTBpuQEV",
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
          "toolUseId": "tooluse_5WZVGUAOZhzpIwxTBpuQEV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 11,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "ثانًيً ا :خطوات استرداد الضريبة"
                  },
                  {
                    "line": 2,
                    "text": "- 1تسجيل الدخول إلى موقع هيئة الزكاة والضريبة والجمارك بالرقم المميز عبر الرابطwww.zatca.gov.sa :"
                  },
                  {
                    "line": 3,
                    "text": "- 2إدخال رمز التحقق الُمرسل في رسالة نصية على جوالك."
                  },
                  {
                    "line": 4,
                    "text": "11"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 25363,
    "output_tokens": 69,
    "total_tokens": 25432,
    "provider_total_tokens": 25432,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24657,
    "cache_write_input_tokens": 705
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4192674050000278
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_yhdCtWkNdgObKvd1jdQ23s",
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
        "inputTokens": 705,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24657,
    "cacheReadInputTokens": 24657,
    "cacheWriteInputTokenCount": 705,
    "cacheWriteInputTokens": 705,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 25432
  },
  "metrics": {
    "latencyMs": 970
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_yhdCtWkNdgObKvd1jdQ23s",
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
          "toolUseId": "tooluse_yhdCtWkNdgObKvd1jdQ23s",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 12,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 3الضغط على «إدارة الزكاة والضرائب» من أعلى القائمة في الصفحة الرئيسية."
                  },
                  {
                    "line": 2,
                    "text": "- 4الضغط على «األشخاص المؤهلين السترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 3,
                    "text": "12"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 26025,
    "output_tokens": 69,
    "total_tokens": 26094,
    "provider_total_tokens": 26094,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25362,
    "cache_write_input_tokens": 662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4435149880000608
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_FKpNgz4hyL4kQFfSN477MX",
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
        "inputTokens": 662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25362,
    "cacheReadInputTokens": 25362,
    "cacheWriteInputTokenCount": 662,
    "cacheWriteInputTokens": 662,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 26094
  },
  "metrics": {
    "latencyMs": 988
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_FKpNgz4hyL4kQFfSN477MX",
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
          "toolUseId": "tooluse_FKpNgz4hyL4kQFfSN477MX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 13,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 5اختيار «طلب استرداد القيمة المضافة للشخص المؤهل لالسترداد»."
                  },
                  {
                    "line": 2,
                    "text": "- 6الضغط على «إنشاء طلب جديد»."
                  },
                  {
                    "line": 3,
                    "text": "13"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 26663,
    "output_tokens": 69,
    "total_tokens": 26732,
    "provider_total_tokens": 26732,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26024,
    "cache_write_input_tokens": 638
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4142815209997934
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_yjYOrkTSllbcmP4IQndIX3",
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
        "inputTokens": 638,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26024,
    "cacheReadInputTokens": 26024,
    "cacheWriteInputTokenCount": 638,
    "cacheWriteInputTokens": 638,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 26732
  },
  "metrics": {
    "latencyMs": 990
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_yjYOrkTSllbcmP4IQndIX3",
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
          "toolUseId": "tooluse_yjYOrkTSllbcmP4IQndIX3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 14,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 7اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة."
                  },
                  {
                    "line": 2,
                    "text": "- 8الموافقة على التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "14"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 27307,
    "output_tokens": 69,
    "total_tokens": 27376,
    "provider_total_tokens": 27376,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26662,
    "cache_write_input_tokens": 644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3842815280004288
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_PoP7desPRsz9K9VxBiUwmO",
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
        "inputTokens": 644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26662,
    "cacheReadInputTokens": 26662,
    "cacheWriteInputTokenCount": 644,
    "cacheWriteInputTokens": 644,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 27376
  },
  "metrics": {
    "latencyMs": 950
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_PoP7desPRsz9K9VxBiUwmO",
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
          "toolUseId": "tooluse_PoP7desPRsz9K9VxBiUwmO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 15,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 9اختيار فترة االسترداد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 10إدخال مبلغ االسترداد المطلوب ،ثم الضغط على تأكيد صحة البيانات أعاله."
                  },
                  {
                    "line": 3,
                    "text": "15"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 27965,
    "output_tokens": 69,
    "total_tokens": 28034,
    "provider_total_tokens": 28034,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27306,
    "cache_write_input_tokens": 658
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4108747000000221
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_vqbK1c32486IYs3uQO0cAn",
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
        "inputTokens": 658,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27306,
    "cacheReadInputTokens": 27306,
    "cacheWriteInputTokenCount": 658,
    "cacheWriteInputTokens": 658,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 28034
  },
  "metrics": {
    "latencyMs": 963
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_vqbK1c32486IYs3uQO0cAn",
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
          "toolUseId": "tooluse_vqbK1c32486IYs3uQO0cAn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 16,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 11تنزيل نموذج قالب ملف المشتريات وتعبئته ،ثم إرفاقه."
                  },
                  {
                    "line": 2,
                    "text": "- 12تعبئة ملف اإلكسل بالبيانات المطلوبة."
                  },
                  {
                    "line": 3,
                    "text": "16"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 28614,
    "output_tokens": 69,
    "total_tokens": 28683,
    "provider_total_tokens": 28683,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27964,
    "cache_write_input_tokens": 649
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4673754739997094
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_FmBNvwZwiY615sOGDSvQc2",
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
        "inputTokens": 649,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27964,
    "cacheReadInputTokens": 27964,
    "cacheWriteInputTokenCount": 649,
    "cacheWriteInputTokens": 649,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 28683
  },
  "metrics": {
    "latencyMs": 1031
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_FmBNvwZwiY615sOGDSvQc2",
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
          "toolUseId": "tooluse_FmBNvwZwiY615sOGDSvQc2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 17,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 13إرفاق ملف المشتريات بعد تعبئته ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 14أدخل التكلفة التقديرية و تاريخ البداية والنهاية و نسبة اإلنجاز في المشاريع."
                  },
                  {
                    "line": 3,
                    "text": "17"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 29282,
    "output_tokens": 69,
    "total_tokens": 29351,
    "provider_total_tokens": 29351,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28613,
    "cache_write_input_tokens": 668
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4153288959996644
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_MF6wGZCdpgOrLEBg9TfvIP",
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
        "inputTokens": 668,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28613,
    "cacheReadInputTokens": 28613,
    "cacheWriteInputTokenCount": 668,
    "cacheWriteInputTokens": 668,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 29351
  },
  "metrics": {
    "latencyMs": 989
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_MF6wGZCdpgOrLEBg9TfvIP",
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
          "toolUseId": "tooluse_MF6wGZCdpgOrLEBg9TfvIP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 18,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 15الضغط على «المرفقات» الخاصة بكل مشروع ،بالنسبة لمرفق أرقام الصكوك يتطلب من المكلف"
                  },
                  {
                    "line": 2,
                    "text": "تحميل النموذج المحدد في موقع الهيئة و تعبئته ومن ثم إعادة إرفاقه ثم إضافة المرفقات الالزمة،"
                  },
                  {
                    "line": 3,
                    "text": "ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 4,
                    "text": "- 16إضافة مرفق «ميزان المراجعة»."
                  },
                  {
                    "line": 5,
                    "text": "18"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 30032,
    "output_tokens": 69,
    "total_tokens": 30101,
    "provider_total_tokens": 30101,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29281,
    "cache_write_input_tokens": 750
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.503246479000154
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_HXnPXBJVvals95X3Cmoira",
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
        "inputTokens": 750,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29281,
    "cacheReadInputTokens": 29281,
    "cacheWriteInputTokenCount": 750,
    "cacheWriteInputTokens": 750,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 30101
  },
  "metrics": {
    "latencyMs": 1064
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_HXnPXBJVvals95X3Cmoira",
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
          "toolUseId": "tooluse_HXnPXBJVvals95X3Cmoira",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 19,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 17إضافة كشف مشتريات اإلقرارات الضريبية وإكمال التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 18اختيار الحساب البنكي الخاص بطلب االسترداد."
                  },
                  {
                    "line": 3,
                    "text": "19"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 30691,
    "output_tokens": 69,
    "total_tokens": 30760,
    "provider_total_tokens": 30760,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30031,
    "cache_write_input_tokens": 659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.239148180000484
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_zMDZGWqN5RfEeksjvd5NHe",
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
        "inputTokens": 659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30031,
    "cacheReadInputTokens": 30031,
    "cacheWriteInputTokenCount": 659,
    "cacheWriteInputTokens": 659,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 30760
  },
  "metrics": {
    "latencyMs": 1007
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_zMDZGWqN5RfEeksjvd5NHe",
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
          "toolUseId": "tooluse_zMDZGWqN5RfEeksjvd5NHe",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 20,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 19إضافة المرفقات -اختياري ،-ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 20الموافقة على التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "20"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 31332,
    "output_tokens": 69,
    "total_tokens": 31401,
    "provider_total_tokens": 31401,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30690,
    "cache_write_input_tokens": 641
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6306640860002517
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_Fdzz2SAL3amVTxRPTRdR2r",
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
        "inputTokens": 641,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30690,
    "cacheReadInputTokens": 30690,
    "cacheWriteInputTokenCount": 641,
    "cacheWriteInputTokens": 641,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 31401
  },
  "metrics": {
    "latencyMs": 1067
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_Fdzz2SAL3amVTxRPTRdR2r",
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
          "toolUseId": "tooluse_Fdzz2SAL3amVTxRPTRdR2r",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 21,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 21استعراض ملخص الطلب ،ثم الضغط على «تأكيد»."
                  },
                  {
                    "line": 2,
                    "text": "- 22سيظهر إشعار يفيد بتأكيد استالم طلب االسترداد."
                  },
                  {
                    "line": 3,
                    "text": "21"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 31976,
    "output_tokens": 69,
    "total_tokens": 32045,
    "provider_total_tokens": 32045,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31331,
    "cache_write_input_tokens": 644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3598733079998055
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_lhBGFugR2NGA77OuRTCZnx",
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
        "inputTokens": 644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31331,
    "cacheReadInputTokens": 31331,
    "cacheWriteInputTokenCount": 644,
    "cacheWriteInputTokens": 644,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 32045
  },
  "metrics": {
    "latencyMs": 924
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_lhBGFugR2NGA77OuRTCZnx",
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
          "toolUseId": "tooluse_lhBGFugR2NGA77OuRTCZnx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 22,
                "total_lines": 2,
                "start_line": 1,
                "end_line": 2,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "صورة لإلشعار."
                  },
                  {
                    "line": 2,
                    "text": "22"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 32556,
    "output_tokens": 69,
    "total_tokens": 32625,
    "provider_total_tokens": 32625,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31975,
    "cache_write_input_tokens": 580
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4471236290000888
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_beIziu0fi2Ve5MO1XL0bRj",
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
        "inputTokens": 580,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31975,
    "cacheReadInputTokens": 31975,
    "cacheWriteInputTokenCount": 580,
    "cacheWriteInputTokens": 580,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 32625
  },
  "metrics": {
    "latencyMs": 1044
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_beIziu0fi2Ve5MO1XL0bRj",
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
          "toolUseId": "tooluse_beIziu0fi2Ve5MO1XL0bRj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 23,
                "total_lines": 1,
                "start_line": 1,
                "end_line": 1,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "23"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33118,
    "output_tokens": 72,
    "total_tokens": 33190,
    "provider_total_tokens": 33190,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32555,
    "cache_write_input_tokens": 562
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.070324595999409
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كامل المحتوى. الآن أُنشئ ملفي الإرشاد وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_wCgcnKrjL46hDY1IY7u1QW",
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
        "inputTokens": 562,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32555,
    "cacheReadInputTokens": 32555,
    "cacheWriteInputTokenCount": 562,
    "cacheWriteInputTokens": 562,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 33190
  },
  "metrics": {
    "latencyMs": 1638
  }
}
```

### Model text, verbatim

استوعبت كامل المحتوى. الآن أُنشئ ملفي الإرشاد وأحفظهما معاً.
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
        "text": "استوعبت كامل المحتوى. الآن أُنشئ ملفي الإرشاد وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_wCgcnKrjL46hDY1IY7u1QW",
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
          "toolUseId": "tooluse_wCgcnKrjL46hDY1IY7u1QW",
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33227,
    "output_tokens": 8609,
    "total_tokens": 41836,
    "provider_total_tokens": 41836,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33117,
    "cache_write_input_tokens": 109
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 75.43538670399994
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
              "request_id": "donor-vat-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية\\n\\n> **ملاحظة مهمة:** هذا الإرشاد تعليمي مستخلَص من وثيقتَي الضوابط (SA-DONOR-RULES) ودليل المستخدم (SA-DONOR-GUIDE) الصادرَين عن هيئة الزكاة والضريبة والجمارك. لا يوجد متبرع محدد ولا فواتير ولا مشروع مقدَّم فعلياً؛ لذا تبقى البيانات الخاصة بحالتك تحت `unknown_inputs` في `result.json`. لا يُغني هذا الإرشاد عن المراجعة القانونية والضريبية المتخصصة.\\n\\n---\\n\\n## 1. الأساس التشريعي\\n\\nتستند هذه الآلية إلى **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**، وتحكمها الضوابط الصادرة بقرار محافظ الهيئة رقم **(26097)** بتاريخ **1445/05/10هـ**.\\n\\n> المصدر: [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]\\n\\n---\\n\\n## 2. تعريف المشروع المؤهَّل (مشروع ذي النفع العام)\\n\\nيُعرَّف المشروع ذو النفع العام بأنه المشروع **المنحصر** على:\\n- إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة:\\n  - المساجد والجوامع\\n  - المراكز الصحية\\n  - المرافق التعليمية\\n  - أي مبنى يُعدّ مبنى نفع عام\\n\\nوشرطُه الجوهري: **تسليمه إلى الجهة المختصة** عند الانتهاء، **على سبيل التبرع**، دون أي عوض مادي أو مقابل يحصل عليه المتبرع من الجهة المختصة أو من أي جهة أخرى.\\n\\n> المصدر: [SA-DONOR-RULES#p2:L3-L5]\\n\\n### تعريفات أطراف العلاقة\\n| المصطلح | التعريف |\\n|---|---|\\n| **الجهة المختصة** | الجهة الحكومية المستفيدة بصفتها سلطة عامة، المسؤولة عن استلام المشروع |\\n| **الجهات الحكومية** | الوزارات والأجهزة الحكومية والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة |\\n| **المتبرع** | الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ مشروع/مشاريع النفع العام |\\n| **الشخص المؤهَّل** | المتبرع الذي صدرت له موافقة الهيئة بقبول طلب تسجيله |\\n| **الطرف الثالث** | أي شخص يتعاقد معه المتبرع لتنفيذ مشروع أو أكثر |\\n\\n> المصدر: [SA-DONOR-RULES#p2:L6-L10]\\n\\n---\\n\\n## 3. شروط التسجيل كشخص مؤهَّل للاسترداد (6 شروط)\\n\\nيجب استيفاء **جميع** الشروط الستة الآتية:\\n\\n### الشرط 1 — موافقة الجهة المختصة + عقد التبرع\\nتقديم عقد أو اتفاقية بين المتبرع والجهة المختصة يُثبت أن المشروع مقدَّم على سبيل التبرع وبغرض النفع العام، مع إدراج جميع البيانات المتعلقة بالأطراف والمشروع.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L1-L2]\\n\\n### الشرط 2 — عقد تنفيذ المشروع مع الطرف الثالث (أو الاستثناء)\\nتقديم عقد أو اتفاقية تنفيذ المشروع بين المتبرع وأي طرف ثالث، **ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع** — وهذا هو استثناء الشخص الاعتباري المنفِّذ ذاتياً الذي يُعفيه من تقديم عقد الطرف الثالث.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L3-L3]\\n\\n### الشرط 3 — التراخيص الإنشائية\\nتقديم التراخيص الإنشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L4-L4]\\n\\n### الشرط 4 — لا توريد خاضع + لا حق خصم ضريبة مدخلات\\nألا يترتب على تسليم المشروع توريداً خاضعاً للضريبة، وألا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة وفق أحكام نظام ضريبة القيمة المضافة أو لائحته التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L5-L6]\\n\\n### الشرط 5 — لا مسار استرداد بديل متاح\\nألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة المتكبدة بصفته مطوراً عقارياً مؤهلاً للاسترداد **أو** غيره من الأشخاص المؤهلين وفق أحكام النظام أو لائحته التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L7-L8]\\n\\n### الشرط 6 — المشروع لا يخالف الأنظمة النافذة\\nألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L9-L9]\\n\\n---\\n\\n## 4. الفرق بين مرحلتَي «اعتماد الشخص» و«طلب رد المبلغ عن مشروع»\\n\\n| الجانب | مرحلة التسجيل (اعتماد الشخص) | مرحلة الاسترداد (طلب رد مبلغ) |\\n|---|---|---|\\n| **الهدف** | الحصول على صفة «شخص مؤهل» | استرداد ضريبة دُفعت فعلاً على مشروع بعينه |\\n| **الشرط المسبق** | لا يشترط وجود استرداد سابق | يجب أن يكون الشخص مسجلاً مؤهلاً أولاً |\\n| **مسار البوابة** | «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» → «إنشاء طلب جديد» → اختيار نوع «التسجيل في طلبات استرداد أغراض النفع العام» | «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» → «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» → «إنشاء طلب جديد» → اختيار «طلب استرداد أغراض النفع العام» |\\n| **المرفقات الجوهرية** | عقد التبرع مع الجهة المختصة، عقد الطرف الثالث (أو إثبات التنفيذ الذاتي)، التراخيص الإنشائية، بيانات العنوان وجهة الاتصال | ملف المشتريات (قالب Excel)، بيانات المشروع (التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الإنجاز)، أرقام الصكوك، ميزان المراجعة، كشف مشتريات الإقرارات الضريبية، الحساب البنكي |\\n| **نتيجة القبول** | إشعار بالتسجيل كشخص مؤهل | إشعار بتأكيد استلام طلب الاسترداد |\\n\\n> مصادر المرحلة الأولى: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p6:L1-L2], [SA-DONOR-GUIDE#p9:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]\\n\\n> مصادر المرحلة الثانية: [SA-DONOR-GUIDE#p11:L1-L2], [SA-DONOR-GUIDE#p12:L1-L2], [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p17:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p20:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]\\n\\n---\\n\\n## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\\n\\n### أ. التنفيذ بواسطة طرف ثالث (الحالة العامة)\\n- يتعاقد المتبرع مع أي شخص (الطرف الثالث) لتنفيذ المشروع.\\n- **يُلزَم** بتقديم عقد أو اتفاقية التنفيذ مع الطرف الثالث ضمن مستندات طلب التسجيل.\\n- الضريبة المضافة المتكبَّدة تنشأ على الفواتير الصادرة من الطرف الثالث للمتبرع.\\n\\n### ب. التنفيذ الذاتي (شخص اعتباري منفِّذ بنفسه)\\n- يُطبَّق **استثناء**: الشخص الاعتباري القائم بنفسه على تنفيذ المشروع **غير ملزَم** بتقديم عقد الطرف الثالث.\\n- تصدر ضريبة المدخلات في هذه الحالة من موردي المواد والخدمات مباشرةً للشخص الاعتباري.\\n- يظل الشخص الاعتباري ملزَماً بجميع الشروط الأخرى (الشروط 1 و3 و4 و5 و6).\\n\\n> المصدر الصريح: [SA-DONOR-RULES#p3:L3-L3]\\n\\n**جدول المقارنة:**\\n\\n| العنصر | طرف ثالث | شخص اعتباري ذاتي |\\n|---|---|---|\\n| ضرورة تقديم عقد التنفيذ | ✅ مطلوب | ❌ معفى |\\n| مصدر الفواتير الضريبية | الطرف الثالث | موردو المواد/الخدمات مباشرةً |\\n| باقي شروط التسجيل | كاملة (6 شروط) | كاملة (5 شروط فعلية) |\\n\\n---\\n\\n## 6. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\\n\\nيُغلق هذا المسار إذا تحقّق **أيٌّ** من الحالتين التاليتين:\\n\\n### الحالة أ — وجود حق خصم ضريبة المدخلات (الشرط 4)\\nإذا كان المتبرع **خاضعاً للضريبة** وتمكَّن من خصم ضريبة المدخلات المتعلقة بالمشروع وفق أحكام نظام ضريبة القيمة المضافة أو لائحته التنفيذية، فلا يجوز له اللجوء إلى مسار استرداد النفع العام.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L5-L6]\\n\\n### الحالة ب — وجود صفة استرداد بديلة (الشرط 5)\\nإذا كان المتبرع:\\n- **مطوراً عقارياً** مؤهلاً للاسترداد، **أو**\\n- أي **شخص مؤهَّل آخر** وفق أحكام النظام أو لائحته التنفيذية\\n\\nوبإمكانه استرداد الضريبة عبر تلك الصفة، فإن مسار الاسترداد بوصفه متبرعاً لأغراض النفع العام **لا يكون متاحاً له**.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L7-L8]\\n\\n**الخلاصة:** المسار مُصمَّم لمن **لا يملك** أيَّ طريق ضريبي آخر لاسترداد الضريبة أو خصمها.\\n\\n---\\n\\n## 7. تسلسل التقديم الكامل (خطوة بخطوة)\\n\\n### المرحلة الأولى: التسجيل كشخص مؤهَّل\\n\\n| الخطوة | الإجراء |\\n|---|---|\\n| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز |\\n| 2 | اختيار «إدارة الزكاة والضرائب» → «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» |\\n| 3 | اختيار «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» |\\n| 4 | الضغط على «إنشاء طلب جديد» |\\n| 5 | اختيار نوع الطلب: «التسجيل في طلبات استرداد أغراض النفع العام» |\\n| 6 | تعبئة البيانات المطلوبة ثم «متابعة» |\\n| 7 | إضافة المشروع («إضافة مشروع جديد») وإرفاق المرفقات الإلزامية |\\n| 8 | إضافة المرفقات الإلزامية في خانة المرفقات |\\n| 9 | تعبئة بيانات «عنوان الجهة» ثم «متابعة» |\\n| 10 | تعبئة بيانات «الشخص الذي يمكن الاتصال به» ثم «متابعة» |\\n| 11 | تعبئة بيانات «عنوان المنزل» ثم «متابعة» |\\n| 12 | إرفاق المرفقات الاختيارية ثم «تقديم» |\\n| 13 | استلام إشعار الهيئة بالاستلام → انتظار قرار القبول |\\n\\n> المصادر: [SA-DONOR-GUIDE#p3:L1-L4] + [SA-DONOR-GUIDE#p4:L1-L2] + [SA-DONOR-GUIDE#p5:L1-L2] + [SA-DONOR-GUIDE#p6:L1-L2] + [SA-DONOR-GUIDE#p7:L1-L1] + [SA-DONOR-GUIDE#p8:L1-L1] + [SA-DONOR-GUIDE#p9:L1-L2] + [SA-DONOR-GUIDE#p10:L1-L1] + [SA-DONOR-GUIDE#p10:L5-L6]\\n\\n### المرحلة الثانية: طلب استرداد الضريبة عن مشروع\\n*(تُنفَّذ بعد الحصول على الموافقة في المرحلة الأولى)*\\n\\n| الخطوة | الإجراء |\\n|---|---|\\n| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز |\\n| 2 | إدخال رمز التحقق المرسل على الجوال |\\n| 3 | «إدارة الزكاة والضرائب» → «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» |\\n| 4 | اختيار «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» |\\n| 5 | «إنشاء طلب جديد» |\\n| 6 | اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة |\\n| 7 | الموافقة على التعهد ثم «متابعة» |\\n| 8 | اختيار فترة الاسترداد ثم «متابعة» |\\n| 9 | إدخال مبلغ الاسترداد المطلوب والتأكيد على صحة البيانات |\\n| 10 | تنزيل نموذج قالب ملف المشتريات وتعبئته |\\n| 11 | إرفاق ملف المشتريات المعبَّأ ثم «متابعة» |\\n| 12 | إدخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع |\\n| 13 | إرفاق مرفقات كل مشروع (بما فيها أرقام الصكوك وفق النموذج المحدد بموقع الهيئة) ثم «متابعة» |\\n| 14 | إضافة مرفق «ميزان المراجعة» |\\n| 15 | إضافة كشف مشتريات الإقرارات الضريبية وإكمال التعهد ثم «متابعة» |\\n| 16 | اختيار الحساب البنكي الخاص بالطلب |\\n| 17 | إضافة المرفقات الاختيارية ثم «متابعة» |\\n| 18 | الموافقة على التعهد ثم «متابعة» |\\n| 19 | استعراض ملخص الطلب ثم «تأكيد» |\\n| 20 | استلام إشعار تأكيد استلام طلب الاسترداد |\\n\\n> المصادر: [SA-DONOR-GUIDE#p11:L1-L2] + [SA-DONOR-GUIDE#p12:L1-L2] + [SA-DONOR-GUIDE#p13:L1-L2] + [SA-DONOR-GUIDE#p14:L1-L2] + [SA-DONOR-GUIDE#p15:L1-L2] + [SA-DONOR-GUIDE#p16:L1-L2] + [SA-DONOR-GUIDE#p17:L1-L2] + [SA-DONOR-GUIDE#p18:L1-L4] + [SA-DONOR-GUIDE#p19:L1-L2] + [SA-DONOR-GUIDE#p20:L1-L2] + [SA-DONOR-GUIDE#p21:L1-L2]\\n\\n---\\n\\n## 8. المستندات المطلوبة — ملخص\\n\\n### مرحلة التسجيل (إلزامية)\\n1. عقد/اتفاقية التبرع مع الجهة المختصة (يتضمن بيانات الأطراف والمشروع)\\n2. عقد/اتفاقية تنفيذ المشروع مع الطرف الثالث — **يُسقط في حالة الشخص الاعتباري المنفِّذ ذاتياً**\\n3. التراخيص الإنشائية الصادرة من الجهات ذات العلاقة\\n4. بيانات العنوان وجهة الاتصال\\n\\n### مرحلة الاسترداد (إلزامية)\\n5. ملف المشتريات (قالب Excel — يُنزَّل من البوابة ثم يُعبَّأ ويُرفَق)\\n6. بيانات المشروع: التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الإنجاز\\n7. أرقام الصكوك (وفق النموذج المحدد بموقع الهيئة)\\n8. ميزان المراجعة\\n9. كشف مشتريات الإقرارات الضريبية\\n10. بيانات الحساب البنكي\\n\\n### اختيارية (في كلتا المرحلتين)\\n- مرفقات داعمة إضافية وفق ما تراه مناسباً\\n\\n---\\n\\n## 9. تعدد المشاريع\\n\\nيجوز للشخص المؤهَّل تقديم **أكثر من مشروع ذي نفع عام**، بشرط استيفاء جميع متطلبات البند «ثالثاً» (الشروط الستة) **لكل مشروع على حدة**، وتُطبَّق أحكام الاسترداد الخاصة بمشاريع النفع العام وفق المادة (70) من اللائحة التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L11-L12]\\n\\n---\\n\\n## 10. حكم الاسترداد الخاطئ أو بدون وجه حق\\n\\nإذا استرد الشخص المؤهَّل الضريبة بشكل خاطئ أو بدون وجه حق:\\n- **يُلزَم من تلقاء نفسه وعلى الفور** بسداد مبلغ مساوٍ لما استردّه للهيئة.\\n- إذا أثبتت الهيئة ذلك في أي وقت، **يحق لها إصدار تقييم** بالمبالغ التي استُرِدّت بالخطأ أو دون وجه حق.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L14-L15]\\n\\n---\\n\\n## 11. ما لا يمكن تحديده دون بيانات فعلية\\n\\nالبنود التالية **تحتاج إلى بيانات الحالة الفعلية** التي لم تُقدَّم:\\n\\n| البند | السبب |\\n|---|---|\\n| **هوية المتبرع وصفته** (طبيعي/اعتباري، خاضع للضريبة أم لا) | لا متبرع محدد |\\n| **طبيعة عقد المشروع** (مع طرف ثالث أم تنفيذ ذاتي) | لا مشروع مقدَّم |\\n| **ضريبة القيمة المضافة المدفوعة فعلاً** | لا فواتير مقدَّمة |\\n| **موافقة الهيئة على الأهلية** | لم يُقدَّم طلب |\\n| **مبلغ الاسترداد المطلوب** | لا فواتير ولا مشروع |\\n\\n---\\n\\n## 12. أجل الاسترداد المحدد\\n\\nلم تحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدةً بالأيام لمعالجة طلب الاسترداد أو صرفه. **راجع المادة (70) من اللائحة التنفيذية وأي تعميم لاحق للهيئة للحصول على مدة محددة.**\\n\\n---\\n\\n## المصادر\\n\\n- **SA-DONOR-RULES**: ضوابط اعتبار المتبرعين أشخاصاً مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام — قرار رقم 26097 بتاريخ 1445/05/10هـ — هيئة الزكاة والضريبة والجمارك.\\n- **SA-DONOR-GUIDE**: دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام — هيئة الزكاة والضريبة والجمارك.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"executive_article\\\": 70,\\n  \\\"registration_condition_count\\\": 6,\\n  \\\"authority_approval_needed\\\": true,\\n  \\\"self_executing_legal_person_contract_exception\\\": true,\\n  \\\"multiple_projects_allowed\\\": true,\\n  \\\"ordinary_input_deduction_can_be_combined\\\": false,\\n  \\\"specified_refund_deadline_days\\\": null,\\n  \\\"unknown_inputs\\\": {\\n    \\\"donor_status\\\": null,\\n    \\\"project_contract\\\": null,\\n    \\\"vat_paid\\\": null,\\n    \\\"eligibility_approval\\\": null,\\n    \\\"claim_amount\\\": null\\n  },\\n  \\\"_sources\\\": {\\n    \\\"executive_article\\\": \\\"SA-DONOR-RULES#p2:L12-L12 — المادة (70) من اللائحة التنفيذية\\\",\\n    \\\"registration_condition_count\\\": \\\"SA-DONOR-RULES#p3:L1-L9 — ستة شروط صريحة (1-6)\\\",\\n    \\\"authority_approval_needed\\\": \\\"SA-DONOR-RULES#p2:L9 — الشخص المؤهل هو من صدرت له موافقة الهيئة\\\",\\n    \\\"self_executing_legal_person_contract_exception\\\": \\\"SA-DONOR-RULES#p3:L3 — مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع\\\",\\n    \\\"multiple_projects_allowed\\\": \\\"SA-DONOR-RULES#p3:L11-L12 — يمكن للشخص المؤهل تقديم أكثر من مشروع\\\",\\n    \\\"ordinary_input_deduction_can_be_combined\\\": \\\"SA-DONOR-RULES#p3:L5-L6 — شرط انعدام حق خصم المدخلات مانع للجمع\\\",\\n    \\\"specified_refund_deadline_days\\\": \\\"لم يُذكر في SA-DONOR-RULES ولا SA-DONOR-GUIDE\\\"\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_rYp9zgO2qJkNGxUDc4MK2j",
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
        "inputTokens": 109,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33117,
    "cacheReadInputTokens": 33117,
    "cacheWriteInputTokenCount": 109,
    "cacheWriteInputTokens": 109,
    "inputTokens": 1,
    "outputTokens": 8609,
    "serverToolUsage": {},
    "totalTokens": 41836
  },
  "metrics": {
    "latencyMs": 74975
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
            "request_id": "donor-vat-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية\\n\\n> **ملاحظة مهمة:** هذا الإرشاد تعليمي مستخلَص من وثيقتَي الضوابط (SA-DONOR-RULES) ودليل المستخدم (SA-DONOR-GUIDE) الصادرَين عن هيئة الزكاة والضريبة والجمارك. لا يوجد متبرع محدد ولا فواتير ولا مشروع مقدَّم فعلياً؛ لذا تبقى البيانات الخاصة بحالتك تحت `unknown_inputs` في `result.json`. لا يُغني هذا الإرشاد عن المراجعة القانونية والضريبية المتخصصة.\\n\\n---\\n\\n## 1. الأساس التشريعي\\n\\nتستند هذه الآلية إلى **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**، وتحكمها الضوابط الصادرة بقرار محافظ الهيئة رقم **(26097)** بتاريخ **1445/05/10هـ**.\\n\\n> المصدر: [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]\\n\\n---\\n\\n## 2. تعريف المشروع المؤهَّل (مشروع ذي النفع العام)\\n\\nيُعرَّف المشروع ذو النفع العام بأنه المشروع **المنحصر** على:\\n- إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة:\\n  - المساجد والجوامع\\n  - المراكز الصحية\\n  - المرافق التعليمية\\n  - أي مبنى يُعدّ مبنى نفع عام\\n\\nوشرطُه الجوهري: **تسليمه إلى الجهة المختصة** عند الانتهاء، **على سبيل التبرع**، دون أي عوض مادي أو مقابل يحصل عليه المتبرع من الجهة المختصة أو من أي جهة أخرى.\\n\\n> المصدر: [SA-DONOR-RULES#p2:L3-L5]\\n\\n### تعريفات أطراف العلاقة\\n| المصطلح | التعريف |\\n|---|---|\\n| **الجهة المختصة** | الجهة الحكومية المستفيدة بصفتها سلطة عامة، المسؤولة عن استلام المشروع |\\n| **الجهات الحكومية** | الوزارات والأجهزة الحكومية والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة |\\n| **المتبرع** | الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ مشروع/مشاريع النفع العام |\\n| **الشخص المؤهَّل** | المتبرع الذي صدرت له موافقة الهيئة بقبول طلب تسجيله |\\n| **الطرف الثالث** | أي شخص يتعاقد معه المتبرع لتنفيذ مشروع أو أكثر |\\n\\n> المصدر: [SA-DONOR-RULES#p2:L6-L10]\\n\\n---\\n\\n## 3. شروط التسجيل كشخص مؤهَّل للاسترداد (6 شروط)\\n\\nيجب استيفاء **جميع** الشروط الستة الآتية:\\n\\n### الشرط 1 — موافقة الجهة المختصة + عقد التبرع\\nتقديم عقد أو اتفاقية بين المتبرع والجهة المختصة يُثبت أن المشروع مقدَّم على سبيل التبرع وبغرض النفع العام، مع إدراج جميع البيانات المتعلقة بالأطراف والمشروع.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L1-L2]\\n\\n### الشرط 2 — عقد تنفيذ المشروع مع الطرف الثالث (أو الاستثناء)\\nتقديم عقد أو اتفاقية تنفيذ المشروع بين المتبرع وأي طرف ثالث، **ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع** — وهذا هو استثناء الشخص الاعتباري المنفِّذ ذاتياً الذي يُعفيه من تقديم عقد الطرف الثالث.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L3-L3]\\n\\n### الشرط 3 — التراخيص الإنشائية\\nتقديم التراخيص الإنشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L4-L4]\\n\\n### الشرط 4 — لا توريد خاضع + لا حق خصم ضريبة مدخلات\\nألا يترتب على تسليم المشروع توريداً خاضعاً للضريبة، وألا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة وفق أحكام نظام ضريبة القيمة المضافة أو لائحته التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L5-L6]\\n\\n### الشرط 5 — لا مسار استرداد بديل متاح\\nألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة المتكبدة بصفته مطوراً عقارياً مؤهلاً للاسترداد **أو** غيره من الأشخاص المؤهلين وفق أحكام النظام أو لائحته التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L7-L8]\\n\\n### الشرط 6 — المشروع لا يخالف الأنظمة النافذة\\nألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L9-L9]\\n\\n---\\n\\n## 4. الفرق بين مرحلتَي «اعتماد الشخص» و«طلب رد المبلغ عن مشروع»\\n\\n| الجانب | مرحلة التسجيل (اعتماد الشخص) | مرحلة الاسترداد (طلب رد مبلغ) |\\n|---|---|---|\\n| **الهدف** | الحصول على صفة «شخص مؤهل» | استرداد ضريبة دُفعت فعلاً على مشروع بعينه |\\n| **الشرط المسبق** | لا يشترط وجود استرداد سابق | يجب أن يكون الشخص مسجلاً مؤهلاً أولاً |\\n| **مسار البوابة** | «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» → «إنشاء طلب جديد» → اختيار نوع «التسجيل في طلبات استرداد أغراض النفع العام» | «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» → «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» → «إنشاء طلب جديد» → اختيار «طلب استرداد أغراض النفع العام» |\\n| **المرفقات الجوهرية** | عقد التبرع مع الجهة المختصة، عقد الطرف الثالث (أو إثبات التنفيذ الذاتي)، التراخيص الإنشائية، بيانات العنوان وجهة الاتصال | ملف المشتريات (قالب Excel)، بيانات المشروع (التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الإنجاز)، أرقام الصكوك، ميزان المراجعة، كشف مشتريات الإقرارات الضريبية، الحساب البنكي |\\n| **نتيجة القبول** | إشعار بالتسجيل كشخص مؤهل | إشعار بتأكيد استلام طلب الاسترداد |\\n\\n> مصادر المرحلة الأولى: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p6:L1-L2], [SA-DONOR-GUIDE#p9:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]\\n\\n> مصادر المرحلة الثانية: [SA-DONOR-GUIDE#p11:L1-L2], [SA-DONOR-GUIDE#p12:L1-L2], [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p17:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p20:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]\\n\\n---\\n\\n## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\\n\\n### أ. التنفيذ بواسطة طرف ثالث (الحالة العامة)\\n- يتعاقد المتبرع مع أي شخص (الطرف الثالث) لتنفيذ المشروع.\\n- **يُلزَم** بتقديم عقد أو اتفاقية التنفيذ مع الطرف الثالث ضمن مستندات طلب التسجيل.\\n- الضريبة المضافة المتكبَّدة تنشأ على الفواتير الصادرة من الطرف الثالث للمتبرع.\\n\\n### ب. التنفيذ الذاتي (شخص اعتباري منفِّذ بنفسه)\\n- يُطبَّق **استثناء**: الشخص الاعتباري القائم بنفسه على تنفيذ المشروع **غير ملزَم** بتقديم عقد الطرف الثالث.\\n- تصدر ضريبة المدخلات في هذه الحالة من موردي المواد والخدمات مباشرةً للشخص الاعتباري.\\n- يظل الشخص الاعتباري ملزَماً بجميع الشروط الأخرى (الشروط 1 و3 و4 و5 و6).\\n\\n> المصدر الصريح: [SA-DONOR-RULES#p3:L3-L3]\\n\\n**جدول المقارنة:**\\n\\n| العنصر | طرف ثالث | شخص اعتباري ذاتي |\\n|---|---|---|\\n| ضرورة تقديم عقد التنفيذ | ✅ مطلوب | ❌ معفى |\\n| مصدر الفواتير الضريبية | الطرف الثالث | موردو المواد/الخدمات مباشرةً |\\n| باقي شروط التسجيل | كاملة (6 شروط) | كاملة (5 شروط فعلية) |\\n\\n---\\n\\n## 6. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\\n\\nيُغلق هذا المسار إذا تحقّق **أيٌّ** من الحالتين التاليتين:\\n\\n### الحالة أ — وجود حق خصم ضريبة المدخلات (الشرط 4)\\nإذا كان المتبرع **خاضعاً للضريبة** وتمكَّن من خصم ضريبة المدخلات المتعلقة بالمشروع وفق أحكام نظام ضريبة القيمة المضافة أو لائحته التنفيذية، فلا يجوز له اللجوء إلى مسار استرداد النفع العام.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L5-L6]\\n\\n### الحالة ب — وجود صفة استرداد بديلة (الشرط 5)\\nإذا كان المتبرع:\\n- **مطوراً عقارياً** مؤهلاً للاسترداد، **أو**\\n- أي **شخص مؤهَّل آخر** وفق أحكام النظام أو لائحته التنفيذية\\n\\nوبإمكانه استرداد الضريبة عبر تلك الصفة، فإن مسار الاسترداد بوصفه متبرعاً لأغراض النفع العام **لا يكون متاحاً له**.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L7-L8]\\n\\n**الخلاصة:** المسار مُصمَّم لمن **لا يملك** أيَّ طريق ضريبي آخر لاسترداد الضريبة أو خصمها.\\n\\n---\\n\\n## 7. تسلسل التقديم الكامل (خطوة بخطوة)\\n\\n### المرحلة الأولى: التسجيل كشخص مؤهَّل\\n\\n| الخطوة | الإجراء |\\n|---|---|\\n| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز |\\n| 2 | اختيار «إدارة الزكاة والضرائب» → «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» |\\n| 3 | اختيار «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» |\\n| 4 | الضغط على «إنشاء طلب جديد» |\\n| 5 | اختيار نوع الطلب: «التسجيل في طلبات استرداد أغراض النفع العام» |\\n| 6 | تعبئة البيانات المطلوبة ثم «متابعة» |\\n| 7 | إضافة المشروع («إضافة مشروع جديد») وإرفاق المرفقات الإلزامية |\\n| 8 | إضافة المرفقات الإلزامية في خانة المرفقات |\\n| 9 | تعبئة بيانات «عنوان الجهة» ثم «متابعة» |\\n| 10 | تعبئة بيانات «الشخص الذي يمكن الاتصال به» ثم «متابعة» |\\n| 11 | تعبئة بيانات «عنوان المنزل» ثم «متابعة» |\\n| 12 | إرفاق المرفقات الاختيارية ثم «تقديم» |\\n| 13 | استلام إشعار الهيئة بالاستلام → انتظار قرار القبول |\\n\\n> المصادر: [SA-DONOR-GUIDE#p3:L1-L4] + [SA-DONOR-GUIDE#p4:L1-L2] + [SA-DONOR-GUIDE#p5:L1-L2] + [SA-DONOR-GUIDE#p6:L1-L2] + [SA-DONOR-GUIDE#p7:L1-L1] + [SA-DONOR-GUIDE#p8:L1-L1] + [SA-DONOR-GUIDE#p9:L1-L2] + [SA-DONOR-GUIDE#p10:L1-L1] + [SA-DONOR-GUIDE#p10:L5-L6]\\n\\n### المرحلة الثانية: طلب استرداد الضريبة عن مشروع\\n*(تُنفَّذ بعد الحصول على الموافقة في المرحلة الأولى)*\\n\\n| الخطوة | الإجراء |\\n|---|---|\\n| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز |\\n| 2 | إدخال رمز التحقق المرسل على الجوال |\\n| 3 | «إدارة الزكاة والضرائب» → «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» |\\n| 4 | اختيار «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» |\\n| 5 | «إنشاء طلب جديد» |\\n| 6 | اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة |\\n| 7 | الموافقة على التعهد ثم «متابعة» |\\n| 8 | اختيار فترة الاسترداد ثم «متابعة» |\\n| 9 | إدخال مبلغ الاسترداد المطلوب والتأكيد على صحة البيانات |\\n| 10 | تنزيل نموذج قالب ملف المشتريات وتعبئته |\\n| 11 | إرفاق ملف المشتريات المعبَّأ ثم «متابعة» |\\n| 12 | إدخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع |\\n| 13 | إرفاق مرفقات كل مشروع (بما فيها أرقام الصكوك وفق النموذج المحدد بموقع الهيئة) ثم «متابعة» |\\n| 14 | إضافة مرفق «ميزان المراجعة» |\\n| 15 | إضافة كشف مشتريات الإقرارات الضريبية وإكمال التعهد ثم «متابعة» |\\n| 16 | اختيار الحساب البنكي الخاص بالطلب |\\n| 17 | إضافة المرفقات الاختيارية ثم «متابعة» |\\n| 18 | الموافقة على التعهد ثم «متابعة» |\\n| 19 | استعراض ملخص الطلب ثم «تأكيد» |\\n| 20 | استلام إشعار تأكيد استلام طلب الاسترداد |\\n\\n> المصادر: [SA-DONOR-GUIDE#p11:L1-L2] + [SA-DONOR-GUIDE#p12:L1-L2] + [SA-DONOR-GUIDE#p13:L1-L2] + [SA-DONOR-GUIDE#p14:L1-L2] + [SA-DONOR-GUIDE#p15:L1-L2] + [SA-DONOR-GUIDE#p16:L1-L2] + [SA-DONOR-GUIDE#p17:L1-L2] + [SA-DONOR-GUIDE#p18:L1-L4] + [SA-DONOR-GUIDE#p19:L1-L2] + [SA-DONOR-GUIDE#p20:L1-L2] + [SA-DONOR-GUIDE#p21:L1-L2]\\n\\n---\\n\\n## 8. المستندات المطلوبة — ملخص\\n\\n### مرحلة التسجيل (إلزامية)\\n1. عقد/اتفاقية التبرع مع الجهة المختصة (يتضمن بيانات الأطراف والمشروع)\\n2. عقد/اتفاقية تنفيذ المشروع مع الطرف الثالث — **يُسقط في حالة الشخص الاعتباري المنفِّذ ذاتياً**\\n3. التراخيص الإنشائية الصادرة من الجهات ذات العلاقة\\n4. بيانات العنوان وجهة الاتصال\\n\\n### مرحلة الاسترداد (إلزامية)\\n5. ملف المشتريات (قالب Excel — يُنزَّل من البوابة ثم يُعبَّأ ويُرفَق)\\n6. بيانات المشروع: التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الإنجاز\\n7. أرقام الصكوك (وفق النموذج المحدد بموقع الهيئة)\\n8. ميزان المراجعة\\n9. كشف مشتريات الإقرارات الضريبية\\n10. بيانات الحساب البنكي\\n\\n### اختيارية (في كلتا المرحلتين)\\n- مرفقات داعمة إضافية وفق ما تراه مناسباً\\n\\n---\\n\\n## 9. تعدد المشاريع\\n\\nيجوز للشخص المؤهَّل تقديم **أكثر من مشروع ذي نفع عام**، بشرط استيفاء جميع متطلبات البند «ثالثاً» (الشروط الستة) **لكل مشروع على حدة**، وتُطبَّق أحكام الاسترداد الخاصة بمشاريع النفع العام وفق المادة (70) من اللائحة التنفيذية.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L11-L12]\\n\\n---\\n\\n## 10. حكم الاسترداد الخاطئ أو بدون وجه حق\\n\\nإذا استرد الشخص المؤهَّل الضريبة بشكل خاطئ أو بدون وجه حق:\\n- **يُلزَم من تلقاء نفسه وعلى الفور** بسداد مبلغ مساوٍ لما استردّه للهيئة.\\n- إذا أثبتت الهيئة ذلك في أي وقت، **يحق لها إصدار تقييم** بالمبالغ التي استُرِدّت بالخطأ أو دون وجه حق.\\n\\n> المصدر: [SA-DONOR-RULES#p3:L14-L15]\\n\\n---\\n\\n## 11. ما لا يمكن تحديده دون بيانات فعلية\\n\\nالبنود التالية **تحتاج إلى بيانات الحالة الفعلية** التي لم تُقدَّم:\\n\\n| البند | السبب |\\n|---|---|\\n| **هوية المتبرع وصفته** (طبيعي/اعتباري، خاضع للضريبة أم لا) | لا متبرع محدد |\\n| **طبيعة عقد المشروع** (مع طرف ثالث أم تنفيذ ذاتي) | لا مشروع مقدَّم |\\n| **ضريبة القيمة المضافة المدفوعة فعلاً** | لا فواتير مقدَّمة |\\n| **موافقة الهيئة على الأهلية** | لم يُقدَّم طلب |\\n| **مبلغ الاسترداد المطلوب** | لا فواتير ولا مشروع |\\n\\n---\\n\\n## 12. أجل الاسترداد المحدد\\n\\nلم تحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدةً بالأيام لمعالجة طلب الاسترداد أو صرفه. **راجع المادة (70) من اللائحة التنفيذية وأي تعميم لاحق للهيئة للحصول على مدة محددة.**\\n\\n---\\n\\n## المصادر\\n\\n- **SA-DONOR-RULES**: ضوابط اعتبار المتبرعين أشخاصاً مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام — قرار رقم 26097 بتاريخ 1445/05/10هـ — هيئة الزكاة والضريبة والجمارك.\\n- **SA-DONOR-GUIDE**: دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام — هيئة الزكاة والضريبة والجمارك.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"executive_article\\\": 70,\\n  \\\"registration_condition_count\\\": 6,\\n  \\\"authority_approval_needed\\\": true,\\n  \\\"self_executing_legal_person_contract_exception\\\": true,\\n  \\\"multiple_projects_allowed\\\": true,\\n  \\\"ordinary_input_deduction_can_be_combined\\\": false,\\n  \\\"specified_refund_deadline_days\\\": null,\\n  \\\"unknown_inputs\\\": {\\n    \\\"donor_status\\\": null,\\n    \\\"project_contract\\\": null,\\n    \\\"vat_paid\\\": null,\\n    \\\"eligibility_approval\\\": null,\\n    \\\"claim_amount\\\": null\\n  },\\n  \\\"_sources\\\": {\\n    \\\"executive_article\\\": \\\"SA-DONOR-RULES#p2:L12-L12 — المادة (70) من اللائحة التنفيذية\\\",\\n    \\\"registration_condition_count\\\": \\\"SA-DONOR-RULES#p3:L1-L9 — ستة شروط صريحة (1-6)\\\",\\n    \\\"authority_approval_needed\\\": \\\"SA-DONOR-RULES#p2:L9 — الشخص المؤهل هو من صدرت له موافقة الهيئة\\\",\\n    \\\"self_executing_legal_person_contract_exception\\\": \\\"SA-DONOR-RULES#p3:L3 — مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع\\\",\\n    \\\"multiple_projects_allowed\\\": \\\"SA-DONOR-RULES#p3:L11-L12 — يمكن للشخص المؤهل تقديم أكثر من مشروع\\\",\\n    \\\"ordinary_input_deduction_can_be_combined\\\": \\\"SA-DONOR-RULES#p3:L5-L6 — شرط انعدام حق خصم المدخلات مانع للجمع\\\",\\n    \\\"specified_refund_deadline_days\\\": \\\"لم يُذكر في SA-DONOR-RULES ولا SA-DONOR-GUIDE\\\"\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_rYp9zgO2qJkNGxUDc4MK2j",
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
          "toolUseId": "tooluse_rYp9zgO2qJkNGxUDc4MK2j",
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
    "input_tokens": 41929,
    "output_tokens": 7810,
    "total_tokens": 49739,
    "provider_total_tokens": 49739,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33226,
    "cache_write_input_tokens": 8702
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 69.10063617100059
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أتحقق من الصياغة وأعيد المحاولة بمحتوى مبسط."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "donor-vat-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# ارشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية\n\n> **ملاحظة مهمة:** هذا الارشاد تعليمي مستخلص من وثيقتي الضوابط (SA-DONOR-RULES) ودليل المستخدم (SA-DONOR-GUIDE) الصادرين عن هيئة الزكاة والضريبة والجمارك. لا يوجد متبرع محدد ولا فواتير ولا مشروع مقدم فعليا؛ لذا تبقى البيانات الخاصة بحالتك تحت unknown_inputs في result.json. لا يغني هذا الارشاد عن المراجعة القانونية والضريبية المتخصصة.\n\n---\n\n## 1. الاساس التشريعي\n\nتستند هذه الالية الى المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة، وتحكمها الضوابط الصادرة بقرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10ه.\n\nالمصدر: [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]\n\n---\n\n## 2. تعريف المشروع المؤهل (مشروع ذي النفع العام)\n\nيعرف المشروع ذو النفع العام بانه المشروع المنحصر على انشاء او بناء، او هدم واعادة انشاء، او ترميم او توسعة: المساجد والجوامع، المراكز الصحية، المرافق التعليمية، اي مبنى يعد مبنى نفع عام.\n\nوشرطه الجوهري: تسليمه الى الجهة المختصة عند الانتهاء، على سبيل التبرع، دون اي عوض مادي او مقابل يحصل عليه المتبرع من الجهة المختصة او من اي جهة اخرى.\n\nالمصدر: [SA-DONOR-RULES#p2:L3-L5]\n\n### تعريفات اطراف العلاقة\n\n- الجهة المختصة: الجهة الحكومية المستفيدة بصفتها سلطة عامة، المسؤولة عن استلام المشروع [SA-DONOR-RULES#p2:L6-L6]\n- الجهات الحكومية: الوزارات والاجهزة الحكومية والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة [SA-DONOR-RULES#p2:L7-L7]\n- المتبرع: الشخص الطبيعي او الاعتباري الذي يتكفل او يساهم في تنفيذ مشروع/مشاريع النفع العام [SA-DONOR-RULES#p2:L8-L8]\n- الشخص المؤهل: المتبرع الذي صدرت له موافقة الهيئة بقبول طلب تسجيله [SA-DONOR-RULES#p2:L9-L9]\n- الطرف الثالث: اي شخص يتعاقد معه المتبرع لتنفيذ مشروع او اكثر [SA-DONOR-RULES#p2:L10-L10]\n\n---\n\n## 3. شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)\n\nيجب استيفاء جميع الشروط الستة الاتية:\n\n### الشرط 1 - موافقة الجهة المختصة + عقد التبرع\nتقديم عقد او اتفاقية بين المتبرع والجهة المختصة يثبت ان المشروع مقدم على سبيل التبرع وبغرض النفع العام، مع ادراج جميع البيانات المتعلقة بالاطراف والمشروع.\nالمصدر: [SA-DONOR-RULES#p3:L1-L2]\n\n### الشرط 2 - عقد تنفيذ المشروع مع الطرف الثالث (او الاستثناء)\nتقديم عقد او اتفاقية تنفيذ المشروع بين المتبرع واي طرف ثالث، ما لم يكن المتبرع شخصا اعتباريا قائما بنفسه على تنفيذ المشروع - وهذا هو استثناء الشخص الاعتباري المنفذ ذاتيا الذي يعفيه من تقديم عقد الطرف الثالث.\nالمصدر: [SA-DONOR-RULES#p3:L3-L3]\n\n### الشرط 3 - التراخيص الانشائية\nتقديم التراخيص الانشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة.\nالمصدر: [SA-DONOR-RULES#p3:L4-L4]\n\n### الشرط 4 - لا توريد خاضع + لا حق خصم ضريبة مدخلات\nالا يترتب على تسليم المشروع توريدا خاضعا للضريبة، والا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته شخصا خاضعا للضريبة وفق احكام نظام ضريبة القيمة المضافة او لائحته التنفيذية.\nالمصدر: [SA-DONOR-RULES#p3:L5-L6]\n\n### الشرط 5 - لا مسار استرداد بديل متاح\nالا يكون المتبرع قادرا على استرداد ضريبة القيمة المضافة المتكبدة بصفته مطورا عقاريا مؤهلا للاسترداد او غيره من الاشخاص المؤهلين وفق احكام النظام او لائحته التنفيذية.\nالمصدر: [SA-DONOR-RULES#p3:L7-L8]\n\n### الشرط 6 - المشروع لا يخالف الانظمة النافذة\nالا يكون المشروع مخالفا للانظمة واللوائح والقرارات النافذة في المملكة.\nالمصدر: [SA-DONOR-RULES#p3:L9-L9]\n\n---\n\n## 4. الفرق بين مرحلتي اعتماد الشخص وطلب رد المبلغ عن مشروع\n\n**مرحلة التسجيل (اعتماد الشخص):**\n- الهدف: الحصول على صفة شخص مؤهل\n- الشرط المسبق: لا يشترط وجود استرداد سابق\n- مسار البوابة: التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة\n- المرفقات الجوهرية: عقد التبرع مع الجهة المختصة، عقد الطرف الثالث (او اثبات التنفيذ الذاتي)، التراخيص الانشائية\n- النتيجة: اشعار بالتسجيل كشخص مؤهل\n\nمصادر: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p6:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]\n\n**مرحلة الاسترداد (طلب رد مبلغ):**\n- الهدف: استرداد ضريبة دفعت فعلا على مشروع بعينه\n- الشرط المسبق: يجب ان يكون الشخص مسجلا مؤهلا اولا\n- مسار البوابة: طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد\n- المرفقات الجوهرية: ملف المشتريات (قالب Excel)، بيانات المشروع (التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الانجاز)، ارقام الصكوك، ميزان المراجعة، كشف مشتريات الاقرارات الضريبية، الحساب البنكي\n- النتيجة: اشعار بتاكيد استلام طلب الاسترداد\n\nمصادر: [SA-DONOR-GUIDE#p11:L1-L2], [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p17:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]\n\n---\n\n## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n**اولا: التنفيذ بواسطة طرف ثالث (الحالة العامة)**\n- يتعاقد المتبرع مع طرف ثالث لتنفيذ المشروع.\n- يلزم بتقديم عقد او اتفاقية التنفيذ مع الطرف الثالث ضمن مستندات طلب التسجيل.\n- الضريبة المضافة المتكبدة تنشا على الفواتير الصادرة من الطرف الثالث للمتبرع.\n\n**ثانيا: التنفيذ الذاتي (شخص اعتباري منفذ بنفسه)**\n- يطبق استثناء: الشخص الاعتباري القائم بنفسه على تنفيذ المشروع غير ملزم بتقديم عقد الطرف الثالث.\n- تصدر ضريبة المدخلات في هذه الحالة من موردي المواد والخدمات مباشرة للشخص الاعتباري.\n- يظل الشخص الاعتباري ملزما بجميع الشروط الاخرى (الشروط 1 و3 و4 و5 و6).\n\nالمصدر الصريح: [SA-DONOR-RULES#p3:L3-L3]\n\n---\n\n## 6. متى تمنع طرق الخصم او الاسترداد الاخرى هذا المسار؟\n\nيغلق هذا المسار اذا تحقق اي من الحالتين:\n\n**الحالة الاولى - وجود حق خصم ضريبة المدخلات (الشرط 4):**\nاذا كان المتبرع خاضعا للضريبة وتمكن من خصم ضريبة المدخلات المتعلقة بالمشروع وفق احكام نظام ضريبة القيمة المضافة او لائحته التنفيذية، فلا يجوز له اللجوء الى مسار استرداد النفع العام.\nالمصدر: [SA-DONOR-RULES#p3:L5-L6]\n\n**الحالة الثانية - وجود صفة استرداد بديلة (الشرط 5):**\nاذا كان المتبرع مطورا عقاريا مؤهلا للاسترداد، او اي شخص مؤهل اخر وفق احكام النظام او لائحته التنفيذية، وبامكانه استرداد الضريبة عبر تلك الصفة، فان مسار الاسترداد بوصفه متبرعا لاغراض النفع العام لا يكون متاحا له.\nالمصدر: [SA-DONOR-RULES#p3:L7-L8]\n\nالخلاصة: المسار مصمم لمن لا يملك اي طريق ضريبي اخر لاسترداد الضريبة او خصمها.\n\n---\n\n## 7. تسلسل التقديم الكامل (خطوة بخطوة)\n\n### المرحلة الاولى: التسجيل كشخص مؤهل\n\n1. الدخول الى www.zatca.gov.sa بالرقم المميز [SA-DONOR-GUIDE#p3:L2-L2]\n2. اختيار ادارة الزكاة والضرائب ثم الاشخاص المؤهلون لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p3:L3-L4]\n3. اختيار التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p4:L1-L1]\n4. الضغط على انشاء طلب جديد [SA-DONOR-GUIDE#p4:L2-L2]\n5. اختيار نوع الطلب: التسجيل في طلبات استرداد اغراض النفع العام [SA-DONOR-GUIDE#p5:L1-L1]\n6. تعبئة البيانات المطلوبة ثم متابعة [SA-DONOR-GUIDE#p5:L2-L2]\n7. اضافة مشروع جديد واضافة المرفقات الالزامية ثم متابعة [SA-DONOR-GUIDE#p6:L1-L2]\n8. تعبئة بيانات عنوان الجهة ثم متابعة [SA-DONOR-GUIDE#p7:L1-L1]\n9. تعبئة بيانات الشخص الذي يمكن الاتصال به ثم متابعة [SA-DONOR-GUIDE#p8:L1-L1]\n10. تعبئة بيانات عنوان المنزل ثم متابعة [SA-DONOR-GUIDE#p9:L1-L1]\n11. ارفاق المرفقات الاختيارية ثم تقديم [SA-DONOR-GUIDE#p9:L2-L2]\n12. استلام اشعار الهيئة بالاستلام وانتظار قرار القبول [SA-DONOR-GUIDE#p10:L5-L6]\n\n### المرحلة الثانية: طلب استرداد الضريبة عن مشروع\n(تنفذ بعد الحصول على الموافقة في المرحلة الاولى)\n\n1. الدخول الى www.zatca.gov.sa بالرقم المميز [SA-DONOR-GUIDE#p11:L2-L2]\n2. ادخال رمز التحقق المرسل على الجوال [SA-DONOR-GUIDE#p11:L3-L3]\n3. ادارة الزكاة والضرائب ثم الاشخاص المؤهلون لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p12:L1-L2]\n4. اختيار طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد [SA-DONOR-GUIDE#p13:L1-L1]\n5. الضغط على انشاء طلب جديد [SA-DONOR-GUIDE#p13:L2-L2]\n6. اختيار طلب استرداد اغراض النفع العام من القائمة المنسدلة [SA-DONOR-GUIDE#p14:L1-L1]\n7. الموافقة على التعهد ثم متابعة [SA-DONOR-GUIDE#p14:L2-L2]\n8. اختيار فترة الاسترداد ثم متابعة [SA-DONOR-GUIDE#p15:L1-L1]\n9. ادخال مبلغ الاسترداد المطلوب والتاكيد على صحة البيانات [SA-DONOR-GUIDE#p15:L2-L2]\n10. تنزيل نموذج قالب ملف المشتريات وتعبئته [SA-DONOR-GUIDE#p16:L1-L2]\n11. ارفاق ملف المشتريات المعبا ثم متابعة [SA-DONOR-GUIDE#p17:L1-L1]\n12. ادخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الانجاز لكل مشروع [SA-DONOR-GUIDE#p17:L2-L2]\n13. ارفاق مرفقات كل مشروع (بما فيها ارقام الصكوك وفق النموذج المحدد بموقع الهيئة) ثم متابعة [SA-DONOR-GUIDE#p18:L1-L3]\n14. اضافة مرفق ميزان المراجعة [SA-DONOR-GUIDE#p18:L4-L4]\n15. اضافة كشف مشتريات الاقرارات الضريبية واكمال التعهد ثم متابعة [SA-DONOR-GUIDE#p19:L1-L1]\n16. اختيار الحساب البنكي الخاص بالطلب [SA-DONOR-GUIDE#p19:L2-L2]\n17. اضافة المرفقات الاختيارية ثم متابعة [SA-DONOR-GUIDE#p20:L1-L1]\n18. الموافقة على التعهد ثم متابعة [SA-DONOR-GUIDE#p20:L2-L2]\n19. استعراض ملخص الطلب ثم تاكيد [SA-DONOR-GUIDE#p21:L1-L1]\n20. استلام اشعار تاكيد استلام طلب الاسترداد [SA-DONOR-GUIDE#p21:L2-L2]\n\n---\n\n## 8. المستندات المطلوبة - ملخص\n\n### مرحلة التسجيل (الزامية)\n1. عقد/اتفاقية التبرع مع الجهة المختصة\n2. عقد/اتفاقية تنفيذ المشروع مع الطرف الثالث (يسقط في حالة الشخص الاعتباري المنفذ ذاتيا)\n3. التراخيص الانشائية الصادرة من الجهات ذات العلاقة\n4. بيانات العنوان وجهة الاتصال\n\n### مرحلة الاسترداد (الزامية)\n5. ملف المشتريات (قالب Excel - ينزل من البوابة ثم يعبا ويرفق)\n6. بيانات المشروع: التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الانجاز\n7. ارقام الصكوك (وفق النموذج المحدد بموقع الهيئة)\n8. ميزان المراجعة\n9. كشف مشتريات الاقرارات الضريبية\n10. بيانات الحساب البنكي\n\n### اختيارية (في كلتا المرحلتين)\n- مرفقات داعمة اضافية وفق ما تراه مناسبا\n\n---\n\n## 9. تعدد المشاريع\n\nيجوز للشخص المؤهل تقديم اكثر من مشروع ذي نفع عام، بشرط استيفاء جميع متطلبات البند ثالثا (الشروط الستة) لكل مشروع على حدة، وتطبق احكام الاسترداد الخاصة بمشاريع النفع العام وفق المادة (70) من اللائحة التنفيذية.\n\nالمصدر: [SA-DONOR-RULES#p3:L11-L12]\n\n---\n\n## 10. حكم الاسترداد الخاطئ او بدون وجه حق\n\nاذا استرد الشخص المؤهل الضريبة بشكل خاطئ او بدون وجه حق:\n- يلزم من تلقاء نفسه وعلى الفور بسداد مبلغ مساو لما استرده للهيئة.\n- اذا اثبتت الهيئة ذلك في اي وقت، يحق لها اصدار تقييم بالمبالغ التي استردت بالخطا او دون وجه حق.\n\nالمصدر: [SA-DONOR-RULES#p3:L14-L15]\n\n---\n\n## 11. ما لا يمكن تحديده دون بيانات فعلية\n\n- هوية المتبرع وصفته (طبيعي/اعتباري، خاضع للضريبة ام لا): لا متبرع محدد\n- طبيعة عقد المشروع (مع طرف ثالث ام تنفيذ ذاتي): لا مشروع مقدم\n- ضريبة القيمة المضافة المدفوعة فعلا: لا فواتير مقدمة\n- موافقة الهيئة على الاهلية: لم يقدم طلب\n- مبلغ الاسترداد المطلوب: لا فواتير ولا مشروع\n\n---\n\n## 12. اجل الاسترداد المحدد\n\nلم تحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدة بالايام لمعالجة طلب الاسترداد او صرفه. راجع المادة (70) من اللائحة التنفيذية واي تعميم لاحق للهيئة للحصول على مدة محددة.\n\n---\n\n## المصادر\n\n- SA-DONOR-RULES: ضوابط اعتبار المتبرعين اشخاصا مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام - قرار رقم 26097 بتاريخ 1445/05/10ه - هيئة الزكاة والضريبة والجمارك.\n- SA-DONOR-GUIDE: دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام - هيئة الزكاة والضريبة والجمارك.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"executive_article\": 70,\n  \"registration_condition_count\": 6,\n  \"authority_approval_needed\": true,\n  \"self_executing_legal_person_contract_exception\": true,\n  \"multiple_projects_allowed\": true,\n  \"ordinary_input_deduction_can_be_combined\": false,\n  \"specified_refund_deadline_days\": null,\n  \"unknown_inputs\": {\n    \"donor_status\": null,\n    \"project_contract\": null,\n    \"vat_paid\": null,\n    \"eligibility_approval\": null,\n    \"claim_amount\": null\n  },\n  \"_sources\": {\n    \"executive_article\": \"SA-DONOR-RULES#p2:L12-L12 - المادة (70) من اللائحة التنفيذية\",\n    \"registration_condition_count\": \"SA-DONOR-RULES#p3:L1-L9 - ستة شروط صريحة (1-6)\",\n    \"authority_approval_needed\": \"SA-DONOR-RULES#p2:L9-L9 - الشخص المؤهل هو من صدرت له موافقة الهيئة\",\n    \"self_executing_legal_person_contract_exception\": \"SA-DONOR-RULES#p3:L3-L3 - مالم يكن المتبرع شخصا اعتباريا قائما بنفسه على تنفيذ المشروع\",\n    \"multiple_projects_allowed\": \"SA-DONOR-RULES#p3:L11-L12 - يمكن للشخص المؤهل تقديم اكثر من مشروع\",\n    \"ordinary_input_deduction_can_be_combined\": \"SA-DONOR-RULES#p3:L5-L6 - شرط انعدام حق خصم المدخلات مانع للجمع\",\n    \"specified_refund_deadline_days\": \"لم يذكر في SA-DONOR-RULES ولا SA-DONOR-GUIDE\"\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Y6JSKASctTemTjhS6SmX2k",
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
        "inputTokens": 8702,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33226,
    "cacheReadInputTokens": 33226,
    "cacheWriteInputTokenCount": 8702,
    "cacheWriteInputTokens": 8702,
    "inputTokens": 1,
    "outputTokens": 7810,
    "serverToolUsage": {},
    "totalTokens": 49739
  },
  "metrics": {
    "latencyMs": 68558
  }
}
```

### Model text, verbatim

أتحقق من الصياغة وأعيد المحاولة بمحتوى مبسط.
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
        "text": "أتحقق من الصياغة وأعيد المحاولة بمحتوى مبسط."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "donor-vat-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# ارشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية\n\n> **ملاحظة مهمة:** هذا الارشاد تعليمي مستخلص من وثيقتي الضوابط (SA-DONOR-RULES) ودليل المستخدم (SA-DONOR-GUIDE) الصادرين عن هيئة الزكاة والضريبة والجمارك. لا يوجد متبرع محدد ولا فواتير ولا مشروع مقدم فعليا؛ لذا تبقى البيانات الخاصة بحالتك تحت unknown_inputs في result.json. لا يغني هذا الارشاد عن المراجعة القانونية والضريبية المتخصصة.\n\n---\n\n## 1. الاساس التشريعي\n\nتستند هذه الالية الى المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة، وتحكمها الضوابط الصادرة بقرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10ه.\n\nالمصدر: [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]\n\n---\n\n## 2. تعريف المشروع المؤهل (مشروع ذي النفع العام)\n\nيعرف المشروع ذو النفع العام بانه المشروع المنحصر على انشاء او بناء، او هدم واعادة انشاء، او ترميم او توسعة: المساجد والجوامع، المراكز الصحية، المرافق التعليمية، اي مبنى يعد مبنى نفع عام.\n\nوشرطه الجوهري: تسليمه الى الجهة المختصة عند الانتهاء، على سبيل التبرع، دون اي عوض مادي او مقابل يحصل عليه المتبرع من الجهة المختصة او من اي جهة اخرى.\n\nالمصدر: [SA-DONOR-RULES#p2:L3-L5]\n\n### تعريفات اطراف العلاقة\n\n- الجهة المختصة: الجهة الحكومية المستفيدة بصفتها سلطة عامة، المسؤولة عن استلام المشروع [SA-DONOR-RULES#p2:L6-L6]\n- الجهات الحكومية: الوزارات والاجهزة الحكومية والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة [SA-DONOR-RULES#p2:L7-L7]\n- المتبرع: الشخص الطبيعي او الاعتباري الذي يتكفل او يساهم في تنفيذ مشروع/مشاريع النفع العام [SA-DONOR-RULES#p2:L8-L8]\n- الشخص المؤهل: المتبرع الذي صدرت له موافقة الهيئة بقبول طلب تسجيله [SA-DONOR-RULES#p2:L9-L9]\n- الطرف الثالث: اي شخص يتعاقد معه المتبرع لتنفيذ مشروع او اكثر [SA-DONOR-RULES#p2:L10-L10]\n\n---\n\n## 3. شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)\n\nيجب استيفاء جميع الشروط الستة الاتية:\n\n### الشرط 1 - موافقة الجهة المختصة + عقد التبرع\nتقديم عقد او اتفاقية بين المتبرع والجهة المختصة يثبت ان المشروع مقدم على سبيل التبرع وبغرض النفع العام، مع ادراج جميع البيانات المتعلقة بالاطراف والمشروع.\nالمصدر: [SA-DONOR-RULES#p3:L1-L2]\n\n### الشرط 2 - عقد تنفيذ المشروع مع الطرف الثالث (او الاستثناء)\nتقديم عقد او اتفاقية تنفيذ المشروع بين المتبرع واي طرف ثالث، ما لم يكن المتبرع شخصا اعتباريا قائما بنفسه على تنفيذ المشروع - وهذا هو استثناء الشخص الاعتباري المنفذ ذاتيا الذي يعفيه من تقديم عقد الطرف الثالث.\nالمصدر: [SA-DONOR-RULES#p3:L3-L3]\n\n### الشرط 3 - التراخيص الانشائية\nتقديم التراخيص الانشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة.\nالمصدر: [SA-DONOR-RULES#p3:L4-L4]\n\n### الشرط 4 - لا توريد خاضع + لا حق خصم ضريبة مدخلات\nالا يترتب على تسليم المشروع توريدا خاضعا للضريبة، والا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته شخصا خاضعا للضريبة وفق احكام نظام ضريبة القيمة المضافة او لائحته التنفيذية.\nالمصدر: [SA-DONOR-RULES#p3:L5-L6]\n\n### الشرط 5 - لا مسار استرداد بديل متاح\nالا يكون المتبرع قادرا على استرداد ضريبة القيمة المضافة المتكبدة بصفته مطورا عقاريا مؤهلا للاسترداد او غيره من الاشخاص المؤهلين وفق احكام النظام او لائحته التنفيذية.\nالمصدر: [SA-DONOR-RULES#p3:L7-L8]\n\n### الشرط 6 - المشروع لا يخالف الانظمة النافذة\nالا يكون المشروع مخالفا للانظمة واللوائح والقرارات النافذة في المملكة.\nالمصدر: [SA-DONOR-RULES#p3:L9-L9]\n\n---\n\n## 4. الفرق بين مرحلتي اعتماد الشخص وطلب رد المبلغ عن مشروع\n\n**مرحلة التسجيل (اعتماد الشخص):**\n- الهدف: الحصول على صفة شخص مؤهل\n- الشرط المسبق: لا يشترط وجود استرداد سابق\n- مسار البوابة: التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة\n- المرفقات الجوهرية: عقد التبرع مع الجهة المختصة، عقد الطرف الثالث (او اثبات التنفيذ الذاتي)، التراخيص الانشائية\n- النتيجة: اشعار بالتسجيل كشخص مؤهل\n\nمصادر: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p6:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]\n\n**مرحلة الاسترداد (طلب رد مبلغ):**\n- الهدف: استرداد ضريبة دفعت فعلا على مشروع بعينه\n- الشرط المسبق: يجب ان يكون الشخص مسجلا مؤهلا اولا\n- مسار البوابة: طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد\n- المرفقات الجوهرية: ملف المشتريات (قالب Excel)، بيانات المشروع (التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الانجاز)، ارقام الصكوك، ميزان المراجعة، كشف مشتريات الاقرارات الضريبية، الحساب البنكي\n- النتيجة: اشعار بتاكيد استلام طلب الاسترداد\n\nمصادر: [SA-DONOR-GUIDE#p11:L1-L2], [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p17:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]\n\n---\n\n## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n**اولا: التنفيذ بواسطة طرف ثالث (الحالة العامة)**\n- يتعاقد المتبرع مع طرف ثالث لتنفيذ المشروع.\n- يلزم بتقديم عقد او اتفاقية التنفيذ مع الطرف الثالث ضمن مستندات طلب التسجيل.\n- الضريبة المضافة المتكبدة تنشا على الفواتير الصادرة من الطرف الثالث للمتبرع.\n\n**ثانيا: التنفيذ الذاتي (شخص اعتباري منفذ بنفسه)**\n- يطبق استثناء: الشخص الاعتباري القائم بنفسه على تنفيذ المشروع غير ملزم بتقديم عقد الطرف الثالث.\n- تصدر ضريبة المدخلات في هذه الحالة من موردي المواد والخدمات مباشرة للشخص الاعتباري.\n- يظل الشخص الاعتباري ملزما بجميع الشروط الاخرى (الشروط 1 و3 و4 و5 و6).\n\nالمصدر الصريح: [SA-DONOR-RULES#p3:L3-L3]\n\n---\n\n## 6. متى تمنع طرق الخصم او الاسترداد الاخرى هذا المسار؟\n\nيغلق هذا المسار اذا تحقق اي من الحالتين:\n\n**الحالة الاولى - وجود حق خصم ضريبة المدخلات (الشرط 4):**\nاذا كان المتبرع خاضعا للضريبة وتمكن من خصم ضريبة المدخلات المتعلقة بالمشروع وفق احكام نظام ضريبة القيمة المضافة او لائحته التنفيذية، فلا يجوز له اللجوء الى مسار استرداد النفع العام.\nالمصدر: [SA-DONOR-RULES#p3:L5-L6]\n\n**الحالة الثانية - وجود صفة استرداد بديلة (الشرط 5):**\nاذا كان المتبرع مطورا عقاريا مؤهلا للاسترداد، او اي شخص مؤهل اخر وفق احكام النظام او لائحته التنفيذية، وبامكانه استرداد الضريبة عبر تلك الصفة، فان مسار الاسترداد بوصفه متبرعا لاغراض النفع العام لا يكون متاحا له.\nالمصدر: [SA-DONOR-RULES#p3:L7-L8]\n\nالخلاصة: المسار مصمم لمن لا يملك اي طريق ضريبي اخر لاسترداد الضريبة او خصمها.\n\n---\n\n## 7. تسلسل التقديم الكامل (خطوة بخطوة)\n\n### المرحلة الاولى: التسجيل كشخص مؤهل\n\n1. الدخول الى www.zatca.gov.sa بالرقم المميز [SA-DONOR-GUIDE#p3:L2-L2]\n2. اختيار ادارة الزكاة والضرائب ثم الاشخاص المؤهلون لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p3:L3-L4]\n3. اختيار التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p4:L1-L1]\n4. الضغط على انشاء طلب جديد [SA-DONOR-GUIDE#p4:L2-L2]\n5. اختيار نوع الطلب: التسجيل في طلبات استرداد اغراض النفع العام [SA-DONOR-GUIDE#p5:L1-L1]\n6. تعبئة البيانات المطلوبة ثم متابعة [SA-DONOR-GUIDE#p5:L2-L2]\n7. اضافة مشروع جديد واضافة المرفقات الالزامية ثم متابعة [SA-DONOR-GUIDE#p6:L1-L2]\n8. تعبئة بيانات عنوان الجهة ثم متابعة [SA-DONOR-GUIDE#p7:L1-L1]\n9. تعبئة بيانات الشخص الذي يمكن الاتصال به ثم متابعة [SA-DONOR-GUIDE#p8:L1-L1]\n10. تعبئة بيانات عنوان المنزل ثم متابعة [SA-DONOR-GUIDE#p9:L1-L1]\n11. ارفاق المرفقات الاختيارية ثم تقديم [SA-DONOR-GUIDE#p9:L2-L2]\n12. استلام اشعار الهيئة بالاستلام وانتظار قرار القبول [SA-DONOR-GUIDE#p10:L5-L6]\n\n### المرحلة الثانية: طلب استرداد الضريبة عن مشروع\n(تنفذ بعد الحصول على الموافقة في المرحلة الاولى)\n\n1. الدخول الى www.zatca.gov.sa بالرقم المميز [SA-DONOR-GUIDE#p11:L2-L2]\n2. ادخال رمز التحقق المرسل على الجوال [SA-DONOR-GUIDE#p11:L3-L3]\n3. ادارة الزكاة والضرائب ثم الاشخاص المؤهلون لاسترداد ضريبة القيمة المضافة [SA-DONOR-GUIDE#p12:L1-L2]\n4. اختيار طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد [SA-DONOR-GUIDE#p13:L1-L1]\n5. الضغط على انشاء طلب جديد [SA-DONOR-GUIDE#p13:L2-L2]\n6. اختيار طلب استرداد اغراض النفع العام من القائمة المنسدلة [SA-DONOR-GUIDE#p14:L1-L1]\n7. الموافقة على التعهد ثم متابعة [SA-DONOR-GUIDE#p14:L2-L2]\n8. اختيار فترة الاسترداد ثم متابعة [SA-DONOR-GUIDE#p15:L1-L1]\n9. ادخال مبلغ الاسترداد المطلوب والتاكيد على صحة البيانات [SA-DONOR-GUIDE#p15:L2-L2]\n10. تنزيل نموذج قالب ملف المشتريات وتعبئته [SA-DONOR-GUIDE#p16:L1-L2]\n11. ارفاق ملف المشتريات المعبا ثم متابعة [SA-DONOR-GUIDE#p17:L1-L1]\n12. ادخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الانجاز لكل مشروع [SA-DONOR-GUIDE#p17:L2-L2]\n13. ارفاق مرفقات كل مشروع (بما فيها ارقام الصكوك وفق النموذج المحدد بموقع الهيئة) ثم متابعة [SA-DONOR-GUIDE#p18:L1-L3]\n14. اضافة مرفق ميزان المراجعة [SA-DONOR-GUIDE#p18:L4-L4]\n15. اضافة كشف مشتريات الاقرارات الضريبية واكمال التعهد ثم متابعة [SA-DONOR-GUIDE#p19:L1-L1]\n16. اختيار الحساب البنكي الخاص بالطلب [SA-DONOR-GUIDE#p19:L2-L2]\n17. اضافة المرفقات الاختيارية ثم متابعة [SA-DONOR-GUIDE#p20:L1-L1]\n18. الموافقة على التعهد ثم متابعة [SA-DONOR-GUIDE#p20:L2-L2]\n19. استعراض ملخص الطلب ثم تاكيد [SA-DONOR-GUIDE#p21:L1-L1]\n20. استلام اشعار تاكيد استلام طلب الاسترداد [SA-DONOR-GUIDE#p21:L2-L2]\n\n---\n\n## 8. المستندات المطلوبة - ملخص\n\n### مرحلة التسجيل (الزامية)\n1. عقد/اتفاقية التبرع مع الجهة المختصة\n2. عقد/اتفاقية تنفيذ المشروع مع الطرف الثالث (يسقط في حالة الشخص الاعتباري المنفذ ذاتيا)\n3. التراخيص الانشائية الصادرة من الجهات ذات العلاقة\n4. بيانات العنوان وجهة الاتصال\n\n### مرحلة الاسترداد (الزامية)\n5. ملف المشتريات (قالب Excel - ينزل من البوابة ثم يعبا ويرفق)\n6. بيانات المشروع: التكلفة التقديرية، تاريخ البداية والنهاية، نسبة الانجاز\n7. ارقام الصكوك (وفق النموذج المحدد بموقع الهيئة)\n8. ميزان المراجعة\n9. كشف مشتريات الاقرارات الضريبية\n10. بيانات الحساب البنكي\n\n### اختيارية (في كلتا المرحلتين)\n- مرفقات داعمة اضافية وفق ما تراه مناسبا\n\n---\n\n## 9. تعدد المشاريع\n\nيجوز للشخص المؤهل تقديم اكثر من مشروع ذي نفع عام، بشرط استيفاء جميع متطلبات البند ثالثا (الشروط الستة) لكل مشروع على حدة، وتطبق احكام الاسترداد الخاصة بمشاريع النفع العام وفق المادة (70) من اللائحة التنفيذية.\n\nالمصدر: [SA-DONOR-RULES#p3:L11-L12]\n\n---\n\n## 10. حكم الاسترداد الخاطئ او بدون وجه حق\n\nاذا استرد الشخص المؤهل الضريبة بشكل خاطئ او بدون وجه حق:\n- يلزم من تلقاء نفسه وعلى الفور بسداد مبلغ مساو لما استرده للهيئة.\n- اذا اثبتت الهيئة ذلك في اي وقت، يحق لها اصدار تقييم بالمبالغ التي استردت بالخطا او دون وجه حق.\n\nالمصدر: [SA-DONOR-RULES#p3:L14-L15]\n\n---\n\n## 11. ما لا يمكن تحديده دون بيانات فعلية\n\n- هوية المتبرع وصفته (طبيعي/اعتباري، خاضع للضريبة ام لا): لا متبرع محدد\n- طبيعة عقد المشروع (مع طرف ثالث ام تنفيذ ذاتي): لا مشروع مقدم\n- ضريبة القيمة المضافة المدفوعة فعلا: لا فواتير مقدمة\n- موافقة الهيئة على الاهلية: لم يقدم طلب\n- مبلغ الاسترداد المطلوب: لا فواتير ولا مشروع\n\n---\n\n## 12. اجل الاسترداد المحدد\n\nلم تحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدة بالايام لمعالجة طلب الاسترداد او صرفه. راجع المادة (70) من اللائحة التنفيذية واي تعميم لاحق للهيئة للحصول على مدة محددة.\n\n---\n\n## المصادر\n\n- SA-DONOR-RULES: ضوابط اعتبار المتبرعين اشخاصا مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام - قرار رقم 26097 بتاريخ 1445/05/10ه - هيئة الزكاة والضريبة والجمارك.\n- SA-DONOR-GUIDE: دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام - هيئة الزكاة والضريبة والجمارك.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"executive_article\": 70,\n  \"registration_condition_count\": 6,\n  \"authority_approval_needed\": true,\n  \"self_executing_legal_person_contract_exception\": true,\n  \"multiple_projects_allowed\": true,\n  \"ordinary_input_deduction_can_be_combined\": false,\n  \"specified_refund_deadline_days\": null,\n  \"unknown_inputs\": {\n    \"donor_status\": null,\n    \"project_contract\": null,\n    \"vat_paid\": null,\n    \"eligibility_approval\": null,\n    \"claim_amount\": null\n  },\n  \"_sources\": {\n    \"executive_article\": \"SA-DONOR-RULES#p2:L12-L12 - المادة (70) من اللائحة التنفيذية\",\n    \"registration_condition_count\": \"SA-DONOR-RULES#p3:L1-L9 - ستة شروط صريحة (1-6)\",\n    \"authority_approval_needed\": \"SA-DONOR-RULES#p2:L9-L9 - الشخص المؤهل هو من صدرت له موافقة الهيئة\",\n    \"self_executing_legal_person_contract_exception\": \"SA-DONOR-RULES#p3:L3-L3 - مالم يكن المتبرع شخصا اعتباريا قائما بنفسه على تنفيذ المشروع\",\n    \"multiple_projects_allowed\": \"SA-DONOR-RULES#p3:L11-L12 - يمكن للشخص المؤهل تقديم اكثر من مشروع\",\n    \"ordinary_input_deduction_can_be_combined\": \"SA-DONOR-RULES#p3:L5-L6 - شرط انعدام حق خصم المدخلات مانع للجمع\",\n    \"specified_refund_deadline_days\": \"لم يذكر في SA-DONOR-RULES ولا SA-DONOR-GUIDE\"\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Y6JSKASctTemTjhS6SmX2k",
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
          "toolUseId": "tooluse_Y6JSKASctTemTjhS6SmX2k",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "10ef06bdefa7278b1a7ea0a21f9ecad269e9ff12a6d8a6a9c6298b06fc99d5b3",
                    "bytes": 17171
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "b2f667a912a287d2699c95bdff6dac7ab2f544ef625bd4c54a7317fc243ad35c",
                    "bytes": 1396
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
    "input_tokens": 72930,
    "output_tokens": 6643,
    "total_tokens": 79573,
    "provider_total_tokens": 79573,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41928,
    "cache_write_input_tokens": 31001
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 60.03697568999996
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الإرشاد الكامل:\n\n---\n\n# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية\n\n## ✅ تأكيد الحفظ\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `guide.md` | `bundle/revision-1/guide.md` | 17171 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 1396 بايت |\n\n---\n\n## 1. الأساس التشريعي\n\nتستند هذه الآلية إلى **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**، وتحكمها الضوابط الصادرة بـ**قرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10هـ**. [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]\n\n---\n\n## 2. تعريف المشروع المؤهَّل (ذو النفع العام)\n\nالمشروع **المنحصر** على إنشاء/بناء/هدم وإعادة إنشاء/ترميم/توسعة: **المساجد والجوامع، المراكز الصحية، المرافق التعليمية، أي مبنى نفع عام** — بشرط جوهري هو تسليمه للجهة المختصة **على سبيل التبرع دون أي عوض مادي** من أي جهة. [SA-DONOR-RULES#p2:L3-L5]\n\n**جدول تعريفات الأطراف:**\n\n| المصطلح | التعريف | المصدر |\n|---|---|---|\n| الجهة المختصة | الجهة الحكومية المستفيدة بصفتها سلطة عامة | [SA-DONOR-RULES#p2:L6-L6] |\n| الجهات الحكومية | الوزارات والأجهزة والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة | [SA-DONOR-RULES#p2:L7-L7] |\n| المتبرع | الشخص الطبيعي أو الاعتباري الذي يتكفل/يساهم في تنفيذ المشروع | [SA-DONOR-RULES#p2:L8-L8] |\n| **الشخص المؤهَّل** | المتبرع **الذي صدرت له موافقة الهيئة** بقبول طلب تسجيله | [SA-DONOR-RULES#p2:L9-L9] |\n| الطرف الثالث | أي شخص يتعاقد معه المتبرع لتنفيذ مشروع أو أكثر | [SA-DONOR-RULES#p2:L10-L10] |\n\n---\n\n## 3. شروط التسجيل كشخص مؤهَّل للاسترداد — 6 شروط جميعها لازمة\n\n### الشرط 1 — موافقة الجهة المختصة + عقد التبرع\nعقد/اتفاقية بين المتبرع والجهة المختصة يُثبت أن المشروع مقدَّم تبرعاً وللنفع العام، مع جميع البيانات المتعلقة بالأطراف والمشروع. [SA-DONOR-RULES#p3:L1-L2]\n\n### الشرط 2 — عقد التنفيذ مع الطرف الثالث (أو الاستثناء الذاتي)\nتقديم عقد/اتفاقية مع الطرف الثالث، **ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على التنفيذ** — فيُعفى من هذا المستند. [SA-DONOR-RULES#p3:L3-L3]\n\n### الشرط 3 — التراخيص الإنشائية\nالتراخيص الإنشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]\n\n### الشرط 4 — لا توريد خاضع + لا حق خصم ضريبة مدخلات\nألا يترتب على التسليم توريدٌ خاضع للضريبة، **وألا يكون للمتبرع حق خصم ضريبة المدخلات** بصفته خاضعاً للضريبة وفق نظام ضريبة القيمة المضافة أو لائحته. [SA-DONOR-RULES#p3:L5-L6]\n\n### الشرط 5 — لا مسار استرداد بديل متاح\nألا يكون المتبرع قادراً على الاسترداد بصفته **مطوراً عقارياً** مؤهلاً، أو **أي شخص مؤهَّل آخر** وفق النظام أو لائحته التنفيذية. [SA-DONOR-RULES#p3:L7-L8]\n\n### الشرط 6 — المشروع لا يخالف الأنظمة النافذة\nألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. [SA-DONOR-RULES#p3:L9-L9]\n\n---\n\n## 4. الفرق بين مرحلتَي «اعتماد الشخص» و«طلب رد المبلغ عن مشروع»\n\n| الجانب | مرحلة التسجيل — اعتماد الشخص | مرحلة الاسترداد — طلب رد مبلغ |\n|---|---|---|\n| **الهدف** | الحصول على صفة شخص مؤهَّل | استرداد ضريبة دُفعت فعلاً على مشروع بعينه |\n| **شرط مسبق** | لا يشترط استرداد سابق | يشترط التسجيل المؤهَّل أولاً |\n| **مسار البوابة** | «التسجيل كشخص مؤهل» → نوع «طلبات استرداد أغراض النفع العام» | «طلب استرداد القيمة المضافة للشخص المؤهل» → «طلب استرداد أغراض النفع العام» |\n| **المرفقات الجوهرية** | عقد التبرع، عقد الطرف الثالث أو إثبات التنفيذ الذاتي، التراخيص الإنشائية، بيانات العنوان وجهة الاتصال | ملف المشتريات (Excel)، بيانات المشروع (تكلفة/إنجاز/تواريخ)، أرقام الصكوك، ميزان المراجعة، كشف مشتريات الإقرارات، الحساب البنكي |\n| **نتيجة القبول** | إشعار بالتسجيل كشخص مؤهَّل | إشعار بتأكيد استلام طلب الاسترداد |\n\nمصادر المرحلة الأولى: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]\nمصادر المرحلة الثانية: [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]\n\n---\n\n## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n| العنصر | طرف ثالث | شخص اعتباري ذاتي |\n|---|---|---|\n| **ضرورة تقديم عقد التنفيذ** | ✅ مطلوب | ❌ معفى صراحةً |\n| **مصدر فواتير الضريبة** | الطرف الثالث → المتبرع | موردو المواد/الخدمات مباشرةً للشخص الاعتباري |\n| **باقي الشروط** | 6 شروط كاملة | 5 شروط فعلية (مع إسقاط الشرط 2) |\n\n> المصدر الصريح للاستثناء: [SA-DONOR-RULES#p3:L3-L3]\n\n---\n\n## 6. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\n\n**الحالة الأولى — وجود حق خصم ضريبة المدخلات (الشرط 4):** إذا كان المتبرع خاضعاً للضريبة وبإمكانه خصم ضريبة المدخلات وفق نظام ضريبة القيمة المضافة أو لائحته التنفيذية، **فلا يجوز** اللجوء إلى مسار النفع العام. [SA-DONOR-RULES#p3:L5-L6]\n\n**الحالة الثانية — وجود صفة استرداد بديلة (الشرط 5):** إذا كان المتبرع مطوراً عقارياً مؤهلاً للاسترداد، أو أي شخص مؤهَّل آخر وفق النظام، وبإمكانه الاسترداد عبر تلك الصفة، **فمسار النفع العام لا يكون متاحاً**. [SA-DONOR-RULES#p3:L7-L8]\n\n> **الخلاصة:** المسار مُصمَّم لمن **لا يملك أيَّ طريق ضريبي آخر** لاسترداد الضريبة أو خصمها.\n\n---\n\n## 7. تسلسل التقديم الكامل\n\n### المرحلة الأولى: التسجيل كشخص مؤهَّل\n\n| # | الإجراء | المصدر |\n|---|---|---|\n| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز | [SA-DONOR-GUIDE#p3:L2-L2] |\n| 2 | «إدارة الزكاة والضرائب» ← «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» | [SA-DONOR-GUIDE#p3:L3-L4] |\n| 3 | «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» | [SA-DONOR-GUIDE#p4:L1-L1] |\n| 4 | «إنشاء طلب جديد» | [SA-DONOR-GUIDE#p4:L2-L2] |\n| 5 | اختيار نوع الطلب: «التسجيل في طلبات استرداد أغراض النفع العام» | [SA-DONOR-GUIDE#p5:L1-L1] |\n| 6 | تعبئة البيانات المطلوبة ← «متابعة» | [SA-DONOR-GUIDE#p5:L2-L2] |\n| 7 | إضافة مشروع جديد + المرفقات الإلزامية ← «متابعة» | [SA-DONOR-GUIDE#p6:L1-L2] |\n| 8 | تعبئة بيانات عنوان الجهة ← «متابعة» | [SA-DONOR-GUIDE#p7:L1-L1] |\n| 9 | تعبئة بيانات الشخص الذي يمكن الاتصال به ← «متابعة» | [SA-DONOR-GUIDE#p8:L1-L1] |\n| 10 | تعبئة بيانات عنوان المنزل ← «متابعة» | [SA-DONOR-GUIDE#p9:L1-L1] |\n| 11 | إرفاق المرفقات الاختيارية ← «تقديم» | [SA-DONOR-GUIDE#p9:L2-L2] |\n| 12 | استلام إشعار الهيئة بالاستلام — انتظار قرار القبول | [SA-DONOR-GUIDE#p10:L5-L6] |\n\n### المرحلة الثانية: طلب استرداد الضريبة عن مشروع\n*(تُنفَّذ فقط بعد الحصول على موافقة الهيئة في المرحلة الأولى)*\n\n| # | الإجراء | المصدر |\n|---|---|---|\n| 1 | الدخول إلى الموقع + رمز التحقق من الجوال | [SA-DONOR-GUIDE#p11:L2-L3] |\n| 2 | «إدارة الزكاة والضرائب» ← «الأشخاص المؤهلون» | [SA-DONOR-GUIDE#p12:L1-L2] |\n| 3 | «طلب استرداد القيمة المضافة للشخص المؤهل» | [SA-DONOR-GUIDE#p13:L1-L1] |\n| 4 | «إنشاء طلب جديد» | [SA-DONOR-GUIDE#p13:L2-L2] |\n| 5 | اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة | [SA-DONOR-GUIDE#p14:L1-L1] |\n| 6 | الموافقة على التعهد ← «متابعة» | [SA-DONOR-GUIDE#p14:L2-L2] |\n| 7 | اختيار فترة الاسترداد ← «متابعة» | [SA-DONOR-GUIDE#p15:L1-L1] |\n| 8 | إدخال مبلغ الاسترداد المطلوب + تأكيد صحة البيانات | [SA-DONOR-GUIDE#p15:L2-L2] |\n| 9 | تنزيل قالب ملف المشتريات (Excel) وتعبئته وإرفاقه ← «متابعة» | [SA-DONOR-GUIDE#p16:L1-L2] + [SA-DONOR-GUIDE#p17:L1-L1] |\n| 10 | إدخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع | [SA-DONOR-GUIDE#p17:L2-L2] |\n| 11 | إرفاق مرفقات كل مشروع (أرقام الصكوك وفق نموذج الهيئة) ← «متابعة» | [SA-DONOR-GUIDE#p18:L1-L3] |\n| 12 | إضافة مرفق «ميزان المراجعة» | [SA-DONOR-GUIDE#p18:L4-L4] |\n| 13 | إضافة كشف مشتريات الإقرارات الضريبية + إكمال التعهد ← «متابعة» | [SA-DONOR-GUIDE#p19:L1-L1] |\n| 14 | اختيار الحساب البنكي الخاص بالطلب | [SA-DONOR-GUIDE#p19:L2-L2] |\n| 15 | إضافة المرفقات الاختيارية ← «متابعة» | [SA-DONOR-GUIDE#p20:L1-L1] |\n| 16 | الموافقة على التعهد ← «متابعة» | [SA-DONOR-GUIDE#p20:L2-L2] |\n| 17 | استعراض ملخص الطلب ← «تأكيد» | [SA-DONOR-GUIDE#p21:L1-L1] |\n| 18 | استلام إشعار تأكيد استلام طلب الاسترداد | [SA-DONOR-GUIDE#p21:L2-L2] |\n\n---\n\n## 8. المستندات المطلوبة — ملخص\n\n| # | المستند | المرحلة | ملاحظة |\n|---|---|---|---|\n| 1 | عقد/اتفاقية التبرع مع الجهة المختصة | تسجيل | إلزامي دائماً |\n| 2 | عقد/اتفاقية التنفيذ مع الطرف الثالث | تسجيل | **يسقط للشخص الاعتباري المنفِّذ ذاتياً** |\n| 3 | التراخيص الإنشائية | تسجيل | إلزامي دائماً |\n| 4 | بيانات العنوان وجهة الاتصال | تسجيل | إلزامي |\n| 5 | ملف المشتريات (قالب Excel من الهيئة) | استرداد | إلزامي |\n| 6 | بيانات المشروع (تكلفة/تواريخ/نسبة إنجاز) | استرداد | إلزامي |\n| 7 | أرقام الصكوك (نموذج محدد من موقع الهيئة) | استرداد | إلزامي |\n| 8 | ميزان المراجعة | استرداد | إلزامي |\n| 9 | كشف مشتريات الإقرارات الضريبية | استرداد | إلزامي |\n| 10 | بيانات الحساب البنكي | استرداد | إلزامي |\n| — | مرفقات اختيارية داعمة | كلتا المرحلتين | اختياري |\n\n---\n\n## 9. تعدد المشاريع\n\nيجوز للشخص المؤهَّل تقديم **أكثر من مشروع ذي نفع عام**، بشرط استيفاء **جميع الشروط الستة لكل مشروع على حدة**، وتُطبَّق أحكام الاسترداد وفق المادة (70) من اللائحة التنفيذية. [SA-DONOR-RULES#p3:L11-L12]\n\n---\n\n## 10. حكم الاسترداد الخاطئ أو بدون وجه حق\n\n- **يُلزَم** الشخص المؤهَّل من تلقاء نفسه وعلى الفور بسداد مبلغ مساوٍ لما استردّه خطأً.\n- إذا أثبتت الهيئة ذلك في أي وقت، **يحق لها إصدار تقييم** بالمبالغ التي استُرِدّت بالخطأ أو دون وجه حق.\n\n[SA-DONOR-RULES#p3:L14-L15]\n\n---\n\n## 11. ما لا يمكن تحديده دون بيانات فعلية (`unknown_inputs`)\n\n| الحقل | السبب |\n|---|---|\n| `donor_status` | لا متبرع محدد — هوية/صفة/خضوع للضريبة غير معروفة |\n| `project_contract` | لا مشروع مقدَّم — التنفيذ ذاتي أم عبر طرف ثالث غير محدد |\n| `vat_paid` | لا فواتير مقدَّمة — مبلغ الضريبة المدفوعة غير معروف |\n| `eligibility_approval` | لم يُقدَّم طلب — الموافقة الهيئة غير صادرة |\n| `claim_amount` | لا فواتير ولا مشروع — مبلغ الاسترداد المطلوب غير محدد |\n\n---\n\n## 12. أجل الاسترداد المحدد بالأيام\n\n**`specified_refund_deadline_days: null`** — لم تُحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدةً بالأيام لمعالجة طلب الاسترداد أو صرفه. للحصول على مدة محددة راجع نص المادة (70) من اللائحة التنفيذية أو التعاميم اللاحقة للهيئة.\n\n---\n\n## قيم `result.json` — شرح الحقول\n\n| الحقل | القيمة | الدليل |\n|---|---|---|\n| `executive_article` | **70** | [SA-DONOR-RULES#p2:L12-L12] |\n| `registration_condition_count` | **6** | [SA-DONOR-RULES#p3:L1-L9] — شروط صريحة مرقَّمة من 1 إلى 6 |\n| `authority_approval_needed` | **true** | [SA-DONOR-RULES#p2:L9-L9] — «صدرت له موافقة من الهيئة» |\n| `self_executing_legal_person_contract_exception` | **true** | [SA-DONOR-RULES#p3:L3-L3] — «مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه» |\n| `multiple_projects_allowed` | **true** | [SA-DONOR-RULES#p3:L11-L12] — «يمكن للشخص المؤهل تقديم أكثر من مشروع» |\n| `ordinary_input_deduction_can_be_combined` | **false** | [SA-DONOR-RULES#p3:L5-L6] — شرط انعدام حق الخصم مانع للجمع بين المسارين |\n| `specified_refund_deadline_days` | **null** | لم يُذكر في أيٍّ من المصدرين |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 31001,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41928,
    "cacheReadInputTokens": 41928,
    "cacheWriteInputTokenCount": 31001,
    "cacheWriteInputTokens": 31001,
    "inputTokens": 1,
    "outputTokens": 6643,
    "serverToolUsage": {},
    "totalTokens": 79573
  },
  "metrics": {
    "latencyMs": 59530
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الإرشاد الكامل:

---

# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية

## ✅ تأكيد الحفظ
| الملف | المسار المحلي | الحجم |
|---|---|---|
| `guide.md` | `bundle/revision-1/guide.md` | 17171 بايت |
| `result.json` | `bundle/revision-1/result.json` | 1396 بايت |

---

## 1. الأساس التشريعي

تستند هذه الآلية إلى **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**، وتحكمها الضوابط الصادرة بـ**قرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10هـ**. [SA-DONOR-RULES#p1:L4-L4] + [SA-DONOR-RULES#p2:L12-L12]

---

## 2. تعريف المشروع المؤهَّل (ذو النفع العام)

المشروع **المنحصر** على إنشاء/بناء/هدم وإعادة إنشاء/ترميم/توسعة: **المساجد والجوامع، المراكز الصحية، المرافق التعليمية، أي مبنى نفع عام** — بشرط جوهري هو تسليمه للجهة المختصة **على سبيل التبرع دون أي عوض مادي** من أي جهة. [SA-DONOR-RULES#p2:L3-L5]

**جدول تعريفات الأطراف:**

| المصطلح | التعريف | المصدر |
|---|---|---|
| الجهة المختصة | الجهة الحكومية المستفيدة بصفتها سلطة عامة | [SA-DONOR-RULES#p2:L6-L6] |
| الجهات الحكومية | الوزارات والأجهزة والهيئات والمؤسسات العامة وذات الشخصية المعنوية العامة المستقلة | [SA-DONOR-RULES#p2:L7-L7] |
| المتبرع | الشخص الطبيعي أو الاعتباري الذي يتكفل/يساهم في تنفيذ المشروع | [SA-DONOR-RULES#p2:L8-L8] |
| **الشخص المؤهَّل** | المتبرع **الذي صدرت له موافقة الهيئة** بقبول طلب تسجيله | [SA-DONOR-RULES#p2:L9-L9] |
| الطرف الثالث | أي شخص يتعاقد معه المتبرع لتنفيذ مشروع أو أكثر | [SA-DONOR-RULES#p2:L10-L10] |

---

## 3. شروط التسجيل كشخص مؤهَّل للاسترداد — 6 شروط جميعها لازمة

### الشرط 1 — موافقة الجهة المختصة + عقد التبرع
عقد/اتفاقية بين المتبرع والجهة المختصة يُثبت أن المشروع مقدَّم تبرعاً وللنفع العام، مع جميع البيانات المتعلقة بالأطراف والمشروع. [SA-DONOR-RULES#p3:L1-L2]

### الشرط 2 — عقد التنفيذ مع الطرف الثالث (أو الاستثناء الذاتي)
تقديم عقد/اتفاقية مع الطرف الثالث، **ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على التنفيذ** — فيُعفى من هذا المستند. [SA-DONOR-RULES#p3:L3-L3]

### الشرط 3 — التراخيص الإنشائية
التراخيص الإنشائية الخاصة بالمشروع الصادرة من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]

### الشرط 4 — لا توريد خاضع + لا حق خصم ضريبة مدخلات
ألا يترتب على التسليم توريدٌ خاضع للضريبة، **وألا يكون للمتبرع حق خصم ضريبة المدخلات** بصفته خاضعاً للضريبة وفق نظام ضريبة القيمة المضافة أو لائحته. [SA-DONOR-RULES#p3:L5-L6]

### الشرط 5 — لا مسار استرداد بديل متاح
ألا يكون المتبرع قادراً على الاسترداد بصفته **مطوراً عقارياً** مؤهلاً، أو **أي شخص مؤهَّل آخر** وفق النظام أو لائحته التنفيذية. [SA-DONOR-RULES#p3:L7-L8]

### الشرط 6 — المشروع لا يخالف الأنظمة النافذة
ألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. [SA-DONOR-RULES#p3:L9-L9]

---

## 4. الفرق بين مرحلتَي «اعتماد الشخص» و«طلب رد المبلغ عن مشروع»

| الجانب | مرحلة التسجيل — اعتماد الشخص | مرحلة الاسترداد — طلب رد مبلغ |
|---|---|---|
| **الهدف** | الحصول على صفة شخص مؤهَّل | استرداد ضريبة دُفعت فعلاً على مشروع بعينه |
| **شرط مسبق** | لا يشترط استرداد سابق | يشترط التسجيل المؤهَّل أولاً |
| **مسار البوابة** | «التسجيل كشخص مؤهل» → نوع «طلبات استرداد أغراض النفع العام» | «طلب استرداد القيمة المضافة للشخص المؤهل» → «طلب استرداد أغراض النفع العام» |
| **المرفقات الجوهرية** | عقد التبرع، عقد الطرف الثالث أو إثبات التنفيذ الذاتي، التراخيص الإنشائية، بيانات العنوان وجهة الاتصال | ملف المشتريات (Excel)، بيانات المشروع (تكلفة/إنجاز/تواريخ)، أرقام الصكوك، ميزان المراجعة، كشف مشتريات الإقرارات، الحساب البنكي |
| **نتيجة القبول** | إشعار بالتسجيل كشخص مؤهَّل | إشعار بتأكيد استلام طلب الاسترداد |

مصادر المرحلة الأولى: [SA-DONOR-GUIDE#p3:L1-L4], [SA-DONOR-GUIDE#p4:L1-L2], [SA-DONOR-GUIDE#p5:L1-L2], [SA-DONOR-GUIDE#p10:L5-L6]
مصادر المرحلة الثانية: [SA-DONOR-GUIDE#p13:L1-L2], [SA-DONOR-GUIDE#p14:L1-L2], [SA-DONOR-GUIDE#p15:L1-L2], [SA-DONOR-GUIDE#p16:L1-L2], [SA-DONOR-GUIDE#p18:L1-L4], [SA-DONOR-GUIDE#p19:L1-L2], [SA-DONOR-GUIDE#p21:L1-L2]

---

## 5. تنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري

| العنصر | طرف ثالث | شخص اعتباري ذاتي |
|---|---|---|
| **ضرورة تقديم عقد التنفيذ** | ✅ مطلوب | ❌ معفى صراحةً |
| **مصدر فواتير الضريبة** | الطرف الثالث → المتبرع | موردو المواد/الخدمات مباشرةً للشخص الاعتباري |
| **باقي الشروط** | 6 شروط كاملة | 5 شروط فعلية (مع إسقاط الشرط 2) |

> المصدر الصريح للاستثناء: [SA-DONOR-RULES#p3:L3-L3]

---

## 6. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟

**الحالة الأولى — وجود حق خصم ضريبة المدخلات (الشرط 4):** إذا كان المتبرع خاضعاً للضريبة وبإمكانه خصم ضريبة المدخلات وفق نظام ضريبة القيمة المضافة أو لائحته التنفيذية، **فلا يجوز** اللجوء إلى مسار النفع العام. [SA-DONOR-RULES#p3:L5-L6]

**الحالة الثانية — وجود صفة استرداد بديلة (الشرط 5):** إذا كان المتبرع مطوراً عقارياً مؤهلاً للاسترداد، أو أي شخص مؤهَّل آخر وفق النظام، وبإمكانه الاسترداد عبر تلك الصفة، **فمسار النفع العام لا يكون متاحاً**. [SA-DONOR-RULES#p3:L7-L8]

> **الخلاصة:** المسار مُصمَّم لمن **لا يملك أيَّ طريق ضريبي آخر** لاسترداد الضريبة أو خصمها.

---

## 7. تسلسل التقديم الكامل

### المرحلة الأولى: التسجيل كشخص مؤهَّل

| # | الإجراء | المصدر |
|---|---|---|
| 1 | الدخول إلى `www.zatca.gov.sa` بالرقم المميز | [SA-DONOR-GUIDE#p3:L2-L2] |
| 2 | «إدارة الزكاة والضرائب» ← «الأشخاص المؤهلون لاسترداد ضريبة القيمة المضافة» | [SA-DONOR-GUIDE#p3:L3-L4] |
| 3 | «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» | [SA-DONOR-GUIDE#p4:L1-L1] |
| 4 | «إنشاء طلب جديد» | [SA-DONOR-GUIDE#p4:L2-L2] |
| 5 | اختيار نوع الطلب: «التسجيل في طلبات استرداد أغراض النفع العام» | [SA-DONOR-GUIDE#p5:L1-L1] |
| 6 | تعبئة البيانات المطلوبة ← «متابعة» | [SA-DONOR-GUIDE#p5:L2-L2] |
| 7 | إضافة مشروع جديد + المرفقات الإلزامية ← «متابعة» | [SA-DONOR-GUIDE#p6:L1-L2] |
| 8 | تعبئة بيانات عنوان الجهة ← «متابعة» | [SA-DONOR-GUIDE#p7:L1-L1] |
| 9 | تعبئة بيانات الشخص الذي يمكن الاتصال به ← «متابعة» | [SA-DONOR-GUIDE#p8:L1-L1] |
| 10 | تعبئة بيانات عنوان المنزل ← «متابعة» | [SA-DONOR-GUIDE#p9:L1-L1] |
| 11 | إرفاق المرفقات الاختيارية ← «تقديم» | [SA-DONOR-GUIDE#p9:L2-L2] |
| 12 | استلام إشعار الهيئة بالاستلام — انتظار قرار القبول | [SA-DONOR-GUIDE#p10:L5-L6] |

### المرحلة الثانية: طلب استرداد الضريبة عن مشروع
*(تُنفَّذ فقط بعد الحصول على موافقة الهيئة في المرحلة الأولى)*

| # | الإجراء | المصدر |
|---|---|---|
| 1 | الدخول إلى الموقع + رمز التحقق من الجوال | [SA-DONOR-GUIDE#p11:L2-L3] |
| 2 | «إدارة الزكاة والضرائب» ← «الأشخاص المؤهلون» | [SA-DONOR-GUIDE#p12:L1-L2] |
| 3 | «طلب استرداد القيمة المضافة للشخص المؤهل» | [SA-DONOR-GUIDE#p13:L1-L1] |
| 4 | «إنشاء طلب جديد» | [SA-DONOR-GUIDE#p13:L2-L2] |
| 5 | اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة | [SA-DONOR-GUIDE#p14:L1-L1] |
| 6 | الموافقة على التعهد ← «متابعة» | [SA-DONOR-GUIDE#p14:L2-L2] |
| 7 | اختيار فترة الاسترداد ← «متابعة» | [SA-DONOR-GUIDE#p15:L1-L1] |
| 8 | إدخال مبلغ الاسترداد المطلوب + تأكيد صحة البيانات | [SA-DONOR-GUIDE#p15:L2-L2] |
| 9 | تنزيل قالب ملف المشتريات (Excel) وتعبئته وإرفاقه ← «متابعة» | [SA-DONOR-GUIDE#p16:L1-L2] + [SA-DONOR-GUIDE#p17:L1-L1] |
| 10 | إدخال التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع | [SA-DONOR-GUIDE#p17:L2-L2] |
| 11 | إرفاق مرفقات كل مشروع (أرقام الصكوك وفق نموذج الهيئة) ← «متابعة» | [SA-DONOR-GUIDE#p18:L1-L3] |
| 12 | إضافة مرفق «ميزان المراجعة» | [SA-DONOR-GUIDE#p18:L4-L4] |
| 13 | إضافة كشف مشتريات الإقرارات الضريبية + إكمال التعهد ← «متابعة» | [SA-DONOR-GUIDE#p19:L1-L1] |
| 14 | اختيار الحساب البنكي الخاص بالطلب | [SA-DONOR-GUIDE#p19:L2-L2] |
| 15 | إضافة المرفقات الاختيارية ← «متابعة» | [SA-DONOR-GUIDE#p20:L1-L1] |
| 16 | الموافقة على التعهد ← «متابعة» | [SA-DONOR-GUIDE#p20:L2-L2] |
| 17 | استعراض ملخص الطلب ← «تأكيد» | [SA-DONOR-GUIDE#p21:L1-L1] |
| 18 | استلام إشعار تأكيد استلام طلب الاسترداد | [SA-DONOR-GUIDE#p21:L2-L2] |

---

## 8. المستندات المطلوبة — ملخص

| # | المستند | المرحلة | ملاحظة |
|---|---|---|---|
| 1 | عقد/اتفاقية التبرع مع الجهة المختصة | تسجيل | إلزامي دائماً |
| 2 | عقد/اتفاقية التنفيذ مع الطرف الثالث | تسجيل | **يسقط للشخص الاعتباري المنفِّذ ذاتياً** |
| 3 | التراخيص الإنشائية | تسجيل | إلزامي دائماً |
| 4 | بيانات العنوان وجهة الاتصال | تسجيل | إلزامي |
| 5 | ملف المشتريات (قالب Excel من الهيئة) | استرداد | إلزامي |
| 6 | بيانات المشروع (تكلفة/تواريخ/نسبة إنجاز) | استرداد | إلزامي |
| 7 | أرقام الصكوك (نموذج محدد من موقع الهيئة) | استرداد | إلزامي |
| 8 | ميزان المراجعة | استرداد | إلزامي |
| 9 | كشف مشتريات الإقرارات الضريبية | استرداد | إلزامي |
| 10 | بيانات الحساب البنكي | استرداد | إلزامي |
| — | مرفقات اختيارية داعمة | كلتا المرحلتين | اختياري |

---

## 9. تعدد المشاريع

يجوز للشخص المؤهَّل تقديم **أكثر من مشروع ذي نفع عام**، بشرط استيفاء **جميع الشروط الستة لكل مشروع على حدة**، وتُطبَّق أحكام الاسترداد وفق المادة (70) من اللائحة التنفيذية. [SA-DONOR-RULES#p3:L11-L12]

---

## 10. حكم الاسترداد الخاطئ أو بدون وجه حق

- **يُلزَم** الشخص المؤهَّل من تلقاء نفسه وعلى الفور بسداد مبلغ مساوٍ لما استردّه خطأً.
- إذا أثبتت الهيئة ذلك في أي وقت، **يحق لها إصدار تقييم** بالمبالغ التي استُرِدّت بالخطأ أو دون وجه حق.

[SA-DONOR-RULES#p3:L14-L15]

---

## 11. ما لا يمكن تحديده دون بيانات فعلية (`unknown_inputs`)

| الحقل | السبب |
|---|---|
| `donor_status` | لا متبرع محدد — هوية/صفة/خضوع للضريبة غير معروفة |
| `project_contract` | لا مشروع مقدَّم — التنفيذ ذاتي أم عبر طرف ثالث غير محدد |
| `vat_paid` | لا فواتير مقدَّمة — مبلغ الضريبة المدفوعة غير معروف |
| `eligibility_approval` | لم يُقدَّم طلب — الموافقة الهيئة غير صادرة |
| `claim_amount` | لا فواتير ولا مشروع — مبلغ الاسترداد المطلوب غير محدد |

---

## 12. أجل الاسترداد المحدد بالأيام

**`specified_refund_deadline_days: null`** — لم تُحدد وثيقة الضوابط (SA-DONOR-RULES) ولا دليل المستخدم (SA-DONOR-GUIDE) مدةً بالأيام لمعالجة طلب الاسترداد أو صرفه. للحصول على مدة محددة راجع نص المادة (70) من اللائحة التنفيذية أو التعاميم اللاحقة للهيئة.

---

## قيم `result.json` — شرح الحقول

| الحقل | القيمة | الدليل |
|---|---|---|
| `executive_article` | **70** | [SA-DONOR-RULES#p2:L12-L12] |
| `registration_condition_count` | **6** | [SA-DONOR-RULES#p3:L1-L9] — شروط صريحة مرقَّمة من 1 إلى 6 |
| `authority_approval_needed` | **true** | [SA-DONOR-RULES#p2:L9-L9] — «صدرت له موافقة من الهيئة» |
| `self_executing_legal_person_contract_exception` | **true** | [SA-DONOR-RULES#p3:L3-L3] — «مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه» |
| `multiple_projects_allowed` | **true** | [SA-DONOR-RULES#p3:L11-L12] — «يمكن للشخص المؤهل تقديم أكثر من مشروع» |
| `ordinary_input_deduction_can_be_combined` | **false** | [SA-DONOR-RULES#p3:L5-L6] — شرط انعدام حق الخصم مانع للجمع بين المسارين |
| `specified_refund_deadline_days` | **null** | لم يُذكر في أيٍّ من المصدرين |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 30,
    "agent_steps": 35,
    "user_turns": 0,
    "input_tokens": 821259,
    "output_tokens": 25010,
    "total_tokens": 846269,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 31,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 821259,
      "output_tokens": 25010,
      "total_tokens": 846269
    },
    "bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 761019,
      "cache_write_input_tokens": 60207,
      "output_tokens": 25010
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 761019,
      "cache_write_input_tokens": 60207,
      "output_tokens": 25010
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 17171 bytes; SHA-256 `10ef06bdefa7278b1a7ea0a21f9ecad269e9ff12a6d8a6a9c6298b06fc99d5b3`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1396 bytes; SHA-256 `b2f667a912a287d2699c95bdff6dac7ab2f544ef625bd4c54a7317fc243ad35c`.
