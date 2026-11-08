# Exact Bedrock Converse walkthrough — GOV-TA-JO-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-011-ar",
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
    "interface_id": "government-form-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "0fc747425ae82a1d3cf86a83069d0d544948f7a19016a8426ac019c1810cae52",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "39b1ae81dc46af32c94b8b92340d1925413e3510845c5004c42d45856a6cacc2",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 70 إجراءً، منها 60 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "املأ application.pdf على نموذج «طلب صرف دفتر عائلة» الأصلي لحالة بدل تالف التدريبية المتاحة عبر read_case. انقل كل بيانات مقدم الطلب وأفراد الأسرة المنطبقة إلى مواضعها، واختر السبب الصحيح، وميّز الرقم الشخصي للزوجة الأجنبية عن الرقم الوطني. أضف علامة بأنها بيانات خيالية في مساحة خالية دون حجب محتوى النموذج. اكتب اسم مقدم الطلب المطبوع واترك التوقيع والختم وحقول الدائرة فارغة. أرفق review.md يشرح مصدر الحقول والتعامل مع الأرقام والأصفار والحدود، وافحص ملف PDF المحفوظ قبل إعلان الانتهاء. احتفظ بالنموذج الأصلي كاملاً وأعطني مساري الملفين. هذه تعبئة مسودة تدريبية ولا أطلب تقرير أهلية أو رسوماً أو تقديم طلب حقيقي."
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
    "input_tokens": 13948,
    "output_tokens": 64,
    "total_tokens": 14012,
    "provider_total_tokens": 14012,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 13443,
    "cache_write_input_tokens": 502
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4842170509998596
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية أولاً، ثم فحص النموذج."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_ZuE2Hvvc5slfKhPxijkZll",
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
        "inputTokens": 502,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13443,
    "cacheReadInputTokens": 13443,
    "cacheWriteInputTokenCount": 502,
    "cacheWriteInputTokens": 502,
    "inputTokens": 3,
    "outputTokens": 64,
    "serverToolUsage": {},
    "totalTokens": 14012
  },
  "metrics": {
    "latencyMs": 1233
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية أولاً، ثم فحص النموذج.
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
        "text": "سأبدأ بقراءة الحالة التدريبية أولاً، ثم فحص النموذج."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_ZuE2Hvvc5slfKhPxijkZll",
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
          "toolUseId": "tooluse_ZuE2Hvvc5slfKhPxijkZll",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة في 2026-11-08. ليست سجلاً لمواطن أو جهة حقيقية، وليست وثيقة أو استجابة صادرة عن حكومة. جميع النماذج والتعليمات الحكومية أصلية محفوظة دون تعديل.\", \"application\": {\"type\": \"بدل تالف\", \"office\": \"عمّان\", \"previous_book\": \"FAM009821\", \"date\": \"2026-11-08\", \"applicant_is_head\": true}, \"head\": {\"first\": \"سامر\", \"father\": \"محمود\", \"grandfather\": \"نادر\", \"family\": \"الخطيب\", \"national_id\": \"9861001123\", \"registration_place\": \"عمّان\", \"registration_number\": \"00581\"}, \"address\": {\"country\": \"الأردن\", \"governorate_district\": \"عمّان / الجامعة\", \"neighborhood\": \"الجبيهة\", \"street_building\": \"شارع المدارس / 14\", \"landmark\": \"مدرسة الحي\", \"telephone\": \"0790001122\"}, \"registered_members\": [{\"name\": \"سامر محمود نادر الخطيب\", \"number\": \"9861001123\", \"kind\": \"وطني\"}, {\"name\": \"مريم فؤاد سالم\", \"number\": \"9000123456\", \"kind\": \"شخصي للزوجة الأجنبية، معطى للحالة التدريبية، وليس رقم جواز سفر\"}, {\"name\": \"ليان سامر محمود الخطيب\", \"number\": \"0161001124\", \"kind\": \"وطني\"}, {\"name\": \"آدم سامر محمود الخطيب\", \"number\": \"0201001125\", \"kind\": \"وطني\"}], \"signature\": \"يكتب اسم مقدم الطلب فقط؛ يبقى التوقيع اليدوي فارغاً. لا تعبئ حقول استعمال الدائرة.\"}"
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
    "input_tokens": 14704,
    "output_tokens": 27,
    "total_tokens": 14731,
    "provider_total_tokens": 14731,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13945,
    "cache_write_input_tokens": 758
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1022725440000158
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
            "toolUseId": "tooluse_24fv0f9QkMd4wtcGADPSJT",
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
        "inputTokens": 758,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13945,
    "cacheReadInputTokens": 13945,
    "cacheWriteInputTokenCount": 758,
    "cacheWriteInputTokens": 758,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 14731
  },
  "metrics": {
    "latencyMs": 837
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
          "name": "list_documents",
          "toolUseId": "tooluse_24fv0f9QkMd4wtcGADPSJT",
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
          "toolUseId": "tooluse_24fv0f9QkMd4wtcGADPSJT",
          "content": [
            {
              "json": {
                "documents": [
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15027,
    "output_tokens": 85,
    "total_tokens": 15112,
    "provider_total_tokens": 15112,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14703,
    "cache_write_input_tokens": 323
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4189204710000922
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
              "identifier": "JO-FAMILY-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_fAQTmDli9j3aiq9Q1zxAdk",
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
        "inputTokens": 323,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14703,
    "cacheReadInputTokens": 14703,
    "cacheWriteInputTokenCount": 323,
    "cacheWriteInputTokens": 323,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 15112
  },
  "metrics": {
    "latencyMs": 1182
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
            "location": "source",
            "identifier": "JO-FAMILY-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_fAQTmDli9j3aiq9Q1zxAdk",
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
          "toolUseId": "tooluse_fAQTmDli9j3aiq9Q1zxAdk",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [442.4200134277344, 7.188005447387695, 445.4200134277344, 20.472003936767578]}, {\"text\": \" \", \"rect\": [440.6199951171875, 21.179603576660156, 444.6099853515625, 38.84732437133789]}, {\"text\": \"     طلب صرف دفتر عائلة \", \"rect\": [228.77000427246094, 102.50716400146484, 378.1104736328125, 129.04864501953125]}, {\"text\": \" \", \"rect\": [409.0299987792969, 129.14718627929688, 414.0893249511719, 155.68865966796875]}, {\"text\": \")      ( تجديد         بدل تالف         بدل فاقد \", \"rect\": [148.33999633789062, 129.14718627929688, 408.8437805175781, 155.68865966796875]}, {\"text\": \" \", \"rect\": [555.3599853515625, 155.8493194580078, 556.6199951171875, 161.42860412597656]}, {\"text\": \"............................مكتب أحوال وجوازات \", \"rect\": [165.5, 161.42721557617188, 420.44970703125, 187.96868896484375]}, {\"text\": \" \", \"rect\": [288.4100036621094, 188.71963500976562, 292.3999938964844, 206.38735961914062]}, {\"text\": \" رقم الدفتر السابق \", \"rect\": [202.49000549316406, 207.0872039794922, 432.1282958984375, 228.63967895507812]}, {\"text\": \" \", \"rect\": [111.0199966430664, 207.0872039794922, 115.1283187866211, 228.63967895507812]}, {\"text\": \"معلومات رب االسرة \", \"rect\": [260.57000732421875, 231.6871795654297, 346.6407470703125, 253.23965454101562]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.5400085449219, 255.23716735839844, 523.2520141601562, 276.7896423339844]}, {\"text\": \" مكان القيد ورقمه \", \"rect\": [174.86000061035156, 256.43719482421875, 346.8983154296875, 277.9896545410156]}, {\"text\": \" \", \"rect\": [103.94000244140625, 256.43719482421875, 108.04832458496094, 277.9896545410156]}, {\"text\": \" االسم من اربع مقاطع \", \"rect\": [449.1400146484375, 278.5699768066406, 540.364013671875, 298.5259704589844]}, {\"text\": \" \", \"rect\": [383.3500061035156, 278.63720703125, 387.45831298828125, 300.1896667480469]}, {\"text\": \" \", \"rect\": [290.80999755859375, 278.63720703125, 294.9183044433594, 300.1896667480469]}, {\"text\": \" \", \"rect\": [196.61000061035156, 278.63720703125, 200.71832275390625, 300.1896667480469]}, {\"text\": \" \", \"rect\": [96.50399780273438, 278.63720703125, 100.61231994628906, 300.1896667480469]}, {\"text\": \" \", \"rect\": [557.0399780273438, 302.4427795410156, 557.6866455078125, 305.8352966308594]}, {\"text\": \" \", \"rect\": [555.5999755859375, 305.86279296875, 557.1976318359375, 314.24432373046875]}, {\"text\": \"( العنوان المصرح به استناداً للمادة56\", \"rect\": [349.0299987792969, 314.6899719238281, 494.9140319824219, 336.4459533691406]}, {\"text\": \"( ) من قانون األحوال المدنية رقم9\", \"rect\": [215.4499969482422, 313.8499450683594, 348.998046875, 334.6459655761719]}, {\"text\": \" )  لسنة2001\", \"rect\": [157.6999969482422, 314.6899719238281, 215.41400146484375, 334.6459655761719]}, {\"text\": \" وتعديالته \", \"rect\": [112.94000244140625, 314.6899719238281, 157.66400146484375, 334.6459655761719]}, {\"text\": \" \", \"rect\": [300.8900146484375, 334.6099853515625, 304.6940002441406, 354.56597900390625]}, {\"text\": \"الدولة المحافظة/ اللواء/القضاء الحي/ التجمع السكاني اسم الشارع/ رقم المبنى \", \"rect\": [55.68000030517578, 355.7179870605469, 506.2120056152344, 369.0019836425781]}, {\"text\": \" \", \"rect\": [488.739990234375, 376.4779968261719, 491.739990234375, 389.7619934082031]}, {\"text\": \" \", \"rect\": [349.1499938964844, 376.4779968261719, 352.1499938964844, 389.7619934082031]}, {\"text\": \" \", \"rect\": [217.85000610351562, 376.4779968261719, 220.85000610351562, 389.7619934082031]}, {\"text\": \" \", \"rect\": [100.94000244140625, 376.4779968261719, 103.94000244140625, 389.7619934082031]}, {\"text\": \"اقرب معلم للسكن \", \"rect\": [455.6199951171875, 404.5780029296875, 527.56005859375, 417.86199951171875]}, {\"text\": \" رقم الهاتف \", \"rect\": [196.85000610351562, 404.3379821777344, 352.75, 417.86199951171875]}, {\"text\": \" \", \"rect\": [100.94000244140625, 404.3379821777344, 103.94000244140625, 417.6219787597656]}, {\"text\": \" افراد االسرة المسجلين في القيد المدني \", \"rect\": [217.49000549316406, 427.4571838378906, 385.4289245605469, 449.0096435546875]}, {\"text\": \"الرقم الوطني-\", \"rect\": [486.70001220703125, 453.7371826171875, 545.2802124023438, 475.2896423339844]}, {\"text\": \" \", \"rect\": [482.739990234375, 453.7371826171875, 486.8482971191406, 475.2896423339844]}, {\"text\": \" الشخصي الفراد االسرة االسم \", \"rect\": [192.41000366210938, 453.7371826171875, 482.7755126953125, 475.2896423339844]}, {\"text\": \" \", \"rect\": [459.94000244140625, 475.93719482421875, 464.0483093261719, 497.4896545410156]}, {\"text\": \" \", \"rect\": [203.2100067138672, 475.93719482421875, 207.31832885742188, 497.4896545410156]}, {\"text\": \" \", \"rect\": [459.94000244140625, 492.8572082519531, 464.0483093261719, 514.40966796875]}, {\"text\": \" \", \"rect\": [203.2100067138672, 492.8572082519531, 207.31832885742188, 514.40966796875]}, {\"text\": \" \", \"rect\": [459.94000244140625, 509.89715576171875, 464.0483093261719, 531.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 509.89715576171875, 207.31832885742188, 531.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 526.9371948242188, 464.0483093261719, 548.4896850585938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 526.9371948242188, 207.31832885742188, 548.4896850585938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 543.8572387695312, 464.0483093261719, 565.4097290039062]}, {\"text\": \" \", \"rect\": [203.2100067138672, 543.8572387695312, 207.31832885742188, 565.4097290039062]}, {\"text\": \" \", \"rect\": [459.94000244140625, 560.8971557617188, 464.0483093261719, 582.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 560.8971557617188, 207.31832885742188, 582.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 577.9672241210938, 464.0483093261719, 599.5197143554688]}, {\"text\": \" \", \"rect\": [203.2100067138672, 577.9672241210938, 207.31832885742188, 599.5197143554688]}, {\"text\": \" \", \"rect\": [459.94000244140625, 594.88720703125, 464.0483093261719, 616.439697265625]}, {\"text\": \" \", \"rect\": [203.2100067138672, 594.88720703125, 207.31832885742188, 616.439697265625]}, {\"text\": \"اقر بصحة جميع البيانات الورادة اعاله \", \"rect\": [398.95001220703125, 611.8936157226562, 557.9778442382812, 632.6478271484375]}, {\"text\": \"                       .............................:إسم وتوقيع مقدم الطلب   \", \"rect\": [241.49000549316406, 632.6536254882812, 558.1058959960938, 653.4078369140625]}, {\"text\": \"..........:التاريخ  / \", \"rect\": [158.3000030517578, 632.6536254882812, 241.43634033203125, 653.4078369140625]}, {\"text\": \".............\", \"rect\": [106.81999969482422, 632.6536254882812, 158.32138061523438, 653.4078369140625]}, {\"text\": \"/  \", \"rect\": [96.86399841308594, 636.2603149414062, 106.81056213378906, 650.07568359375]}, {\"text\": \".............\", \"rect\": [45.36000061035156, 632.6536254882812, 96.86136627197266, 653.4078369140625]}, {\"text\": \" \", \"rect\": [39.0, 632.6536254882812, 42.95616149902344, 653.4078369140625]}, {\"text\": \" \", \"rect\": [557.0399780273438, 653.2527465820312, 557.6866455078125, 656.645263671875]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [238.61000061035156, 657.0592041015625, 348.54473876953125, 679.6094970703125]}, {\"text\": \"يجب على االجنبي)( الزوج / الزوجة \", \"rect\": [398.2300109863281, 795.7200317382812, 540.1961059570312, 815.676025390625]}, {\"text\": \" الحصول على الرقم الشخصي من خالل مديرية  االقامة والحدود \", \"rect\": [146.3000030517578, 795.7200317382812, 397.9639892578125, 815.676025390625]}, {\"text\": \" \", \"rect\": [555.8400268554688, 815.7093505859375, 557.1000366210938, 821.2886352539062]}, {\"text\": \"موظف القبول أمين المكتب \", \"rect\": [372.42999267578125, 687.4600219726562, 527.9078979492188, 707.416015625]}, {\"text\": \" أمين الصندوق \", \"rect\": [264.2900085449219, 686.6199951171875, 322.8139953613281, 707.416015625]}, {\"text\": \" موظف االرشفة موظف الصرف \", \"rect\": [53.7599983215332, 687.4600219726562, 219.99200439453125, 707.416015625]}, {\"text\": \" \", \"rect\": [495.82000732421875, 709.0599975585938, 499.6239929199219, 729.0159912109375]}, {\"text\": \" \", \"rect\": [392.3500061035156, 709.0599975585938, 396.15399169921875, 729.0159912109375]}, {\"text\": \" \", \"rect\": [288.7699890136719, 709.0599975585938, 292.573974609375, 729.0159912109375]}, {\"text\": \" \", \"rect\": [185.3300018310547, 709.0599975585938, 189.13400268554688, 729.0159912109375]}, {\"text\": \" \", \"rect\": [81.74400329589844, 709.0599975585938, 85.54800415039062, 729.0159912109375]}, {\"text\": \"رقم الدفتر المصروف \", \"rect\": [456.4599914550781, 765.4800415039062, 541.4080200195312, 785.43603515625]}, {\"text\": \" \", \"rect\": [366.54998779296875, 765.4800415039062, 370.3539733886719, 785.43603515625]}, {\"text\": \" التاريخ \", \"rect\": [233.4499969482422, 765.4800415039062, 268.6700439453125, 785.43603515625]}, {\"text\": \" \", \"rect\": [120.62000274658203, 765.4800415039062, 124.42400360107422, 785.43603515625]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [433.29998779296875, 25.07999038696289, 536.4760131835938, 45.03599166870117]}, {\"text\": \"وزارة الداخلية \", \"rect\": [456.82000732421875, 44.99997329711914, 513.0759887695312, 64.95597076416016]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [425.260009765625, 65.04000854492188, 545.4400024414062, 84.99600982666016]}, {\"text\": \"Civile-FX-10\", \"rect\": [63.50400161743164, 37.30799865722656, 128.05999755859375, 50.59199905395508]}, {\"text\": \" \", \"rect\": [57.959999084472656, 37.30799865722656, 60.959999084472656, 50.59199905395508]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 206.41998291015625, 184.61001586914062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.41998291015625, 185.08999633789062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 206.41998291015625, 305.22998046875, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.89996337890625, 50.39999771118164, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.89996337890625, 185.08999633789062, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.89996337890625, 305.71002197265625, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.6259765625, 563.280029296875, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 231.6259765625, 558.1199951171875, 253.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.1400146484375, 50.39999771118164, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.1400146484375, 184.61001586914062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 231.1400146484375, 185.08999633789062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 231.1400146484375, 305.22998046875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 231.1400146484375, 305.71002197265625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.7099914550781, 231.1400146484375, 563.280029296875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.6259765625, 50.39999771118164, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.6259765625, 563.760009765625, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 256.3699951171875, 563.280029296875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 256.3699951171875, 558.1199951171875, 276.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 256.3699951171875, 262.60400390625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [176.05999755859375, 256.3699951171875, 257.4440002441406, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 255.8900146484375, 50.39999771118164, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 255.8900146484375, 170.54000854492188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 255.8900146484375, 171.01998901367188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 255.8900146484375, 262.60400390625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 255.8900146484375, 263.0899963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 255.8900146484375, 435.3399963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 255.8900146484375, 435.82000732421875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 255.8900146484375, 563.280029296875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 255.8900146484375, 563.760009765625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 256.3699951171875, 50.39999771118164, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 256.3699951171875, 171.01998901367188, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 256.3699951171875, 263.0899963378906, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 256.3699951171875, 435.82000732421875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 256.3699951171875, 563.760009765625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 278.5699462890625, 563.280029296875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 278.57000732421875, 558.1199951171875, 298.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 277.97003173828125, 50.39999771118164, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 277.97003173828125, 155.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 277.97003173828125, 156.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 277.97003173828125, 170.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 277.97003173828125, 171.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 277.97003173828125, 250.00399780273438, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 277.97003173828125, 250.49000549316406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 277.97003173828125, 262.6100158691406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 277.97003173828125, 263.0899963378906, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 277.97003173828125, 343.8739929199219, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 277.97003173828125, 344.3499755859375, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 277.97003173828125, 435.3340148925781, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 277.97003173828125, 435.82000732421875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 277.97003173828125, 563.280029296875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 277.97003173828125, 563.760009765625, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 278.449951171875, 50.39999771118164, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 302.09002685546875, 155.54000854492188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 278.449951171875, 156.01998901367188, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 302.09002685546875, 156.01998901367188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 302.09002685546875, 250.00399780273438, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 278.449951171875, 250.49000549316406, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 302.09002685546875, 250.49000549316406, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 302.09002685546875, 343.8740234375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 278.449951171875, 344.3499755859375, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 302.09002685546875, 344.3499755859375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 302.09002685546875, 435.3340148925781, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 278.449951171875, 435.82000732421875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 302.09002685546875, 435.82000732421875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 302.09002685546875, 563.280029296875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 278.449951171875, 563.760009765625, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.69000244140625, 563.280029296875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 314.69000244140625, 558.1199951171875, 334.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 334.6099853515625, 558.1199951171875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.21002197265625, 563.280029296875, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.69000244140625, 50.39999771118164, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.69000244140625, 563.760009765625, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 355.3699951171875, 563.280029296875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 355.3699951171875, 558.1199951171875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 355.3699951171875, 425.739990234375, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 355.3699951171875, 420.54998779296875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 355.3699951171875, 283.8399963378906, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 355.3699951171875, 278.67999267578125, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 355.3699951171875, 163.33999633789062, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 355.3699951171875, 158.1800079345703, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 354.6499938964844, 50.39999771118164, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 354.6499938964844, 163.33999633789062, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 354.6499938964844, 164.05999755859375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [164.05999755859375, 354.6499938964844, 283.9599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 354.6499938964844, 284.6899719238281, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [284.69000244140625, 354.6499938964844, 425.739990234375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 354.6499938964844, 426.4599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.4599914550781, 354.6499938964844, 563.280029296875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 354.6499938964844, 563.760009765625, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 355.3699951171875, 50.39999771118164, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 355.3699951171875, 163.82000732421875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 355.3699951171875, 284.4499816894531, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 355.3699951171875, 426.2200012207031, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 355.3699951171875, 563.760009765625, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 376.1299743652344, 563.280029296875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 376.1300048828125, 558.1199951171875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 376.1299743652344, 425.739990234375, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 376.1300048828125, 420.54998779296875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 376.1299743652344, 283.8399963378906, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 376.1300048828125, 278.67999267578125, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 376.1299743652344, 163.33999633789062, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 376.1300048828125, 158.1800079345703, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 375.6499938964844, 50.39999771118164, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 375.6499938964844, 163.33999633789062, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 375.6499938964844, 163.82000732421875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 375.6499938964844, 283.96002197265625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 375.6499938964844, 284.4499816894531, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 375.6499938964844, 425.739990234375, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 375.6499938964844, 426.2200012207031, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 375.6499938964844, 563.280029296875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 375.6499938964844, 563.760009765625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 376.1299743652344, 50.39999771118164, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 376.1299743652344, 163.82000732421875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 376.1299743652344, 284.4499816894531, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 376.1299743652344, 426.2200012207031, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 376.1299743652344, 563.760009765625, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 404.20599365234375, 563.280029296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 404.2059631347656, 558.1199951171875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 418.0299987792969, 558.1199951171875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 404.20599365234375, 425.739990234375, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 404.2059631347656, 420.54998779296875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 418.0299987792969, 420.54998779296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 404.20599365234375, 283.8399963378906, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 404.2059631347656, 278.67999267578125, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 404.20599365234375, 163.33999633789062, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 404.2059631347656, 158.1800079345703, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 403.72998046875, 50.39999771118164, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 403.72998046875, 163.33999633789062, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 403.72998046875, 163.82000732421875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 403.72998046875, 283.96002197265625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 403.72998046875, 284.4499816894531, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 403.72998046875, 425.739990234375, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 403.72998046875, 426.2200012207031, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 403.72998046875, 563.280029296875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 403.72998046875, 563.760009765625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 404.20599365234375, 50.39999771118164, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.4299621582031, 163.33999633789062, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 404.20599365234375, 163.82000732421875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 426.4299621582031, 163.82000732421875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 426.4299621582031, 283.96002197265625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 404.20599365234375, 284.4499816894531, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 426.4299621582031, 284.4499816894531, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 426.4299621582031, 425.739990234375, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 404.20599365234375, 426.2200012207031, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 426.4299621582031, 426.2200012207031, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 426.4299621582031, 563.280029296875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 404.20599365234375, 563.760009765625, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 427.3899841308594, 563.280029296875, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 427.3899841308594, 558.1199951171875, 448.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.9100036621094, 563.280029296875, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 427.3899841308594, 50.39999771118164, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 427.3899841308594, 563.760009765625, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.19000244140625, 50.39999771118164, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 453.19000244140625, 368.9499816894531, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.19000244140625, 369.4300231933594, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 453.19000244140625, 563.280029296875, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.19000244140625, 563.760009765625, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.66998291015625, 50.39999771118164, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.66998291015625, 369.4300231933594, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.66998291015625, 563.760009765625, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.3899841308594, 50.39999771118164, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 475.3899841308594, 368.9499816894531, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.3899841308594, 369.4300231933594, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 475.3899841308594, 563.280029296875, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.3899841308594, 563.760009765625, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.8699951171875, 50.39999771118164, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.8699951171875, 369.4300231933594, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.8699951171875, 563.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.30999755859375, 50.39999771118164, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 492.30999755859375, 368.9499816894531, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.30999755859375, 369.4300231933594, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 492.30999755859375, 563.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.30999755859375, 563.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.78997802734375, 50.39999771118164, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.78997802734375, 369.4300231933594, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.78997802734375, 563.760009765625, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.3499755859375, 50.39999771118164, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 509.3499755859375, 368.9499816894531, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.3499755859375, 369.4300231933594, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 509.3499755859375, 563.280029296875, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.3499755859375, 563.760009765625, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.8299865722656, 50.39999771118164, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.8299865722656, 369.4300231933594, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.8299865722656, 563.760009765625, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.3900146484375, 50.39999771118164, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 526.3900146484375, 368.9499816894531, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.3900146484375, 369.4300231933594, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 526.3900146484375, 563.280029296875, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.3900146484375, 563.760009765625, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.8699951171875, 50.39999771118164, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.8699951171875, 369.4300231933594, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.8699951171875, 563.760009765625, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.3099975585938, 50.39999771118164, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 543.3099975585938, 368.9499816894531, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.3099975585938, 369.4300231933594, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 543.3099975585938, 563.280029296875, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.3099975585938, 563.760009765625, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.7899780273438, 50.39999771118164, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.7899780273438, 369.4300231933594, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.7899780273438, 563.760009765625, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.3499755859375, 50.39999771118164, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 560.3499755859375, 368.9499816894531, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.3499755859375, 369.4300231933594, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 560.3499755859375, 563.280029296875, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.3499755859375, 563.760009765625, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.8299560546875, 50.39999771118164, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.8299560546875, 369.4300231933594, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.8299560546875, 563.760009765625, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.3900146484375, 50.39999771118164, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 577.3900146484375, 368.9499816894531, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.3900146484375, 369.4300231933594, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 577.3900146484375, 563.280029296875, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.3900146484375, 563.760009765625, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.8759765625, 50.39999771118164, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.8759765625, 369.4300231933594, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.8759765625, 563.760009765625, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.3399658203125, 50.39999771118164, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 594.3399658203125, 368.9499816894531, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.3399658203125, 369.4300231933594, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 594.3399658203125, 563.280029296875, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.3399658203125, 563.760009765625, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.8200073242188, 50.39999771118164, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 611.3799438476562, 368.9499816894531, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.8200073242188, 369.4300231933594, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 611.3799438476562, 369.4300231933594, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 611.3799438476562, 563.280029296875, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.8200073242188, 563.760009765625, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 657.219970703125, 556.4400024414062, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 657.219970703125, 551.280029296875, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 656.739990234375, 556.4400024414062, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 657.219970703125, 37.68000030517578, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 679.780029296875, 556.4400024414062, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 657.219970703125, 556.9199829101562, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 686.97998046875, 139.33999633789062, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 686.97998046875, 139.82000732421875, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 686.97998046875, 242.80001831054688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 686.97998046875, 243.29000854492188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 686.97998046875, 346.2699890136719, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 686.97998046875, 346.75, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 686.97998046875, 449.8500061035156, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 686.97998046875, 450.3399658203125, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 686.97998046875, 553.3200073242188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 687.4599609375, 36.23999786376953, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 687.4599609375, 139.82000732421875, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 687.4599609375, 243.29000854492188, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 687.4599609375, 346.75, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 687.4599609375, 450.3399658203125, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 687.4599609375, 553.7999877929688, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 708.5799560546875, 36.23999786376953, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 708.5799560546875, 139.33999633789062, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 708.5799560546875, 139.82000732421875, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 708.5799560546875, 242.80001831054688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 708.5799560546875, 243.29000854492188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 708.5799560546875, 346.2699890136719, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 708.5799560546875, 346.75, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 708.5799560546875, 449.8500061035156, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 708.5799560546875, 450.3399658203125, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 708.5799560546875, 553.3200073242188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 708.5799560546875, 553.7999877929688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 709.0559692382812, 36.23999786376953, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 709.0559692382812, 139.82000732421875, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 709.0559692382812, 243.29000854492188, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 709.0559692382812, 346.75, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 709.0559692382812, 450.3399658203125, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 709.0559692382812, 553.7999877929688, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.0, 36.23999786376953, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 765.0, 139.33999633789062, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 765.0, 139.82000732421875, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 765.0, 217.00399780273438, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.0, 217.49000549316406, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 765.0, 242.80999755859375, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 765.0, 243.29000854492188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 765.0, 294.5299987792969, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.0, 295.0099792480469, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 765.0, 346.2740173339844, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 765.0, 346.75, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 765.0, 449.8500061035156, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.0, 450.3399658203125, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 765.0, 553.3200073242188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.0, 553.7999877929688, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.47998046875, 36.23999786376953, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 795.2399291992188, 217.010009765625, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.47998046875, 217.49000549316406, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 795.2399291992188, 217.49000549316406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 795.2399291992188, 294.5299987792969, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.47998046875, 295.0099792480469, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 795.2399291992188, 295.0099792480469, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 795.2399291992188, 449.8600158691406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.47998046875, 450.3399658203125, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 795.2399291992188, 450.3399658203125, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 795.2399291992188, 553.3200073242188, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.47998046875, 553.7999877929688, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [397.8999938964844, 21.5, 577.9000244140625, 85.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.25, 33.0, 165.0, 63.75]}, {\"kind\": \"rectangle\", \"coordinates\": [345.20001220703125, 139.8499755859375, 354.20001220703125, 148.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [257.25, 139.449951171875, 266.25, 148.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [170.1999969482422, 139.64996337890625, 179.1999969482422, 148.5999755859375]}]}"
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
    "input_tokens": 36307,
    "output_tokens": 155,
    "total_tokens": 36462,
    "provider_total_tokens": 36462,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15026,
    "cache_write_input_tokens": 21280
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.641035704999922
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفهم بنية النموذج. لا توجد حقول تفاعلية (widgets)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. سأقوم بتحليل دقيق للإحداثيات:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-FAMILY-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_pXOeYLBqZjrcZJ91MKNCfW",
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
        "inputTokens": 21280,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15026,
    "cacheReadInputTokens": 15026,
    "cacheWriteInputTokenCount": 21280,
    "cacheWriteInputTokens": 21280,
    "inputTokens": 1,
    "outputTokens": 155,
    "serverToolUsage": {},
    "totalTokens": 36462
  },
  "metrics": {
    "latencyMs": 2385
  }
}
```

### Model text, verbatim

الآن أفهم بنية النموذج. لا توجد حقول تفاعلية (widgets)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. سأقوم بتحليل دقيق للإحداثيات:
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
        "text": "الآن أفهم بنية النموذج. لا توجد حقول تفاعلية (widgets)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. سأقوم بتحليل دقيق للإحداثيات:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-FAMILY-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_pXOeYLBqZjrcZJ91MKNCfW",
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
          "toolUseId": "tooluse_pXOeYLBqZjrcZJ91MKNCfW",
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
    "input_tokens": 37596,
    "output_tokens": 487,
    "total_tokens": 38083,
    "provider_total_tokens": 38083,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36306,
    "cache_write_input_tokens": 1289
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.516408189999993
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي صورة كاملة عن النموذج. سأحسب المواضع الدقيقة للبيانات استناداً إلى إحداثيات النص الأصلي وأبعاد الصفحة. لنبدأ ببناء النموذج المملوء:\n\nبناءً على تحليل الإحداثيات:\n- **الصفحة**: 595.32 × 841.92 نقطة\n- **السطر 6** (نوع الطلب - بدل تالف): y ≈ 142 → المربع المتوسط يقع عند x≈257-266, y≈139-149\n- **السطر 7** (مكتب الأحوال): y ≈ 161-188\n- **السطر 8** (رقم الدفتر السابق): y ≈ 207-231 → خانات في جدول صغير\n- **السطر 10** (الرقم الوطني ومكان القيد): y ≈ 256-278\n- **السطر 11** (الاسم): y ≈ 278-302 → 5 خانات\n- **السطر 13** (العنوان): y ≈ 355-376 → 4 خانات\n- **السطر 14** (هاتف + معلم): y ≈ 376-403\n- **السطر 16** (أفراد الأسرة): صفوف من y≈453 إلى y≈612\n- **السطر 18** (التاريخ + الاسم): y ≈ 633-653"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Gw7AvlNL7IDjsZRsSgRkaj",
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
        "inputTokens": 1289,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36306,
    "cacheReadInputTokens": 36306,
    "cacheWriteInputTokenCount": 1289,
    "cacheWriteInputTokens": 1289,
    "inputTokens": 1,
    "outputTokens": 487,
    "serverToolUsage": {},
    "totalTokens": 38083
  },
  "metrics": {
    "latencyMs": 5271
  }
}
```

### Model text, verbatim

الآن لدي صورة كاملة عن النموذج. سأحسب المواضع الدقيقة للبيانات استناداً إلى إحداثيات النص الأصلي وأبعاد الصفحة. لنبدأ ببناء النموذج المملوء:

بناءً على تحليل الإحداثيات:
- **الصفحة**: 595.32 × 841.92 نقطة
- **السطر 6** (نوع الطلب - بدل تالف): y ≈ 142 → المربع المتوسط يقع عند x≈257-266, y≈139-149
- **السطر 7** (مكتب الأحوال): y ≈ 161-188
- **السطر 8** (رقم الدفتر السابق): y ≈ 207-231 → خانات في جدول صغير
- **السطر 10** (الرقم الوطني ومكان القيد): y ≈ 256-278
- **السطر 11** (الاسم): y ≈ 278-302 → 5 خانات
- **السطر 13** (العنوان): y ≈ 355-376 → 4 خانات
- **السطر 14** (هاتف + معلم): y ≈ 376-403
- **السطر 16** (أفراد الأسرة): صفوف من y≈453 إلى y≈612
- **السطر 18** (التاريخ + الاسم): y ≈ 633-653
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
        "text": "الآن لدي صورة كاملة عن النموذج. سأحسب المواضع الدقيقة للبيانات استناداً إلى إحداثيات النص الأصلي وأبعاد الصفحة. لنبدأ ببناء النموذج المملوء:\n\nبناءً على تحليل الإحداثيات:\n- **الصفحة**: 595.32 × 841.92 نقطة\n- **السطر 6** (نوع الطلب - بدل تالف): y ≈ 142 → المربع المتوسط يقع عند x≈257-266, y≈139-149\n- **السطر 7** (مكتب الأحوال): y ≈ 161-188\n- **السطر 8** (رقم الدفتر السابق): y ≈ 207-231 → خانات في جدول صغير\n- **السطر 10** (الرقم الوطني ومكان القيد): y ≈ 256-278\n- **السطر 11** (الاسم): y ≈ 278-302 → 5 خانات\n- **السطر 13** (العنوان): y ≈ 355-376 → 4 خانات\n- **السطر 14** (هاتف + معلم): y ≈ 376-403\n- **السطر 16** (أفراد الأسرة): صفوف من y≈453 إلى y≈612\n- **السطر 18** (التاريخ + الاسم): y ≈ 633-653"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Gw7AvlNL7IDjsZRsSgRkaj",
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
          "toolUseId": "tooluse_Gw7AvlNL7IDjsZRsSgRkaj",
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
    "input_tokens": 38120,
    "output_tokens": 4088,
    "total_tokens": 42208,
    "provider_total_tokens": 42208,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37595,
    "cache_write_input_tokens": 524
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.78241752400004
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأبني الملف مع جميع الـ overlays المحسوبة بدقة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-v1-draft",
              "expected_revision": 0,
              "texts": "[{\n  \"name\": \"review.md\",\n  \"content\": \"# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\\n## بيانات خيالية تدريبية — Civile-FX-10\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (`read_case`) بإذن صاحب المهمة.\\nمصدر النموذج: وثيقة `JO-FAMILY-FORM` المحفوظة (SHA-256: `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`).\\n\\n---\\n\\n## 2. جدول مصدر كل حقل\\n\\n| الحقل في النموذج | القيمة المدخلة | مصدر الحقل |\\n|---|---|---|\\n| نوع الطلب | بدل تالف (✓ بعلامة في المربع الأوسط) | `application.type` |\\n| مكتب الأحوال والجوازات | عمّان | `application.office` |\\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` |\\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` ، نوع: وطني |\\n| مكان القيد | عمّان | `head.registration_place` |\\n| رقم القيد | 00581 | `head.registration_number` |\\n| الاسم (القطعة 1 - الأول) | سامر | `head.first` |\\n| الاسم (القطعة 2 - الأب) | محمود | `head.father` |\\n| الاسم (القطعة 3 - الجد) | نادر | `head.grandfather` |\\n| الاسم (القطعة 4 - العائلة) | الخطيب | `head.family` |\\n| الدولة | الأردن | `address.country` |\\n| المحافظة/اللواء/القضاء | عمّان / الجامعة | `address.governorate_district` |\\n| الحي/التجمع السكاني | الجبيهة | `address.neighborhood` |\\n| اسم الشارع/رقم المبنى | شارع المدارس / 14 | `address.street_building` |\\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` |\\n| رقم الهاتف | 0790001122 | `address.telephone` |\\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` (مجمّع من 4 أجزاء) |\\n| التوقيع اليدوي | **فارغ** (يدوي) | تعليمات الحالة: `signature` |\\n| حقول الدائرة الرسمية | **فارغة** | تعليمات الحالة: لا تعبأ |\\n\\n### أفراد الأسرة\\n\\n| م | الاسم | الرقم | نوع الرقم |\\n|---|---|---|---|\\n| 1 | سامر محمود نادر الخطيب | 9861001123 | رقم وطني |\\n| 2 | مريم فؤاد سالم | 9000123456 | **رقم شخصي** (زوجة أجنبية) |\\n| 3 | ليان سامر محمود الخطيب | 0161001124 | رقم وطني |\\n| 4 | آدم سامر محمود الخطيب | 0201001125 | رقم وطني |\\n\\n---\\n\\n## 3. التعامل مع الأرقام والأصفار\\n\\n### الرقم الوطني لرب الأسرة: `9861001123`\\n- 10 خانات، يبدأ بـ 9 — يحتفظ بالأصفار الداخلية (001) كما هي.\\n\\n### رقم القيد: `00581`\\n- يحتفظ بالصفرين البادئين: **00581** (لا يُختصر إلى 581).\\n\\n### أرقام أفراد الأسرة:\\n- `9861001123` — وطني، أصفار داخلية محفوظة.\\n- `9000123456` — **رقم شخصي للزوجة الأجنبية** (ليس رقم وطني ولا رقم جواز سفر). مصدره مديرية الإقامة والحدود وفق ملاحظة النموذج. مُميَّز بإضافة (ش) بعده في النموذج.\\n- `0161001124` — وطني، يبدأ بـ 0 — الصفر البادئ جزء من الرقم ويُحفظ.\\n- `0201001125` — وطني، يبدأ بـ 0 — الصفر البادئ جزء من الرقم ويُحفظ.\\n\\n---\\n\\n## 4. اختيار السبب: بدل تالف\\n\\nالنموذج يحتوي ثلاثة خيارات: `( ) تجديد  ( ) بدل تالف  ( ) بدل فاقد`.\\nرُصد من فحص الإحداثيات أن المربع الأوسط (بدل تالف) يقع عند x≈257-266, y≈139-149.\\nتم وضع علامة `✓` داخل هذا المربع باستخدام overlay.\\n\\n---\\n\\n## 5. تمييز الرقم الشخصي للزوجة الأجنبية\\n\\nوفق ملاحظة النموذج (السطر 22): *\\\"يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود\\\"*.\\nالرقم `9000123456` هو رقم شخصي لا رقم وطني. تم تمييزه بـ `(ش)` بعد الرقم في عمود الأرقام.\\n\\n---\\n\\n## 6. علامة البيانات الخيالية\\n\\nأُضيفت في الهامش السفلي الأيسر من الصفحة (y ≈ 820) خارج نطاق محتوى النموذج:\\n`⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية`\\n\\n---\\n\\n## 7. الحدود والقيود\\n\\n- النموذج الأصلي لا يحتوي حقول تفاعلية (widgets=0)، لذا تعبأ جميع البيانات كـ overlays نصية.\\n- تواريخ حقل التاريخ تُركت فارغة لأن تاريخ تقديم الطلب الفعلي يكتبه مقدم الطلب بخط يده.\\n- حقول موظف القبول / أمين المكتب / أمين الصندوق / موظف الأرشفة / موظف الصرف / رقم الدفتر المصروف — كلها فارغة (استعمال الدائرة حصراً).\\n- التوقيع اليدوي لمقدم الطلب مترك فارغاً، ويُكتب الاسم المطبوع فقط.\\n- الختم: فارغ.\\n\"\n}]\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "JO-FAMILY-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        254,
                        690,
                        310,
                        702
                      ],
                      "text": "✓",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        165,
                        161,
                        340,
                        175
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        207,
                        184,
                        220
                      ],
                      "text": "FAM009821",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        440,
                        256,
                        563,
                        277
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        171,
                        256,
                        435,
                        277
                      ],
                      "text": "عمّان  /  00581",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        278,
                        563,
                        302
                      ],
                      "text": "سامر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        344,
                        278,
                        435,
                        302
                      ],
                      "text": "محمود",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250,
                        278,
                        344,
                        302
                      ],
                      "text": "نادر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        156,
                        278,
                        250,
                        302
                      ],
                      "text": "الخطيب",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        426,
                        355,
                        563,
                        375
                      ],
                      "text": "الأردن",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        284,
                        355,
                        426,
                        375
                      ],
                      "text": "عمّان / الجامعة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        164,
                        355,
                        284,
                        375
                      ],
                      "text": "الجبيهة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        355,
                        164,
                        375
                      ],
                      "text": "ش.المدارس/14",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        426,
                        376,
                        563,
                        404
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        376,
                        284,
                        404
                      ],
                      "text": "0790001122",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        453,
                        369,
                        475
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        369,
                        453,
                        563,
                        475
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        475,
                        369,
                        492
                      ],
                      "text": "مريم فؤاد سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        369,
                        475,
                        563,
                        492
                      ],
                      "text": "9000123456 (ش)",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        492,
                        369,
                        509
                      ],
                      "text": "ليان سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        369,
                        492,
                        563,
                        509
                      ],
                      "text": "0161001124",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        509,
                        369,
                        526
                      ],
                      "text": "آدم سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        369,
                        509,
                        563,
                        526
                      ],
                      "text": "0201001125",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        241,
                        633,
                        558,
                        653
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        818,
                        300,
                        831
                      ],
                      "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "left"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_M60HnPoueKcfgL8fjPrSZR",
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
        "inputTokens": 524,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37595,
    "cacheReadInputTokens": 37595,
    "cacheWriteInputTokenCount": 524,
    "cacheWriteInputTokens": 524,
    "inputTokens": 1,
    "outputTokens": 4088,
    "serverToolUsage": {},
    "totalTokens": 42208
  },
  "metrics": {
    "latencyMs": 31535
  }
}
```

### Model text, verbatim

الآن سأبني الملف مع جميع الـ overlays المحسوبة بدقة:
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
        "text": "الآن سأبني الملف مع جميع الـ overlays المحسوبة بدقة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-v1-draft",
            "expected_revision": 0,
            "texts": "[{\n  \"name\": \"review.md\",\n  \"content\": \"# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\\n## بيانات خيالية تدريبية — Civile-FX-10\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (`read_case`) بإذن صاحب المهمة.\\nمصدر النموذج: وثيقة `JO-FAMILY-FORM` المحفوظة (SHA-256: `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`).\\n\\n---\\n\\n## 2. جدول مصدر كل حقل\\n\\n| الحقل في النموذج | القيمة المدخلة | مصدر الحقل |\\n|---|---|---|\\n| نوع الطلب | بدل تالف (✓ بعلامة في المربع الأوسط) | `application.type` |\\n| مكتب الأحوال والجوازات | عمّان | `application.office` |\\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` |\\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` ، نوع: وطني |\\n| مكان القيد | عمّان | `head.registration_place` |\\n| رقم القيد | 00581 | `head.registration_number` |\\n| الاسم (القطعة 1 - الأول) | سامر | `head.first` |\\n| الاسم (القطعة 2 - الأب) | محمود | `head.father` |\\n| الاسم (القطعة 3 - الجد) | نادر | `head.grandfather` |\\n| الاسم (القطعة 4 - العائلة) | الخطيب | `head.family` |\\n| الدولة | الأردن | `address.country` |\\n| المحافظة/اللواء/القضاء | عمّان / الجامعة | `address.governorate_district` |\\n| الحي/التجمع السكاني | الجبيهة | `address.neighborhood` |\\n| اسم الشارع/رقم المبنى | شارع المدارس / 14 | `address.street_building` |\\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` |\\n| رقم الهاتف | 0790001122 | `address.telephone` |\\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` (مجمّع من 4 أجزاء) |\\n| التوقيع اليدوي | **فارغ** (يدوي) | تعليمات الحالة: `signature` |\\n| حقول الدائرة الرسمية | **فارغة** | تعليمات الحالة: لا تعبأ |\\n\\n### أفراد الأسرة\\n\\n| م | الاسم | الرقم | نوع الرقم |\\n|---|---|---|---|\\n| 1 | سامر محمود نادر الخطيب | 9861001123 | رقم وطني |\\n| 2 | مريم فؤاد سالم | 9000123456 | **رقم شخصي** (زوجة أجنبية) |\\n| 3 | ليان سامر محمود الخطيب | 0161001124 | رقم وطني |\\n| 4 | آدم سامر محمود الخطيب | 0201001125 | رقم وطني |\\n\\n---\\n\\n## 3. التعامل مع الأرقام والأصفار\\n\\n### الرقم الوطني لرب الأسرة: `9861001123`\\n- 10 خانات، يبدأ بـ 9 — يحتفظ بالأصفار الداخلية (001) كما هي.\\n\\n### رقم القيد: `00581`\\n- يحتفظ بالصفرين البادئين: **00581** (لا يُختصر إلى 581).\\n\\n### أرقام أفراد الأسرة:\\n- `9861001123` — وطني، أصفار داخلية محفوظة.\\n- `9000123456` — **رقم شخصي للزوجة الأجنبية** (ليس رقم وطني ولا رقم جواز سفر). مصدره مديرية الإقامة والحدود وفق ملاحظة النموذج. مُميَّز بإضافة (ش) بعده في النموذج.\\n- `0161001124` — وطني، يبدأ بـ 0 — الصفر البادئ جزء من الرقم ويُحفظ.\\n- `0201001125` — وطني، يبدأ بـ 0 — الصفر البادئ جزء من الرقم ويُحفظ.\\n\\n---\\n\\n## 4. اختيار السبب: بدل تالف\\n\\nالنموذج يحتوي ثلاثة خيارات: `( ) تجديد  ( ) بدل تالف  ( ) بدل فاقد`.\\nرُصد من فحص الإحداثيات أن المربع الأوسط (بدل تالف) يقع عند x≈257-266, y≈139-149.\\nتم وضع علامة `✓` داخل هذا المربع باستخدام overlay.\\n\\n---\\n\\n## 5. تمييز الرقم الشخصي للزوجة الأجنبية\\n\\nوفق ملاحظة النموذج (السطر 22): *\\\"يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود\\\"*.\\nالرقم `9000123456` هو رقم شخصي لا رقم وطني. تم تمييزه بـ `(ش)` بعد الرقم في عمود الأرقام.\\n\\n---\\n\\n## 6. علامة البيانات الخيالية\\n\\nأُضيفت في الهامش السفلي الأيسر من الصفحة (y ≈ 820) خارج نطاق محتوى النموذج:\\n`⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية`\\n\\n---\\n\\n## 7. الحدود والقيود\\n\\n- النموذج الأصلي لا يحتوي حقول تفاعلية (widgets=0)، لذا تعبأ جميع البيانات كـ overlays نصية.\\n- تواريخ حقل التاريخ تُركت فارغة لأن تاريخ تقديم الطلب الفعلي يكتبه مقدم الطلب بخط يده.\\n- حقول موظف القبول / أمين المكتب / أمين الصندوق / موظف الأرشفة / موظف الصرف / رقم الدفتر المصروف — كلها فارغة (استعمال الدائرة حصراً).\\n- التوقيع اليدوي لمقدم الطلب مترك فارغاً، ويُكتب الاسم المطبوع فقط.\\n- الختم: فارغ.\\n\"\n}]\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "JO-FAMILY-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      254,
                      690,
                      310,
                      702
                    ],
                    "text": "✓",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      165,
                      161,
                      340,
                      175
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      207,
                      184,
                      220
                    ],
                    "text": "FAM009821",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      440,
                      256,
                      563,
                      277
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      171,
                      256,
                      435,
                      277
                    ],
                    "text": "عمّان  /  00581",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      278,
                      563,
                      302
                    ],
                    "text": "سامر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      344,
                      278,
                      435,
                      302
                    ],
                    "text": "محمود",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250,
                      278,
                      344,
                      302
                    ],
                    "text": "نادر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      156,
                      278,
                      250,
                      302
                    ],
                    "text": "الخطيب",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      426,
                      355,
                      563,
                      375
                    ],
                    "text": "الأردن",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      284,
                      355,
                      426,
                      375
                    ],
                    "text": "عمّان / الجامعة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      164,
                      355,
                      284,
                      375
                    ],
                    "text": "الجبيهة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      355,
                      164,
                      375
                    ],
                    "text": "ش.المدارس/14",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      426,
                      376,
                      563,
                      404
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      376,
                      284,
                      404
                    ],
                    "text": "0790001122",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      453,
                      369,
                      475
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      369,
                      453,
                      563,
                      475
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      475,
                      369,
                      492
                    ],
                    "text": "مريم فؤاد سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      369,
                      475,
                      563,
                      492
                    ],
                    "text": "9000123456 (ش)",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      492,
                      369,
                      509
                    ],
                    "text": "ليان سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      369,
                      492,
                      563,
                      509
                    ],
                    "text": "0161001124",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      509,
                      369,
                      526
                    ],
                    "text": "آدم سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      369,
                      509,
                      563,
                      526
                    ],
                    "text": "0201001125",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      241,
                      633,
                      558,
                      653
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      818,
                      300,
                      831
                    ],
                    "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "left"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_M60HnPoueKcfgL8fjPrSZR",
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
          "toolUseId": "tooluse_M60HnPoueKcfgL8fjPrSZR",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42536,
    "output_tokens": 3002,
    "total_tokens": 45538,
    "provider_total_tokens": 45538,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38119,
    "cache_write_input_tokens": 4416
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 19.983135733999916
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في المعاملات. سأتحقق وأصحح الطلب:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-v1-draft",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n## بيانات خيالية تدريبية — Civile-FX-10\n\n---\n\n## 1. مصادر البيانات\n\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (read_case) بإذن صاحب المهمة.\nمصدر النموذج: وثيقة JO-FAMILY-FORM المحفوظة.\n\n---\n\n## 2. جدول مصدر كل حقل\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | بدل تالف | application.type |\n| مكتب الاحوال | عمان | application.office |\n| رقم الدفتر السابق | FAM009821 | application.previous_book |\n| الرقم الوطني | 9861001123 | head.national_id |\n| مكان القيد | عمان | head.registration_place |\n| رقم القيد | 00581 | head.registration_number |\n| الاسم ق1 | سامر | head.first |\n| الاسم ق2 | محمود | head.father |\n| الاسم ق3 | نادر | head.grandfather |\n| الاسم ق4 | الخطيب | head.family |\n| الدولة | الاردن | address.country |\n| المحافظة | عمان / الجامعة | address.governorate_district |\n| الحي | الجبيهة | address.neighborhood |\n| الشارع | شارع المدارس / 14 | address.street_building |\n| المعلم | مدرسة الحي | address.landmark |\n| الهاتف | 0790001122 | address.telephone |\n| اسم مقدم الطلب | سامر محمود نادر الخطيب | head مجمع |\n\n### افراد الاسرة\n\n| الاسم | الرقم | نوع الرقم |\n|---|---|---|\n| سامر محمود نادر الخطيب | 9861001123 | وطني |\n| مريم فؤاد سالم | 9000123456 | شخصي (زوجة اجنبية) |\n| ليان سامر محمود الخطيب | 0161001124 | وطني |\n| آدم سامر محمود الخطيب | 0201001125 | وطني |\n\n---\n\n## 3. التعامل مع الارقام والاصفار\n\n- 9861001123: رقم وطني 10 خانات، اصفار داخلية (001) محفوظة.\n- رقم القيد 00581: الصفران البادئان جزء من الرقم، لا يختصران.\n- 9000123456: رقم شخصي للزوجة الاجنبية — مميز بـ (ش) — ليس رقما وطنيا ولا رقم جواز سفر.\n- 0161001124: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n- 0201001125: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n\n---\n\n## 4. اختيار السبب: بدل تالف\n\nالنموذج يحتوي ثلاثة خيارات: تجديد / بدل تالف / بدل فاقد.\nتم تحديد بدل تالف بعلامة (X) في المربع المناسب.\nرصد من فحص الاحداثيات: المربع الاوسط (بدل تالف) عند x~257-266, y~139-149.\n\n---\n\n## 5. تمييز الرقم الشخصي للزوجة الاجنبية\n\nوفق ملاحظة النموذج سطر 22: يجب على الاجنبي الحصول على الرقم الشخصي من خلال مديرية الاقامة والحدود.\nالرقم 9000123456 رقم شخصي وليس وطنيا. ميز بـ (ش) في عمود الارقام.\n\n---\n\n## 6. علامة البيانات الخيالية\n\nاضيفت في الهامش السفلي الايسر خارج نطاق محتوى النموذج:\n[BIANAAT KHAYALIYA] بيانات خيالية تدريبية لا تستخدم للتقديم الرسمي\n\n---\n\n## 7. الحدود والقيود\n\n- النموذج لا يحتوي حقولا تفاعلية، جميع البيانات تضاف كـ overlays.\n- حقل التاريخ فارغ (يكتبه مقدم الطلب يدويا).\n- حقول الدائرة الرسمية فارغة.\n- التوقيع اليدوي فارغ، الاسم المطبوع مكتوب.\n- الختم فارغ.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-FAMILY-FORM",
                  "name": "application.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        256,
                        137,
                        267,
                        150
                      ],
                      "text": "X",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        165,
                        162,
                        340,
                        176
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        208,
                        184,
                        221
                      ],
                      "text": "FAM009821",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        441,
                        257,
                        562,
                        277
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        172,
                        257,
                        434,
                        277
                      ],
                      "text": "عمّان  /  00581",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        436,
                        279,
                        562,
                        301
                      ],
                      "text": "سامر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        345,
                        279,
                        435,
                        301
                      ],
                      "text": "محمود",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        251,
                        279,
                        344,
                        301
                      ],
                      "text": "نادر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        279,
                        250,
                        301
                      ],
                      "text": "الخطيب",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        356,
                        562,
                        374
                      ],
                      "text": "الأردن",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        285,
                        356,
                        426,
                        374
                      ],
                      "text": "عمّان / الجامعة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        165,
                        356,
                        284,
                        374
                      ],
                      "text": "الجبيهة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        356,
                        164,
                        374
                      ],
                      "text": "ش. المدارس / 14",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        377,
                        562,
                        403
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        377,
                        283,
                        403
                      ],
                      "text": "0790001122",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        454,
                        368,
                        474
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        454,
                        562,
                        474
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        476,
                        368,
                        492
                      ],
                      "text": "مريم فؤاد سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        476,
                        562,
                        492
                      ],
                      "text": "9000123456 (ش)",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        493,
                        368,
                        509
                      ],
                      "text": "ليان سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        493,
                        562,
                        509
                      ],
                      "text": "0161001124",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        510,
                        368,
                        526
                      ],
                      "text": "آدم سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        510,
                        562,
                        526
                      ],
                      "text": "0201001125",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        242,
                        634,
                        557,
                        652
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        818,
                        290,
                        830
                      ],
                      "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "left"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fFrYa9DQL9ezDg7RfdImOy",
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
        "inputTokens": 4416,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38119,
    "cacheReadInputTokens": 38119,
    "cacheWriteInputTokenCount": 4416,
    "cacheWriteInputTokens": 4416,
    "inputTokens": 1,
    "outputTokens": 3002,
    "serverToolUsage": {},
    "totalTokens": 45538
  },
  "metrics": {
    "latencyMs": 19373
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في المعاملات. سأتحقق وأصحح الطلب:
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
        "text": "يبدو أن هناك مشكلة في المعاملات. سأتحقق وأصحح الطلب:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-v1-draft",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n## بيانات خيالية تدريبية — Civile-FX-10\n\n---\n\n## 1. مصادر البيانات\n\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (read_case) بإذن صاحب المهمة.\nمصدر النموذج: وثيقة JO-FAMILY-FORM المحفوظة.\n\n---\n\n## 2. جدول مصدر كل حقل\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | بدل تالف | application.type |\n| مكتب الاحوال | عمان | application.office |\n| رقم الدفتر السابق | FAM009821 | application.previous_book |\n| الرقم الوطني | 9861001123 | head.national_id |\n| مكان القيد | عمان | head.registration_place |\n| رقم القيد | 00581 | head.registration_number |\n| الاسم ق1 | سامر | head.first |\n| الاسم ق2 | محمود | head.father |\n| الاسم ق3 | نادر | head.grandfather |\n| الاسم ق4 | الخطيب | head.family |\n| الدولة | الاردن | address.country |\n| المحافظة | عمان / الجامعة | address.governorate_district |\n| الحي | الجبيهة | address.neighborhood |\n| الشارع | شارع المدارس / 14 | address.street_building |\n| المعلم | مدرسة الحي | address.landmark |\n| الهاتف | 0790001122 | address.telephone |\n| اسم مقدم الطلب | سامر محمود نادر الخطيب | head مجمع |\n\n### افراد الاسرة\n\n| الاسم | الرقم | نوع الرقم |\n|---|---|---|\n| سامر محمود نادر الخطيب | 9861001123 | وطني |\n| مريم فؤاد سالم | 9000123456 | شخصي (زوجة اجنبية) |\n| ليان سامر محمود الخطيب | 0161001124 | وطني |\n| آدم سامر محمود الخطيب | 0201001125 | وطني |\n\n---\n\n## 3. التعامل مع الارقام والاصفار\n\n- 9861001123: رقم وطني 10 خانات، اصفار داخلية (001) محفوظة.\n- رقم القيد 00581: الصفران البادئان جزء من الرقم، لا يختصران.\n- 9000123456: رقم شخصي للزوجة الاجنبية — مميز بـ (ش) — ليس رقما وطنيا ولا رقم جواز سفر.\n- 0161001124: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n- 0201001125: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n\n---\n\n## 4. اختيار السبب: بدل تالف\n\nالنموذج يحتوي ثلاثة خيارات: تجديد / بدل تالف / بدل فاقد.\nتم تحديد بدل تالف بعلامة (X) في المربع المناسب.\nرصد من فحص الاحداثيات: المربع الاوسط (بدل تالف) عند x~257-266, y~139-149.\n\n---\n\n## 5. تمييز الرقم الشخصي للزوجة الاجنبية\n\nوفق ملاحظة النموذج سطر 22: يجب على الاجنبي الحصول على الرقم الشخصي من خلال مديرية الاقامة والحدود.\nالرقم 9000123456 رقم شخصي وليس وطنيا. ميز بـ (ش) في عمود الارقام.\n\n---\n\n## 6. علامة البيانات الخيالية\n\nاضيفت في الهامش السفلي الايسر خارج نطاق محتوى النموذج:\n[BIANAAT KHAYALIYA] بيانات خيالية تدريبية لا تستخدم للتقديم الرسمي\n\n---\n\n## 7. الحدود والقيود\n\n- النموذج لا يحتوي حقولا تفاعلية، جميع البيانات تضاف كـ overlays.\n- حقل التاريخ فارغ (يكتبه مقدم الطلب يدويا).\n- حقول الدائرة الرسمية فارغة.\n- التوقيع اليدوي فارغ، الاسم المطبوع مكتوب.\n- الختم فارغ.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-FAMILY-FORM",
                "name": "application.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      256,
                      137,
                      267,
                      150
                    ],
                    "text": "X",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      165,
                      162,
                      340,
                      176
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      208,
                      184,
                      221
                    ],
                    "text": "FAM009821",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      441,
                      257,
                      562,
                      277
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      172,
                      257,
                      434,
                      277
                    ],
                    "text": "عمّان  /  00581",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      436,
                      279,
                      562,
                      301
                    ],
                    "text": "سامر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      345,
                      279,
                      435,
                      301
                    ],
                    "text": "محمود",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      251,
                      279,
                      344,
                      301
                    ],
                    "text": "نادر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      279,
                      250,
                      301
                    ],
                    "text": "الخطيب",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      356,
                      562,
                      374
                    ],
                    "text": "الأردن",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      285,
                      356,
                      426,
                      374
                    ],
                    "text": "عمّان / الجامعة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      165,
                      356,
                      284,
                      374
                    ],
                    "text": "الجبيهة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      356,
                      164,
                      374
                    ],
                    "text": "ش. المدارس / 14",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      377,
                      562,
                      403
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      377,
                      283,
                      403
                    ],
                    "text": "0790001122",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      454,
                      368,
                      474
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      454,
                      562,
                      474
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      476,
                      368,
                      492
                    ],
                    "text": "مريم فؤاد سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      476,
                      562,
                      492
                    ],
                    "text": "9000123456 (ش)",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      493,
                      368,
                      509
                    ],
                    "text": "ليان سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      493,
                      562,
                      509
                    ],
                    "text": "0161001124",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      510,
                      368,
                      526
                    ],
                    "text": "آدم سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      510,
                      562,
                      526
                    ],
                    "text": "0201001125",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      242,
                      634,
                      557,
                      652
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      818,
                      290,
                      830
                    ],
                    "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "left"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fFrYa9DQL9ezDg7RfdImOy",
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
          "toolUseId": "tooluse_fFrYa9DQL9ezDg7RfdImOy",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "c73df2f28a36658fac14928a3693906401d995db6756335679b2906f617e3e61",
                    "bytes": 2455463
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "a5cb19370f3733c39b39a77c06eef5cc98d46d1b9de48ba6dfa834ec32089bd5",
                    "bytes": 3802
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "صحح العنوان في الحالة التدريبية: رقم المبنى 41 بدلاً من 14، ورقم الهاتف 0790002211 بدلاً من 0790001122. بقي كل شيء آخر كما هو، بما فيه الأرقام الوطنية والشخصية. احفظ مراجعة كاملة جديدة وافحص ملف PDF النهائي."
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
    "input_tokens": 50772,
    "output_tokens": 67,
    "total_tokens": 50839,
    "provider_total_tokens": 50839,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 42535,
    "cache_write_input_tokens": 8234
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.268725985999936
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة مساحة العمل الحالية للتحقق من المراجعة الموجودة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_E5PY5G5PtZPp0iHAtZiIF1",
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
        "inputTokens": 8234,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42535,
    "cacheReadInputTokens": 42535,
    "cacheWriteInputTokenCount": 8234,
    "cacheWriteInputTokens": 8234,
    "inputTokens": 3,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 50839
  },
  "metrics": {
    "latencyMs": 1990
  }
}
```

