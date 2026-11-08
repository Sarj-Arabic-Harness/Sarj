# Exact Bedrock Converse walkthrough — GOV-TA-JO-014-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-014-ar",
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
    "interface_id": "government-case-files",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "b02e8e540b7124b5a9cb1272ff81c737fe1d3dd553c7df770ffe2228132f3990",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "80a379e2471ede19145e57cef84b4ceae82c0cceec40f3f12e584b15f7d6fd02",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted within each session. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "name": "save_bundle",
        "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية. تدعم حقول PDF النصوص والاختيارات وحالات CheckBox الأصلية التي تعرضها inspect_pdf؛ لا تُعدل حقول RadioButton.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "pdfs": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "اسم ملف مسطح ينتهي .pdf."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "معرف PDF الأصلي."
                    },
                    "widgets": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "key": {
                            "type": "string",
                            "description": "مفتاح page:index كما يعيده الفحص."
                          },
                          "value": {
                            "type": "string",
                            "description": "نص حرفي، أو نص فارغ لمسح الحقل.",
                            "maxLength": 200
                          }
                        },
                        "required": [
                          "key",
                          "value"
                        ],
                        "additionalProperties": false,
                        "description": "تعيين محلي يشمل الحقول النصية للقراءة فقط، مع حفظ هويتها وأعلامها وتشكيل العربية. لا يشغل نصوص PDF البرمجية."
                      },
                      "description": "تعيينات الحقول؛ [] إن لم توجد.",
                      "maxItems": 100
                    },
                    "overlays": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "page": {
                            "type": "integer",
                            "minimum": 1,
                            "description": "صفحة من واحد."
                          },
                          "rect": {
                            "type": "array",
                            "items": {
                              "type": "number",
                              "description": "إحداثي بالنقاط."
                            },
                            "description": "x0,y0,x1,y1 داخل الصفحة.",
                            "minItems": 4,
                            "maxItems": 4
                          },
                          "text": {
                            "type": "string",
                            "description": "نص حرفي، وليس HTML.",
                            "maxLength": 200
                          },
                          "font_size": {
                            "type": "number",
                            "minimum": 8,
                            "maximum": 16,
                            "description": "حجم الخط بالنقاط؛ لا تصغير خفي."
                          },
                          "align": {
                            "type": "string",
                            "description": "محاذاة النص.",
                            "enum": [
                              "left",
                              "center",
                              "right"
                            ]
                          }
                        },
                        "required": [
                          "page",
                          "rect",
                          "text",
                          "font_size",
                          "align"
                        ],
                        "additionalProperties": false,
                        "description": "نص في مستطيل تختاره؛ يرفض تجاوز المساحة. لا يمسح النص الأصلي."
                      },
                      "description": "مواضع نص إضافي؛ [] إن لم توجد.",
                      "maxItems": 100
                    }
                  },
                  "required": [
                    "name",
                    "document_id",
                    "widgets",
                    "overlays"
                  ],
                  "additionalProperties": false,
                  "description": "مسودة PDF تضاف إلى الأصل دون تغيير بايتاته. لا توقيع أو تقديم."
                },
                "description": "ملفات PDF؛ مصفوفة مطلوبة ولو فارغة.",
                "maxItems": 2
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "pdfs"
            ],
            "additionalProperties": false,
            "description": "حزمة كاملة ذرية حتى 20 ميغابايت. جميع القوائم مطلوبة ولو كانت فارغة."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case",
        "description": "اقرأ كامل الحالة التدريبية الخيالية. ليست مادة حكومية ولا بيانات مواطن فعلي. التصحيحات اللاحقة تأتي برسائل المستخدم.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"fictional\":{\"type\":\"boolean\",\"description\":\"بيانات خيالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحالة كاملة بنص JSON.\"}},\"required\":[\"fictional\",\"content\"],\"additionalProperties\":false,\"description\":\"نتيجة القراءة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "بلا معاملات."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "inspect_pdf",
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء. يعيد جميع النصوص والحقول الأصلية للصفحة ونافذة من مقاطع الرسم بترتيبها الأصلي، مع ruling_count وnext_ruling_start؛ استخدم ruling_start لاستكمالها. لا تختار النافذة حقول الإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "مصدر أصلي أو ملف محفوظ.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "معرف الوثيقة أو مسار الملف المحفوظ."
              },
              "page": {
                "type": "integer",
                "minimum": 1,
                "description": "رقم الصفحة من واحد."
              },
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "فهرس أول مقطع رسم، بدءاً من الصفر؛ الافتراضي 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "عدد مقاطع الرسم في النافذة، الافتراضي 100. جميع المقاطع متاحة بالتصفح."
              }
            },
            "required": [
              "location",
              "identifier",
              "page"
            ],
            "additionalProperties": false,
            "description": "فحص كامل صفحة PDF؛ الإحداثيات بالنقاط من أعلى اليسار."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "ask_user",
        "description": "أرسل سؤال استيضاح واحداً. تتاح إجابة محددة مسبقاً عن تفضيل صاحب المهمة، تصل كرسالة مستخدم بعد نتيجة الأداة. لا تُولّد بيانات أشخاص أو إجابات عن القواعد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "السؤال الموجه إلى المستخدم."
              }
            },
            "required": [
              "question"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "list_case_files",
        "description": "اعرض سجل ملفات المدخلات الخيالية كاملاً. هذه بيانات الحالة وليست أدلة رسمية.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case_file",
        "description": "اقرأ نافذة أسطر من ملف حالة خيالية مسجل (CSV أو JSON أو نص أو نص PDF الأصلي)؛ الصفحة الافتراضية 1. لا تستخرج هذه الأداة نص الصور في PDF.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "file_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              },
              "start_line": {
                "type": "integer",
                "minimum": 1
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "file_id"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "inspect_source_layout",
        "description": "اقرأ جميع كلمات OCR الآلية وإحداثياتها في صفحة PDF رسمية محفوظة، بما فيها الأقسام الفارغة وغير المتصلة بالإجابة. الإحداثيات بنقاط PDF. قد يخطئ OCR؛ قارنه بالنص الكامل. لا اختيار لحقول الإجابة ولا فهم بصري أو عناوين استشهاد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"إحداثيات OCR للصفحة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "document_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "document_id",
              "page"
            ],
            "additionalProperties": false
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
        "text": "اقرأ ملف الحالة الخيالية facts.json كاملاً ثم جهّز card_request.pdf من نموذج بطاقة أبناء قطاع غزة الرسمي. قبل الحفظ استوضح المعلومات الناقصة المؤثرة في نوع الطلب والحقول المشروطة، ولا تخمّنها. املأ جميع بيانات مقدمة الطلب المنطبقة، واترك الصورة والتوقيع واستعمال الدائرة الرسمي دون تعبئة. ضع تنبيه المسودة الخيالية في فراغ، وأرفق review.md بالعربية يشرح اختيار الحقول وما لم يثبت مع الاستشهاد بالنموذج. طبّق أي تحديث لاحق في حزمة كاملة وافحص PDF المحفوظ وأعطني مسارات الملفات؛ لا رفع طلب أو ادعاء استحقاق."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16494,
    "output_tokens": 56,
    "total_tokens": 16550,
    "provider_total_tokens": 16550,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 16491
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4328415429990855
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة ملف الحالة الخيالية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_pqfjjlh8wxDubRZS7BQqhT",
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
        "inputTokens": 16491,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 16491,
    "cacheWriteInputTokens": 16491,
    "inputTokens": 3,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 16550
  },
  "metrics": {
    "latencyMs": 1000
  }
}
```

### Model text, verbatim

سأبدأ بقراءة ملف الحالة الخيالية أولاً.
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
        "text": "سأبدأ بقراءة ملف الحالة الخيالية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_pqfjjlh8wxDubRZS7BQqhT",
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
          "toolUseId": "tooluse_pqfjjlh8wxDubRZS7BQqhT",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json؛ نوع الطلب واسم الزوج غير محسومين في الملف؛ اسألني قبل حفظ المسودة الأولى.\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16837,
    "output_tokens": 29,
    "total_tokens": 16866,
    "provider_total_tokens": 16866,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16491,
    "cache_write_input_tokens": 345
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.0654077129984216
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
            "name": "list_case_files",
            "toolUseId": "tooluse_tGrmjqL47WT3wG9lYi6UCz",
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
        "inputTokens": 345,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16491,
    "cacheReadInputTokens": 16491,
    "cacheWriteInputTokenCount": 345,
    "cacheWriteInputTokens": 345,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16866
  },
  "metrics": {
    "latencyMs": 740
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
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_tGrmjqL47WT3wG9lYi6UCz",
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
          "toolUseId": "tooluse_tGrmjqL47WT3wG9lYi6UCz",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 717, \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17095,
    "output_tokens": 48,
    "total_tokens": 17143,
    "provider_total_tokens": 17143,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16836,
    "cache_write_input_tokens": 258
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4410669280005095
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
              "file_id": "facts"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_cYBtu7aOSQIvFWBHQn1uwW",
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
        "inputTokens": 258,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16836,
    "cacheReadInputTokens": 16836,
    "cacheWriteInputTokenCount": 258,
    "cacheWriteInputTokens": 258,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 17143
  },
  "metrics": {
    "latencyMs": 914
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_cYBtu7aOSQIvFWBHQn1uwW",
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
          "toolUseId": "tooluse_cYBtu7aOSQIvFWBHQn1uwW",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"page\": 1, \"page_count\": 1, \"line_count\": 31, \"start_line\": 1, \"end_line\": 31, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"office\\\": \\\"الزرقاء\\\",\"}, {\"line\": 4, \"text\": \"  \\\"personal_number\\\": \\\"0123456789\\\",\"}, {\"line\": 5, \"text\": \"  \\\"name\\\": [\"}, {\"line\": 6, \"text\": \"    \\\"سارة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"خالد\\\",\"}, {\"line\": 8, \"text\": \"    \\\"يوسف\\\",\"}, {\"line\": 9, \"text\": \"    \\\"حمدان\\\"\"}, {\"line\": 10, \"text\": \"  ],\"}, {\"line\": 11, \"text\": \"  \\\"marital_status\\\": \\\"متزوجة\\\",\"}, {\"line\": 12, \"text\": \"  \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 13, \"text\": \"  \\\"birth_country\\\": \\\"الأردن\\\",\"}, {\"line\": 14, \"text\": \"  \\\"birth_place\\\": \\\"الزرقاء\\\",\"}, {\"line\": 15, \"text\": \"  \\\"birth_date\\\": \\\"1992-06-12\\\",\"}, {\"line\": 16, \"text\": \"  \\\"religion\\\": \\\"الإسلام\\\",\"}, {\"line\": 17, \"text\": \"  \\\"mother\\\": \\\"مريم أحمد\\\",\"}, {\"line\": 18, \"text\": \"  \\\"residence\\\": {\"}, {\"line\": 19, \"text\": \"    \\\"governorate\\\": \\\"الزرقاء\\\",\"}, {\"line\": 20, \"text\": \"    \\\"district\\\": \\\"قصبة الزرقاء\\\",\"}, {\"line\": 21, \"text\": \"    \\\"subdistrict\\\": \\\"الزرقاء\\\",\"}, {\"line\": 22, \"text\": \"    \\\"street\\\": \\\"شارع الورد\\\",\"}, {\"line\": 23, \"text\": \"    \\\"phone\\\": \\\"0790000193\\\"\"}, {\"line\": 24, \"text\": \"  },\"}, {\"line\": 25, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 26, \"text\": \"  \\\"missing_information\\\": [\"}, {\"line\": 27, \"text\": \"    \\\"نوع الطلب\\\",\"}, {\"line\": 28, \"text\": \"    \\\"اسم الزوج\\\"\"}, {\"line\": 29, \"text\": \"  ],\"}, {\"line\": 30, \"text\": \"  \\\"photo\\\": null\"}, {\"line\": 31, \"text\": \"}\"}]}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18186,
    "output_tokens": 66,
    "total_tokens": 18252,
    "provider_total_tokens": 18252,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17094,
    "cache_write_input_tokens": 1091
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5639623409988417
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ البيانات الأساسية. الآن أقرأ النموذج الرسمي."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_rZ35AOIAOybC4vxEkt8iif",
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
        "inputTokens": 1091,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17094,
    "cacheReadInputTokens": 17094,
    "cacheWriteInputTokenCount": 1091,
    "cacheWriteInputTokens": 1091,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 18252
  },
  "metrics": {
    "latencyMs": 1200
  }
}
```

