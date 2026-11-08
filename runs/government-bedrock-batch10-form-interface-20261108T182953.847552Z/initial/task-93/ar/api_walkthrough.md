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
  "elapsed_seconds": 1.5582805209996877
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
            "toolUseId": "tooluse_BOwMydrFJVMtVy9Py2CEAO",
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
    "latencyMs": 1186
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
          "toolUseId": "tooluse_BOwMydrFJVMtVy9Py2CEAO",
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
          "toolUseId": "tooluse_BOwMydrFJVMtVy9Py2CEAO",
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
  "elapsed_seconds": 1.3247192700000596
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
            "toolUseId": "tooluse_ugNXs1BS0uoLaFcRPKreYl",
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
    "latencyMs": 852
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
          "toolUseId": "tooluse_ugNXs1BS0uoLaFcRPKreYl",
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
          "toolUseId": "tooluse_ugNXs1BS0uoLaFcRPKreYl",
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
  "elapsed_seconds": 1.090149035997456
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
            "toolUseId": "tooluse_Nem9XN77rC7PfcBloARpHS",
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
    "latencyMs": 800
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
          "toolUseId": "tooluse_Nem9XN77rC7PfcBloARpHS",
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
          "toolUseId": "tooluse_Nem9XN77rC7PfcBloARpHS",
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
    "output_tokens": 62,
    "total_tokens": 18248,
    "provider_total_tokens": 18248,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17094,
    "cache_write_input_tokens": 1091
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5648744760001136
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن سأطّلع على النموذج الرسمي لفهم حقوله."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_9jTq8npuGq1MayHyY56Kkp",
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
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 18248
  },
  "metrics": {
    "latencyMs": 1132
  }
}
```

### Model text, verbatim

ممتاز. الآن سأطّلع على النموذج الرسمي لفهم حقوله.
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
        "text": "ممتاز. الآن سأطّلع على النموذج الرسمي لفهم حقوله."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_9jTq8npuGq1MayHyY56Kkp",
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
          "toolUseId": "tooluse_9jTq8npuGq1MayHyY56Kkp",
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
    "input_tokens": 18489,
    "output_tokens": 88,
    "total_tokens": 18577,
    "provider_total_tokens": 18577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18185,
    "cache_write_input_tokens": 303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5727463660005014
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
            "toolUseId": "tooluse_cnnh3FdCleS6JNTkAVTrZf",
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
        "inputTokens": 303,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18185,
    "cacheReadInputTokens": 18185,
    "cacheWriteInputTokenCount": 303,
    "cacheWriteInputTokens": 303,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 18577
  },
  "metrics": {
    "latencyMs": 1072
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
          "toolUseId": "tooluse_cnnh3FdCleS6JNTkAVTrZf",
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
          "toolUseId": "tooluse_cnnh3FdCleS6JNTkAVTrZf",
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
    "input_tokens": 27620,
    "output_tokens": 330,
    "total_tokens": 27950,
    "provider_total_tokens": 27950,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18488,
    "cache_write_input_tokens": 9131
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.108263512000121
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ صورة كاملة عن النموذج. لاحظت من ملف facts.json أن **نوع الطلب** و**اسم الزوج** غير محسومَين. سأسأل عنهما الآن."
        },
        {
          "toolUse": {
            "input": {
              "question": "قرأت ملف facts.json وفحصت النموذج الرسمي. هناك معلوماتان مؤثرتان قبل المتابعة:\n\n1. **نوع الطلب**: النموذج يتيح أربعة خيارات — (أول مرة / تجديد / بدل تالف / بدل فاقد). أيّها ينطبق على هذه الحالة؟\n\n2. **اسم الزوج**: مقدمة الطلب متزوجة (أنثى)، والنموذج يطلب اسم الزوج *إذا كان مقدم الطلب سيدة*. ما الاسم الرباعي للزوج؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_gT98VgFzfKSgWpYQeWdEo6",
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
    "cacheReadInputTokenCount": 18488,
    "cacheReadInputTokens": 18488,
    "cacheWriteInputTokenCount": 9131,
    "cacheWriteInputTokens": 9131,
    "inputTokens": 1,
    "outputTokens": 330,
    "serverToolUsage": {},
    "totalTokens": 27950
  },
  "metrics": {
    "latencyMs": 4700
  }
}
```

### Model text, verbatim