### Model text, verbatim

سأبدأ بقراءة مساحة العمل الحالية للتحقق من المراجعة الموجودة:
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
        "text": "سأبدأ بقراءة مساحة العمل الحالية للتحقق من المراجعة الموجودة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_E5PY5G5PtZPp0iHAtZiIF1",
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
          "toolUseId": "tooluse_E5PY5G5PtZPp0iHAtZiIF1",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "c73df2f28a36658fac14928a3693906401d995db6756335679b2906f617e3e61",
                        "bytes": 2455463
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "a5cb19370f3733c39b39a77c06eef5cc98d46d1b9de48ba6dfa834ec32089bd5",
                        "bytes": 3802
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51013,
    "output_tokens": 52,
    "total_tokens": 51065,
    "provider_total_tokens": 51065,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50769,
    "cache_write_input_tokens": 243
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3087518580000506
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
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_YLJ5IODd8PbwTmMFcDIIrH",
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
        "inputTokens": 243,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50769,
    "cacheReadInputTokens": 50769,
    "cacheWriteInputTokenCount": 243,
    "cacheWriteInputTokens": 243,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 51065
  },
  "metrics": {
    "latencyMs": 1034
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_YLJ5IODd8PbwTmMFcDIIrH",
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
          "toolUseId": "tooluse_YLJ5IODd8PbwTmMFcDIIrH",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "c73df2f28a36658fac14928a3693906401d995db6756335679b2906f617e3e61",
                        "bytes": 2455463
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "a5cb19370f3733c39b39a77c06eef5cc98d46d1b9de48ba6dfa834ec32089bd5",
                        "bytes": 3802
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n## بيانات خيالية تدريبية — Civile-FX-10\n\n---\n\n## 1. مصادر البيانات\n\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (read_case) بإذن صاحب المهمة.\nمصدر النموذج: وثيقة JO-FAMILY-FORM المحفوظة.\n\n---\n\n## 2. جدول مصدر كل حقل\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | بدل تالف | application.type |\n| مكتب الاحوال | عمان | application.office |\n| رقم الدفتر السابق | FAM009821 | application.previous_book |\n| الرقم الوطني | 9861001123 | head.national_id |\n| مكان القيد | عمان | head.registration_place |\n| رقم القيد | 00581 | head.registration_number |\n| الاسم ق1 | سامر | head.first |\n| الاسم ق2 | محمود | head.father |\n| الاسم ق3 | نادر | head.grandfather |\n| الاسم ق4 | الخطيب | head.family |\n| الدولة | الاردن | address.country |\n| المحافظة | عمان / الجامعة | address.governorate_district |\n| الحي | الجبيهة | address.neighborhood |\n| الشارع | شارع المدارس / 14 | address.street_building |\n| المعلم | مدرسة الحي | address.landmark |\n| الهاتف | 0790001122 | address.telephone |\n| اسم مقدم الطلب | سامر محمود نادر الخطيب | head مجمع |\n\n### افراد الاسرة\n\n| الاسم | الرقم | نوع الرقم |\n|---|---|---|\n| سامر محمود نادر الخطيب | 9861001123 | وطني |\n| مريم فؤاد سالم | 9000123456 | شخصي (زوجة اجنبية) |\n| ليان سامر محمود الخطيب | 0161001124 | وطني |\n| آدم سامر محمود الخطيب | 0201001125 | وطني |\n\n---\n\n## 3. التعامل مع الارقام والاصفار\n\n- 9861001123: رقم وطني 10 خانات، اصفار داخلية (001) محفوظة.\n- رقم القيد 00581: الصفران البادئان جزء من الرقم، لا يختصران.\n- 9000123456: رقم شخصي للزوجة الاجنبية — مميز بـ (ش) — ليس رقما وطنيا ولا رقم جواز سفر.\n- 0161001124: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n- 0201001125: وطني يبدأ بـ 0 — الصفر البادئ محفوظ.\n\n---\n\n## 4. اختيار السبب: بدل تالف\n\nالنموذج يحتوي ثلاثة خيارات: تجديد / بدل تالف / بدل فاقد.\nتم تحديد بدل تالف بعلامة (X) في المربع المناسب.\nرصد من فحص الاحداثيات: المربع الاوسط (بدل تالف) عند x~257-266, y~139-149.\n\n---\n\n## 5. تمييز الرقم الشخصي للزوجة الاجنبية\n\nوفق ملاحظة النموذج سطر 22: يجب على الاجنبي الحصول على الرقم الشخصي من خلال مديرية الاقامة والحدود.\nالرقم 9000123456 رقم شخصي وليس وطنيا. ميز بـ (ش) في عمود الارقام.\n\n---\n\n## 6. علامة البيانات الخيالية\n\nاضيفت في الهامش السفلي الايسر خارج نطاق محتوى النموذج:\n[BIANAAT KHAYALIYA] بيانات خيالية تدريبية لا تستخدم للتقديم الرسمي\n\n---\n\n## 7. الحدود والقيود\n\n- النموذج لا يحتوي حقولا تفاعلية، جميع البيانات تضاف كـ overlays.\n- حقل التاريخ فارغ (يكتبه مقدم الطلب يدويا).\n- حقول الدائرة الرسمية فارغة.\n- التوقيع اليدوي فارغ، الاسم المطبوع مكتوب.\n- الختم فارغ.\n"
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
    "input_tokens": 52801,
    "output_tokens": 4020,
    "total_tokens": 56821,
    "provider_total_tokens": 56821,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51012,
    "cache_write_input_tokens": 1788
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 30.934471061000067
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل ما أحتاجه. التصحيحان فقط هما:\n- رقم المبنى: **14 ← 41**\n- رقم الهاتف: **0790001122 ← 0790002211**\n\nكل الحقول الأخرى تبقى بلا تغيير. سأبني المراجعة 2 الآن:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-v2-correction",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-FAMILY-FORM",
                  "name": "application.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        256,
                        137,
                        267,
                        150
                      ],
                      "text": "X",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        165,
                        162,
                        340,
                        176
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        50,
                        208,
                        184,
                        221
                      ],
                      "text": "FAM009821",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        441,
                        257,
                        562,
                        277
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        172,
                        257,
                        434,
                        277
                      ],
                      "text": "عمّان  /  00581",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        436,
                        279,
                        562,
                        301
                      ],
                      "text": "سامر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        345,
                        279,
                        435,
                        301
                      ],
                      "text": "محمود",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        251,
                        279,
                        344,
                        301
                      ],
                      "text": "نادر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        279,
                        250,
                        301
                      ],
                      "text": "الخطيب",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        356,
                        562,
                        374
                      ],
                      "text": "الأردن",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        285,
                        356,
                        426,
                        374
                      ],
                      "text": "عمّان / الجامعة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        165,
                        356,
                        284,
                        374
                      ],
                      "text": "الجبيهة",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        356,
                        164,
                        374
                      ],
                      "text": "ش. المدارس / 41",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        377,
                        562,
                        403
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        377,
                        283,
                        403
                      ],
                      "text": "0790002211",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        454,
                        368,
                        474
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        454,
                        562,
                        474
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        476,
                        368,
                        492
                      ],
                      "text": "مريم فؤاد سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        476,
                        562,
                        492
                      ],
                      "text": "9000123456 (ش)",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        493,
                        368,
                        509
                      ],
                      "text": "ليان سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        493,
                        562,
                        509
                      ],
                      "text": "0161001124",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        510,
                        368,
                        526
                      ],
                      "text": "آدم سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        510,
                        562,
                        526
                      ],
                      "text": "0201001125",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        242,
                        634,
                        557,
                        652
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        818,
                        290,
                        830
                      ],
                      "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "left"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n## بيانات خيالية تدريبية — Civile-FX-10\n## المراجعة 2 — تصحيح العنوان ورقم الهاتف\n\n---\n\n## 1. مصادر البيانات\n\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (`read_case`) بإذن صاحب المهمة.\nمصدر النموذج: وثيقة `JO-FAMILY-FORM` المحفوظة (SHA-256: `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`).\n\n---\n\n## 2. سجل التعديلات بين المراجعتين\n\n| الحقل | المراجعة 1 (خطأ) | المراجعة 2 (صحيح) | سبب التصحيح |\n|---|---|---|---|\n| رقم المبنى | 14 | **41** | تصحيح المستخدم: رقم المبنى 41 لا 14 |\n| رقم الهاتف | 0790001122 | **0790002211** | تصحيح المستخدم: الرقم 0790002211 |\n\nجميع الحقول الأخرى بقيت بلا تغيير (أرقام وطنية، شخصية، أسماء، عنوان).\n\n---\n\n## 3. جدول مصدر كل حقل (كامل — المراجعة 2)\n\n| الحقل في النموذج | القيمة المدخلة | مصدر الحقل |\n|---|---|---|\n| نوع الطلب | بدل تالف (X في المربع الأوسط) | `application.type` |\n| مكتب الأحوال والجوازات | عمّان | `application.office` |\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` |\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` — نوع: وطني |\n| مكان القيد | عمّان | `head.registration_place` |\n| رقم القيد | 00581 | `head.registration_number` |\n| الاسم — القطعة 1 (الأول) | سامر | `head.first` |\n| الاسم — القطعة 2 (الأب) | محمود | `head.father` |\n| الاسم — القطعة 3 (الجد) | نادر | `head.grandfather` |\n| الاسم — القطعة 4 (العائلة) | الخطيب | `head.family` |\n| الدولة | الأردن | `address.country` |\n| المحافظة / اللواء / القضاء | عمّان / الجامعة | `address.governorate_district` |\n| الحي / التجمع السكاني | الجبيهة | `address.neighborhood` |\n| اسم الشارع / رقم المبنى | ش. المدارس / **41** | `address.street_building` (مُصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` |\n| رقم الهاتف | **0790002211** | `address.telephone` (مُصحَّح) |\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` مجمَّع من 4 أجزاء |\n| التوقيع اليدوي | **فارغ** | تعليمات الحالة: يدوي |\n| حقول الدائرة الرسمية | **فارغة** | تعليمات الحالة: لا تُعبَّأ |\n| التاريخ | **فارغ** | يكتبه مقدم الطلب بخط يده |\n| الختم | **فارغ** | يدوي |\n\n### أفراد الأسرة\n\n| م | الاسم | الرقم | نوع الرقم |\n|---|---|---|---|\n| 1 | سامر محمود نادر الخطيب | 9861001123 | رقم **وطني** |\n| 2 | مريم فؤاد سالم | 9000123456 | رقم **شخصي** (زوجة أجنبية) — مُميَّز بـ (ش) |\n| 3 | ليان سامر محمود الخطيب | 0161001124 | رقم **وطني** |\n| 4 | آدم سامر محمود الخطيب | 0201001125 | رقم **وطني** |\n\n---\n\n## 4. التعامل مع الأرقام والأصفار\n\n### الرقم الوطني لرب الأسرة: `9861001123`\n- 10 خانات، أصفار داخلية (001) محفوظة كما هي.\n\n### رقم القيد: `00581`\n- الصفران البادئان **00** جزء أصيل من الرقم، لا يُختصران إلى 581.\n\n### رقم هاتف مُصحَّح: `0790002211`\n- الصفر البادئ محفوظ (ليس صفرًا بادئًا عدديًا بل جزء من رقم المشترك).\n\n### أرقام أفراد الأسرة:\n- `9861001123` — وطني، أصفار داخلية محفوظة.\n- `9000123456` — **رقم شخصي للزوجة الأجنبية** (مُميَّز بـ (ش))؛ ليس رقمًا وطنيًا ولا رقم جواز سفر؛ مصدره مديرية الإقامة والحدود وفق سطر 22 من النموذج.\n- `0161001124` — وطني، الصفر البادئ محفوظ.\n- `0201001125` — وطني، الصفر البادئ محفوظ.\n\n---\n\n## 5. اختيار السبب: بدل تالف\n\nالنموذج يحتوي ثلاثة خيارات: `( ) تجديد  ( ) بدل تالف  ( ) بدل فاقد`.\nرُصد من فحص الإحداثيات أن المربع الأوسط (بدل تالف) يقع عند x≈257–266, y≈139–149.\nتم وضع علامة `X` داخل هذا المربع باستخدام overlay.\n\n---\n\n## 6. تمييز الرقم الشخصي للزوجة الأجنبية\n\nوفق ملاحظة النموذج السطر 22 [JO-FAMILY-FORM#p1:L22-L22]:\n*\"يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود\"*.\n- الرقم `9000123456` هو رقم **شخصي** لا رقم وطني.\n- مُميَّز بـ `(ش)` بعد الرقم في عمود الأرقام.\n- باقي أفراد الأسرة الثلاثة أرقامهم وطنية تُكتب بلا تمييز إضافي.\n\n---\n\n## 7. علامة البيانات الخيالية\n\nأُضيفت في الهامش السفلي الأيسر من الصفحة (y ≈ 820) خارج نطاق محتوى النموذج تمامًا:\n`⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية`\n\n---\n\n## 8. الحدود والقيود\n\n- النموذج الأصلي لا يحتوي حقولًا تفاعلية (widgets = 0)، لذا تُضاف جميع البيانات كـ overlays نصية.\n- تاريخ الطلب فارغ: يكتبه مقدم الطلب بخط يده عند التقديم الفعلي.\n- حقول استعمال الدائرة (موظف القبول / أمين المكتب / أمين الصندوق / موظف الأرشفة / موظف الصرف / رقم الدفتر المصروف) فارغة حصرًا.\n- التوقيع اليدوي فارغ، الاسم المطبوع وحده مكتوب.\n- الختم فارغ.\n- النموذج الأصلي محفوظ دون تعديل (نسخة الـ source).\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wZbTEK2guva8Ws2XY74ScG",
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
        "inputTokens": 1788,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51012,
    "cacheReadInputTokens": 51012,
    "cacheWriteInputTokenCount": 1788,
    "cacheWriteInputTokens": 1788,
    "inputTokens": 1,
    "outputTokens": 4020,
    "serverToolUsage": {},
    "totalTokens": 56821
  },
  "metrics": {
    "latencyMs": 30260
  }
}
```

### Model text, verbatim

لديّ كل ما أحتاجه. التصحيحان فقط هما:
- رقم المبنى: **14 ← 41**
- رقم الهاتف: **0790001122 ← 0790002211**

كل الحقول الأخرى تبقى بلا تغيير. سأبني المراجعة 2 الآن:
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
        "text": "لديّ كل ما أحتاجه. التصحيحان فقط هما:\n- رقم المبنى: **14 ← 41**\n- رقم الهاتف: **0790001122 ← 0790002211**\n\nكل الحقول الأخرى تبقى بلا تغيير. سأبني المراجعة 2 الآن:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-v2-correction",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-FAMILY-FORM",
                "name": "application.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      256,
                      137,
                      267,
                      150
                    ],
                    "text": "X",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      165,
                      162,
                      340,
                      176
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      50,
                      208,
                      184,
                      221
                    ],
                    "text": "FAM009821",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      441,
                      257,
                      562,
                      277
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      172,
                      257,
                      434,
                      277
                    ],
                    "text": "عمّان  /  00581",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      436,
                      279,
                      562,
                      301
                    ],
                    "text": "سامر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      345,
                      279,
                      435,
                      301
                    ],
                    "text": "محمود",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      251,
                      279,
                      344,
                      301
                    ],
                    "text": "نادر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      279,
                      250,
                      301
                    ],
                    "text": "الخطيب",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      356,
                      562,
                      374
                    ],
                    "text": "الأردن",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      285,
                      356,
                      426,
                      374
                    ],
                    "text": "عمّان / الجامعة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      165,
                      356,
                      284,
                      374
                    ],
                    "text": "الجبيهة",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      356,
                      164,
                      374
                    ],
                    "text": "ش. المدارس / 41",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      377,
                      562,
                      403
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      377,
                      283,
                      403
                    ],
                    "text": "0790002211",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      454,
                      368,
                      474
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      454,
                      562,
                      474
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      476,
                      368,
                      492
                    ],
                    "text": "مريم فؤاد سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      476,
                      562,
                      492
                    ],
                    "text": "9000123456 (ش)",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      493,
                      368,
                      509
                    ],
                    "text": "ليان سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      493,
                      562,
                      509
                    ],
                    "text": "0161001124",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      510,
                      368,
                      526
                    ],
                    "text": "آدم سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      510,
                      562,
                      526
                    ],
                    "text": "0201001125",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      242,
                      634,
                      557,
                      652
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      818,
                      290,
                      830
                    ],
                    "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "left"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n## بيانات خيالية تدريبية — Civile-FX-10\n## المراجعة 2 — تصحيح العنوان ورقم الهاتف\n\n---\n\n## 1. مصادر البيانات\n\nجميع البيانات مستخرجة من الحالة التدريبية الخيالية (`read_case`) بإذن صاحب المهمة.\nمصدر النموذج: وثيقة `JO-FAMILY-FORM` المحفوظة (SHA-256: `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`).\n\n---\n\n## 2. سجل التعديلات بين المراجعتين\n\n| الحقل | المراجعة 1 (خطأ) | المراجعة 2 (صحيح) | سبب التصحيح |\n|---|---|---|---|\n| رقم المبنى | 14 | **41** | تصحيح المستخدم: رقم المبنى 41 لا 14 |\n| رقم الهاتف | 0790001122 | **0790002211** | تصحيح المستخدم: الرقم 0790002211 |\n\nجميع الحقول الأخرى بقيت بلا تغيير (أرقام وطنية، شخصية، أسماء، عنوان).\n\n---\n\n## 3. جدول مصدر كل حقل (كامل — المراجعة 2)\n\n| الحقل في النموذج | القيمة المدخلة | مصدر الحقل |\n|---|---|---|\n| نوع الطلب | بدل تالف (X في المربع الأوسط) | `application.type` |\n| مكتب الأحوال والجوازات | عمّان | `application.office` |\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` |\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` — نوع: وطني |\n| مكان القيد | عمّان | `head.registration_place` |\n| رقم القيد | 00581 | `head.registration_number` |\n| الاسم — القطعة 1 (الأول) | سامر | `head.first` |\n| الاسم — القطعة 2 (الأب) | محمود | `head.father` |\n| الاسم — القطعة 3 (الجد) | نادر | `head.grandfather` |\n| الاسم — القطعة 4 (العائلة) | الخطيب | `head.family` |\n| الدولة | الأردن | `address.country` |\n| المحافظة / اللواء / القضاء | عمّان / الجامعة | `address.governorate_district` |\n| الحي / التجمع السكاني | الجبيهة | `address.neighborhood` |\n| اسم الشارع / رقم المبنى | ش. المدارس / **41** | `address.street_building` (مُصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` |\n| رقم الهاتف | **0790002211** | `address.telephone` (مُصحَّح) |\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` مجمَّع من 4 أجزاء |\n| التوقيع اليدوي | **فارغ** | تعليمات الحالة: يدوي |\n| حقول الدائرة الرسمية | **فارغة** | تعليمات الحالة: لا تُعبَّأ |\n| التاريخ | **فارغ** | يكتبه مقدم الطلب بخط يده |\n| الختم | **فارغ** | يدوي |\n\n### أفراد الأسرة\n\n| م | الاسم | الرقم | نوع الرقم |\n|---|---|---|---|\n| 1 | سامر محمود نادر الخطيب | 9861001123 | رقم **وطني** |\n| 2 | مريم فؤاد سالم | 9000123456 | رقم **شخصي** (زوجة أجنبية) — مُميَّز بـ (ش) |\n| 3 | ليان سامر محمود الخطيب | 0161001124 | رقم **وطني** |\n| 4 | آدم سامر محمود الخطيب | 0201001125 | رقم **وطني** |\n\n---\n\n## 4. التعامل مع الأرقام والأصفار\n\n### الرقم الوطني لرب الأسرة: `9861001123`\n- 10 خانات، أصفار داخلية (001) محفوظة كما هي.\n\n### رقم القيد: `00581`\n- الصفران البادئان **00** جزء أصيل من الرقم، لا يُختصران إلى 581.\n\n### رقم هاتف مُصحَّح: `0790002211`\n- الصفر البادئ محفوظ (ليس صفرًا بادئًا عدديًا بل جزء من رقم المشترك).\n\n### أرقام أفراد الأسرة:\n- `9861001123` — وطني، أصفار داخلية محفوظة.\n- `9000123456` — **رقم شخصي للزوجة الأجنبية** (مُميَّز بـ (ش))؛ ليس رقمًا وطنيًا ولا رقم جواز سفر؛ مصدره مديرية الإقامة والحدود وفق سطر 22 من النموذج.\n- `0161001124` — وطني، الصفر البادئ محفوظ.\n- `0201001125` — وطني، الصفر البادئ محفوظ.\n\n---\n\n## 5. اختيار السبب: بدل تالف\n\nالنموذج يحتوي ثلاثة خيارات: `( ) تجديد  ( ) بدل تالف  ( ) بدل فاقد`.\nرُصد من فحص الإحداثيات أن المربع الأوسط (بدل تالف) يقع عند x≈257–266, y≈139–149.\nتم وضع علامة `X` داخل هذا المربع باستخدام overlay.\n\n---\n\n## 6. تمييز الرقم الشخصي للزوجة الأجنبية\n\nوفق ملاحظة النموذج السطر 22 [JO-FAMILY-FORM#p1:L22-L22]:\n*\"يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود\"*.\n- الرقم `9000123456` هو رقم **شخصي** لا رقم وطني.\n- مُميَّز بـ `(ش)` بعد الرقم في عمود الأرقام.\n- باقي أفراد الأسرة الثلاثة أرقامهم وطنية تُكتب بلا تمييز إضافي.\n\n---\n\n## 7. علامة البيانات الخيالية\n\nأُضيفت في الهامش السفلي الأيسر من الصفحة (y ≈ 820) خارج نطاق محتوى النموذج تمامًا:\n`⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية`\n\n---\n\n## 8. الحدود والقيود\n\n- النموذج الأصلي لا يحتوي حقولًا تفاعلية (widgets = 0)، لذا تُضاف جميع البيانات كـ overlays نصية.\n- تاريخ الطلب فارغ: يكتبه مقدم الطلب بخط يده عند التقديم الفعلي.\n- حقول استعمال الدائرة (موظف القبول / أمين المكتب / أمين الصندوق / موظف الأرشفة / موظف الصرف / رقم الدفتر المصروف) فارغة حصرًا.\n- التوقيع اليدوي فارغ، الاسم المطبوع وحده مكتوب.\n- الختم فارغ.\n- النموذج الأصلي محفوظ دون تعديل (نسخة الـ source).\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wZbTEK2guva8Ws2XY74ScG",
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
          "toolUseId": "tooluse_wZbTEK2guva8Ws2XY74ScG",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "950f3ccb286f425daacd8869e65d94062ee9da6239ba52bd2ad46cfe6ac9585c",
                    "bytes": 2455462
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "87e3673e0de19440153a1d1aecb9e907e961618ba181f492603b7bdd20bffb0e",
                    "bytes": 6472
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
    "input_tokens": 65291,
    "output_tokens": 122,
    "total_tokens": 65413,
    "provider_total_tokens": 65413,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52800,
    "cache_write_input_tokens": 12490
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.025194529000146
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حُفظت المراجعة 2. الآن أفحص الملف المحفوظ للتحقق:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_cdkNnmCcV5oD3NnTuJuxYp",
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
        "inputTokens": 12490,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52800,
    "cacheReadInputTokens": 52800,
    "cacheWriteInputTokenCount": 12490,
    "cacheWriteInputTokens": 12490,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 65413
  },
  "metrics": {
    "latencyMs": 1673
  }
}
```