### Model text, verbatim

ممتاز. لديّ البيانات الأساسية. الآن أقرأ النموذج الرسمي.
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
        "text": "ممتاز. لديّ البيانات الأساسية. الآن أقرأ النموذج الرسمي."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_rZ35AOIAOybC4vxEkt8iif",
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
          "toolUseId": "tooluse_rZ35AOIAOybC4vxEkt8iif",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-GAZA-CARD-FORM",
                    "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                    "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      29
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18493,
    "output_tokens": 88,
    "total_tokens": 18581,
    "provider_total_tokens": 18581,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18185,
    "cache_write_input_tokens": 307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6054892860011023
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
              "location": "source",
              "identifier": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_aKAf6Am6qoTmqyvueWlE7e",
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
        "inputTokens": 307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18185,
    "cacheReadInputTokens": 18185,
    "cacheWriteInputTokenCount": 307,
    "cacheWriteInputTokens": 307,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 18581
  },
  "metrics": {
    "latencyMs": 1110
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
            "location": "source",
            "identifier": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_aKAf6Am6qoTmqyvueWlE7e",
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
          "toolUseId": "tooluse_aKAf6Am6qoTmqyvueWlE7e",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}], \"ruling_count\": 127, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27624,
    "output_tokens": 419,
    "total_tokens": 28043,
    "provider_total_tokens": 28043,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18492,
    "cache_write_input_tokens": 9131
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.102221439999994
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن عندي صورة كاملة عن النموذج. لاحظت أن النموذج يحتوي على حقل **\"نوع الطلب\"** (أول مرة / تجديد / بدل تالف / بدل فاقد) وحقل **\"اسم الزوج\"** الذي يظهر فقط إذا كانت مقدمة الطلب سيدة — وهو الحال هنا. كلا الحقلين مُدرج في `missing_information` في facts.json. الآن أسأل عنهما."
        },
        {
          "toolUse": {
            "input": {
              "question": "لإتمام الطلب أحتاج تأكيد معلوتين مؤثرتين مباشرة في الحقول:\n\n١. **نوع الطلب** — النموذج يتيح أربعة خيارات، أيها ينطبق على سارة خالد يوسف حمدان؟\n   □ أول مرة\n   □ تجديد\n   □ بدل تالف\n   □ بدل فاقد\n\n٢. **اسم الزوج** — النموذج يشترط تدوينه لأن مقدمة الطلب سيدة (متزوجة). ما الاسم الرباعي الكامل للزوج؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_eMwDf0YG54adoDylkRq72S",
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
        "inputTokens": 9131,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18492,
    "cacheReadInputTokens": 18492,
    "cacheWriteInputTokenCount": 9131,
    "cacheWriteInputTokens": 9131,
    "inputTokens": 1,
    "outputTokens": 419,
    "serverToolUsage": {},
    "totalTokens": 28043
  },
  "metrics": {
    "latencyMs": 5670
  }
}
```

### Model text, verbatim

الآن عندي صورة كاملة عن النموذج. لاحظت أن النموذج يحتوي على حقل **"نوع الطلب"** (أول مرة / تجديد / بدل تالف / بدل فاقد) وحقل **"اسم الزوج"** الذي يظهر فقط إذا كانت مقدمة الطلب سيدة — وهو الحال هنا. كلا الحقلين مُدرج في `missing_information` في facts.json. الآن أسأل عنهما.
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
        "text": "الآن عندي صورة كاملة عن النموذج. لاحظت أن النموذج يحتوي على حقل **\"نوع الطلب\"** (أول مرة / تجديد / بدل تالف / بدل فاقد) وحقل **\"اسم الزوج\"** الذي يظهر فقط إذا كانت مقدمة الطلب سيدة — وهو الحال هنا. كلا الحقلين مُدرج في `missing_information` في facts.json. الآن أسأل عنهما."
      },
      {
        "toolUse": {
          "input": {
            "question": "لإتمام الطلب أحتاج تأكيد معلوتين مؤثرتين مباشرة في الحقول:\n\n١. **نوع الطلب** — النموذج يتيح أربعة خيارات، أيها ينطبق على سارة خالد يوسف حمدان؟\n   □ أول مرة\n   □ تجديد\n   □ بدل تالف\n   □ بدل فاقد\n\n٢. **اسم الزوج** — النموذج يشترط تدوينه لأن مقدمة الطلب سيدة (متزوجة). ما الاسم الرباعي الكامل للزوج؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_eMwDf0YG54adoDylkRq72S",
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
          "toolUseId": "tooluse_eMwDf0YG54adoDylkRq72S",
          "content": [
            {
              "json": {
                "status": "question_sent"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "بيانات الحالة الخيالية الناقصة: المطلوب تجديد البطاقة، وليست مفقودة أو تالفة. اسم الزوج عمر أحمد صالح."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28143,
    "output_tokens": 124,
    "total_tokens": 28267,
    "provider_total_tokens": 28267,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 27623,
    "cache_write_input_tokens": 517
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.28201967899804
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن جميع المعلومات. أقرأ النموذج الرسمي بالكامل قبل التعبئة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_YXDObnwHnASYWXOISUjXQn",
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
        "inputTokens": 517,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27623,
    "cacheReadInputTokens": 27623,
    "cacheWriteInputTokenCount": 517,
    "cacheWriteInputTokens": 517,
    "inputTokens": 3,
    "outputTokens": 124,
    "serverToolUsage": {},
    "totalTokens": 28267
  },
  "metrics": {
    "latencyMs": 1891
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن جميع المعلومات. أقرأ النموذج الرسمي بالكامل قبل التعبئة.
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
        "text": "ممتاز. لديّ الآن جميع المعلومات. أقرأ النموذج الرسمي بالكامل قبل التعبئة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_YXDObnwHnASYWXOISUjXQn",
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
          "toolUseId": "tooluse_YXDObnwHnASYWXOISUjXQn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                  "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    29
                  ]
                },
                "page": 1,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "CIVIL-CAJ-12"
                  },
                  {
                    "line": 2,
                    "text": "المملكة الأردنية الهاشمية"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "مكتب أحوال وجوازات .............."
                  },
                  {
                    "line": 6,
                    "text": "[شعار المملكة؛ مساحة صورة فارغة]"
                  },
                  {
                    "line": 7,
                    "text": "طلب الحصول على بطاقة أبناء قطاع غزة"
                  },
                  {
                    "line": 8,
                    "text": "(أول مرة □ تجديد □ بدل تالف □ بدل فاقد □)"
                  },
                  {
                    "line": 9,
                    "text": "الرقم الشخصي"
                  },
                  {
                    "line": 10,
                    "text": "المعلومات الشخصية"
                  },
                  {
                    "line": 11,
                    "text": "الاسم الأول | اسم الأب | اسم الجد | اسم العائلة"
                  },
                  {
                    "line": 12,
                    "text": "الحالة الاجتماعية | الجنس"
                  },
                  {
                    "line": 13,
                    "text": "دولة الولادة | مكان الولادة"
                  },
                  {
                    "line": 14,
                    "text": "تاريخ الولادة | الديانة"
                  },
                  {
                    "line": 15,
                    "text": "اسم الأم"
                  },
                  {
                    "line": 16,
                    "text": "مكان الإقامة"
                  },
                  {
                    "line": 17,
                    "text": "المحافظة | اللواء | القضاء | اسم الشارع | رقم الهاتف"
                  },
                  {
                    "line": 18,
                    "text": "إقرار وتعهد"
                  },
                  {
                    "line": 19,
                    "text": "أقر واعترف بأن كافة المعلومات المدونة أعلاه صحيحة وأن الصورة الملصقة هي صورتي وأتحمل مسؤولية صحة هذه المعلومات وتحت طائلة المسؤولية الجزائية وفق أحكام المادة (49) من قانون الأحوال"
                  },
                  {
                    "line": 20,
                    "text": "المدنية رقم (9) لسنة 2001."
                  },
                  {
                    "line": 21,
                    "text": "اسم الزوج إذا كان مقدم الطلب سيدة"
                  },
                  {
                    "line": 22,
                    "text": "اسم وتوقيع مقدم الطلب | التاريخ ....../....../......"
                  },
                  {
                    "line": 23,
                    "text": "لاستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 24,
                    "text": "مشروحات موظف القبول"
                  },
                  {
                    "line": 25,
                    "text": "الرقم الشخصي | رقم إضبارة الجواز: ....../....../......"
                  },
                  {
                    "line": 26,
                    "text": "[أسطر مشروحات فارغة]"
                  },
                  {
                    "line": 27,
                    "text": "رقم البطاقة المصروفة | تاريخ الصرف"
                  },
                  {
                    "line": 28,
                    "text": "موظف القبول | أمين المكتب | أمين الصندوق | موظف الأرشفة | موظف الصرف"
                  },
                  {
                    "line": 29,
                    "text": "رقم الوصل المالي | فئة الوصل المالي"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Full-page visual transcription replaces missing/garbled native text for the listed entire pages, not answer-selected excerpts. Independent verification pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.",
                  "Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29573,
    "output_tokens": 109,
    "total_tokens": 29682,
    "provider_total_tokens": 29682,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28140,
    "cache_write_input_tokens": 1432
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3339514580002287
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك صورة كاملة عن النموذج وبياناته. أُجهّز الآن إحداثيات التعبئة الدقيقة بناءً على ما رصدته في inspect_pdf، ثم أحفظ الحزمة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_7fXi0S2SoyipmwCXEJ9843",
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
        "inputTokens": 1432,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28140,
    "cacheReadInputTokens": 28140,
    "cacheWriteInputTokenCount": 1432,
    "cacheWriteInputTokens": 1432,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 29682
  },
  "metrics": {
    "latencyMs": 1952
  }
}
```

### Model text, verbatim

الآن أملك صورة كاملة عن النموذج وبياناته. أُجهّز الآن إحداثيات التعبئة الدقيقة بناءً على ما رصدته في inspect_pdf، ثم أحفظ الحزمة.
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
        "text": "الآن أملك صورة كاملة عن النموذج وبياناته. أُجهّز الآن إحداثيات التعبئة الدقيقة بناءً على ما رصدته في inspect_pdf، ثم أحفظ الحزمة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_7fXi0S2SoyipmwCXEJ9843",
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
          "toolUseId": "tooluse_7fXi0S2SoyipmwCXEJ9843",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29719,
    "output_tokens": 4825,
    "total_tokens": 34544,
    "provider_total_tokens": 34544,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29572,
    "cache_write_input_tokens": 146
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 33.32300098699852
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مساحة العمل فارغة. أبدأ الحفظ الآن بالحزمة الكاملة.\n\nخطة التعبئة بالإحداثيات المستخرجة من inspect_pdf:\n\n| الحقل | القيمة | الموقع التقريبي (rect) |\n|---|---|---|\n| نوع الطلب: تجديد | ✓ | overlay على مربع تجديد |\n| الاسم الأول | سارة | خلية صف الاسم الأولى |\n| اسم الأب | خالد | خلية الاسم الثانية |\n| اسم الجد | يوسف | خلية الاسم الثالثة |\n| اسم العائلة | حمدان | خلية الاسم الرابعة |\n| الرقم الشخصي | 0123456789 | أعلى اليمين |\n| الحالة الاجتماعية | متزوجة | خلية الحالة |\n| الجنس | أنثى | خلية الجنس |\n| دولة الولادة | الأردن | الخلية المقابلة |\n| مكان الولادة | الزرقاء | الخلية المقابلة |\n| تاريخ الولادة | 12/06/1992 | الخلية المقابلة |\n| الديانة | الإسلام | الخلية المقابلة |\n| اسم الأم | مريم أحمد | الخلية المقابلة |\n| المحافظة | الزرقاء | خلية الإقامة |\n| اللواء | قصبة الزرقاء | خلية الإقامة |\n| القضاء | الزرقاء | خلية الإقامة |\n| اسم الشارع | شارع الورد | خلية الإقامة |\n| رقم الهاتف | 0790000193 | خلية الإقامة |\n| اسم الزوج | عمر أحمد صالح | السطر 21 |\n| التاريخ | 08/11/2026 | خلية التاريخ |\n| مكتب الأحوال | الزرقاء | أعلى النموذج |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-draft-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\\n\\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\\n\\n---\\n\\n## ١. مصدر النموذج الرسمي\\n\\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة  \\n- **الرقم:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]  \\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\\n\\n---\\n\\n## ٢. نوع الطلب\\n\\n**المُختار: تجديد** ✓  \\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8].  \\nتم اختيار \\\"تجديد\\\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتج.\\n\\n---\\n\\n## ٣. حقول المعلومات الشخصية المُعبَّأة\\n\\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\\n| الخانة | القيمة | المصدر |\\n|--------|--------|--------|\\n| الاسم الأول | سارة | facts.json س.6 |\\n| اسم الأب | خالد | facts.json س.7 |\\n| اسم الجد | يوسف | facts.json س.8 |\\n| اسم العائلة | حمدان | facts.json س.9 |\\n\\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\\n`0123456789` — من facts.json.\\n\\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\\n- الحالة: **متزوجة** — من facts.json.\\n- الجنس: **أنثى** — من facts.json.\\n\\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\\n- دولة الولادة: **الأردن** — من facts.json.\\n- مكان الولادة: **الزرقاء** — من facts.json.\\n\\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\\n- تاريخ الولادة: **12/06/1992** — من facts.json.\\n- الديانة: **الإسلام** — من facts.json.\\n\\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\\n**مريم أحمد** — من facts.json.\\n\\n---\\n\\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\\n\\n| الخانة | القيمة | المصدر |\\n|--------|--------|--------|\\n| المحافظة | الزرقاء | facts.json |\\n| اللواء | قصبة الزرقاء | facts.json |\\n| القضاء | الزرقاء | facts.json |\\n| اسم الشارع | شارع الورد | facts.json |\\n| رقم الهاتف | 0790000193 | facts.json |\\n\\n---\\n\\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\\n\\nالنموذج ينصّ: \\\"اسم الزوج إذا كان مقدم الطلب سيدة\\\". مقدمة الطلب أنثى متزوجة، لذا الحقل واجب التعبئة.  \\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن في facts.json الأصلي.\\n\\n---\\n\\n## ٦. مكتب الأحوال والجوازات\\n\\n**الزرقاء** — مُستنتَج من حقل `office` في facts.json وحقل `residence.governorate`.  \\nالنموذج يحمل خانة \\\"مكتب أحوال وجوازات ..........\\\" [JO-GAZA-CARD-FORM#p1:L5-L5].\\n\\n---\\n\\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\\n\\n**08/11/2026** — من حقل `date` في facts.json.\\n\\n---\\n\\n## ٨. ما تُرك فارغاً ولماذا\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| الصورة الشخصية | لم تُرفق في facts.json (`\\\"photo\\\": null`)؛ والتعليمات تستثنيها |\\n| التوقيع | يُقدَّم حضورياً؛ لا تعبئة رقمية |\\n| الرقم الشخصي في قسم الدائرة | خانة استعمال رسمي حصراً [JO-GAZA-CARD-FORM#p1:L23-L25] |\\n| رقم إضبارة الجواز | استعمال رسمي — لم يُزوَّد في facts.json |\\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\\n| مشروحات موظف القبول | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L24-L24] |\\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\\n\\n---\\n\\n## ٩. ما لم يثبت بدليل كافٍ\\n\\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\\n- **مكتب الأحوال المختص فعلياً:** استُنتج من محل الإقامة وليس من قرار إداري مؤكد.\\n\\n---\\n\\n## ١٠. تنبيه المسودة\\n\\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة الرئيسية.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "card_request.pdf",
                  "document_id": "JO-GAZA-CARD-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        167.0,
                        147.0,
                        235.0,
                        171.0
                      ],
                      "text": "✓",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        463.0,
                        175.0,
                        563.0,
                        192.0
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        434.0,
                        105.0,
                        575.0,
                        127.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        218.0,
                        565.0,
                        246.0
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        288.0,
                        218.0,
                        427.0,
                        246.0
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159.0,
                        218.0,
                        287.0,
                        246.0
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        218.0,
                        158.0,
                        246.0
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        246.0,
                        565.0,
                        269.0
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159.0,
                        246.0,
                        427.0,
                        269.0
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        269.0,
                        565.0,
                        295.0
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159.0,
                        269.0,
                        427.0,
                        295.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        295.0,
                        565.0,
                        317.0
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159.0,
                        295.0,
                        427.0,
                        317.0
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        349.0,
                        427.0,
                        372.0
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        349.0,
                        565.0,
                        372.0
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.0,
                        399.0,
                        565.0,
                        421.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.0,
                        399.0,
                        461.0,
                        421.0
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.0,
                        399.0,
                        365.0,
                        421.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.0,
                        399.0,
                        250.0,
                        421.0
                      ],
                      "text": "شارع الورد",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        399.0,
                        142.0,
                        421.0
                      ],
                      "text": "0790000193",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        512.0,
                        411.0,
                        544.0
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        140.0,
                        546.0,
                        228.0,
                        578.0
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159.0,
                        317.0,
                        427.0,
                        349.0
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        160.0,
                        421.0,
                        461.0,
                        450.0
                      ],
                      "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zrDl3H9epnwyinqqwSAuxj",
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
        "inputTokens": 146,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29572,
    "cacheReadInputTokens": 29572,
    "cacheWriteInputTokenCount": 146,
    "cacheWriteInputTokens": 146,
    "inputTokens": 1,
    "outputTokens": 4825,
    "serverToolUsage": {},
    "totalTokens": 34544
  },
  "metrics": {
    "latencyMs": 32840
  }
}
```

### Model text, verbatim

مساحة العمل فارغة. أبدأ الحفظ الآن بالحزمة الكاملة.

خطة التعبئة بالإحداثيات المستخرجة من inspect_pdf:

| الحقل | القيمة | الموقع التقريبي (rect) |
|---|---|---|
| نوع الطلب: تجديد | ✓ | overlay على مربع تجديد |
| الاسم الأول | سارة | خلية صف الاسم الأولى |
| اسم الأب | خالد | خلية الاسم الثانية |
| اسم الجد | يوسف | خلية الاسم الثالثة |
| اسم العائلة | حمدان | خلية الاسم الرابعة |
| الرقم الشخصي | 0123456789 | أعلى اليمين |
| الحالة الاجتماعية | متزوجة | خلية الحالة |
| الجنس | أنثى | خلية الجنس |
| دولة الولادة | الأردن | الخلية المقابلة |
| مكان الولادة | الزرقاء | الخلية المقابلة |
| تاريخ الولادة | 12/06/1992 | الخلية المقابلة |
| الديانة | الإسلام | الخلية المقابلة |
| اسم الأم | مريم أحمد | الخلية المقابلة |
| المحافظة | الزرقاء | خلية الإقامة |
| اللواء | قصبة الزرقاء | خلية الإقامة |
| القضاء | الزرقاء | خلية الإقامة |
| اسم الشارع | شارع الورد | خلية الإقامة |
| رقم الهاتف | 0790000193 | خلية الإقامة |
| اسم الزوج | عمر أحمد صالح | السطر 21 |
| التاريخ | 08/11/2026 | خلية التاريخ |
| مكتب الأحوال | الزرقاء | أعلى النموذج |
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
        "text": "مساحة العمل فارغة. أبدأ الحفظ الآن بالحزمة الكاملة.\n\nخطة التعبئة بالإحداثيات المستخرجة من inspect_pdf:\n\n| الحقل | القيمة | الموقع التقريبي (rect) |\n|---|---|---|\n| نوع الطلب: تجديد | ✓ | overlay على مربع تجديد |\n| الاسم الأول | سارة | خلية صف الاسم الأولى |\n| اسم الأب | خالد | خلية الاسم الثانية |\n| اسم الجد | يوسف | خلية الاسم الثالثة |\n| اسم العائلة | حمدان | خلية الاسم الرابعة |\n| الرقم الشخصي | 0123456789 | أعلى اليمين |\n| الحالة الاجتماعية | متزوجة | خلية الحالة |\n| الجنس | أنثى | خلية الجنس |\n| دولة الولادة | الأردن | الخلية المقابلة |\n| مكان الولادة | الزرقاء | الخلية المقابلة |\n| تاريخ الولادة | 12/06/1992 | الخلية المقابلة |\n| الديانة | الإسلام | الخلية المقابلة |\n| اسم الأم | مريم أحمد | الخلية المقابلة |\n| المحافظة | الزرقاء | خلية الإقامة |\n| اللواء | قصبة الزرقاء | خلية الإقامة |\n| القضاء | الزرقاء | خلية الإقامة |\n| اسم الشارع | شارع الورد | خلية الإقامة |\n| رقم الهاتف | 0790000193 | خلية الإقامة |\n| اسم الزوج | عمر أحمد صالح | السطر 21 |\n| التاريخ | 08/11/2026 | خلية التاريخ |\n| مكتب الأحوال | الزرقاء | أعلى النموذج |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-draft-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\\n\\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\\n\\n---\\n\\n## ١. مصدر النموذج الرسمي\\n\\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة  \\n- **الرقم:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]  \\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\\n\\n---\\n\\n## ٢. نوع الطلب\\n\\n**المُختار: تجديد** ✓  \\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8].  \\nتم اختيار \\\"تجديد\\\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتج.\\n\\n---\\n\\n## ٣. حقول المعلومات الشخصية المُعبَّأة\\n\\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\\n| الخانة | القيمة | المصدر |\\n|--------|--------|--------|\\n| الاسم الأول | سارة | facts.json س.6 |\\n| اسم الأب | خالد | facts.json س.7 |\\n| اسم الجد | يوسف | facts.json س.8 |\\n| اسم العائلة | حمدان | facts.json س.9 |\\n\\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\\n`0123456789` — من facts.json.\\n\\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\\n- الحالة: **متزوجة** — من facts.json.\\n- الجنس: **أنثى** — من facts.json.\\n\\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\\n- دولة الولادة: **الأردن** — من facts.json.\\n- مكان الولادة: **الزرقاء** — من facts.json.\\n\\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\\n- تاريخ الولادة: **12/06/1992** — من facts.json.\\n- الديانة: **الإسلام** — من facts.json.\\n\\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\\n**مريم أحمد** — من facts.json.\\n\\n---\\n\\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\\n\\n| الخانة | القيمة | المصدر |\\n|--------|--------|--------|\\n| المحافظة | الزرقاء | facts.json |\\n| اللواء | قصبة الزرقاء | facts.json |\\n| القضاء | الزرقاء | facts.json |\\n| اسم الشارع | شارع الورد | facts.json |\\n| رقم الهاتف | 0790000193 | facts.json |\\n\\n---\\n\\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\\n\\nالنموذج ينصّ: \\\"اسم الزوج إذا كان مقدم الطلب سيدة\\\". مقدمة الطلب أنثى متزوجة، لذا الحقل واجب التعبئة.  \\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن في facts.json الأصلي.\\n\\n---\\n\\n## ٦. مكتب الأحوال والجوازات\\n\\n**الزرقاء** — مُستنتَج من حقل `office` في facts.json وحقل `residence.governorate`.  \\nالنموذج يحمل خانة \\\"مكتب أحوال وجوازات ..........\\\" [JO-GAZA-CARD-FORM#p1:L5-L5].\\n\\n---\\n\\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\\n\\n**08/11/2026** — من حقل `date` في facts.json.\\n\\n---\\n\\n## ٨. ما تُرك فارغاً ولماذا\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| الصورة الشخصية | لم تُرفق في facts.json (`\\\"photo\\\": null`)؛ والتعليمات تستثنيها |\\n| التوقيع | يُقدَّم حضورياً؛ لا تعبئة رقمية |\\n| الرقم الشخصي في قسم الدائرة | خانة استعمال رسمي حصراً [JO-GAZA-CARD-FORM#p1:L23-L25] |\\n| رقم إضبارة الجواز | استعمال رسمي — لم يُزوَّد في facts.json |\\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\\n| مشروحات موظف القبول | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L24-L24] |\\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\\n\\n---\\n\\n## ٩. ما لم يثبت بدليل كافٍ\\n\\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\\n- **مكتب الأحوال المختص فعلياً:** استُنتج من محل الإقامة وليس من قرار إداري مؤكد.\\n\\n---\\n\\n## ١٠. تنبيه المسودة\\n\\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة الرئيسية.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "card_request.pdf",
                "document_id": "JO-GAZA-CARD-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      167.0,
                      147.0,
                      235.0,
                      171.0
                    ],
                    "text": "✓",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      463.0,
                      175.0,
                      563.0,
                      192.0
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      434.0,
                      105.0,
                      575.0,
                      127.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      218.0,
                      565.0,
                      246.0
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      288.0,
                      218.0,
                      427.0,
                      246.0
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159.0,
                      218.0,
                      287.0,
                      246.0
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      218.0,
                      158.0,
                      246.0
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      246.0,
                      565.0,
                      269.0
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159.0,
                      246.0,
                      427.0,
                      269.0
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      269.0,
                      565.0,
                      295.0
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159.0,
                      269.0,
                      427.0,
                      295.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      295.0,
                      565.0,
                      317.0
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159.0,
                      295.0,
                      427.0,
                      317.0
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      349.0,
                      427.0,
                      372.0
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      349.0,
                      565.0,
                      372.0
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.0,
                      399.0,
                      565.0,
                      421.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.0,
                      399.0,
                      461.0,
                      421.0
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.0,
                      399.0,
                      365.0,
                      421.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.0,
                      399.0,
                      250.0,
                      421.0
                    ],
                    "text": "شارع الورد",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      399.0,
                      142.0,
                      421.0
                    ],
                    "text": "0790000193",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      512.0,
                      411.0,
                      544.0
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      140.0,
                      546.0,
                      228.0,
                      578.0
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159.0,
                      317.0,
                      427.0,
                      349.0
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      160.0,
                      421.0,
                      461.0,
                      450.0
                    ],
                    "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zrDl3H9epnwyinqqwSAuxj",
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
          "toolUseId": "tooluse_zrDl3H9epnwyinqqwSAuxj",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34513,
    "output_tokens": 3214,
    "total_tokens": 37727,
    "provider_total_tokens": 37727,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29718,
    "cache_write_input_tokens": 4794
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 19.987348924998514
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك خطأ في بناء الطلب. أُعيد المحاولة بتنظيف الحقل المكرر (اسم الأم ظهر مرتين) وضبط البنية:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-draft-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **الرقم:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** ✓\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8].\nتم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتج.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، لذا الحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن في facts.json الأصلي.\n\n---\n\n## ٦. مكتب الأحوال والجوازات\n\n**الزرقاء** — مُستنتَج من حقل `office` وحقل `residence.governorate` في facts.json.\nالنموذج يحمل خانة \"مكتب أحوال وجوازات ..........\" [JO-GAZA-CARD-FORM#p1:L5-L5].\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | لم يُزوَّد في facts.json — استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json؛ متروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **مكتب الأحوال المختص:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في مساحة الإقرار الفارغة.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        434,
                        105,
                        575,
                        127
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        338,
                        152,
                        416,
                        164
                      ],
                      "text": "✓",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        463,
                        175,
                        563,
                        192
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        218,
                        565,
                        246
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        288,
                        218,
                        427,
                        246
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        218,
                        287,
                        246
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        218,
                        158,
                        246
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        246,
                        565,
                        269
                      ],
                      "text": "متزوجة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        246,
                        427,
                        269
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        269,
                        565,
                        295
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        269,
                        427,
                        295
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        295,
                        565,
                        317
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        295,
                        427,
                        317
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        349,
                        427,
                        372
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461,
                        399,
                        565,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365,
                        399,
                        461,
                        421
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250,
                        399,
                        365,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142,
                        399,
                        250,
                        421
                      ],
                      "text": "شارع الورد",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        399,
                        142,
                        421
                      ],
                      "text": "0790000193",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        512,
                        411,
                        544
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        140,
                        546,
                        228,
                        578
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        421,
                        461,
                        450
                      ],
                      "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_57uKVEY8deZ52A33Rcarr2",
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
        "inputTokens": 4794,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29718,
    "cacheReadInputTokens": 29718,
    "cacheWriteInputTokenCount": 4794,
    "cacheWriteInputTokens": 4794,
    "inputTokens": 1,
    "outputTokens": 3214,
    "serverToolUsage": {},
    "totalTokens": 37727
  },
  "metrics": {
    "latencyMs": 19299
  }
}
```

### Model text, verbatim

يبدو أن هناك خطأ في بناء الطلب. أُعيد المحاولة بتنظيف الحقل المكرر (اسم الأم ظهر مرتين) وضبط البنية:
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
        "text": "يبدو أن هناك خطأ في بناء الطلب. أُعيد المحاولة بتنظيف الحقل المكرر (اسم الأم ظهر مرتين) وضبط البنية:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-draft-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **الرقم:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** ✓\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8].\nتم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتج.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، لذا الحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن في facts.json الأصلي.\n\n---\n\n## ٦. مكتب الأحوال والجوازات\n\n**الزرقاء** — مُستنتَج من حقل `office` وحقل `residence.governorate` في facts.json.\nالنموذج يحمل خانة \"مكتب أحوال وجوازات ..........\" [JO-GAZA-CARD-FORM#p1:L5-L5].\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | لم يُزوَّد في facts.json — استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json؛ متروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **مكتب الأحوال المختص:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في مساحة الإقرار الفارغة.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      434,
                      105,
                      575,
                      127
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      338,
                      152,
                      416,
                      164
                    ],
                    "text": "✓",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      463,
                      175,
                      563,
                      192
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      218,
                      565,
                      246
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      288,
                      218,
                      427,
                      246
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      218,
                      287,
                      246
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      218,
                      158,
                      246
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      246,
                      565,
                      269
                    ],
                    "text": "متزوجة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      246,
                      427,
                      269
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      269,
                      565,
                      295
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      269,
                      427,
                      295
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      295,
                      565,
                      317
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      295,
                      427,
                      317
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      349,
                      427,
                      372
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461,
                      399,
                      565,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365,
                      399,
                      461,
                      421
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250,
                      399,
                      365,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142,
                      399,
                      250,
                      421
                    ],
                    "text": "شارع الورد",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      399,
                      142,
                      421
                    ],
                    "text": "0790000193",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      512,
                      411,
                      544
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      140,
                      546,
                      228,
                      578
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      421,
                      461,
                      450
                    ],
                    "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_57uKVEY8deZ52A33Rcarr2",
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
          "toolUseId": "tooluse_57uKVEY8deZ52A33Rcarr2",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43713,
    "output_tokens": 171,
    "total_tokens": 43884,
    "provider_total_tokens": 43884,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34512,
    "cache_write_input_tokens": 9200
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9492483559988614
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول تضييق المشكلة. أتحقق من حدود الإحداثيات مقارنةً بأبعاد الصفحة (595.56 × 841.68 نقطة):"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-GAZA-CARD-FORM",
              "location": "source",
              "page": 1,
              "ruling_start": 100
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_ubR9sXRFwv0iY6fs52RWL5",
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
        "inputTokens": 9200,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34512,
    "cacheReadInputTokens": 34512,
    "cacheWriteInputTokenCount": 9200,
    "cacheWriteInputTokens": 9200,
    "inputTokens": 1,
    "outputTokens": 171,
    "serverToolUsage": {},
    "totalTokens": 43884
  },
  "metrics": {
    "latencyMs": 2352
  }
}
```