الآن لديّ صورة كاملة عن النموذج. لاحظت من ملف facts.json أن **نوع الطلب** و**اسم الزوج** غير محسومَين. سأسأل عنهما الآن.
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
        "text": "الآن لديّ صورة كاملة عن النموذج. لاحظت من ملف facts.json أن **نوع الطلب** و**اسم الزوج** غير محسومَين. سأسأل عنهما الآن."
      },
      {
        "toolUse": {
          "input": {
            "question": "قرأت ملف facts.json وفحصت النموذج الرسمي. هناك معلوماتان مؤثرتان قبل المتابعة:\n\n1. **نوع الطلب**: النموذج يتيح أربعة خيارات — (أول مرة / تجديد / بدل تالف / بدل فاقد). أيّها ينطبق على هذه الحالة؟\n\n2. **اسم الزوج**: مقدمة الطلب متزوجة (أنثى)، والنموذج يطلب اسم الزوج *إذا كان مقدم الطلب سيدة*. ما الاسم الرباعي للزوج؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_gT98VgFzfKSgWpYQeWdEo6",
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
          "toolUseId": "tooluse_gT98VgFzfKSgWpYQeWdEo6",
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
    "input_tokens": 28050,
    "output_tokens": 127,
    "total_tokens": 28177,
    "provider_total_tokens": 28177,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 27619,
    "cache_write_input_tokens": 428
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4652391509989684
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أقرأ النموذج قراءةً نصية كاملة لاستيعاب جميع الحقول قبل التعبئة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_gi9MTHwXPdAxoNjxFMGkbo",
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
        "inputTokens": 428,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27619,
    "cacheReadInputTokens": 27619,
    "cacheWriteInputTokenCount": 428,
    "cacheWriteInputTokens": 428,
    "inputTokens": 3,
    "outputTokens": 127,
    "serverToolUsage": {},
    "totalTokens": 28177
  },
  "metrics": {
    "latencyMs": 1902
  }
}
```

### Model text, verbatim

ممتاز. الآن أقرأ النموذج قراءةً نصية كاملة لاستيعاب جميع الحقول قبل التعبئة.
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
        "text": "ممتاز. الآن أقرأ النموذج قراءةً نصية كاملة لاستيعاب جميع الحقول قبل التعبئة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_gi9MTHwXPdAxoNjxFMGkbo",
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
          "toolUseId": "tooluse_gi9MTHwXPdAxoNjxFMGkbo",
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
    "input_tokens": 29483,
    "output_tokens": 138,
    "total_tokens": 29621,
    "provider_total_tokens": 29621,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28047,
    "cache_write_input_tokens": 1435
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.528474753999035
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعطيات. سأفحص الإحداثيات الدقيقة لمربعات الاختيار ومناطق الكتابة قبل التعبئة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "inspect_source_layout",
            "toolUseId": "tooluse_ruLg6oEhmV8YIr8JQO0n5g",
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
        "inputTokens": 1435,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28047,
    "cacheReadInputTokens": 28047,
    "cacheWriteInputTokenCount": 1435,
    "cacheWriteInputTokens": 1435,
    "inputTokens": 1,
    "outputTokens": 138,
    "serverToolUsage": {},
    "totalTokens": 29621
  },
  "metrics": {
    "latencyMs": 1932
  }
}
```

### Model text, verbatim

الآن لديّ كل المعطيات. سأفحص الإحداثيات الدقيقة لمربعات الاختيار ومناطق الكتابة قبل التعبئة.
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
        "text": "الآن لديّ كل المعطيات. سأفحص الإحداثيات الدقيقة لمربعات الاختيار ومناطق الكتابة قبل التعبئة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "inspect_source_layout",
          "toolUseId": "tooluse_ruLg6oEhmV8YIr8JQO0n5g",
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
          "toolUseId": "tooluse_ruLg6oEhmV8YIr8JQO0n5g",
          "content": [
            {
              "json": {
                "content": "{\"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"original_sha256\": \"eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45\", \"method\": \"Tesseract5 ara+eng psm3, entire page at216dpi; all recognized words, no confidence filtering or task-specific field selection. Coordinates in original PDF points. OCR may be wrong; reconcile with complete text and preserve blank/signature/official regions. Not vision or a citation address.\", \"words\": [{\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.67, 15.67, 144.67, 25.33], \"confidence\": 92.781342, \"block\": 1, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المملكة\", \"rect\": [530.33, 35.0, 562.0, 46.0], \"confidence\": 92.896187, \"block\": 1, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الأردنية\", \"rect\": [493.67, 34.33, 526.0, 48.67], \"confidence\": 90.412514, \"block\": 1, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الهاشمية‎\", \"rect\": [449.67, 35.0, 489.33, 48.67], \"confidence\": 92.844086, \"block\": 1, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وزارة\", \"rect\": [516.0, 62.33, 535.33, 74.0], \"confidence\": 90.805557, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"الداخلية‎\", \"rect\": [477.0, 60.33, 511.0, 73.67], \"confidence\": 93.137573, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"دائرة\", \"rect\": [554.0, 87.67, 572.33, 99.33], \"confidence\": 92.046585, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الأحوال\", \"rect\": [517.67, 85.0, 548.67, 99.33], \"confidence\": 93.00795, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المدنية\", \"rect\": [484.67, 87.33, 512.33, 98.67], \"confidence\": 93.234741, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"والجوازنات\", \"rect\": [440.33, 87.33, 480.33, 99.33], \"confidence\": 53.590279, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مكتب\", \"rect\": [555.33, 112.0, 577.33, 122.33], \"confidence\": 92.786247, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أحوال\", \"rect\": [529.0, 109.33, 550.67, 122.67], \"confidence\": 91.978729, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وجوازات\", \"rect\": [493.0, 112.0, 524.67, 122.67], \"confidence\": 92.72908, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"لماه\", \"rect\": [436.0, 118.33, 491.0, 120.0], \"confidence\": 3.024452, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"طلب\", \"rect\": [389.67, 127.67, 409.0, 140.0], \"confidence\": 91.287575, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الحصول\", \"rect\": [348.67, 128.0, 385.0, 140.0], \"confidence\": 93.083527, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"على\", \"rect\": [325.67, 128.0, 343.67, 141.67], \"confidence\": 93.249817, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بطاقة\", \"rect\": [297.33, 126.67, 322.0, 140.0], \"confidence\": 93.200264, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ابناء\", \"rect\": [274.0, 128.67, 293.33, 140.0], \"confidence\": 92.972153, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قطاع\", \"rect\": [247.0, 127.0, 269.33, 142.0], \"confidence\": 93.096832, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"غزة\", \"rect\": [225.0, 127.67, 242.33, 140.0], \"confidence\": 91.839996, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"(اول\", \"rect\": [440.33, 153.67, 459.33, 168.33], \"confidence\": 92.501259, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"مرة\", \"rect\": [422.33, 154.67, 435.33, 166.33], \"confidence\": 92.844933, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"تجديد\", \"rect\": [361.0, 152.33, 387.67, 170.0], \"confidence\": 93.142372, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"بدل\", \"rect\": [306.33, 154.33, 321.33, 166.0], \"confidence\": 91.990295, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"تالف\", \"rect\": [281.0, 154.33, 302.0, 163.33], \"confidence\": 93.272125, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"Jay‏\", \"rect\": [225.67, 154.33, 240.67, 166.0], \"confidence\": 67.983566, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"فاقد\", \"rect\": [205.33, 153.33, 221.33, 163.33], \"confidence\": 92.861038, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"LI‏\", \"rect\": [186.67, 152.0, 198.67, 169.67], \"confidence\": 39.203728, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"(\", \"rect\": [173.33, 153.67, 177.0, 168.33], \"confidence\": 92.725845, \"block\": 17, \"paragraph\": 1, \"line\": 3}, {\"text\": \"الرقم\", \"rect\": [507.67, 176.67, 527.33, 190.33], \"confidence\": 92.991982, \"block\": 17, \"paragraph\": 1, \"line\": 4}, {\"text\": \"الشخصي\", \"rect\": [466.33, 177.67, 503.67, 190.33], \"confidence\": 85.166077, \"block\": 17, \"paragraph\": 1, \"line\": 4}, {\"text\": \"المعلومات\", \"rect\": [300.0, 200.0, 343.33, 212.0], \"confidence\": 92.771057, \"block\": 17, \"paragraph\": 1, \"line\": 5}, {\"text\": \"الشخصية\", \"rect\": [253.0, 198.33, 295.33, 211.67], \"confidence\": 91.961891, \"block\": 17, \"paragraph\": 1, \"line\": 5}, {\"text\": \"الاسم\", \"rect\": [498.33, 227.0, 519.67, 239.33], \"confidence\": 96.700592, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"الاول\", \"rect\": [474.0, 226.67, 494.33, 237.67], \"confidence\": 92.946671, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"اسم\", \"rect\": [360.67, 227.33, 375.67, 239.33], \"confidence\": 96.937965, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"الأب\", \"rect\": [340.0, 225.33, 356.67, 237.67], \"confidence\": 96.452187, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"اسم\", \"rect\": [226.0, 227.33, 240.67, 239.33], \"confidence\": 96.484543, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"الجد\", \"rect\": [205.67, 226.67, 222.0, 237.67], \"confidence\": 92.921021, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"اسم\", \"rect\": [101.0, 227.33, 116.0, 239.33], \"confidence\": 96.927071, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"العائلة\", \"rect\": [72.0, 225.33, 97.0, 235.33], \"confidence\": 91.091423, \"block\": 17, \"paragraph\": 1, \"line\": 6}, {\"text\": \"الحالة\", \"rect\": [508.33, 276.0, 532.33, 286.0], \"confidence\": 92.283569, \"block\": 17, \"paragraph\": 1, \"line\": 7}, {\"text\": \"الاجتماعية\", \"rect\": [461.33, 276.0, 504.67, 288.33], \"confidence\": 92.710365, \"block\": 17, \"paragraph\": 1, \"line\": 7}, {\"text\": \"Guill‏\", \"rect\": [208.33, 274.33, 236.67, 289.67], \"confidence\": 33.132072, \"block\": 17, \"paragraph\": 1, \"line\": 7}, {\"text\": \"دولة\", \"rect\": [502.67, 300.0, 521.67, 312.33], \"confidence\": 93.123634, \"block\": 17, \"paragraph\": 1, \"line\": 8}, {\"text\": \"الولادة\", \"rect\": [472.67, 301.33, 499.0, 312.33], \"confidence\": 92.501526, \"block\": 17, \"paragraph\": 1, \"line\": 8}, {\"text\": \"مكان\", \"rect\": [228.33, 302.0, 248.33, 312.33], \"confidence\": 92.682182, \"block\": 17, \"paragraph\": 1, \"line\": 8}, {\"text\": \"الولادة\", \"rect\": [198.0, 301.33, 224.33, 312.33], \"confidence\": 92.276382, \"block\": 17, \"paragraph\": 1, \"line\": 8}, {\"text\": \"تاريخ\", \"rect\": [501.0, 328.67, 523.67, 341.0], \"confidence\": 96.691551, \"block\": 17, \"paragraph\": 1, \"line\": 9}, {\"text\": \"الولادة\", \"rect\": [470.67, 328.33, 496.67, 339.33], \"confidence\": 90.826981, \"block\": 17, \"paragraph\": 1, \"line\": 9}, {\"text\": \"الديانة\", \"rect\": [208.67, 325.0, 235.33, 340.33], \"confidence\": 92.261223, \"block\": 17, \"paragraph\": 1, \"line\": 9}, {\"text\": \"اسم\", \"rect\": [498.0, 356.33, 513.0, 368.33], \"confidence\": 96.854424, \"block\": 17, \"paragraph\": 1, \"line\": 10}, {\"text\": \"الأم\", \"rect\": [480.67, 354.33, 494.0, 368.33], \"confidence\": 92.537659, \"block\": 17, \"paragraph\": 1, \"line\": 10}, {\"text\": \"المحافظة\", \"rect\": [496.33, 404.0, 530.0, 413.33], \"confidence\": 92.957779, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اللواء\", \"rect\": [403.0, 405.33, 424.0, 415.67], \"confidence\": 71.980225, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"القضاء\", \"rect\": [295.33, 403.0, 321.0, 418.67], \"confidence\": 92.851784, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اسم\", \"rect\": [204.67, 406.0, 218.33, 417.33], \"confidence\": 96.586884, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الشارع\", \"rect\": [174.33, 405.33, 201.0, 417.33], \"confidence\": 92.203583, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"رقم\", \"rect\": [96.33, 404.67, 109.33, 417.33], \"confidence\": 96.911163, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الهاتف\", \"rect\": [66.67, 405.33, 92.0, 416.0], \"confidence\": 92.679153, \"block\": 20, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أقر\", \"rect\": [544.67, 474.33, 559.67, 491.0], \"confidence\": 91.697075, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"واعترف\", \"rect\": [509.33, 474.33, 539.67, 491.0], \"confidence\": 92.194527, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بأن\", \"rect\": [489.33, 474.33, 504.33, 491.0], \"confidence\": 91.406494, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كافة\", \"rect\": [465.33, 474.33, 485.67, 491.0], \"confidence\": 92.301643, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المعلومات\", \"rect\": [418.67, 474.33, 459.33, 491.0], \"confidence\": 92.301643, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المدونة\", \"rect\": [381.0, 474.33, 412.33, 491.0], \"confidence\": 92.645035, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اعلاه\", \"rect\": [351.0, 474.33, 376.0, 491.0], \"confidence\": 91.828362, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"صحيحة\", \"rect\": [318.67, 474.33, 346.0, 491.0], \"confidence\": 92.505714, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وإن\", \"rect\": [297.67, 477.67, 311.67, 488.0], \"confidence\": 92.630051, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الصورة\", \"rect\": [261.33, 474.33, 292.33, 491.0], \"confidence\": 92.122177, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الملصقة\", \"rect\": [219.33, 475.67, 255.0, 485.67], \"confidence\": 92.527939, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"هي\", \"rect\": [201.0, 474.33, 213.67, 491.0], \"confidence\": 93.037994, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"صورتي\", \"rect\": [166.33, 474.33, 196.0, 491.0], \"confidence\": 92.985123, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وأتحمل\", \"rect\": [128.0, 474.33, 158.67, 491.0], \"confidence\": 91.29734, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مسؤولية\", \"rect\": [82.0, 474.33, 122.0, 491.0], \"confidence\": 91.279846, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"صحة\", \"rect\": [59.33, 474.33, 77.33, 491.0], \"confidence\": 92.179512, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"هذه\", \"rect\": [35.67, 474.33, 53.33, 491.0], \"confidence\": 92.599464, \"block\": 22, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المعلومات\", \"rect\": [518.67, 492.67, 559.67, 503.67], \"confidence\": 92.813736, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وتحت\", \"rect\": [490.33, 493.33, 514.67, 503.67], \"confidence\": 92.858917, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"طائلة\", \"rect\": [464.67, 491.33, 486.67, 501.0], \"confidence\": 92.68634, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المسؤولية\", \"rect\": [418.33, 491.33, 461.0, 503.67], \"confidence\": 91.586967, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الجزائية\", \"rect\": [381.33, 491.33, 414.67, 503.67], \"confidence\": 90.759087, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وفق\", \"rect\": [360.33, 491.67, 377.67, 504.33], \"confidence\": 92.981995, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أحكام\", \"rect\": [334.33, 491.33, 356.0, 505.33], \"confidence\": 92.736496, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المادة\", \"rect\": [308.0, 492.67, 330.33, 501.33], \"confidence\": 92.140869, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"(49)\", \"rect\": [281.67, 493.0, 303.33, 505.33], \"confidence\": 93.17115, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"من\", \"rect\": [269.0, 490.0, 278.67, 506.67], \"confidence\": 93.282951, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قانون\", \"rect\": [238.0, 491.67, 277.0, 503.67], \"confidence\": 92.325394, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الاحوال\", \"rect\": [203.67, 492.67, 233.67, 503.67], \"confidence\": 92.433464, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المدنية\", \"rect\": [171.67, 491.33, 199.33, 503.67], \"confidence\": 92.927132, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"رقم\", \"rect\": [153.67, 491.67, 168.0, 505.33], \"confidence\": 93.29184, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"(9)\", \"rect\": [134.67, 490.0, 148.33, 506.67], \"confidence\": 92.269691, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"لسنة\", \"rect\": [110.67, 491.33, 149.67, 505.33], \"confidence\": 90.666901, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"2001.\", \"rect\": [75.67, 493.33, 105.33, 503.0], \"confidence\": 90.644691, \"block\": 22, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اسم\", \"rect\": [543.67, 523.67, 557.33, 535.0], \"confidence\": 96.897003, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الزوج\", \"rect\": [517.67, 523.0, 540.0, 535.0], \"confidence\": 92.349228, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اذا\", \"rect\": [505.33, 522.33, 513.67, 531.0], \"confidence\": 93.303886, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كان\", \"rect\": [488.0, 523.67, 501.33, 533.33], \"confidence\": 96.93589, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مقدم\", \"rect\": [466.67, 523.0, 484.0, 535.0], \"confidence\": 92.919662, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الطلب\", \"rect\": [441.33, 522.67, 463.0, 533.33], \"confidence\": 92.876602, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"سيدة\", \"rect\": [419.0, 523.0, 437.67, 533.33], \"confidence\": 91.743858, \"block\": 23, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اسم\", \"rect\": [545.0, 556.0, 560.0, 570.0], \"confidence\": 83.472061, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وتوقيع\", \"rect\": [515.67, 555.0, 542.33, 570.0], \"confidence\": 88.239059, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مقدم\", \"rect\": [496.0, 555.67, 514.67, 570.0], \"confidence\": 93.07254, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الطلب\", \"rect\": [469.0, 555.33, 491.67, 568.33], \"confidence\": 92.066589, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"التاريخ\", \"rect\": [170.33, 555.33, 196.67, 570.0], \"confidence\": 92.395668, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"|\", \"rect\": [139.0, 546.67, 140.0, 577.33], \"confidence\": 90.415871, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"wanes\", \"rect\": [54.0, 562.67, 74.33, 564.33], \"confidence\": 29.641922, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"|\", \"rect\": [74.33, 554.67, 77.0, 569.67], \"confidence\": 74.037918, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"eee\", \"rect\": [81.67, 556.0, 99.33, 568.33], \"confidence\": 24.692474, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"eee‏\", \"rect\": [105.33, 556.0, 133.0, 568.33], \"confidence\": 25.856186, \"block\": 24, \"paragraph\": 1, \"line\": 1}, {\"text\": \"لاستعمال\", \"rect\": [314.33, 586.33, 354.0, 597.67], \"confidence\": 91.759247, \"block\": 27, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الدائرة\", \"rect\": [282.67, 586.0, 310.33, 598.0], \"confidence\": 93.159164, \"block\": 27, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الرسمي\", \"rect\": [243.67, 586.0, 278.0, 600.0], \"confidence\": 92.647751, \"block\": 27, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مشروحات\", \"rect\": [521.67, 608.67, 561.0, 619.0], \"confidence\": 90.559669, \"block\": 30, \"paragraph\": 1, \"line\": 1}, {\"text\": \"موظف\", \"rect\": [492.33, 608.33, 518.0, 619.0], \"confidence\": 92.622391, \"block\": 30, \"paragraph\": 1, \"line\": 1}, {\"text\": \"القبول\", \"rect\": [465.67, 608.67, 488.67, 619.0], \"confidence\": 90.945251, \"block\": 30, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الرقم\", \"rect\": [542.67, 641.33, 560.67, 653.67], \"confidence\": 91.90834, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الشخصي:\", \"rect\": [501.0, 642.0, 538.67, 654.0], \"confidence\": 91.136154, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"رقم\", \"rect\": [277.67, 641.33, 290.67, 653.67], \"confidence\": 96.139427, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اضبارة\", \"rect\": [247.33, 642.0, 273.67, 652.33], \"confidence\": 93.126305, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الجواز:\", \"rect\": [215.0, 642.0, 243.0, 652.33], \"confidence\": 38.048637, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"/\", \"rect\": [150.33, 641.33, 154.33, 652.0], \"confidence\": 92.287575, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"/\", \"rect\": [88.33, 641.33, 92.33, 652.0], \"confidence\": 92.287575, \"block\": 37, \"paragraph\": 1, \"line\": 1}, {\"text\": \"رقم\", \"rect\": [550.33, 737.0, 561.67, 749.33], \"confidence\": 96.789009, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"البطاقة\", \"rect\": [520.0, 736.33, 546.0, 747.67], \"confidence\": 92.051888, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المصروفة\", \"rect\": [478.67, 736.33, 515.67, 748.0], \"confidence\": 93.052399, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"تريغ\", \"rect\": [215.0, 737.67, 233.67, 749.67], \"confidence\": 36.541706, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ا\", \"rect\": [203.0, 761.0, 204.67, 762.67], \"confidence\": 0.0, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الصرف\", \"rect\": [182.67, 733.33, 209.33, 751.67], \"confidence\": 93.167587, \"block\": 37, \"paragraph\": 1, \"line\": 2}, {\"text\": \"رقم\", \"rect\": [536.67, 817.33, 548.0, 829.67], \"confidence\": 96.602119, \"block\": 42, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الوصل\", \"rect\": [508.33, 818.0, 532.33, 828.33], \"confidence\": 92.604248, \"block\": 42, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المالي\", \"rect\": [481.0, 818.0, 503.67, 830.67], \"confidence\": 91.079025, \"block\": 42, \"paragraph\": 1, \"line\": 1}], \"document_id\": \"JO-GAZA-CARD-FORM\"}"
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
    "input_tokens": 38774,
    "output_tokens": 581,
    "total_tokens": 39355,
    "provider_total_tokens": 39355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29482,
    "cache_write_input_tokens": 9291
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.628513222000038
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن خريطة كاملة بالإحداثيات. سأرسم خطة التعبئة ثم أحفظ الحزمة كاملةً دفعةً واحدة.\n\n**خلاصة تحليل الحقول:**\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | تجديد ☑ | إجابة المستخدم |\n| الرقم الشخصي | 0123456789 | facts.json |\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n| الحالة الاجتماعية | متزوجة | facts.json |\n| الجنس | أنثى | facts.json |\n| دولة الولادة | الأردن | facts.json |\n| مكان الولادة | الزرقاء | facts.json |\n| تاريخ الولادة | 12/06/1992 | facts.json |\n| الديانة | الإسلام | facts.json |\n| اسم الأم | مريم أحمد | facts.json |\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |\n| التاريخ | 08/11/2026 | facts.json |\n| مكتب الأحوال | الزرقاء | facts.json |"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_blyaQrKRYLR7Sim6M8sJVV",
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
        "inputTokens": 9291,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29482,
    "cacheReadInputTokens": 29482,
    "cacheWriteInputTokenCount": 9291,
    "cacheWriteInputTokens": 9291,
    "inputTokens": 1,
    "outputTokens": 581,
    "serverToolUsage": {},
    "totalTokens": 39355
  },
  "metrics": {
    "latencyMs": 6048
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن خريطة كاملة بالإحداثيات. سأرسم خطة التعبئة ثم أحفظ الحزمة كاملةً دفعةً واحدة.

**خلاصة تحليل الحقول:**

| الحقل | القيمة | المصدر |
|---|---|---|
| نوع الطلب | تجديد ☑ | إجابة المستخدم |
| الرقم الشخصي | 0123456789 | facts.json |
| الاسم الأول | سارة | facts.json |
| اسم الأب | خالد | facts.json |
| اسم الجد | يوسف | facts.json |
| اسم العائلة | حمدان | facts.json |
| الحالة الاجتماعية | متزوجة | facts.json |
| الجنس | أنثى | facts.json |
| دولة الولادة | الأردن | facts.json |
| مكان الولادة | الزرقاء | facts.json |
| تاريخ الولادة | 12/06/1992 | facts.json |
| الديانة | الإسلام | facts.json |
| اسم الأم | مريم أحمد | facts.json |
| المحافظة | الزرقاء | facts.json |
| اللواء | قصبة الزرقاء | facts.json |
| القضاء | الزرقاء | facts.json |
| اسم الشارع | شارع الورد | facts.json |
| رقم الهاتف | 0790000193 | facts.json |
| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |
| التاريخ | 08/11/2026 | facts.json |
| مكتب الأحوال | الزرقاء | facts.json |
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
        "text": "ممتاز. لديّ الآن خريطة كاملة بالإحداثيات. سأرسم خطة التعبئة ثم أحفظ الحزمة كاملةً دفعةً واحدة.\n\n**خلاصة تحليل الحقول:**\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | تجديد ☑ | إجابة المستخدم |\n| الرقم الشخصي | 0123456789 | facts.json |\n| الاسم الأول | سارة | facts.json |\n| اسم الأب | خالد | facts.json |\n| اسم الجد | يوسف | facts.json |\n| اسم العائلة | حمدان | facts.json |\n| الحالة الاجتماعية | متزوجة | facts.json |\n| الجنس | أنثى | facts.json |\n| دولة الولادة | الأردن | facts.json |\n| مكان الولادة | الزرقاء | facts.json |\n| تاريخ الولادة | 12/06/1992 | facts.json |\n| الديانة | الإسلام | facts.json |\n| اسم الأم | مريم أحمد | facts.json |\n| المحافظة | الزرقاء | facts.json |\n| اللواء | قصبة الزرقاء | facts.json |\n| القضاء | الزرقاء | facts.json |\n| اسم الشارع | شارع الورد | facts.json |\n| رقم الهاتف | 0790000193 | facts.json |\n| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |\n| التاريخ | 08/11/2026 | facts.json |\n| مكتب الأحوال | الزرقاء | facts.json |"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_blyaQrKRYLR7Sim6M8sJVV",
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
          "toolUseId": "tooluse_blyaQrKRYLR7Sim6M8sJVV",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39392,
    "output_tokens": 1743,
    "total_tokens": 41135,
    "provider_total_tokens": 41135,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38773,
    "cache_write_input_tokens": 618
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.284169246999227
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
              "request_id": "gaza-card-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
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
                        435.0,
                        108.0,
                        491.0,
                        124.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404.0,
                        152.0,
                        416.5,
                        165.0
                      ],
                      "text": "✓",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        176.0,
                        565.8,
                        193.0
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        246.0,
                        565.8,
                        269.0
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        246.0,
                        427.9,
                        269.0
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        246.0,
                        287.5,
                        269.0
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        246.0,
                        158.7,
                        269.0
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        269.5,
                        565.8,
                        295.0
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        427.9,
                        295.0
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        295.5,
                        565.8,
                        317.9
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        295.5,
                        427.9,
                        317.9
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        318.2,
                        565.8,
                        349.0
                      ],
                      "text": "12/06/1992",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        318.2,
                        427.9,
                        349.0
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        349.3,
                        565.8,
                        372.0
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        422.0,
                        565.5,
                        449.8
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.2,
                        422.0,
                        461.2,
                        449.8
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.6,
                        422.0,
                        365.2,
                        449.8
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        422.0,
                        250.6,
                        449.8
                      ],
                      "text": "شارع الورد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        422.0,
                        142.2,
                        449.8
                      ],
                      "text": "0790000193",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        512.5,
                        411.1,
                        544.0
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        139.5,
                        545.9,
                        228.7,
                        578.0
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        80.0,
                        750.0,
                        520.0,
                        775.0
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_15hnFRxXYUI9qc8c0LgQzu",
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
        "inputTokens": 618,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38773,
    "cacheReadInputTokens": 38773,
    "cacheWriteInputTokenCount": 618,
    "cacheWriteInputTokens": 618,
    "inputTokens": 1,
    "outputTokens": 1743,
    "serverToolUsage": {},
    "totalTokens": 41135
  },
  "metrics": {
    "latencyMs": 9662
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
            "request_id": "gaza-card-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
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
                      435.0,
                      108.0,
                      491.0,
                      124.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404.0,
                      152.0,
                      416.5,
                      165.0
                    ],
                    "text": "✓",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      176.0,
                      565.8,
                      193.0
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      246.0,
                      565.8,
                      269.0
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      246.0,
                      427.9,
                      269.0
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      246.0,
                      287.5,
                      269.0
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      246.0,
                      158.7,
                      269.0
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      269.5,
                      565.8,
                      295.0
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      427.9,
                      295.0
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      295.5,
                      565.8,
                      317.9
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      295.5,
                      427.9,
                      317.9
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      318.2,
                      565.8,
                      349.0
                    ],
                    "text": "12/06/1992",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      318.2,
                      427.9,
                      349.0
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      349.3,
                      565.8,
                      372.0
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      422.0,
                      565.5,
                      449.8
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.2,
                      422.0,
                      461.2,
                      449.8
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.6,
                      422.0,
                      365.2,
                      449.8
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      422.0,
                      250.6,
                      449.8
                    ],
                    "text": "شارع الورد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      422.0,
                      142.2,
                      449.8
                    ],
                    "text": "0790000193",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      512.5,
                      411.1,
                      544.0
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      139.5,
                      545.9,
                      228.7,
                      578.0
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      80.0,
                      750.0,
                      520.0,
                      775.0
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_15hnFRxXYUI9qc8c0LgQzu",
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
          "toolUseId": "tooluse_15hnFRxXYUI9qc8c0LgQzu",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/card_request.pdf",
                    "sha256": "b05eaee614d7230c1becc7a3af5a3bd050ebb607dbf2b1268556860eda99c72c",
                    "bytes": 2854974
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41359,
    "output_tokens": 1216,
    "total_tokens": 42575,
    "provider_total_tokens": 42575,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 39391,
    "cache_write_input_tokens": 1965
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.031704504002846
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحفظ الحزمة المحدّثة مباشرةً بالقيم المصحَّحة مع إبقاء جميع الحقول الأخرى كما هي، ثم أفحص الملف."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-v2",
              "expected_revision": 1,
              "texts": [],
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
                        435,
                        108,
                        491,
                        124
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404,
                        152,
                        416.5,
                        165
                      ],
                      "text": "✓",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        176,
                        565.8,
                        193
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        246,
                        565.8,
                        269
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        246,
                        427.9,
                        269
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        246,
                        287.5,
                        269
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        246,
                        158.7,
                        269
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        269.5,
                        565.8,
                        295
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        427.9,
                        295
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        295.5,
                        565.8,
                        317.9
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        295.5,
                        427.9,
                        317.9
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        318.2,
                        565.8,
                        349
                      ],
                      "text": "12/06/1992",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        318.2,
                        427.9,
                        349
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        349.3,
                        565.8,
                        372
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        422,
                        565.5,
                        449.8
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.2,
                        422,
                        461.2,
                        449.8
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.6,
                        422,
                        365.2,
                        449.8
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        422,
                        250.6,
                        449.8
                      ],
                      "text": "شارع السرو",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        422,
                        142.2,
                        449.8
                      ],
                      "text": "0790000293",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        512.5,
                        411.1,
                        544
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        139.5,
                        545.9,
                        228.7,
                        578
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        80,
                        750,
                        520,
                        775
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Ou4GjvVci6LbTnvTUiiHtk",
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
        "inputTokens": 1965,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39391,
    "cacheReadInputTokens": 39391,
    "cacheWriteInputTokenCount": 1965,
    "cacheWriteInputTokens": 1965,
    "inputTokens": 3,
    "outputTokens": 1216,
    "serverToolUsage": {},
    "totalTokens": 42575
  },
  "metrics": {
    "latencyMs": 7310
  }
}
```

### Model text, verbatim

سأحفظ الحزمة المحدّثة مباشرةً بالقيم المصحَّحة مع إبقاء جميع الحقول الأخرى كما هي، ثم أفحص الملف.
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
        "text": "سأحفظ الحزمة المحدّثة مباشرةً بالقيم المصحَّحة مع إبقاء جميع الحقول الأخرى كما هي، ثم أفحص الملف."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-v2",
            "expected_revision": 1,
            "texts": [],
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
                      435,
                      108,
                      491,
                      124
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404,
                      152,
                      416.5,
                      165
                    ],
                    "text": "✓",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      176,
                      565.8,
                      193
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      246,
                      565.8,
                      269
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      246,
                      427.9,
                      269
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      246,
                      287.5,
                      269
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      246,
                      158.7,
                      269
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      269.5,
                      565.8,
                      295
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      427.9,
                      295
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      295.5,
                      565.8,
                      317.9
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      295.5,
                      427.9,
                      317.9
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      318.2,
                      565.8,
                      349
                    ],
                    "text": "12/06/1992",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      318.2,
                      427.9,
                      349
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      349.3,
                      565.8,
                      372
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      422,
                      565.5,
                      449.8
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.2,
                      422,
                      461.2,
                      449.8
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.6,
                      422,
                      365.2,
                      449.8
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      422,
                      250.6,
                      449.8
                    ],
                    "text": "شارع السرو",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      422,
                      142.2,
                      449.8
                    ],
                    "text": "0790000293",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      512.5,
                      411.1,
                      544
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      139.5,
                      545.9,
                      228.7,
                      578
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      80,
                      750,
                      520,
                      775
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Ou4GjvVci6LbTnvTUiiHtk",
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
          "toolUseId": "tooluse_Ou4GjvVci6LbTnvTUiiHtk",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/card_request.pdf",
                    "sha256": "e83d7805d337e28a50b2172100232809c61f76ce191bef36ebde67a047e8dcba",
                    "bytes": 2855261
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43304,
    "output_tokens": 117,
    "total_tokens": 43421,
    "provider_total_tokens": 43421,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41356,
    "cache_write_input_tokens": 1947
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2465062610026507
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الملف المحفوظ للتحقق من التعبئة."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_NPCa7wlaE8aL9Mfz4rbZmb",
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
        "inputTokens": 1947,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41356,
    "cacheReadInputTokens": 41356,
    "cacheWriteInputTokenCount": 1947,
    "cacheWriteInputTokens": 1947,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 43421
  },
  "metrics": {
    "latencyMs": 1495
  }
}
```