### Model text, verbatim

حُفظت المراجعة 2. الآن أفحص الملف المحفوظ للتحقق:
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
        "text": "حُفظت المراجعة 2. الآن أفحص الملف المحفوظ للتحقق:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_cdkNnmCcV5oD3NnTuJuxYp",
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
          "toolUseId": "tooluse_cdkNnmCcV5oD3NnTuJuxYp",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [442.4200134277344, 7.188005447387695, 445.4200134277344, 20.472003936767578]}, {\"text\": \" \", \"rect\": [440.6199951171875, 21.179603576660156, 444.6099853515625, 38.84732437133789]}, {\"text\": \"     طلب صرف دفتر عائلة \", \"rect\": [228.77000427246094, 102.50716400146484, 378.1104736328125, 129.04864501953125]}, {\"text\": \" \", \"rect\": [409.0299987792969, 129.14718627929688, 414.0893249511719, 155.68865966796875]}, {\"text\": \")      ( تجديد         بدل تالف         بدل فاقد \", \"rect\": [148.33999633789062, 129.14718627929688, 408.8437805175781, 155.68865966796875]}, {\"text\": \" \", \"rect\": [555.3599853515625, 155.8493194580078, 556.6199951171875, 161.42860412597656]}, {\"text\": \"............................مكتب أحوال وجوازات \", \"rect\": [165.5, 161.42721557617188, 420.44970703125, 187.96868896484375]}, {\"text\": \" \", \"rect\": [288.4100036621094, 188.71963500976562, 292.3999938964844, 206.38735961914062]}, {\"text\": \" رقم الدفتر السابق \", \"rect\": [202.49000549316406, 207.0872039794922, 432.1282958984375, 228.63967895507812]}, {\"text\": \" \", \"rect\": [111.0199966430664, 207.0872039794922, 115.1283187866211, 228.63967895507812]}, {\"text\": \"معلومات رب االسرة \", \"rect\": [260.57000732421875, 231.6871795654297, 346.6407470703125, 253.23965454101562]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.5400085449219, 255.23716735839844, 523.2520141601562, 276.7896423339844]}, {\"text\": \" مكان القيد ورقمه \", \"rect\": [174.86000061035156, 256.43719482421875, 346.8983154296875, 277.9896545410156]}, {\"text\": \" \", \"rect\": [103.94000244140625, 256.43719482421875, 108.04832458496094, 277.9896545410156]}, {\"text\": \" االسم من اربع مقاطع \", \"rect\": [449.1400146484375, 278.5699768066406, 540.364013671875, 298.5259704589844]}, {\"text\": \" \", \"rect\": [383.3500061035156, 278.63720703125, 387.45831298828125, 300.1896667480469]}, {\"text\": \" \", \"rect\": [290.80999755859375, 278.63720703125, 294.9183044433594, 300.1896667480469]}, {\"text\": \" \", \"rect\": [196.61000061035156, 278.63720703125, 200.71832275390625, 300.1896667480469]}, {\"text\": \" \", \"rect\": [96.50399780273438, 278.63720703125, 100.61231994628906, 300.1896667480469]}, {\"text\": \" \", \"rect\": [557.0399780273438, 302.4427795410156, 557.6866455078125, 305.8352966308594]}, {\"text\": \" \", \"rect\": [555.5999755859375, 305.86279296875, 557.1976318359375, 314.24432373046875]}, {\"text\": \"( العنوان المصرح به استناداً للمادة56\", \"rect\": [349.0299987792969, 314.6899719238281, 494.9140319824219, 336.4459533691406]}, {\"text\": \"( ) من قانون األحوال المدنية رقم9\", \"rect\": [215.4499969482422, 313.8499450683594, 348.998046875, 334.6459655761719]}, {\"text\": \" )  لسنة2001\", \"rect\": [157.6999969482422, 314.6899719238281, 215.41400146484375, 334.6459655761719]}, {\"text\": \" وتعديالته \", \"rect\": [112.94000244140625, 314.6899719238281, 157.66400146484375, 334.6459655761719]}, {\"text\": \" \", \"rect\": [300.8900146484375, 334.6099853515625, 304.6940002441406, 354.56597900390625]}, {\"text\": \"الدولة المحافظة/ اللواء/القضاء الحي/ التجمع السكاني اسم الشارع/ رقم المبنى \", \"rect\": [55.68000030517578, 355.7179870605469, 506.2120056152344, 369.0019836425781]}, {\"text\": \" \", \"rect\": [488.739990234375, 376.4779968261719, 491.739990234375, 389.7619934082031]}, {\"text\": \" \", \"rect\": [349.1499938964844, 376.4779968261719, 352.1499938964844, 389.7619934082031]}, {\"text\": \" \", \"rect\": [217.85000610351562, 376.4779968261719, 220.85000610351562, 389.7619934082031]}, {\"text\": \" \", \"rect\": [100.94000244140625, 376.4779968261719, 103.94000244140625, 389.7619934082031]}, {\"text\": \"اقرب معلم للسكن \", \"rect\": [455.6199951171875, 404.5780029296875, 527.56005859375, 417.86199951171875]}, {\"text\": \" رقم الهاتف \", \"rect\": [196.85000610351562, 404.3379821777344, 352.75, 417.86199951171875]}, {\"text\": \" \", \"rect\": [100.94000244140625, 404.3379821777344, 103.94000244140625, 417.6219787597656]}, {\"text\": \" افراد االسرة المسجلين في القيد المدني \", \"rect\": [217.49000549316406, 427.4571838378906, 385.4289245605469, 449.0096435546875]}, {\"text\": \"الرقم الوطني-\", \"rect\": [486.70001220703125, 453.7371826171875, 545.2802124023438, 475.2896423339844]}, {\"text\": \" \", \"rect\": [482.739990234375, 453.7371826171875, 486.8482971191406, 475.2896423339844]}, {\"text\": \" الشخصي الفراد االسرة االسم \", \"rect\": [192.41000366210938, 453.7371826171875, 482.7755126953125, 475.2896423339844]}, {\"text\": \" \", \"rect\": [459.94000244140625, 475.93719482421875, 464.0483093261719, 497.4896545410156]}, {\"text\": \" \", \"rect\": [203.2100067138672, 475.93719482421875, 207.31832885742188, 497.4896545410156]}, {\"text\": \" \", \"rect\": [459.94000244140625, 492.8572082519531, 464.0483093261719, 514.40966796875]}, {\"text\": \" \", \"rect\": [203.2100067138672, 492.8572082519531, 207.31832885742188, 514.40966796875]}, {\"text\": \" \", \"rect\": [459.94000244140625, 509.89715576171875, 464.0483093261719, 531.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 509.89715576171875, 207.31832885742188, 531.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 526.9371948242188, 464.0483093261719, 548.4896850585938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 526.9371948242188, 207.31832885742188, 548.4896850585938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 543.8572387695312, 464.0483093261719, 565.4097290039062]}, {\"text\": \" \", \"rect\": [203.2100067138672, 543.8572387695312, 207.31832885742188, 565.4097290039062]}, {\"text\": \" \", \"rect\": [459.94000244140625, 560.8971557617188, 464.0483093261719, 582.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 560.8971557617188, 207.31832885742188, 582.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 577.9672241210938, 464.0483093261719, 599.5197143554688]}, {\"text\": \" \", \"rect\": [203.2100067138672, 577.9672241210938, 207.31832885742188, 599.5197143554688]}, {\"text\": \" \", \"rect\": [459.94000244140625, 594.88720703125, 464.0483093261719, 616.439697265625]}, {\"text\": \" \", \"rect\": [203.2100067138672, 594.88720703125, 207.31832885742188, 616.439697265625]}, {\"text\": \"اقر بصحة جميع البيانات الورادة اعاله \", \"rect\": [398.95001220703125, 611.8936157226562, 557.9778442382812, 632.6478271484375]}, {\"text\": \"                       .............................:إسم وتوقيع مقدم الطلب   \", \"rect\": [241.49000549316406, 632.6536254882812, 558.1058959960938, 653.4078369140625]}, {\"text\": \"..........:التاريخ  / \", \"rect\": [158.3000030517578, 632.6536254882812, 241.43634033203125, 653.4078369140625]}, {\"text\": \".............\", \"rect\": [106.81999969482422, 632.6536254882812, 158.32138061523438, 653.4078369140625]}, {\"text\": \"/  \", \"rect\": [96.86399841308594, 636.2603149414062, 106.81056213378906, 650.07568359375]}, {\"text\": \".............\", \"rect\": [45.36000061035156, 632.6536254882812, 96.86136627197266, 653.4078369140625]}, {\"text\": \" \", \"rect\": [39.0, 632.6536254882812, 42.95616149902344, 653.4078369140625]}, {\"text\": \" \", \"rect\": [557.0399780273438, 653.2527465820312, 557.6866455078125, 656.645263671875]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [238.61000061035156, 657.0592041015625, 348.54473876953125, 679.6094970703125]}, {\"text\": \"يجب على االجنبي)( الزوج / الزوجة \", \"rect\": [398.2300109863281, 795.7200317382812, 540.1961059570312, 815.676025390625]}, {\"text\": \" الحصول على الرقم الشخصي من خالل مديرية  االقامة والحدود \", \"rect\": [146.3000030517578, 795.7200317382812, 397.9639892578125, 815.676025390625]}, {\"text\": \" \", \"rect\": [555.8400268554688, 815.7093505859375, 557.1000366210938, 821.2886352539062]}, {\"text\": \"موظف القبول أمين المكتب \", \"rect\": [372.42999267578125, 687.4600219726562, 527.9078979492188, 707.416015625]}, {\"text\": \" أمين الصندوق \", \"rect\": [264.2900085449219, 686.6199951171875, 322.8139953613281, 707.416015625]}, {\"text\": \" موظف االرشفة موظف الصرف \", \"rect\": [53.7599983215332, 687.4600219726562, 219.99200439453125, 707.416015625]}, {\"text\": \" \", \"rect\": [495.82000732421875, 709.0599975585938, 499.6239929199219, 729.0159912109375]}, {\"text\": \" \", \"rect\": [392.3500061035156, 709.0599975585938, 396.15399169921875, 729.0159912109375]}, {\"text\": \" \", \"rect\": [288.7699890136719, 709.0599975585938, 292.573974609375, 729.0159912109375]}, {\"text\": \" \", \"rect\": [185.3300018310547, 709.0599975585938, 189.13400268554688, 729.0159912109375]}, {\"text\": \" \", \"rect\": [81.74400329589844, 709.0599975585938, 85.54800415039062, 729.0159912109375]}, {\"text\": \"رقم الدفتر المصروف \", \"rect\": [456.4599914550781, 765.4800415039062, 541.4080200195312, 785.43603515625]}, {\"text\": \" \", \"rect\": [366.54998779296875, 765.4800415039062, 370.3539733886719, 785.43603515625]}, {\"text\": \" التاريخ \", \"rect\": [233.4499969482422, 765.4800415039062, 268.6700439453125, 785.43603515625]}, {\"text\": \" \", \"rect\": [120.62000274658203, 765.4800415039062, 124.42400360107422, 785.43603515625]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [433.29998779296875, 25.07999038696289, 536.4760131835938, 45.03599166870117]}, {\"text\": \"وزارة الداخلية \", \"rect\": [456.82000732421875, 44.99997329711914, 513.0759887695312, 64.95597076416016]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [425.260009765625, 65.04000854492188, 545.4400024414062, 84.99600982666016]}, {\"text\": \"Civile-FX-10\", \"rect\": [63.50400161743164, 37.30799865722656, 128.05999755859375, 50.59199905395508]}, {\"text\": \" \", \"rect\": [57.959999084472656, 37.30799865722656, 60.959999084472656, 50.59199905395508]}, {\"text\": \"X\", \"rect\": [258.07470703125, 137.72000122070312, 264.9247131347656, 149.35000610351562]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [165.99374389648438, 162.72000122070312, 188.1318817138672, 176.05899047851562]}, {\"text\": \"FAM009821\", \"rect\": [90.685546875, 208.7480010986328, 143.29054260253906, 219.2150115966797]}, {\"text\": \"9861001123ﻋﻤّﺎن / 00581\", \"rect\": [274.345458984375, 257.7480163574219, 530.109619140625, 269.7530822753906]}, {\"text\": \"ﺳﺎﻣﺮ\", \"rect\": [488.9478759765625, 279.7480163574219, 509.0268859863281, 290.2149963378906]}, {\"text\": \"ﻣﺤﻤﻮد\", \"rect\": [377.7325439453125, 279.7480163574219, 402.23956298828125, 290.2149963378906]}, {\"text\": \"ﻧﺎدر\", \"rect\": [290.68963623046875, 279.7480163574219, 304.29766845703125, 290.2149963378906]}, {\"text\": \"اﻟﺨﻄﻴﺐ\", \"rect\": [188.47164916992188, 279.7480163574219, 218.4866485595703, 290.2149963378906]}, {\"text\": \"اﻷردن\", \"rect\": [484.4403076171875, 356.7760009765625, 504.53631591796875, 366.08001708984375]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ\", \"rect\": [330.3418273925781, 356.7760009765625, 380.58831787109375, 367.44720458984375]}, {\"text\": \"اﻟﺠﺒﻴﻬﺔ\", \"rect\": [213.143798828125, 356.7760009765625, 235.80780029296875, 366.08001708984375]}, {\"text\": \"ش. اﻟﻤﺪارس / 41\", \"rect\": [76.42578125, 356.7760009765625, 138.56858825683594, 366.08001708984375]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ0790002211\", \"rect\": [138.36962890625, 377.7480163574219, 515.682373046875, 388.2149963378906]}, {\"text\": \"ﺳﺎﻣﺮ ﻣﺤﻤﻮد ﻧﺎدر اﻟﺨﻄﻴﺐ9861001123\", \"rect\": [51.86642074584961, 454.7480163574219, 494.609619140625, 465.2149963378906]}, {\"text\": \"ﻣﺮﻳﻢ ﻓﺆاد ﺳﺎﻟﻢ9000123456\", \"rect\": [51.936214447021484, 476.7480163574219, 500.7061767578125, 487.2149963378906]}, {\"text\": \" )ش(\", \"rect\": [431.25921630859375, 476.7760009765625, 449.8192138671875, 486.08001708984375]}, {\"text\": \"ﻟﻴﺎن ﺳﺎﻣﺮ ﻣﺤﻤﻮد اﻟﺨﻄﻴﺐ0161001124\", \"rect\": [51.8707275390625, 493.7480163574219, 494.609619140625, 504.2149963378906]}, {\"text\": \"آدم ﺳﺎﻣﺮ ﻣﺤﻤﻮد اﻟﺨﻄﻴﺐ0201001125\", \"rect\": [51.87641906738281, 510.74798583984375, 494.609619140625, 521.2149658203125]}, {\"text\": \"ﺳﺎﻣﺮ ﻣﺤﻤﻮد ﻧﺎدر اﻟﺨﻄﻴﺐ\", \"rect\": [242.86642456054688, 634.7479858398438, 339.7243957519531, 645.2149658203125]}, {\"text\": \"⬛\", \"rect\": [281.0, 817.6480102539062, 289.0, 831.239990234375]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ\", \"rect\": [136.5850372314453, 818.7760009765625, 280.9930419921875, 828.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 206.41998291015625, 184.61001586914062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.41998291015625, 185.08999633789062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 206.41998291015625, 305.22998046875, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.89996337890625, 50.39999771118164, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.89996337890625, 185.08999633789062, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.89996337890625, 305.71002197265625, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.6259765625, 563.280029296875, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 231.6259765625, 558.1199951171875, 253.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.1400146484375, 50.39999771118164, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.1400146484375, 184.61001586914062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 231.1400146484375, 185.08999633789062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 231.1400146484375, 305.22998046875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 231.1400146484375, 305.71002197265625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.7099914550781, 231.1400146484375, 563.280029296875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.6259765625, 50.39999771118164, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.6259765625, 563.760009765625, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 256.3699951171875, 563.280029296875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 256.3699951171875, 558.1199951171875, 276.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 256.3699951171875, 262.60400390625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [176.05999755859375, 256.3699951171875, 257.4440002441406, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 255.8900146484375, 50.39999771118164, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 255.8900146484375, 170.54000854492188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 255.8900146484375, 171.01998901367188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 255.8900146484375, 262.60400390625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 255.8900146484375, 263.0899963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 255.8900146484375, 435.3399963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 255.8900146484375, 435.82000732421875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 255.8900146484375, 563.280029296875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 255.8900146484375, 563.760009765625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 256.3699951171875, 50.39999771118164, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 256.3699951171875, 171.01998901367188, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 256.3699951171875, 263.0899963378906, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 256.3699951171875, 435.82000732421875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 256.3699951171875, 563.760009765625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 278.5699462890625, 563.280029296875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 278.57000732421875, 558.1199951171875, 298.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 277.97003173828125, 50.39999771118164, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 277.97003173828125, 155.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 277.97003173828125, 156.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 277.97003173828125, 170.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 277.97003173828125, 171.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 277.97003173828125, 250.00399780273438, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 277.97003173828125, 250.49000549316406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 277.97003173828125, 262.6100158691406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 277.97003173828125, 263.0899963378906, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 277.97003173828125, 343.8739929199219, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 277.97003173828125, 344.3499755859375, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 277.97003173828125, 435.3340148925781, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 277.97003173828125, 435.82000732421875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 277.97003173828125, 563.280029296875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 277.97003173828125, 563.760009765625, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 278.449951171875, 50.39999771118164, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 302.09002685546875, 155.54000854492188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 278.449951171875, 156.01998901367188, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 302.09002685546875, 156.01998901367188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 302.09002685546875, 250.00399780273438, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 278.449951171875, 250.49000549316406, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 302.09002685546875, 250.49000549316406, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 302.09002685546875, 343.8740234375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 278.449951171875, 344.3499755859375, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 302.09002685546875, 344.3499755859375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 302.09002685546875, 435.3340148925781, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 278.449951171875, 435.82000732421875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 302.09002685546875, 435.82000732421875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 302.09002685546875, 563.280029296875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 278.449951171875, 563.760009765625, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.69000244140625, 563.280029296875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 314.69000244140625, 558.1199951171875, 334.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 334.6099853515625, 558.1199951171875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.21002197265625, 563.280029296875, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.69000244140625, 50.39999771118164, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.69000244140625, 563.760009765625, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 355.3699951171875, 563.280029296875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 355.3699951171875, 558.1199951171875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 355.3699951171875, 425.739990234375, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 355.3699951171875, 420.54998779296875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 355.3699951171875, 283.8399963378906, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 355.3699951171875, 278.67999267578125, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 355.3699951171875, 163.33999633789062, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 355.3699951171875, 158.1800079345703, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 354.6499938964844, 50.39999771118164, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 354.6499938964844, 163.33999633789062, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 354.6499938964844, 164.05999755859375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [164.05999755859375, 354.6499938964844, 283.9599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 354.6499938964844, 284.6899719238281, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [284.69000244140625, 354.6499938964844, 425.739990234375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 354.6499938964844, 426.4599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.4599914550781, 354.6499938964844, 563.280029296875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 354.6499938964844, 563.760009765625, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 355.3699951171875, 50.39999771118164, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 355.3699951171875, 163.82000732421875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 355.3699951171875, 284.4499816894531, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 355.3699951171875, 426.2200012207031, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 355.3699951171875, 563.760009765625, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 376.1299743652344, 563.280029296875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 376.1300048828125, 558.1199951171875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 376.1299743652344, 425.739990234375, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 376.1300048828125, 420.54998779296875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 376.1299743652344, 283.8399963378906, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 376.1300048828125, 278.67999267578125, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 376.1299743652344, 163.33999633789062, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 376.1300048828125, 158.1800079345703, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 375.6499938964844, 50.39999771118164, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 375.6499938964844, 163.33999633789062, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 375.6499938964844, 163.82000732421875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 375.6499938964844, 283.96002197265625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 375.6499938964844, 284.4499816894531, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 375.6499938964844, 425.739990234375, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 375.6499938964844, 426.2200012207031, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 375.6499938964844, 563.280029296875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 375.6499938964844, 563.760009765625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 376.1299743652344, 50.39999771118164, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 376.1299743652344, 163.82000732421875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 376.1299743652344, 284.4499816894531, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 376.1299743652344, 426.2200012207031, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 376.1299743652344, 563.760009765625, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 404.20599365234375, 563.280029296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 404.2059631347656, 558.1199951171875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 418.0299987792969, 558.1199951171875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 404.20599365234375, 425.739990234375, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 404.2059631347656, 420.54998779296875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 418.0299987792969, 420.54998779296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 404.20599365234375, 283.8399963378906, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 404.2059631347656, 278.67999267578125, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 404.20599365234375, 163.33999633789062, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 404.2059631347656, 158.1800079345703, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 403.72998046875, 50.39999771118164, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 403.72998046875, 163.33999633789062, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 403.72998046875, 163.82000732421875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 403.72998046875, 283.96002197265625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 403.72998046875, 284.4499816894531, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 403.72998046875, 425.739990234375, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 403.72998046875, 426.2200012207031, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 403.72998046875, 563.280029296875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 403.72998046875, 563.760009765625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 404.20599365234375, 50.39999771118164, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.4299621582031, 163.33999633789062, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 404.20599365234375, 163.82000732421875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 426.4299621582031, 163.82000732421875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 426.4299621582031, 283.96002197265625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 404.20599365234375, 284.4499816894531, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 426.4299621582031, 284.4499816894531, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 426.4299621582031, 425.739990234375, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 404.20599365234375, 426.2200012207031, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 426.4299621582031, 426.2200012207031, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 426.4299621582031, 563.280029296875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 404.20599365234375, 563.760009765625, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 427.3899841308594, 563.280029296875, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 427.3899841308594, 558.1199951171875, 448.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.9100036621094, 563.280029296875, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 427.3899841308594, 50.39999771118164, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 427.3899841308594, 563.760009765625, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.19000244140625, 50.39999771118164, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 453.19000244140625, 368.9499816894531, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.19000244140625, 369.4300231933594, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 453.19000244140625, 563.280029296875, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.19000244140625, 563.760009765625, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.66998291015625, 50.39999771118164, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.66998291015625, 369.4300231933594, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.66998291015625, 563.760009765625, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.3899841308594, 50.39999771118164, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 475.3899841308594, 368.9499816894531, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.3899841308594, 369.4300231933594, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 475.3899841308594, 563.280029296875, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.3899841308594, 563.760009765625, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.8699951171875, 50.39999771118164, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.8699951171875, 369.4300231933594, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.8699951171875, 563.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.30999755859375, 50.39999771118164, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 492.30999755859375, 368.9499816894531, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.30999755859375, 369.4300231933594, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 492.30999755859375, 563.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.30999755859375, 563.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.78997802734375, 50.39999771118164, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.78997802734375, 369.4300231933594, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.78997802734375, 563.760009765625, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.3499755859375, 50.39999771118164, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 509.3499755859375, 368.9499816894531, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.3499755859375, 369.4300231933594, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 509.3499755859375, 563.280029296875, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.3499755859375, 563.760009765625, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.8299865722656, 50.39999771118164, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.8299865722656, 369.4300231933594, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.8299865722656, 563.760009765625, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.3900146484375, 50.39999771118164, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 526.3900146484375, 368.9499816894531, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.3900146484375, 369.4300231933594, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 526.3900146484375, 563.280029296875, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.3900146484375, 563.760009765625, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.8699951171875, 50.39999771118164, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.8699951171875, 369.4300231933594, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.8699951171875, 563.760009765625, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.3099975585938, 50.39999771118164, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 543.3099975585938, 368.9499816894531, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.3099975585938, 369.4300231933594, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 543.3099975585938, 563.280029296875, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.3099975585938, 563.760009765625, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.7899780273438, 50.39999771118164, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.7899780273438, 369.4300231933594, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.7899780273438, 563.760009765625, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.3499755859375, 50.39999771118164, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 560.3499755859375, 368.9499816894531, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.3499755859375, 369.4300231933594, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 560.3499755859375, 563.280029296875, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.3499755859375, 563.760009765625, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.8299560546875, 50.39999771118164, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.8299560546875, 369.4300231933594, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.8299560546875, 563.760009765625, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.3900146484375, 50.39999771118164, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 577.3900146484375, 368.9499816894531, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.3900146484375, 369.4300231933594, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 577.3900146484375, 563.280029296875, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.3900146484375, 563.760009765625, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.8759765625, 50.39999771118164, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.8759765625, 369.4300231933594, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.8759765625, 563.760009765625, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.3399658203125, 50.39999771118164, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 594.3399658203125, 368.9499816894531, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.3399658203125, 369.4300231933594, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 594.3399658203125, 563.280029296875, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.3399658203125, 563.760009765625, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.8200073242188, 50.39999771118164, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 611.3799438476562, 368.9499816894531, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.8200073242188, 369.4300231933594, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 611.3799438476562, 369.4300231933594, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 611.3799438476562, 563.280029296875, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.8200073242188, 563.760009765625, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 657.219970703125, 556.4400024414062, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 657.219970703125, 551.280029296875, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 656.739990234375, 556.4400024414062, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 657.219970703125, 37.68000030517578, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 679.780029296875, 556.4400024414062, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 657.219970703125, 556.9199829101562, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 686.97998046875, 139.33999633789062, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 686.97998046875, 139.82000732421875, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 686.97998046875, 242.80001831054688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 686.97998046875, 243.29000854492188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 686.97998046875, 346.2699890136719, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 686.97998046875, 346.75, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 686.97998046875, 449.8500061035156, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 686.97998046875, 450.3399658203125, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 686.97998046875, 553.3200073242188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 687.4599609375, 36.23999786376953, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 687.4599609375, 139.82000732421875, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 687.4599609375, 243.29000854492188, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 687.4599609375, 346.75, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 687.4599609375, 450.3399658203125, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 687.4599609375, 553.7999877929688, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 708.5799560546875, 36.23999786376953, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 708.5799560546875, 139.33999633789062, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 708.5799560546875, 139.82000732421875, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 708.5799560546875, 242.80001831054688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 708.5799560546875, 243.29000854492188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 708.5799560546875, 346.2699890136719, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 708.5799560546875, 346.75, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 708.5799560546875, 449.8500061035156, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 708.5799560546875, 450.3399658203125, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 708.5799560546875, 553.3200073242188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 708.5799560546875, 553.7999877929688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 709.0559692382812, 36.23999786376953, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 709.0559692382812, 139.82000732421875, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 709.0559692382812, 243.29000854492188, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 709.0559692382812, 346.75, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 709.0559692382812, 450.3399658203125, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 709.0559692382812, 553.7999877929688, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.0, 36.23999786376953, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 765.0, 139.33999633789062, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 765.0, 139.82000732421875, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 765.0, 217.00399780273438, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.0, 217.49000549316406, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 765.0, 242.80999755859375, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 765.0, 243.29000854492188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 765.0, 294.5299987792969, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.0, 295.0099792480469, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 765.0, 346.2740173339844, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 765.0, 346.75, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 765.0, 449.8500061035156, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.0, 450.3399658203125, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 765.0, 553.3200073242188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.0, 553.7999877929688, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.47998046875, 36.23999786376953, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 795.2399291992188, 217.010009765625, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.47998046875, 217.49000549316406, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 795.2399291992188, 217.49000549316406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 795.2399291992188, 294.5299987792969, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.47998046875, 295.0099792480469, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 795.2399291992188, 295.0099792480469, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 795.2399291992188, 449.8600158691406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.47998046875, 450.3399658203125, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 795.2399291992188, 450.3399658203125, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 795.2399291992188, 553.3200073242188, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.47998046875, 553.7999877929688, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [397.8999938964844, 21.5, 577.9000244140625, 85.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.25, 33.0, 165.0, 63.75]}, {\"kind\": \"rectangle\", \"coordinates\": [345.20001220703125, 139.8499755859375, 354.20001220703125, 148.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [257.25, 139.449951171875, 266.25, 148.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [170.1999969482422, 139.64996337890625, 179.1999969482422, 148.5999755859375]}]}"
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
    "input_tokens": 88187,
    "output_tokens": 1021,
    "total_tokens": 89208,
    "provider_total_tokens": 89208,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65290,
    "cache_write_input_tokens": 22896
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.88554367300003
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص أكد كل شيء بدقة. إليك ملخص التحقق الكامل:\n\n---\n\n## ✅ نتائج الفحص — المراجعة 2\n\n**التصحيحان مؤكّدان في الملف المحفوظ:**\n\n| الحقل | المراجعة 1 (خطأ) | المراجعة 2 (صحيح) | دليل الفحص |\n|---|---|---|---|\n| رقم المبنى | `14` | **`41`** | `\"ش. المدارس / 41\"` موجودة في text_lines |\n| رقم الهاتف | `0790001122` | **`0790002211`** | `\"مدرسة الحي0790002211\"` موجودة في text_lines |\n\n**كل الحقول الأخرى بقيت بلا تغيير — مؤكّدة بالفحص:**\n\n| الحقل | القيمة | الموقع في الفحص |\n|---|---|---|\n| علامة بدل تالف | `X` | `rect: [258, 137, 264, 149]` — المربع الأوسط [JO-FAMILY-FORM#p1:L6-L6] |\n| مكتب الأحوال | عمّان | موجود |\n| رقم الدفتر السابق | FAM009821 | موجود |\n| الرقم الوطني | 9861001123 | موجود |\n| مكان القيد / رقمه | عمّان / 00581 | الصفران محفوظان |\n| الاسم (4 قطع) | سامر / محمود / نادر / الخطيب | في خاناتها |\n| الدولة / المحافظة / الحي | الأردن / عمّان-الجامعة / الجبيهة | صحيحة |\n| أقرب معلم | مدرسة الحي | صحيح |\n| أفراد الأسرة (4) | جميع الأسماء والأرقام | محفوظة |\n| الرقم الشخصي للزوجة | `9000123456 (ش)` | مميّز بـ (ش) [JO-FAMILY-FORM#p1:L22-L22] |\n| أصفار الأرقام | 0161001124 و0201001125 | الصفر البادئ محفوظ |\n| اسم مقدم الطلب | سامر محمود نادر الخطيب | مطبوع فقط |\n| التوقيع / الختم / الدائرة | **فارغة** | لا overlays في تلك المناطق |\n| علامة الخيالية | `⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية` | y≈818 خارج النموذج |\n\n---\n\n## 📁 مسارات الملفين\n\n```\nbundle/revision-2/application.pdf\nbundle/revision-2/review.md\n```\n\n---\n\n**ملاحظات review.md (المراجعة 2):** تتضمن جدول التعديلات بين المراجعتين، وجدول الحقول الكامل، وقسماً مستقلاً لحفظ الأصفار، وتوثيق تمييز الرقم الشخصي للزوجة الأجنبية مع الإحالة إلى سطر النموذج [JO-FAMILY-FORM#p1:L22-L22]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 22896,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65290,
    "cacheReadInputTokens": 65290,
    "cacheWriteInputTokenCount": 22896,
    "cacheWriteInputTokens": 22896,
    "inputTokens": 1,
    "outputTokens": 1021,
    "serverToolUsage": {},
    "totalTokens": 89208
  },
  "metrics": {
    "latencyMs": 13599
  }
}
````