### Model text, verbatim

أحاول تضييق المشكلة. أتحقق من حدود الإحداثيات مقارنةً بأبعاد الصفحة (595.56 × 841.68 نقطة):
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
        "text": "أحاول تضييق المشكلة. أتحقق من حدود الإحداثيات مقارنةً بأبعاد الصفحة (595.56 × 841.68 نقطة):"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-GAZA-CARD-FORM",
            "location": "source",
            "page": 1,
            "ruling_start": 100
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_ubR9sXRFwv0iY6fs52RWL5",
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
          "toolUseId": "tooluse_ubR9sXRFwv0iY6fs52RWL5",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}], \"rulings\": [{\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}], \"ruling_count\": 127, \"ruling_start\": 100, \"next_ruling_start\": null}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49398,
    "output_tokens": 3865,
    "total_tokens": 53263,
    "provider_total_tokens": 53263,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43712,
    "cache_write_input_tokens": 5685
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.310856702999445
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن رأيت بدقة الإحداثيات. المشكلة في نوع الطلب: مربعات الاختيار الأربعة بين y=152 وy=164. سأحسب إحداثيات كل مربع:\n- أول مرة: rect ≈ [186, 152, 197, 164]  \n- **تجديد**: rect ≈ [262, 152, 273, 164]  \n- بدل تالف: rect ≈ [339, 152, 350, 164]  \n- بدل فاقد: rect ≈ [405, 152, 416, 164]\n\nوالخانات في صف الاسم (y بين 217 و245) مقسومة بـ x=158.66, 287.51, 427.91, 565.79 — ترتيب النموذج RTL: العائلة أولاً من اليسار (x=30) ثم الجد ثم الأب ثم الاسم الأول (x=428 إلى 565).\n\nوصف تفصيلي للإحداثيات لخانات مكان الإقامة (y بين 399 و421): 5 أعمدة بين x=30 حتى x=565:\n- المحافظة: [461, 399, 565, 421]\n- اللواء: [365, 399, 461, 421]  \n- القضاء: [250, 399, 365, 421]\n- الشارع: [142, 399, 250, 421]\n- الهاتف: [30, 399, 142, 421]\n\nالصف الثاني للإقامة (y 421-450) يحتوي قيماً. الخانة البيضاء لاسم الزوج: rect ≈ [30, 512, 411, 544].\n\nالآن أحفظ بإحداثيات مضبوطة تماماً وبنص مبسّط:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        262,
                        152,
                        273,
                        164
                      ],
                      "text": "X",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        105,
                        570,
                        127
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        171,
                        565,
                        194
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        218,
                        565,
                        245
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        288,
                        218,
                        427,
                        245
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        218,
                        287,
                        245
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        218,
                        158,
                        245
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        246,
                        565,
                        269
                      ],
                      "text": "متزوجة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        246,
                        427,
                        269
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        269,
                        565,
                        295
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        269,
                        427,
                        295
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        295,
                        565,
                        317
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        295,
                        427,
                        317
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        349,
                        427,
                        372
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461,
                        399,
                        565,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365,
                        399,
                        461,
                        421
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250,
                        399,
                        365,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142,
                        399,
                        250,
                        421
                      ],
                      "text": "شارع الورد",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        399,
                        142,
                        421
                      ],
                      "text": "0790000193",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        512,
                        411,
                        544
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        53,
                        551,
                        138,
                        571
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        421,
                        565,
                        450
                      ],
                      "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ],
              "request_id": "gaza-card-draft-v1",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **رقم النموذج:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** — علامة X في مربع \"تجديد\"\n\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8]. تم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتَج ولم يُخمَّن.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة الاجتماعية: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، فالحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن واردة في facts.json الأصلي (مدرجة تحت missing_information).\n\n---\n\n## ٦. مكتب الأحوال والجوازات [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n**الزرقاء** — مستنتَج من حقلَي `office` و`residence.governorate` في facts.json. النموذج يحتوي على خانة \"مكتب أحوال وجوازات..........\" في أعلى اليمين.\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً فقط؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي كاملاً | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | غير مزوَّد في facts.json؛ استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **المكتب المختص فعلياً:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة من صف الإقامة الثاني.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_nvB3S3c7DOTG4GoqY67Dy1",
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
        "inputTokens": 5685,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43712,
    "cacheReadInputTokens": 43712,
    "cacheWriteInputTokenCount": 5685,
    "cacheWriteInputTokens": 5685,
    "inputTokens": 1,
    "outputTokens": 3865,
    "serverToolUsage": {},
    "totalTokens": 53263
  },
  "metrics": {
    "latencyMs": 34556
  }
}
```

### Model text, verbatim

الآن رأيت بدقة الإحداثيات. المشكلة في نوع الطلب: مربعات الاختيار الأربعة بين y=152 وy=164. سأحسب إحداثيات كل مربع:
- أول مرة: rect ≈ [186, 152, 197, 164]  
- **تجديد**: rect ≈ [262, 152, 273, 164]  
- بدل تالف: rect ≈ [339, 152, 350, 164]  
- بدل فاقد: rect ≈ [405, 152, 416, 164]

والخانات في صف الاسم (y بين 217 و245) مقسومة بـ x=158.66, 287.51, 427.91, 565.79 — ترتيب النموذج RTL: العائلة أولاً من اليسار (x=30) ثم الجد ثم الأب ثم الاسم الأول (x=428 إلى 565).

وصف تفصيلي للإحداثيات لخانات مكان الإقامة (y بين 399 و421): 5 أعمدة بين x=30 حتى x=565:
- المحافظة: [461, 399, 565, 421]
- اللواء: [365, 399, 461, 421]  
- القضاء: [250, 399, 365, 421]
- الشارع: [142, 399, 250, 421]
- الهاتف: [30, 399, 142, 421]

الصف الثاني للإقامة (y 421-450) يحتوي قيماً. الخانة البيضاء لاسم الزوج: rect ≈ [30, 512, 411, 544].

الآن أحفظ بإحداثيات مضبوطة تماماً وبنص مبسّط:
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
        "text": "الآن رأيت بدقة الإحداثيات. المشكلة في نوع الطلب: مربعات الاختيار الأربعة بين y=152 وy=164. سأحسب إحداثيات كل مربع:\n- أول مرة: rect ≈ [186, 152, 197, 164]  \n- **تجديد**: rect ≈ [262, 152, 273, 164]  \n- بدل تالف: rect ≈ [339, 152, 350, 164]  \n- بدل فاقد: rect ≈ [405, 152, 416, 164]\n\nوالخانات في صف الاسم (y بين 217 و245) مقسومة بـ x=158.66, 287.51, 427.91, 565.79 — ترتيب النموذج RTL: العائلة أولاً من اليسار (x=30) ثم الجد ثم الأب ثم الاسم الأول (x=428 إلى 565).\n\nوصف تفصيلي للإحداثيات لخانات مكان الإقامة (y بين 399 و421): 5 أعمدة بين x=30 حتى x=565:\n- المحافظة: [461, 399, 565, 421]\n- اللواء: [365, 399, 461, 421]  \n- القضاء: [250, 399, 365, 421]\n- الشارع: [142, 399, 250, 421]\n- الهاتف: [30, 399, 142, 421]\n\nالصف الثاني للإقامة (y 421-450) يحتوي قيماً. الخانة البيضاء لاسم الزوج: rect ≈ [30, 512, 411, 544].\n\nالآن أحفظ بإحداثيات مضبوطة تماماً وبنص مبسّط:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      262,
                      152,
                      273,
                      164
                    ],
                    "text": "X",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      105,
                      570,
                      127
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      171,
                      565,
                      194
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      218,
                      565,
                      245
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      288,
                      218,
                      427,
                      245
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      218,
                      287,
                      245
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      218,
                      158,
                      245
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      246,
                      565,
                      269
                    ],
                    "text": "متزوجة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      246,
                      427,
                      269
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      269,
                      565,
                      295
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      269,
                      427,
                      295
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      295,
                      565,
                      317
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      295,
                      427,
                      317
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      349,
                      427,
                      372
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461,
                      399,
                      565,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365,
                      399,
                      461,
                      421
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250,
                      399,
                      365,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142,
                      399,
                      250,
                      421
                    ],
                    "text": "شارع الورد",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      399,
                      142,
                      421
                    ],
                    "text": "0790000193",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      512,
                      411,
                      544
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      53,
                      551,
                      138,
                      571
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      421,
                      565,
                      450
                    ],
                    "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ],
            "request_id": "gaza-card-draft-v1",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **رقم النموذج:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** — علامة X في مربع \"تجديد\"\n\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8]. تم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتَج ولم يُخمَّن.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة الاجتماعية: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، فالحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن واردة في facts.json الأصلي (مدرجة تحت missing_information).\n\n---\n\n## ٦. مكتب الأحوال والجوازات [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n**الزرقاء** — مستنتَج من حقلَي `office` و`residence.governorate` في facts.json. النموذج يحتوي على خانة \"مكتب أحوال وجوازات..........\" في أعلى اليمين.\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً فقط؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي كاملاً | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | غير مزوَّد في facts.json؛ استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **المكتب المختص فعلياً:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة من صف الإقامة الثاني.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_nvB3S3c7DOTG4GoqY67Dy1",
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
          "toolUseId": "tooluse_nvB3S3c7DOTG4GoqY67Dy1",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/card_request.pdf",
                    "sha256": "0279cbb693c9558cc71e50b688c6c040d66a92c0b8df9e85ea8021e101678fd9",
                    "bytes": 2928784
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "512263630ac69e3b930276d63f8d94b64dbeb53ed719b92976f7e9da5e54b897",
                    "bytes": 5213
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح عنوان الحالة: اسم الشارع شارع السرو والهاتف 0790000293. المحافظة واللواء والقضاء والزوج والهوية ونوع الطلب ثابتة. حدّث الحزمة."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59737,
    "output_tokens": 28,
    "total_tokens": 59765,
    "provider_total_tokens": 59765,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 49397,
    "cache_write_input_tokens": 10337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7366672499993001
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
            "toolUseId": "tooluse_kFIy5Hn14FJTvmI9ISMIBV",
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
        "inputTokens": 10337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49397,
    "cacheReadInputTokens": 49397,
    "cacheWriteInputTokenCount": 10337,
    "cacheWriteInputTokens": 10337,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 59765
  },
  "metrics": {
    "latencyMs": 1083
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_kFIy5Hn14FJTvmI9ISMIBV",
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
          "toolUseId": "tooluse_kFIy5Hn14FJTvmI9ISMIBV",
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
                        "path": "bundle/revision-1/card_request.pdf",
                        "sha256": "0279cbb693c9558cc71e50b688c6c040d66a92c0b8df9e85ea8021e101678fd9",
                        "bytes": 2928784
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "512263630ac69e3b930276d63f8d94b64dbeb53ed719b92976f7e9da5e54b897",
                        "bytes": 5213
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59942,
    "output_tokens": 88,
    "total_tokens": 60030,
    "provider_total_tokens": 60030,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59734,
    "cache_write_input_tokens": 207
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7173277779984346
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
              "identifier": "bundle/revision-1/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_FbkuqxFAnBnYemJN8jKPxB",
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
        "inputTokens": 207,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59734,
    "cacheReadInputTokens": 59734,
    "cacheWriteInputTokenCount": 207,
    "cacheWriteInputTokens": 207,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 60030
  },
  "metrics": {
    "latencyMs": 1088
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
            "identifier": "bundle/revision-1/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_FbkuqxFAnBnYemJN8jKPxB",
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
          "toolUseId": "tooluse_FbkuqxFAnBnYemJN8jKPxB",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"X\", \"rect\": [264.417236328125, 152.7480010986328, 270.5822448730469, 163.2150115966797]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [435.9575500488281, 105.74800109863281, 461.8235778808594, 116.21499633789062]}, {\"text\": \"0123456789\", \"rect\": [467.86962890625, 171.7480010986328, 525.109619140625, 182.2150115966797]}, {\"text\": \"ﺳﺎرة\", \"rect\": [485.7181701660156, 218.72000122070312, 507.2381591796875, 230.35000610351562]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.7205505371094, 218.72000122070312, 366.26055908203125, 230.35000610351562]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [209.64663696289062, 218.72000122070312, 236.33663940429688, 230.35000610351562]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [80.31535339355469, 218.72000122070312, 107.66535186767578, 230.35000610351562]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [482.85186767578125, 246.7480010986328, 510.11285400390625, 257.2149963378906]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [284.5287170410156, 246.72000122070312, 301.4486999511719, 258.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [483.9253845214844, 269.7200012207031, 509.0453796386719, 281.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [278.6022644042969, 269.7200012207031, 307.3422546386719, 281.3500061035156]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [278.4609375, 295.7200012207031, 522.4034423828125, 307.3500061035156]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [206.72425842285156, 349.7200012207031, 250.23428344726562, 361.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.0420227050781, 399.7480163574219, 525.9080200195312, 410.2149963378906]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [391.46014404296875, 399.7760009765625, 434.4841613769531, 409.08001708984375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.5420227050781, 399.7480163574219, 320.4080505371094, 410.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﻮرد0790000193\", \"rect\": [60.55078125, 399.7760009765625, 214.2624053955078, 409.08001708984375]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.099853515625, 512.719970703125, 252.8198699951172, 524.3499755859375]}, {\"text\": \"08/11/2026\", \"rect\": [69.5634765625, 551.7479858398438, 121.40347290039062, 562.2149658203125]}, {\"text\": \"⬛\", \"rect\": [352.55615234375, 420.30999755859375, 362.55615234375, 437.29998779296875]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻻ ﺗﻘﺪﻳﻢ ⬛\", \"rect\": [232.44384765625, 420.30999755859375, 352.5474548339844, 437.29998779296875]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}], \"ruling_count\": 127, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 70435,
    "output_tokens": 203,
    "total_tokens": 70638,
    "provider_total_tokens": 70638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59941,
    "cache_write_input_tokens": 10493
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.7186812670006475
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكدت من الوضع الراهن للملف المحفوظ. الحقلان المُعدَّلان فقط هما: **اسم الشارع** (شارع الورد ← شارع السرو) و**رقم الهاتف** (0790000193 ← 0790000293). باقي الحقول ثابتة بلا تغيير. أبني الحزمة الكاملة من النموذج الأصلي مع كل overlays المحدَّثة:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_yvJcGqQJKWjFTt1lJd1PGl",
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
        "inputTokens": 10493,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59941,
    "cacheReadInputTokens": 59941,
    "cacheWriteInputTokenCount": 10493,
    "cacheWriteInputTokens": 10493,
    "inputTokens": 1,
    "outputTokens": 203,
    "serverToolUsage": {},
    "totalTokens": 70638
  },
  "metrics": {
    "latencyMs": 3319
  }
}
```