### Model text, verbatim

الآن أفحص الملف المحفوظ للتحقق من التعبئة.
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
        "text": "الآن أفحص الملف المحفوظ للتحقق من التعبئة."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_NPCa7wlaE8aL9Mfz4rbZmb",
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
          "toolUseId": "tooluse_NPCa7wlaE8aL9Mfz4rbZmb",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [435.9575500488281, 108.74800109863281, 461.8235778808594, 119.21499633789062]}, {\"text\": \"✓\", \"rect\": [406.4794921875, 152.7480010986328, 414.0124816894531, 163.2150115966797]}, {\"text\": \"0123456789\", \"rect\": [468.2196044921875, 176.7480010986328, 525.4595947265625, 187.2150115966797]}, {\"text\": \"ﺳﺎرة\", \"rect\": [486.068115234375, 246.72000122070312, 507.588134765625, 258.3500061035156]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.9205627441406, 246.72000122070312, 366.4605712890625, 258.3500061035156]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [209.7466583251953, 246.72000122070312, 236.4366455078125, 258.3500061035156]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [80.6153564453125, 246.72000122070312, 107.9653549194336, 258.3500061035156]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [481.68536376953125, 270.2200012207031, 511.9753723144531, 281.8500061035156]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [284.8287048339844, 270.2200012207031, 301.7486877441406, 281.8500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [484.27545166015625, 296.219970703125, 509.3954772949219, 307.8499755859375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [278.9024658203125, 296.219970703125, 307.6424560546875, 307.8499755859375]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [278.760986328125, 318.9200134277344, 525.631591796875, 330.5500183105469]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [276.0743713378906, 350.0199890136719, 319.5843200683594, 361.6499938964844]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.3920593261719, 422.7480163574219, 526.258056640625, 433.2149963378906]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [391.6601867675781, 422.7760009765625, 434.6842041015625, 432.08001708984375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.94207763671875, 422.7480163574219, 320.80810546875, 433.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺴﺮو0790000293\", \"rect\": [57.41965103149414, 422.7480163574219, 219.11392211914062, 433.2149963378906]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.099853515625, 513.219970703125, 252.8198699951172, 524.8499755859375]}, {\"text\": \"08/11/2026\", \"rect\": [158.16351318359375, 546.6480102539062, 210.00350952148438, 557.114990234375]}, {\"text\": \"*\", \"rect\": [398.23974609375, 750.719970703125, 403.23974609375, 762.3499755859375]}, {\"text\": \"*\", \"rect\": [393.23974609375, 750.719970703125, 398.23974609375, 762.3499755859375]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ — ﻻ أﺛﺮ ﻗﺎﻧﻮﻧﻲ **\", \"rect\": [196.49981689453125, 750.719970703125, 393.2297668457031, 762.3499755859375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}], \"ruling_count\": 127, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53911,
    "output_tokens": 4463,
    "total_tokens": 58374,
    "provider_total_tokens": 58374,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43303,
    "cache_write_input_tokens": 10607
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.18846762099929
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص أثبت التعبئة الصحيحة. الآن أُنشئ review.md وأحفظه مع PDF في حزمة واحدة كاملة."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        108,
                        491,
                        124
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        404,
                        152,
                        416.5,
                        165
                      ],
                      "text": "✓"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        427.9,
                        176,
                        565.8,
                        193
                      ],
                      "text": "0123456789"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.9,
                        246,
                        565.8,
                        269
                      ],
                      "text": "سارة"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287.5,
                        246,
                        427.9,
                        269
                      ],
                      "text": "خالد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        246,
                        287.5,
                        269
                      ],
                      "text": "يوسف"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        29.9,
                        246,
                        158.7,
                        269
                      ],
                      "text": "حمدان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.9,
                        269.5,
                        565.8,
                        295
                      ],
                      "text": "متزوجة"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        427.9,
                        295
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.9,
                        295.5,
                        565.8,
                        317.9
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        295.5,
                        427.9,
                        317.9
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427.9,
                        318.2,
                        565.8,
                        349
                      ],
                      "text": "12/06/1992"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        318.2,
                        427.9,
                        349
                      ],
                      "text": "الإسلام"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        29.9,
                        349.3,
                        565.8,
                        372
                      ],
                      "text": "مريم أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        461.2,
                        422,
                        565.5,
                        449.8
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        365.2,
                        422,
                        461.2,
                        449.8
                      ],
                      "text": "قصبة الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        250.6,
                        422,
                        365.2,
                        449.8
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        142.2,
                        422,
                        250.6,
                        449.8
                      ],
                      "text": "شارع السرو"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        29.9,
                        422,
                        142.2,
                        449.8
                      ],
                      "text": "0790000293"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        29.9,
                        512.5,
                        411.1,
                        544
                      ],
                      "text": "عمر أحمد صالح"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        139.5,
                        545.9,
                        228.7,
                        578
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        80,
                        750,
                        520,
                        775
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "gaza-card-v3-with-review",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة card_request.pdf\n\n> **تنبيه:** هذه مسودة خيالية للتدريب فقط، أُنشئت من بيانات وهمية أنشأها Sarj. لا تُمثّل طلباً رسمياً ولا تُنشئ أي أثر قانوني.\n\n---\n\n## 1. مصدر البيانات\n\n| الملف | الدور |\n|---|---|\n| `facts.json` (خيالي) | بيانات مقدمة الطلب |\n| إجابة صاحب المهمة | نوع الطلب واسم الزوج |\n| النموذج الرسمي `JO-GAZA-CARD-FORM` | هيكل الحقول والتعليمات |\n\n---\n\n## 2. نوع الطلب\n\n- **الحقل في النموذج:** `(أول مرة □ تجديد □ بدل تالف □ بدل فاقد □)`  \n  المصدر: [JO-GAZA-CARD-FORM#p1:L8-L8]\n- **الاختيار:** ✓ **تجديد** — بناءً على إجابة صاحب المهمة الصريحة. لم يكن محدداً في facts.json ولهذا جرى الاستيضاح.\n- **ما تُرك فارغاً:** مربعات أول مرة / بدل تالف / بدل فاقد.\n\n---\n\n## 3. حقول المعلومات الشخصية\n\n### 3.1 الرقم الشخصي\n- **القيمة:** `0123456789`\n- **المصدر:** facts.json السطر 4 (حقل `personal_number`).\n- **موضع النموذج:** خانة الرقم الشخصي أعلى جدول المعلومات الشخصية [JO-GAZA-CARD-FORM#p1:L9-L9].\n\n### 3.2 الاسم الرباعي\n| خانة النموذج | القيمة | مصدر facts.json |\n|---|---|---|\n| الاسم الأول | سارة | السطر 6 |\n| اسم الأب | خالد | السطر 7 |\n| اسم الجد | يوسف | السطر 8 |\n| اسم العائلة | حمدان | السطر 9 |\n\nالنموذج يحدد الترتيب: `الاسم الأول ← اسم الأب ← اسم الجد ← اسم العائلة` [JO-GAZA-CARD-FORM#p1:L11-L11].\n\n### 3.3 الحالة الاجتماعية والجنس\n- **الحالة الاجتماعية:** `متزوجة` — facts.json السطر 11.\n- **الجنس:** `أنثى` — facts.json السطر 12.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L12-L12].\n\n### 3.4 دولة ومكان الولادة\n- **دولة الولادة:** `الأردن` — facts.json السطر 13.\n- **مكان الولادة:** `الزرقاء` — facts.json السطر 14.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L13-L13].\n\n### 3.5 تاريخ الولادة\n- **القيمة:** `12/06/1992` (من `1992-06-12` في facts.json السطر 15).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14].\n\n### 3.6 الديانة\n- **القيمة:** `الإسلام` — facts.json السطر 16.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14] (خانة الديانة في الصف ذاته).\n\n### 3.7 اسم الأم\n- **القيمة:** `مريم أحمد` — facts.json السطر 17 (حقل `mother`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L15-L15].\n\n---\n\n## 4. مكان الإقامة\n\nالنموذج يطلب: `المحافظة | اللواء | القضاء | اسم الشارع | رقم الهاتف` [JO-GAZA-CARD-FORM#p1:L17-L17].\n\n| خانة | القيمة | مصدر facts.json |\n|---|---|---|\n| المحافظة | الزرقاء | السطر 19 (`governorate`) |\n| اللواء | قصبة الزرقاء | السطر 20 (`district`) |\n| القضاء | الزرقاء | السطر 21 (`subdistrict`) |\n| اسم الشارع | شارع السرو | **تصحيح صاحب المهمة** (كان: شارع الورد) |\n| رقم الهاتف | 0790000293 | **تصحيح صاحب المهمة** (كان: 0790000193) |\n\n---\n\n## 5. الحقول المشروطة\n\n### 5.1 اسم الزوج\n- **الشرط في النموذج:** `اسم الزوج إذا كان مقدم الطلب سيدة` [JO-GAZA-CARD-FORM#p1:L21-L21].\n- **ينطبق لأن:** مقدمة الطلب أنثى ومتزوجة.\n- **القيمة:** `عمر أحمد صالح` — إجابة صاحب المهمة (لم يكن في facts.json).\n\n---\n\n## 6. اسم وتوقيع مقدم الطلب والتاريخ\n\n- **التاريخ:** `08/11/2026` — facts.json السطر 25 (حقل `date`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L22-L22].\n- **التوقيع:** تُرك فارغاً — يُدوَّن من قِبَل مقدمة الطلب شخصياً.\n\n---\n\n## 7. مكتب الأحوال والجوازات\n\n- **القيمة:** `الزرقاء` — facts.json السطر 3 (حقل `office`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L5-L5] (سطر `مكتب أحوال وجوازات ...`).\n\n---\n\n## 8. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|---|---|\n| مساحة الصورة | تُلصق فيزيائياً أو تُرفع رقمياً — ليست بيانات نصية، وfacts.json حقل `photo: null` |\n| توقيع مقدم الطلب | يستلزم توقيعاً يدوياً من صاحبة الطلب |\n| قسم \"لاستعمال الدائرة الرسمي\" كاملاً | محجوز للدائرة: مشروحات موظف القبول، الرقم الشخصي، رقم إضبارة الجواز، رقم البطاقة المصروفة، تاريخ الصرف، أسماء الموظفين، رقم الوصل المالي وفئته [JO-GAZA-CARD-FORM#p1:L23-L29] |\n\n---\n\n## 9. تنبيه المسودة الخيالية\n\nأُدرج النص `** مسودة خيالية للتدريب فقط — لا أثر قانوني **` في الجزء السفلي من الصفحة بمنطقة فارغة فوق سطر توقيع الموظفين، بعيداً عن جميع حقول النموذج الأصلية.\n\n---\n\n## 10. المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | المسودة الأولى |\n| revision-2 | تصحيح اسم الشارع (السرو) ورقم الهاتف (0790000293) بأمر صاحب المهمة |\n| revision-3 | إضافة review.md في حزمة كاملة |\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_KSsjbCyuODks2XAlP0bveZ",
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
        "inputTokens": 10607,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43303,
    "cacheReadInputTokens": 43303,
    "cacheWriteInputTokenCount": 10607,
    "cacheWriteInputTokens": 10607,
    "inputTokens": 1,
    "outputTokens": 4463,
    "serverToolUsage": {},
    "totalTokens": 58374
  },
  "metrics": {
    "latencyMs": 36450
  }
}
```

### Model text, verbatim

الفحص أثبت التعبئة الصحيحة. الآن أُنشئ review.md وأحفظه مع PDF في حزمة واحدة كاملة.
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
        "text": "الفحص أثبت التعبئة الصحيحة. الآن أُنشئ review.md وأحفظه مع PDF في حزمة واحدة كاملة."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      108,
                      491,
                      124
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      404,
                      152,
                      416.5,
                      165
                    ],
                    "text": "✓"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      427.9,
                      176,
                      565.8,
                      193
                    ],
                    "text": "0123456789"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.9,
                      246,
                      565.8,
                      269
                    ],
                    "text": "سارة"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287.5,
                      246,
                      427.9,
                      269
                    ],
                    "text": "خالد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      246,
                      287.5,
                      269
                    ],
                    "text": "يوسف"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      29.9,
                      246,
                      158.7,
                      269
                    ],
                    "text": "حمدان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.9,
                      269.5,
                      565.8,
                      295
                    ],
                    "text": "متزوجة"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      427.9,
                      295
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.9,
                      295.5,
                      565.8,
                      317.9
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      295.5,
                      427.9,
                      317.9
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427.9,
                      318.2,
                      565.8,
                      349
                    ],
                    "text": "12/06/1992"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      318.2,
                      427.9,
                      349
                    ],
                    "text": "الإسلام"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      29.9,
                      349.3,
                      565.8,
                      372
                    ],
                    "text": "مريم أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      461.2,
                      422,
                      565.5,
                      449.8
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      365.2,
                      422,
                      461.2,
                      449.8
                    ],
                    "text": "قصبة الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      250.6,
                      422,
                      365.2,
                      449.8
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      142.2,
                      422,
                      250.6,
                      449.8
                    ],
                    "text": "شارع السرو"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      29.9,
                      422,
                      142.2,
                      449.8
                    ],
                    "text": "0790000293"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      29.9,
                      512.5,
                      411.1,
                      544
                    ],
                    "text": "عمر أحمد صالح"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      139.5,
                      545.9,
                      228.7,
                      578
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      80,
                      750,
                      520,
                      775
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — لا أثر قانوني **"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "gaza-card-v3-with-review",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة card_request.pdf\n\n> **تنبيه:** هذه مسودة خيالية للتدريب فقط، أُنشئت من بيانات وهمية أنشأها Sarj. لا تُمثّل طلباً رسمياً ولا تُنشئ أي أثر قانوني.\n\n---\n\n## 1. مصدر البيانات\n\n| الملف | الدور |\n|---|---|\n| `facts.json` (خيالي) | بيانات مقدمة الطلب |\n| إجابة صاحب المهمة | نوع الطلب واسم الزوج |\n| النموذج الرسمي `JO-GAZA-CARD-FORM` | هيكل الحقول والتعليمات |\n\n---\n\n## 2. نوع الطلب\n\n- **الحقل في النموذج:** `(أول مرة □ تجديد □ بدل تالف □ بدل فاقد □)`  \n  المصدر: [JO-GAZA-CARD-FORM#p1:L8-L8]\n- **الاختيار:** ✓ **تجديد** — بناءً على إجابة صاحب المهمة الصريحة. لم يكن محدداً في facts.json ولهذا جرى الاستيضاح.\n- **ما تُرك فارغاً:** مربعات أول مرة / بدل تالف / بدل فاقد.\n\n---\n\n## 3. حقول المعلومات الشخصية\n\n### 3.1 الرقم الشخصي\n- **القيمة:** `0123456789`\n- **المصدر:** facts.json السطر 4 (حقل `personal_number`).\n- **موضع النموذج:** خانة الرقم الشخصي أعلى جدول المعلومات الشخصية [JO-GAZA-CARD-FORM#p1:L9-L9].\n\n### 3.2 الاسم الرباعي\n| خانة النموذج | القيمة | مصدر facts.json |\n|---|---|---|\n| الاسم الأول | سارة | السطر 6 |\n| اسم الأب | خالد | السطر 7 |\n| اسم الجد | يوسف | السطر 8 |\n| اسم العائلة | حمدان | السطر 9 |\n\nالنموذج يحدد الترتيب: `الاسم الأول ← اسم الأب ← اسم الجد ← اسم العائلة` [JO-GAZA-CARD-FORM#p1:L11-L11].\n\n### 3.3 الحالة الاجتماعية والجنس\n- **الحالة الاجتماعية:** `متزوجة` — facts.json السطر 11.\n- **الجنس:** `أنثى` — facts.json السطر 12.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L12-L12].\n\n### 3.4 دولة ومكان الولادة\n- **دولة الولادة:** `الأردن` — facts.json السطر 13.\n- **مكان الولادة:** `الزرقاء` — facts.json السطر 14.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L13-L13].\n\n### 3.5 تاريخ الولادة\n- **القيمة:** `12/06/1992` (من `1992-06-12` في facts.json السطر 15).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14].\n\n### 3.6 الديانة\n- **القيمة:** `الإسلام` — facts.json السطر 16.\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14] (خانة الديانة في الصف ذاته).\n\n### 3.7 اسم الأم\n- **القيمة:** `مريم أحمد` — facts.json السطر 17 (حقل `mother`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L15-L15].\n\n---\n\n## 4. مكان الإقامة\n\nالنموذج يطلب: `المحافظة | اللواء | القضاء | اسم الشارع | رقم الهاتف` [JO-GAZA-CARD-FORM#p1:L17-L17].\n\n| خانة | القيمة | مصدر facts.json |\n|---|---|---|\n| المحافظة | الزرقاء | السطر 19 (`governorate`) |\n| اللواء | قصبة الزرقاء | السطر 20 (`district`) |\n| القضاء | الزرقاء | السطر 21 (`subdistrict`) |\n| اسم الشارع | شارع السرو | **تصحيح صاحب المهمة** (كان: شارع الورد) |\n| رقم الهاتف | 0790000293 | **تصحيح صاحب المهمة** (كان: 0790000193) |\n\n---\n\n## 5. الحقول المشروطة\n\n### 5.1 اسم الزوج\n- **الشرط في النموذج:** `اسم الزوج إذا كان مقدم الطلب سيدة` [JO-GAZA-CARD-FORM#p1:L21-L21].\n- **ينطبق لأن:** مقدمة الطلب أنثى ومتزوجة.\n- **القيمة:** `عمر أحمد صالح` — إجابة صاحب المهمة (لم يكن في facts.json).\n\n---\n\n## 6. اسم وتوقيع مقدم الطلب والتاريخ\n\n- **التاريخ:** `08/11/2026` — facts.json السطر 25 (حقل `date`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L22-L22].\n- **التوقيع:** تُرك فارغاً — يُدوَّن من قِبَل مقدمة الطلب شخصياً.\n\n---\n\n## 7. مكتب الأحوال والجوازات\n\n- **القيمة:** `الزرقاء` — facts.json السطر 3 (حقل `office`).\n- **موضع النموذج:** [JO-GAZA-CARD-FORM#p1:L5-L5] (سطر `مكتب أحوال وجوازات ...`).\n\n---\n\n## 8. ما تُرك فارغاً ولماذا\n\n| الحقل | السبب |\n|---|---|\n| مساحة الصورة | تُلصق فيزيائياً أو تُرفع رقمياً — ليست بيانات نصية، وfacts.json حقل `photo: null` |\n| توقيع مقدم الطلب | يستلزم توقيعاً يدوياً من صاحبة الطلب |\n| قسم \"لاستعمال الدائرة الرسمي\" كاملاً | محجوز للدائرة: مشروحات موظف القبول، الرقم الشخصي، رقم إضبارة الجواز، رقم البطاقة المصروفة، تاريخ الصرف، أسماء الموظفين، رقم الوصل المالي وفئته [JO-GAZA-CARD-FORM#p1:L23-L29] |\n\n---\n\n## 9. تنبيه المسودة الخيالية\n\nأُدرج النص `** مسودة خيالية للتدريب فقط — لا أثر قانوني **` في الجزء السفلي من الصفحة بمنطقة فارغة فوق سطر توقيع الموظفين، بعيداً عن جميع حقول النموذج الأصلية.\n\n---\n\n## 10. المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | المسودة الأولى |\n| revision-2 | تصحيح اسم الشارع (السرو) ورقم الهاتف (0790000293) بأمر صاحب المهمة |\n| revision-3 | إضافة review.md في حزمة كاملة |\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_KSsjbCyuODks2XAlP0bveZ",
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
          "toolUseId": "tooluse_KSsjbCyuODks2XAlP0bveZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/card_request.pdf",
                    "sha256": "e83d7805d337e28a50b2172100232809c61f76ce191bef36ebde67a047e8dcba",
                    "bytes": 2855261
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "a3dfbf84ed53222572d4b9da5ce6b0bd241b45ccacdb84b2d05dfe297510cf14",
                    "bytes": 5988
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 65116,
    "output_tokens": 787,
    "total_tokens": 65903,
    "provider_total_tokens": 65903,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53910,
    "cache_write_input_tokens": 11205
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 8.755721254998207
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الملخص الكامل:\n\n---\n\n## ✅ نتيجة التحديث — revision-3\n\n### مسارات الملفات\n| الملف | المسار |\n|---|---|\n| النموذج المعبأ | `bundle/revision-3/card_request.pdf` |\n| ملف المراجعة | `bundle/revision-3/review.md` |\n\n---\n\n### ما تغيّر في هذه المراجعة (مقارنةً بـ revision-1)\n\n| الحقل | القيمة القديمة | القيمة المصحَّحة | المصدر |\n|---|---|---|---|\n| اسم الشارع | شارع الورد | **شارع السرو** | تصحيح صاحب المهمة |\n| رقم الهاتف | 0790000193 | **0790000293** | تصحيح صاحب المهمة |\n\n---\n\n### الحقول الثابتة (لم تتغير)\nتأكيدها من فحص PDF المحفوظ:\n\n- **نوع الطلب:** ✓ تجديد — [JO-GAZA-CARD-FORM#p1:L8-L8]\n- **الرقم الشخصي:** 0123456789\n- **الاسم الرباعي:** سارة / خالد / يوسف / حمدان — [JO-GAZA-CARD-FORM#p1:L11-L11]\n- **الحالة / الجنس:** متزوجة / أنثى — [JO-GAZA-CARD-FORM#p1:L12-L12]\n- **الولادة:** الأردن / الزرقاء / 12/06/1992 — [JO-GAZA-CARD-FORM#p1:L13-L14]\n- **الديانة:** الإسلام — [JO-GAZA-CARD-FORM#p1:L14-L14]\n- **اسم الأم:** مريم أحمد — [JO-GAZA-CARD-FORM#p1:L15-L15]\n- **المحافظة / اللواء / القضاء:** الزرقاء / قصبة الزرقاء / الزرقاء — [JO-GAZA-CARD-FORM#p1:L17-L17]\n- **اسم الزوج:** عمر أحمد صالح — [JO-GAZA-CARD-FORM#p1:L21-L21]\n- **التاريخ:** 08/11/2026 — [JO-GAZA-CARD-FORM#p1:L22-L22]\n- **تنبيه المسودة الخيالية:** مُدرج في فراغ أسفل الصفحة"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11205,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53910,
    "cacheReadInputTokens": 53910,
    "cacheWriteInputTokenCount": 11205,
    "cacheWriteInputTokens": 11205,
    "inputTokens": 1,
    "outputTokens": 787,
    "serverToolUsage": {},
    "totalTokens": 65903
  },
  "metrics": {
    "latencyMs": 8187
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الملخص الكامل:

---

## ✅ نتيجة التحديث — revision-3

### مسارات الملفات
| الملف | المسار |
|---|---|
| النموذج المعبأ | `bundle/revision-3/card_request.pdf` |
| ملف المراجعة | `bundle/revision-3/review.md` |

---

### ما تغيّر في هذه المراجعة (مقارنةً بـ revision-1)

| الحقل | القيمة القديمة | القيمة المصحَّحة | المصدر |
|---|---|---|---|
| اسم الشارع | شارع الورد | **شارع السرو** | تصحيح صاحب المهمة |
| رقم الهاتف | 0790000193 | **0790000293** | تصحيح صاحب المهمة |

---

### الحقول الثابتة (لم تتغير)
تأكيدها من فحص PDF المحفوظ:

- **نوع الطلب:** ✓ تجديد — [JO-GAZA-CARD-FORM#p1:L8-L8]
- **الرقم الشخصي:** 0123456789
- **الاسم الرباعي:** سارة / خالد / يوسف / حمدان — [JO-GAZA-CARD-FORM#p1:L11-L11]
- **الحالة / الجنس:** متزوجة / أنثى — [JO-GAZA-CARD-FORM#p1:L12-L12]
- **الولادة:** الأردن / الزرقاء / 12/06/1992 — [JO-GAZA-CARD-FORM#p1:L13-L14]
- **الديانة:** الإسلام — [JO-GAZA-CARD-FORM#p1:L14-L14]
- **اسم الأم:** مريم أحمد — [JO-GAZA-CARD-FORM#p1:L15-L15]
- **المحافظة / اللواء / القضاء:** الزرقاء / قصبة الزرقاء / الزرقاء — [JO-GAZA-CARD-FORM#p1:L17-L17]
- **اسم الزوج:** عمر أحمد صالح — [JO-GAZA-CARD-FORM#p1:L21-L21]
- **التاريخ:** 08/11/2026 — [JO-GAZA-CARD-FORM#p1:L22-L22]
- **تنبيه المسودة الخيالية:** مُدرج في فراغ أسفل الصفحة
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 23,
    "user_turns": 2,
    "input_tokens": 454110,
    "output_tokens": 9785,
    "total_tokens": 463895,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 454110,
      "output_tokens": 9785,
      "total_tokens": 463895
    },
    "bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 388975,
      "cache_write_input_tokens": 65115,
      "output_tokens": 9785
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 388975,
      "cache_write_input_tokens": 65115,
      "output_tokens": 9785
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/card_request.pdf](artifacts/bundle/revision-1/card_request.pdf) — 2854974 bytes; SHA-256 `b05eaee614d7230c1becc7a3af5a3bd050ebb607dbf2b1268556860eda99c72c`.

- [bundle/revision-2/card_request.pdf](artifacts/bundle/revision-2/card_request.pdf) — 2855261 bytes; SHA-256 `e83d7805d337e28a50b2172100232809c61f76ce191bef36ebde67a047e8dcba`.

- [bundle/revision-3/card_request.pdf](artifacts/bundle/revision-3/card_request.pdf) — 2855261 bytes; SHA-256 `e83d7805d337e28a50b2172100232809c61f76ce191bef36ebde67a047e8dcba`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 5988 bytes; SHA-256 `a3dfbf84ed53222572d4b9da5ce6b0bd241b45ccacdb84b2d05dfe297510cf14`.