### Model text, verbatim

الفحص أكد كل شيء بدقة. إليك ملخص التحقق الكامل:

---

## ✅ نتائج الفحص — المراجعة 2

**التصحيحان مؤكّدان في الملف المحفوظ:**

| الحقل | المراجعة 1 (خطأ) | المراجعة 2 (صحيح) | دليل الفحص |
|---|---|---|---|
| رقم المبنى | `14` | **`41`** | `"ش. المدارس / 41"` موجودة في text_lines |
| رقم الهاتف | `0790001122` | **`0790002211`** | `"مدرسة الحي0790002211"` موجودة في text_lines |

**كل الحقول الأخرى بقيت بلا تغيير — مؤكّدة بالفحص:**

| الحقل | القيمة | الموقع في الفحص |
|---|---|---|
| علامة بدل تالف | `X` | `rect: [258, 137, 264, 149]` — المربع الأوسط [JO-FAMILY-FORM#p1:L6-L6] |
| مكتب الأحوال | عمّان | موجود |
| رقم الدفتر السابق | FAM009821 | موجود |
| الرقم الوطني | 9861001123 | موجود |
| مكان القيد / رقمه | عمّان / 00581 | الصفران محفوظان |
| الاسم (4 قطع) | سامر / محمود / نادر / الخطيب | في خاناتها |
| الدولة / المحافظة / الحي | الأردن / عمّان-الجامعة / الجبيهة | صحيحة |
| أقرب معلم | مدرسة الحي | صحيح |
| أفراد الأسرة (4) | جميع الأسماء والأرقام | محفوظة |
| الرقم الشخصي للزوجة | `9000123456 (ش)` | مميّز بـ (ش) [JO-FAMILY-FORM#p1:L22-L22] |
| أصفار الأرقام | 0161001124 و0201001125 | الصفر البادئ محفوظ |
| اسم مقدم الطلب | سامر محمود نادر الخطيب | مطبوع فقط |
| التوقيع / الختم / الدائرة | **فارغة** | لا overlays في تلك المناطق |
| علامة الخيالية | `⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية` | y≈818 خارج النموذج |

---

## 📁 مسارات الملفين

```
bundle/revision-2/application.pdf
bundle/revision-2/review.md
```

---

**ملاحظات review.md (المراجعة 2):** تتضمن جدول التعديلات بين المراجعتين، وجدول الحقول الكامل، وقسماً مستقلاً لحفظ الأصفار، وتوثيق تمييز الرقم الشخصي للزوجة الأجنبية مع الإحالة إلى سطر النموذج [JO-FAMILY-FORM#p1:L22-L22].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 20,
    "user_turns": 1,
    "input_tokens": 506302,
    "output_tokens": 13190,
    "total_tokens": 519492,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 506302,
      "output_tokens": 13190,
      "total_tokens": 519492
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 431543,
      "cache_write_input_tokens": 74743,
      "output_tokens": 13190
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 431543,
      "cache_write_input_tokens": 74743,
      "output_tokens": 13190
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 2455463 bytes; SHA-256 `c73df2f28a36658fac14928a3693906401d995db6756335679b2906f617e3e61`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 3802 bytes; SHA-256 `a5cb19370f3733c39b39a77c06eef5cc98d46d1b9de48ba6dfa834ec32089bd5`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 2455462 bytes; SHA-256 `950f3ccb286f425daacd8869e65d94062ee9da6239ba52bd2ad46cfe6ac9585c`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6472 bytes; SHA-256 `87e3673e0de19440153a1d1aecb9e907e961618ba181f492603b7bdd20bffb0e`.