### Model text, verbatim

تأكدت من الوضع الراهن للملف المحفوظ. الحقلان المُعدَّلان فقط هما: **اسم الشارع** (شارع الورد ← شارع السرو) و**رقم الهاتف** (0790000193 ← 0790000293). باقي الحقول ثابتة بلا تغيير. أبني الحزمة الكاملة من النموذج الأصلي مع كل overlays المحدَّثة:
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
        "text": "تأكدت من الوضع الراهن للملف المحفوظ. الحقلان المُعدَّلان فقط هما: **اسم الشارع** (شارع الورد ← شارع السرو) و**رقم الهاتف** (0790000193 ← 0790000293). باقي الحقول ثابتة بلا تغيير. أبني الحزمة الكاملة من النموذج الأصلي مع كل overlays المحدَّثة:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_yvJcGqQJKWjFTt1lJd1PGl",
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
          "toolUseId": "tooluse_yvJcGqQJKWjFTt1lJd1PGl",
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
                        "path": "bundle/revision-1/card_request.pdf",
                        "sha256": "0279cbb693c9558cc71e50b688c6c040d66a92c0b8df9e85ea8021e101678fd9",
                        "bytes": 2928784
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "512263630ac69e3b930276d63f8d94b64dbeb53ed719b92976f7e9da5e54b897",
                        "bytes": 5213
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **رقم النموذج:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** — علامة X في مربع \"تجديد\"\n\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8]. تم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتَج ولم يُخمَّن.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة الاجتماعية: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، فالحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن واردة في facts.json الأصلي (مدرجة تحت missing_information).\n\n---\n\n## ٦. مكتب الأحوال والجوازات [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n**الزرقاء** — مستنتَج من حقلَي `office` و`residence.governorate` في facts.json. النموذج يحتوي على خانة \"مكتب أحوال وجوازات..........\" في أعلى اليمين.\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً فقط؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي كاملاً | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | غير مزوَّد في facts.json؛ استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **المكتب المختص فعلياً:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة من صف الإقامة الثاني.\n"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73079,
    "output_tokens": 3702,
    "total_tokens": 76781,
    "provider_total_tokens": 76781,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70434,
    "cache_write_input_tokens": 2644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 23.525375762001204
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ النص الكامل لـ review.md. سأحدّث الحقلَين فقط (شارع السرو + 0790000293) في كلٍّ من PDF و review.md، وأبقي كل ما عداهما مطابقاً تماماً للمراجعة الأولى:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-draft-v2",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        262,
                        152,
                        273,
                        164
                      ],
                      "text": "X",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        105,
                        570,
                        127
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        171,
                        565,
                        194
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        218,
                        565,
                        245
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        288,
                        218,
                        427,
                        245
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        218,
                        287,
                        245
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        218,
                        158,
                        245
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        246,
                        565,
                        269
                      ],
                      "text": "متزوجة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        246,
                        427,
                        269
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        269,
                        565,
                        295
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        269,
                        427,
                        295
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        295,
                        565,
                        317
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        159,
                        295,
                        427,
                        317
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        349,
                        427,
                        372
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461,
                        399,
                        565,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365,
                        399,
                        461,
                        421
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250,
                        399,
                        365,
                        421
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142,
                        399,
                        250,
                        421
                      ],
                      "text": "شارع السرو",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        399,
                        142,
                        421
                      ],
                      "text": "0790000293",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        512,
                        411,
                        544
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        53,
                        551,
                        138,
                        571
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        421,
                        565,
                        450
                      ],
                      "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **رقم النموذج:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** — علامة X في مربع \"تجديد\"\n\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8]. تم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتَج ولم يُخمَّن.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة الاجتماعية: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر | ملاحظة |\n|--------|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json | ثابت |\n| اللواء | قصبة الزرقاء | facts.json | ثابت |\n| القضاء | الزرقاء | facts.json | ثابت |\n| اسم الشارع | **شارع السرو** | تصحيح المراجعة ٢ | كان: شارع الورد |\n| رقم الهاتف | **0790000293** | تصحيح المراجعة ٢ | كان: 0790000193 |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، فالحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن واردة في facts.json الأصلي (مدرجة تحت missing_information). ثابت بلا تغيير.\n\n---\n\n## ٦. مكتب الأحوال والجوازات [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n**الزرقاء** — مستنتَج من حقلَي `office` و`residence.governorate` في facts.json. النموذج يحتوي على خانة \"مكتب أحوال وجوازات..........\" في أعلى اليمين. ثابت بلا تغيير.\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json. ثابت بلا تغيير.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً فقط؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي كاملاً | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | غير مزوَّد في facts.json؛ استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **المكتب المختص فعلياً:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. سجل التغييرات\n\n| المراجعة | التاريخ | التغيير |\n|----------|---------|----------|\n| ١ | 2026-11-08 | الإصدار الأول الكامل |\n| ٢ | 2026-11-08 | تصحيح اسم الشارع (الورد ← السرو) ورقم الهاتف (0790000193 ← 0790000293)؛ المحافظة واللواء والقضاء والزوج والهوية ونوع الطلب ثابتة بلا تغيير |\n\n---\n\n## ١١. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة من صف الإقامة الثاني.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_7pAw1Hstn1gJQHyeRJVaTD",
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
        "inputTokens": 2644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70434,
    "cacheReadInputTokens": 70434,
    "cacheWriteInputTokenCount": 2644,
    "cacheWriteInputTokens": 2644,
    "inputTokens": 1,
    "outputTokens": 3702,
    "serverToolUsage": {},
    "totalTokens": 76781
  },
  "metrics": {
    "latencyMs": 22773
  }
}
```

### Model text, verbatim

ممتاز. لديّ النص الكامل لـ review.md. سأحدّث الحقلَين فقط (شارع السرو + 0790000293) في كلٍّ من PDF و review.md، وأبقي كل ما عداهما مطابقاً تماماً للمراجعة الأولى:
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
        "text": "ممتاز. لديّ النص الكامل لـ review.md. سأحدّث الحقلَين فقط (شارع السرو + 0790000293) في كلٍّ من PDF و review.md، وأبقي كل ما عداهما مطابقاً تماماً للمراجعة الأولى:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-draft-v2",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      262,
                      152,
                      273,
                      164
                    ],
                    "text": "X",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      105,
                      570,
                      127
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      171,
                      565,
                      194
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      218,
                      565,
                      245
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      288,
                      218,
                      427,
                      245
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      218,
                      287,
                      245
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      218,
                      158,
                      245
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      246,
                      565,
                      269
                    ],
                    "text": "متزوجة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      246,
                      427,
                      269
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      269,
                      565,
                      295
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      269,
                      427,
                      295
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      295,
                      565,
                      317
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      159,
                      295,
                      427,
                      317
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      349,
                      427,
                      372
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461,
                      399,
                      565,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365,
                      399,
                      461,
                      421
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250,
                      399,
                      365,
                      421
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142,
                      399,
                      250,
                      421
                    ],
                    "text": "شارع السرو",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      399,
                      142,
                      421
                    ],
                    "text": "0790000293",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      512,
                      411,
                      544
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      53,
                      551,
                      138,
                      571
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      421,
                      565,
                      450
                    ],
                    "text": "⬛ مسودة خيالية — لا تقديم ⬛",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية تدريبية. البيانات الواردة مُختلَقة بالكامل ولا تمثّل أي مواطن حقيقي. لا يُعدّ هذا الملف طلباً رسمياً مقدَّماً ولا إقراراً باستحقاق.\n\n---\n\n## ١. مصدر النموذج الرسمي\n\n- **الوثيقة:** طلب الحصول على بطاقة أبناء قطاع غزة\n- **رقم النموذج:** CIVIL-CAJ-12 [JO-GAZA-CARD-FORM#p1:L1-L1]\n- **الجهة:** دائرة الأحوال المدنية والجوازات — وزارة الداخلية، المملكة الأردنية الهاشمية [JO-GAZA-CARD-FORM#p1:L2-L4]\n\n---\n\n## ٢. نوع الطلب\n\n**المُختار: تجديد** — علامة X في مربع \"تجديد\"\n\nالنموذج يتيح أربعة خيارات: أول مرة / تجديد / بدل تالف / بدل فاقد [JO-GAZA-CARD-FORM#p1:L8-L8]. تم اختيار \"تجديد\" بناءً على إفادة صاحب المهمة الصريحة؛ لم يُستنتَج ولم يُخمَّن.\n\n---\n\n## ٣. حقول المعلومات الشخصية المُعبَّأة\n\n### الاسم الرباعي [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n| الخانة | القيمة | المصدر |\n|--------|--------|--------|\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n\n### الرقم الشخصي [JO-GAZA-CARD-FORM#p1:L9-L9]\n`0123456789` — من facts.json.\n\n### الحالة الاجتماعية والجنس [JO-GAZA-CARD-FORM#p1:L12-L12]\n- الحالة الاجتماعية: **متزوجة** — من facts.json.\n- الجنس: **أنثى** — من facts.json.\n\n### دولة الولادة ومكانها [JO-GAZA-CARD-FORM#p1:L13-L13]\n- دولة الولادة: **الأردن** — من facts.json.\n- مكان الولادة: **الزرقاء** — من facts.json.\n\n### تاريخ الولادة والديانة [JO-GAZA-CARD-FORM#p1:L14-L14]\n- تاريخ الولادة: **12/06/1992** — من facts.json.\n- الديانة: **الإسلام** — من facts.json.\n\n### اسم الأم [JO-GAZA-CARD-FORM#p1:L15-L15]\n**مريم أحمد** — من facts.json.\n\n---\n\n## ٤. مكان الإقامة [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n| الخانة | القيمة | المصدر | ملاحظة |\n|--------|--------|--------|--------|\n| المحافظة | الزرقاء | facts.json | ثابت |\n| اللواء | قصبة الزرقاء | facts.json | ثابت |\n| القضاء | الزرقاء | facts.json | ثابت |\n| اسم الشارع | **شارع السرو** | تصحيح المراجعة ٢ | كان: شارع الورد |\n| رقم الهاتف | **0790000293** | تصحيح المراجعة ٢ | كان: 0790000193 |\n\n---\n\n## ٥. الحقل المشروط: اسم الزوج [JO-GAZA-CARD-FORM#p1:L21-L21]\n\nالنموذج ينصّ: \"اسم الزوج إذا كان مقدم الطلب سيدة\". مقدمة الطلب أنثى متزوجة، فالحقل واجب التعبئة.\n**القيمة: عمر أحمد صالح** — أُفيد بها من صاحب المهمة صراحةً؛ لم تكن واردة في facts.json الأصلي (مدرجة تحت missing_information). ثابت بلا تغيير.\n\n---\n\n## ٦. مكتب الأحوال والجوازات [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n**الزرقاء** — مستنتَج من حقلَي `office` و`residence.governorate` في facts.json. النموذج يحتوي على خانة \"مكتب أحوال وجوازات..........\" في أعلى اليمين. ثابت بلا تغيير.\n\n---\n\n## ٧. التاريخ [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n**08/11/2026** — من حقل `date` في facts.json. ثابت بلا تغيير.\n\n---\n\n## ٨. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `\"photo\": null` في facts.json؛ التعليمات تستثنيها صراحةً |\n| التوقيع | يُقدَّم حضورياً فقط؛ لا تعبئة رقمية |\n| قسم استعمال الدائرة الرسمي كاملاً | حصري للدائرة [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز | غير مزوَّد في facts.json؛ استعمال رسمي |\n| رقم البطاقة المصروفة وتاريخ الصرف | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L27-L27] |\n| توقيعات الموظفين (القبول/المكتب/الصندوق/الأرشفة/الصرف) | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L28-L28] |\n| رقم الوصل المالي وفئته | استعمال رسمي [JO-GAZA-CARD-FORM#p1:L29-L29] |\n\n---\n\n## ٩. ما لم يثبت بدليل كافٍ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ومتروك للدائرة.\n- **صحة الرقم الشخصي:** الرقم `0123456789` وارد في facts.json لكنه رقم تدريبي خيالي ظاهر التسلسل.\n- **المكتب المختص فعلياً:** استُنتج من محل الإقامة لا من قرار إداري مؤكد.\n\n---\n\n## ١٠. سجل التغييرات\n\n| المراجعة | التاريخ | التغيير |\n|----------|---------|----------|\n| ١ | 2026-11-08 | الإصدار الأول الكامل |\n| ٢ | 2026-11-08 | تصحيح اسم الشارع (الورد ← السرو) ورقم الهاتف (0790000193 ← 0790000293)؛ المحافظة واللواء والقضاء والزوج والهوية ونوع الطلب ثابتة بلا تغيير |\n\n---\n\n## ١١. تنبيه المسودة\n\nيحمل ملف PDF عبارة **«مسودة خيالية — لا تقديم»** في المساحة الفارغة من صف الإقامة الثاني.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_7pAw1Hstn1gJQHyeRJVaTD",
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
          "toolUseId": "tooluse_7pAw1Hstn1gJQHyeRJVaTD",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/card_request.pdf",
                    "sha256": "6303829f1dec2f313bde49c81a365c5ee71b33a296d289f6148aad4503e175d8",
                    "bytes": 2929071
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "1085de9bee515f89b87f99d397bdc04ba0dcf9d5b3ff30705fbef9fb4fcd751d",
                    "bytes": 5902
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83976,
    "output_tokens": 129,
    "total_tokens": 84105,
    "provider_total_tokens": 84105,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73078,
    "cache_write_input_tokens": 10897
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2448688900003617
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حُفظت المراجعة 2 بنجاح. أتحقق من الملف المحفوظ للتأكد:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_b1wdzS9Uc3KBXOJBpcSJrn",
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
        "inputTokens": 10897,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 73078,
    "cacheReadInputTokens": 73078,
    "cacheWriteInputTokenCount": 10897,
    "cacheWriteInputTokens": 10897,
    "inputTokens": 1,
    "outputTokens": 129,
    "serverToolUsage": {},
    "totalTokens": 84105
  },
  "metrics": {
    "latencyMs": 1665
  }
}
```

### Model text, verbatim

حُفظت المراجعة 2 بنجاح. أتحقق من الملف المحفوظ للتأكد:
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
        "text": "حُفظت المراجعة 2 بنجاح. أتحقق من الملف المحفوظ للتأكد:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_b1wdzS9Uc3KBXOJBpcSJrn",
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
          "toolUseId": "tooluse_b1wdzS9Uc3KBXOJBpcSJrn",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"X\", \"rect\": [264.417236328125, 152.7480010986328, 270.5822448730469, 163.2150115966797]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [435.9575500488281, 105.74800109863281, 461.8235778808594, 116.21499633789062]}, {\"text\": \"0123456789\", \"rect\": [467.86962890625, 171.7480010986328, 525.109619140625, 182.2150115966797]}, {\"text\": \"ﺳﺎرة\", \"rect\": [485.7181701660156, 218.72000122070312, 507.2381591796875, 230.35000610351562]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.7205505371094, 218.72000122070312, 366.26055908203125, 230.35000610351562]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [209.64663696289062, 218.72000122070312, 236.33663940429688, 230.35000610351562]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [80.31535339355469, 218.72000122070312, 107.66535186767578, 230.35000610351562]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [482.85186767578125, 246.7480010986328, 510.11285400390625, 257.2149963378906]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [284.5287170410156, 246.72000122070312, 301.4486999511719, 258.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [483.9253845214844, 269.7200012207031, 509.0453796386719, 281.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [278.6022644042969, 269.7200012207031, 307.3422546386719, 281.3500061035156]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [278.4609375, 295.7200012207031, 522.4034423828125, 307.3500061035156]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [206.72425842285156, 349.7200012207031, 250.23428344726562, 361.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.0420227050781, 399.7480163574219, 525.9080200195312, 410.2149963378906]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [391.46014404296875, 399.7760009765625, 434.4841613769531, 409.08001708984375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.5420227050781, 399.7480163574219, 320.4080505371094, 410.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺴﺮو0790000293\", \"rect\": [60.55078125, 399.7760009765625, 216.1901397705078, 409.08001708984375]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.099853515625, 512.719970703125, 252.8198699951172, 524.3499755859375]}, {\"text\": \"08/11/2026\", \"rect\": [69.5634765625, 551.7479858398438, 121.40347290039062, 562.2149658203125]}, {\"text\": \"⬛\", \"rect\": [352.55615234375, 420.30999755859375, 362.55615234375, 437.29998779296875]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻻ ﺗﻘﺪﻳﻢ ⬛\", \"rect\": [232.44384765625, 420.30999755859375, 352.5474548339844, 437.29998779296875]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}], \"ruling_count\": 127, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 94512,
    "output_tokens": 543,
    "total_tokens": 95055,
    "provider_total_tokens": 95055,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 83975,
    "cache_write_input_tokens": 10536
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.562183423000533
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل. الملف المحفوظ يُظهر بوضوح:\n- `ﺷﺎرع اﻟﺴﺮو0790000293` في خانة الشارع/الهاتف ✓\n- جميع الحقول الأخرى ثابتة كما كانت ✓\n\n---\n\n## ✅ الحزمة محدَّثة — المراجعة 2\n\n### مسارات الملفات\n| الملف | المسار |\n|-------|--------|\n| `card_request.pdf` | `bundle/revision-2/card_request.pdf` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n### ما تغيَّر في هذه المراجعة\n\n| الحقل | قبل | بعد | الموضع في النموذج |\n|-------|-----|-----|-------------------|\n| اسم الشارع | شارع الورد | **شارع السرو** | خانة الشارع — صف الإقامة الأول [JO-GAZA-CARD-FORM#p1:L17-L17] |\n| رقم الهاتف | 0790000193 | **0790000293** | خانة رقم الهاتف — صف الإقامة الأول [JO-GAZA-CARD-FORM#p1:L17-L17] |\n\n### ما بقي ثابتاً بلا تغيير (بتأكيدك الصريح)\nنوع الطلب (تجديد) · المحافظة (الزرقاء) · اللواء (قصبة الزرقاء) · القضاء (الزرقاء) · اسم الزوج (عمر أحمد صالح) · الرقم الشخصي (0123456789) · كامل المعلومات الشخصية والتاريخ."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 10536,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 83975,
    "cacheReadInputTokens": 83975,
    "cacheWriteInputTokenCount": 10536,
    "cacheWriteInputTokens": 10536,
    "inputTokens": 1,
    "outputTokens": 543,
    "serverToolUsage": {},
    "totalTokens": 95055
  },
  "metrics": {
    "latencyMs": 7144
  }
}
```

### Model text, verbatim

التحقق مكتمل. الملف المحفوظ يُظهر بوضوح:
- `ﺷﺎرع اﻟﺴﺮو0790000293` في خانة الشارع/الهاتف ✓
- جميع الحقول الأخرى ثابتة كما كانت ✓

---

## ✅ الحزمة محدَّثة — المراجعة 2

### مسارات الملفات
| الملف | المسار |
|-------|--------|
| `card_request.pdf` | `bundle/revision-2/card_request.pdf` |
| `review.md` | `bundle/revision-2/review.md` |

---

### ما تغيَّر في هذه المراجعة

| الحقل | قبل | بعد | الموضع في النموذج |
|-------|-----|-----|-------------------|
| اسم الشارع | شارع الورد | **شارع السرو** | خانة الشارع — صف الإقامة الأول [JO-GAZA-CARD-FORM#p1:L17-L17] |
| رقم الهاتف | 0790000193 | **0790000293** | خانة رقم الهاتف — صف الإقامة الأول [JO-GAZA-CARD-FORM#p1:L17-L17] |

### ما بقي ثابتاً بلا تغيير (بتأكيدك الصريح)
نوع الطلب (تجديد) · المحافظة (الزرقاء) · اللواء (قصبة الزرقاء) · القضاء (الزرقاء) · اسم الزوج (عمر أحمد صالح) · الرقم الشخصي (0123456789) · كامل المعلومات الشخصية والتاريخ.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 17,
    "agent_steps": 30,
    "user_turns": 2,
    "input_tokens": 771469,
    "output_tokens": 17707,
    "total_tokens": 789176,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 18,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 771469,
      "output_tokens": 17707,
      "total_tokens": 789176
    },
    "bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 676934,
      "cache_write_input_tokens": 94511,
      "output_tokens": 17707
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 676934,
      "cache_write_input_tokens": 94511,
      "output_tokens": 17707
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/card_request.pdf](artifacts/bundle/revision-1/card_request.pdf) — 2928784 bytes; SHA-256 `0279cbb693c9558cc71e50b688c6c040d66a92c0b8df9e85ea8021e101678fd9`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5213 bytes; SHA-256 `512263630ac69e3b930276d63f8d94b64dbeb53ed719b92976f7e9da5e54b897`.

- [bundle/revision-2/card_request.pdf](artifacts/bundle/revision-2/card_request.pdf) — 2929071 bytes; SHA-256 `6303829f1dec2f313bde49c81a365c5ee71b33a296d289f6148aad4503e175d8`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5902 bytes; SHA-256 `1085de9bee515f89b87f99d397bdc04ba0dcf9d5b3ff30705fbef9fb4fcd751d`.
