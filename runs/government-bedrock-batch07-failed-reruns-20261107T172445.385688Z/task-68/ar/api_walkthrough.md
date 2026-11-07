# Exact Bedrock Converse walkthrough — GOV-TA-QA-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-009-ar",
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
    "conditions_sha256": "ec7161aaa28ca83a1654b73f632de1151fd80924e542ea6f32851b872229bdc2",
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
        "text": "أعد حزمة إرشاد للتسجيل لأول مرة في منصة كوادر القطرية وصولاً إلى الترشح لوظيفة، مع بيان ما يختلف إذا كان الحساب معطلاً أو أريد سحب ترشح. لا توجد بيانات باحث عن عمل. احفظ review.md، وresult.json بمفاتيح scope (registration أو reactivation),registration_min_age,registration_max_age,maximum_nominations (أعداد)، application_documents_listed,cancellation_reason_required (منطقيات)، unknown_inputs كائن بمفاتيح individual_eligibility,account_status,current_nominations,disabling_reason وقيم null بلا بيانات. احفظ workflow.json بمفتاح nodes، قائمة عقد لكل منها id فريد وactor وaction بنصوص وrequires قائمة معرفات الاعتماد وstatus=planned. حافظ على الفروع المشروطة، ولا تجعل كل المستندات واجبة على الجميع. أتم أول حزمة كاملة للنطاق المطلوب؛ إذا ورد تعديل لاحق فاحفظ مراجعة كاملة تحافظ على المجهولات والقواعد التي لم تتغير. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13340,
    "output_tokens": 57,
    "total_tokens": 13397,
    "provider_total_tokens": 13397,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 615
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4792292729998735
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
            "toolUseId": "tooluse_DLV17YdobFnlCvqRuwdNiC",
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
        "inputTokens": 615,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 615,
    "cacheWriteInputTokens": 615,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13397
  },
  "metrics": {
    "latencyMs": 1100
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
          "toolUseId": "tooluse_DLV17YdobFnlCvqRuwdNiC",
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
          "toolUseId": "tooluse_DLV17YdobFnlCvqRuwdNiC",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-KAWADER-REGISTER",
                    "title": "التسجيل في منصة كوادر للباحث عن عمل",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.352263+00:00",
                    "sha256": "5702e06b77f9aeccdc163de68fcdc2cb2472dd354686d435411d5df1102820db",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      59
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-APPLY",
                    "title": "الترشح لوظيفة حكومية",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.353329+00:00",
                    "sha256": "2fd62f0d4a7e1a404f4ddc4f59d82960f8c96529fd80e262525836506c9cbfb7",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      49
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-CANCEL",
                    "title": "إلغاء الترشح لوظيفة حكومية",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.353989+00:00",
                    "sha256": "f947ad2972b812d6eb655a7388e9ee3f70dfdbccfab3b75310a8cf357c2db850",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      47
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-REACTIVATE",
                    "title": "إعادة تفعيل حساب باحث عن عمل",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.354718+00:00",
                    "sha256": "546ed032f6d508abe4b6ea1fc382a8ef5c23f752014811497a2664cd3d5faa6e",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      51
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
    "input_tokens": 14688,
    "output_tokens": 97,
    "total_tokens": 14785,
    "provider_total_tokens": 14785,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13337,
    "cache_write_input_tokens": 1350
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9202603670000826
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لدينا أربع وثائق. سأقرأها جميعاً واحدة تلو الأخرى."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-KAWADER-REGISTER"
            },
            "name": "read_document",
            "toolUseId": "tooluse_pAw1MO70xLu0qVAYswDeWw",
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
        "inputTokens": 1350,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13337,
    "cacheReadInputTokens": 13337,
    "cacheWriteInputTokenCount": 1350,
    "cacheWriteInputTokens": 1350,
    "inputTokens": 1,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 14785
  },
  "metrics": {
    "latencyMs": 1491
  }
}
```

### Model text, verbatim

ممتاز، لدينا أربع وثائق. سأقرأها جميعاً واحدة تلو الأخرى.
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
        "text": "ممتاز، لدينا أربع وثائق. سأقرأها جميعاً واحدة تلو الأخرى."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-KAWADER-REGISTER"
          },
          "name": "read_document",
          "toolUseId": "tooluse_pAw1MO70xLu0qVAYswDeWw",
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
          "toolUseId": "tooluse_pAw1MO70xLu0qVAYswDeWw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-REGISTER",
                  "title": "التسجيل في منصة كوادر للباحث عن عمل",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.352263+00:00",
                  "sha256": "5702e06b77f9aeccdc163de68fcdc2cb2472dd354686d435411d5df1102820db",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    59
                  ]
                },
                "page": 1,
                "total_lines": 59,
                "start_line": 1,
                "end_line": 59,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "التسجيل في منصة \"كوادر\" للب..."
                  },
                  {
                    "line": 20,
                    "text": "التسجيل في منصة \"كوادر\" للباحث عن عمل"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية."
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
                    "text": "1.البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 30,
                    "text": "2.الشهادة العلمية (معادلة الشهادة في حال الحصول عليها من خارج الدولة)."
                  },
                  {
                    "line": 31,
                    "text": "3.الدورات التدريبية (إن وجدت)."
                  },
                  {
                    "line": 32,
                    "text": "4.شهادات للخبرات السابقة (إن وجدت)."
                  },
                  {
                    "line": 33,
                    "text": "5.للباحثين الذي سبق لهم العمل: شهادة إخلاء طرف من آخر جهة عمل التحقت بها (داخل دولة قطر)."
                  },
                  {
                    "line": 34,
                    "text": "6.للأشخاص ذوي الإعاقة: تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية، وبطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة."
                  },
                  {
                    "line": 35,
                    "text": "7.للمواطنين الذكور (الذين لا يعملون حالياً): إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1.العمر من 18 إلى 60."
                  },
                  {
                    "line": 38,
                    "text": "2.للقطريين أو أبناء القطريات."
                  },
                  {
                    "line": 39,
                    "text": "3.صلاحية الوثائق المطلوبة."
                  },
                  {
                    "line": 40,
                    "text": "4.معادلة المؤهل الدراسي في حال الحصول عليه من خارج قطر."
                  },
                  {
                    "line": 41,
                    "text": "5.ألا يكون متقاعداً."
                  },
                  {
                    "line": 42,
                    "text": "6.ألا يكون على مقاعد الدراسة (درجة البكالوريوس)."
                  },
                  {
                    "line": 43,
                    "text": "7.ألا يكون مبتعثاً."
                  },
                  {
                    "line": 44,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "مجانية"
                  },
                  {
                    "line": 46,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 47,
                    "text": "1 يوم و 12 دقيقة عمل"
                  },
                  {
                    "line": 48,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 50,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 51,
                    "text": "لا"
                  },
                  {
                    "line": 52,
                    "text": "نعم"
                  },
                  {
                    "line": 53,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 54,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 55,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 56,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 57,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 58,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 59,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 17438,
    "output_tokens": 54,
    "total_tokens": 17492,
    "provider_total_tokens": 17492,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14687,
    "cache_write_input_tokens": 2750
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5615558469999087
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
              "document_id": "QA-KAWADER-APPLY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_ehHudaqtGlQQSqPQqOZoCw",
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
        "inputTokens": 2750,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14687,
    "cacheReadInputTokens": 14687,
    "cacheWriteInputTokenCount": 2750,
    "cacheWriteInputTokens": 2750,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 17492
  },
  "metrics": {
    "latencyMs": 1151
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
            "document_id": "QA-KAWADER-APPLY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_ehHudaqtGlQQSqPQqOZoCw",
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
          "toolUseId": "tooluse_ehHudaqtGlQQSqPQqOZoCw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-APPLY",
                  "title": "الترشح لوظيفة حكومية",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.353329+00:00",
                  "sha256": "2fd62f0d4a7e1a404f4ddc4f59d82960f8c96529fd80e262525836506c9cbfb7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 20,
                    "text": "الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى الترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "1.حساب نشط على منصة كوادر."
                  },
                  {
                    "line": 32,
                    "text": "2.ألا يتجاوز عدد الترشيحات للباحث الواحد 5 ترشيحات."
                  },
                  {
                    "line": 33,
                    "text": "3.توافق السيرة الذاتية لمتطلبات الوظيفة."
                  },
                  {
                    "line": 34,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 35,
                    "text": "مجانية"
                  },
                  {
                    "line": 36,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 37,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "11 دقيقة"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 19557,
    "output_tokens": 54,
    "total_tokens": 19611,
    "provider_total_tokens": 19611,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17437,
    "cache_write_input_tokens": 2119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2640736869998364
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
              "document_id": "QA-KAWADER-CANCEL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_HN5IGdfMIhyad3jWQT6WV4",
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
        "inputTokens": 2119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17437,
    "cacheReadInputTokens": 17437,
    "cacheWriteInputTokenCount": 2119,
    "cacheWriteInputTokens": 2119,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 19611
  },
  "metrics": {
    "latencyMs": 1082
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
            "document_id": "QA-KAWADER-CANCEL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_HN5IGdfMIhyad3jWQT6WV4",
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
          "toolUseId": "tooluse_HN5IGdfMIhyad3jWQT6WV4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-CANCEL",
                  "title": "إلغاء الترشح لوظيفة حكومية",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.353989+00:00",
                  "sha256": "f947ad2972b812d6eb655a7388e9ee3f70dfdbccfab3b75310a8cf357c2db850",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    47
                  ]
                },
                "page": 1,
                "total_lines": 47,
                "start_line": 1,
                "end_line": 47,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "إلغاء الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 20,
                    "text": "إلغاء الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"."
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
                    "text": "لا يوجد"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "أسباب الإلغاء"
                  },
                  {
                    "line": 32,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 33,
                    "text": "مجانية"
                  },
                  {
                    "line": 34,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 35,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 36,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "1 يوم و6 دقائق عمل"
                  },
                  {
                    "line": 38,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 39,
                    "text": "لا"
                  },
                  {
                    "line": 40,
                    "text": "نعم"
                  },
                  {
                    "line": 41,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 42,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 43,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 44,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 45,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 46,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 47,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 21639,
    "output_tokens": 56,
    "total_tokens": 21695,
    "provider_total_tokens": 21695,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19556,
    "cache_write_input_tokens": 2082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5001268190007977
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
              "document_id": "QA-KAWADER-REACTIVATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_EG7spJP0kCzal20guaWfkq",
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
        "inputTokens": 2082,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19556,
    "cacheReadInputTokens": 19556,
    "cacheWriteInputTokenCount": 2082,
    "cacheWriteInputTokens": 2082,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 21695
  },
  "metrics": {
    "latencyMs": 1089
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
            "document_id": "QA-KAWADER-REACTIVATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_EG7spJP0kCzal20guaWfkq",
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
          "toolUseId": "tooluse_EG7spJP0kCzal20guaWfkq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-REACTIVATE",
                  "title": "إعادة تفعيل حساب باحث عن عمل",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.354718+00:00",
                  "sha256": "546ed032f6d508abe4b6ea1fc382a8ef5c23f752014811497a2664cd3d5faa6e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    51
                  ]
                },
                "page": 1,
                "total_lines": 51,
                "start_line": 1,
                "end_line": 51,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "إعادة تفعيل حساب باحث عن عمل"
                  },
                  {
                    "line": 20,
                    "text": "إعادة تفعيل حساب باحث عن عمل"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأحد, ديسمبر 15, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات."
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
                    "text": "1.إفادة بأنه لم يعد على مقاعد الدراسة، في حال توقف الحساب بسبب الدراسة."
                  },
                  {
                    "line": 30,
                    "text": "2.استكمال المرفقات في حال وجود نواقص."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1.العمر بين 18 إلى 60."
                  },
                  {
                    "line": 33,
                    "text": "2.ألا يكون على مقاعد الدراسة (البكالوريوس)."
                  },
                  {
                    "line": 34,
                    "text": "3.أن يكون من الفئات المسموح لها بالتسجيل في \"\"كوادر\"\"."
                  },
                  {
                    "line": 35,
                    "text": "4.التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\""
                  },
                  {
                    "line": 36,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "مجانية"
                  },
                  {
                    "line": 38,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 39,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 40,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "1 يوم و 6 دقائق عمل"
                  },
                  {
                    "line": 42,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 43,
                    "text": "لا"
                  },
                  {
                    "line": 44,
                    "text": "نعم"
                  },
                  {
                    "line": 45,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 46,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 47,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 48,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 49,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 50,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 51,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 23965,
    "output_tokens": 9208,
    "total_tokens": 33173,
    "provider_total_tokens": 33173,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21638,
    "cache_write_input_tokens": 2326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 61.50644119900062
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت جميع الوثائق الأربع. سأبني الآن الملفات الثلاثة وأحفظها معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).\n> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.\n\n---\n\n## 1. التسجيل لأول مرة (Registration)\n\n### الهدف\nتسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية [QA-KAWADER-REGISTER#p1:L25-L25].\n\n### الاشتراطات\n1. **العمر** من 18 إلى 60 سنة [QA-KAWADER-REGISTER#p1:L37-L37].\n2. للقطريين أو أبناء القطريات [QA-KAWADER-REGISTER#p1:L38-L38].\n3. صلاحية الوثائق المطلوبة [QA-KAWADER-REGISTER#p1:L39-L39].\n4. معادلة المؤهل الدراسي إذا حُصِل عليه من خارج قطر [QA-KAWADER-REGISTER#p1:L40-L40].\n5. ألا يكون متقاعداً [QA-KAWADER-REGISTER#p1:L41-L41].\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس) [QA-KAWADER-REGISTER#p1:L42-L42].\n7. ألا يكون مبتعثاً [QA-KAWADER-REGISTER#p1:L43-L43].\n\n### الوثائق المطلوبة\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L29-L29] |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L30-L30] |\n| 3 | شهادات الدورات التدريبية | **إن وجدت** [QA-KAWADER-REGISTER#p1:L31-L31] |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** [QA-KAWADER-REGISTER#p1:L32-L32] |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **فقط من سبق لهم العمل** [QA-KAWADER-REGISTER#p1:L33-L33] |\n| 6 | تقرير طبي من إدارة التأهيل الطبي + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | **ذوو الإعاقة فقط** [QA-KAWADER-REGISTER#p1:L34-L34] |\n| 7 | إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف | **الذكور غير العاملين حالياً فقط** [QA-KAWADER-REGISTER#p1:L35-L35] |\n\n> ⚠️ **ملاحظة تصميم الوثائق:** الوثائق 3 و4 اختيارية (إن وجدت). الوثائق 5 و6 و7 مشروطة بصفة المتقدم. الوثائق 1 و2 إلزامية للجميع. لا تجعل كل المستندات واجبة على كل مستخدم.\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REGISTER#p1:L45-L45].\n- الوقت المقدر: 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47].\n\n---\n\n## 2. الترشح لوظيفة حكومية (Apply)\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].\n2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].\n3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-APPLY#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].\n- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].\n\n---\n\n## 3. سحب (إلغاء) الترشح لوظيفة (Cancel)\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].\n\n### الاشتراطات\nتتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].\n\n> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].\n\n---\n\n## 4. إعادة تفعيل حساب معطَّل (Reactivation)\n\n### متى يُعطَّل الحساب؟\nيُعطَّل الحساب بسبب **خلل في أحد الاشتراطات** [QA-KAWADER-REACTIVATE#p1:L25-L25]، مثل:\n- الالتحاق بالدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n- عدم إمكانية التواصل مع صاحب الحساب [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n> ⚠️ **مجهول:** سبب التعطيل الفعلي لحساب المستخدم غير معروف من بيانات الإدخال؛ لذا يُحفظ هذا الحقل `null`.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].\n2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **فقط إذا توقف الحساب بسبب الدراسة** [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n\n### ما يختلف عن التسجيل الأول\n- لا تُطلب وثائق التسجيل الكاملة من جديد؛ تُطلب فقط الوثيقة المرتبطة بسبب التعطيل أو المرفقات الناقصة.\n- الوقت المقدر: 1 يوم و6 دقائق (أقل من التسجيل الأول) [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n---\n\n## 5. المجهولات الموثَّقة\n\n| الحقل | السبب |\n|-------|-------|\n| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |\n| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |\n| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |\n| `disabling_reason` | سبب تعطيل الحساب (إن وُجد) غير معروف دون بيانات |\n\n---\n\n## 6. ملاحظات الجودة\n\n- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.\n- قناة التسجيل والتفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REGISTER#p1:L27-L27] [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].\n- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"scope\": \"registration = مسار المستخدم الجديد؛ reactivation = فرع الحساب المعطَّل. كلاهما ضمن حزمة الإرشاد هذه.\",\n    \"registration_min_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"registration_max_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"maximum_nominations\": \"[QA-KAWADER-APPLY#p1:L32-L32]\",\n    \"application_documents_listed\": \"لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]\",\n    \"cancellation_reason_required\": \"ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة\"\n  },\n  \"scope\": \"registration\",\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"_note\": \"كل عقدة تحمل id فريداً، actor (من يؤدي الإجراء)، action (ما يفعله)، requires (قائمة معرفات العقد السابقة المطلوبة)، وstatus=planned. الفروع المشروطة تُمثَّل بعقد guard. المستندات غير واجبة على الجميع؛ انظر guard_nodes.\",\n  \"nodes\": [\n    {\n      \"id\": \"START\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"الوصول إلى منصة كوادر عبر بوابة شارك الرقمية\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CHECK_ACCOUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"START\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"BRANCH_ACCOUNT_STATUS\",\n      \"actor\": \"النظام\",\n      \"action\": \"فرع: لا حساب → مسار التسجيل | حساب معطَّل → مسار إعادة التفعيل | حساب نشط → مسار الترشح مباشرة\",\n      \"requires\": [\"CHECK_ACCOUNT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REG_CHECK_ELIGIBILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: قطري أو ابن قطرية، العمر 18-60، غير متقاعد، غير على مقاعد الدراسة (بكالوريوس)، غير مبتعث [QA-KAWADER-REGISTER#p1:L37-L43]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PREPARE_MANDATORY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها) [QA-KAWADER-REGISTER#p1:L29-L30]\",\n      \"requires\": [\"REG_CHECK_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_PREV_WORK\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبق للمتقدم العمل داخل قطر؟ (نعم → إرفاق شهادة إخلاء الطرف)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر [QA-KAWADER-REGISTER#p1:L33-L33]\",\n      \"requires\": [\"GUARD_PREV_WORK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم من ذوي الإعاقة؟ (نعم → إرفاق التقرير الطبي وبطاقة العضوية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_DISABILITY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة [QA-KAWADER-REGISTER#p1:L34-L34]\",\n      \"requires\": [\"GUARD_DISABILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MALE_UNEMPLOYED\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم ذكر غير عامل حالياً؟ (نعم → إرفاق إفادة الخدمة الوطنية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_NATIONAL_SERVICE_DOC\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف [QA-KAWADER-REGISTER#p1:L35-L35]\",\n      \"requires\": [\"GUARD_MALE_UNEMPLOYED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_TRAINING\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد دورات تدريبية؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_TRAINING_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الدورات التدريبية إن وجدت [QA-KAWADER-REGISTER#p1:L31-L31]\",\n      \"requires\": [\"GUARD_TRAINING\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_EXPERIENCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد خبرات سابقة؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_EXPERIENCE_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الخبرات السابقة إن وجدت [QA-KAWADER-REGISTER#p1:L32-L32]\",\n      \"requires\": [\"GUARD_EXPERIENCE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_SUBMIT_FORM\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع الطلب عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REGISTER#p1:L27-L27]\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب والوثائق (الوقت المقدر: 1 يوم و12 دقيقة عمل) [QA-KAWADER-REGISTER#p1:L47-L47]\",\n      \"requires\": [\"REG_SUBMIT_FORM\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تفعيل حساب الباحث عن عمل على كوادر\",\n      \"requires\": [\"REG_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_CHECK_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم التواصل / سبب آخر) [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABLED_STUDY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبب التعطيل الالتحاق بالدراسة؟ (نعم → إرفاق الإفادة)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ADD_STUDY_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\",\n      \"requires\": [\"GUARD_DISABLED_STUDY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MISSING_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل يوجد نواقص في المرفقات؟ (نعم → استكمالها)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_COMPLETE_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"استكمال المرفقات الناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30]\",\n      \"requires\": [\"GUARD_MISSING_ATTACHMENTS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_CONTACT_ISSUE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل توقف الحساب بسبب عدم إمكانية التواصل؟ (نعم → التواصل مع الديوان)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_CONTACT_BUREAU\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التواصل مع ديوان الخدمة المدنية لحل مشكلة التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"GUARD_CONTACT_ISSUE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_SUBMIT_REQUEST\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REACTIVATE#p1:L27-L27]\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\",\n      \"requires\": [\"REACT_SUBMIT_REQUEST\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إعادة تفعيل الحساب بعد التحقق من زوال سبب التعطيل\",\n      \"requires\": [\"REACT_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"APPLY_CHECK_NOMINATIONS_COUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل عدد الترشيحات الحالية أقل من 5؟ [QA-KAWADER-APPLY#p1:L32-L32]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CHECK_CV_MATCH\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]\",\n      \"requires\": [\"APPLY_CHECK_NOMINATIONS_COUNT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]\",\n      \"requires\": [\"APPLY_CHECK_CV_MATCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]\",\n      \"requires\": [\"APPLY_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"CANCEL_SELECT_NOMINATION\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة\",\n      \"requires\": [\"APPLY_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PROVIDE_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم سبب الإلغاء (مطلوب) [QA-KAWADER-CANCEL#p1:L31-L31]\",\n      \"requires\": [\"CANCEL_SELECT_NOMINATION\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]\",\n      \"requires\": [\"CANCEL_PROVIDE_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PLATFORM_PROCESS\",\n      \"actor\": \"المنصة / الديوان\",\n      \"action\": \"معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]\",\n      \"requires\": [\"CANCEL_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد إلغاء الترشح وتحديث عداد الترشيحات\",\n      \"requires\": [\"CANCEL_PLATFORM_PROCESS\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Y13ot2RjTZNFdKSce6e2nR",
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
        "inputTokens": 2326,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21638,
    "cacheReadInputTokens": 21638,
    "cacheWriteInputTokenCount": 2326,
    "cacheWriteInputTokens": 2326,
    "inputTokens": 1,
    "outputTokens": 9208,
    "serverToolUsage": {},
    "totalTokens": 33173
  },
  "metrics": {
    "latencyMs": 61065
  }
}
```

### Model text, verbatim

استوعبت جميع الوثائق الأربع. سأبني الآن الملفات الثلاثة وأحفظها معاً.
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
        "text": "استوعبت جميع الوثائق الأربع. سأبني الآن الملفات الثلاثة وأحفظها معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).\n> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.\n\n---\n\n## 1. التسجيل لأول مرة (Registration)\n\n### الهدف\nتسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية [QA-KAWADER-REGISTER#p1:L25-L25].\n\n### الاشتراطات\n1. **العمر** من 18 إلى 60 سنة [QA-KAWADER-REGISTER#p1:L37-L37].\n2. للقطريين أو أبناء القطريات [QA-KAWADER-REGISTER#p1:L38-L38].\n3. صلاحية الوثائق المطلوبة [QA-KAWADER-REGISTER#p1:L39-L39].\n4. معادلة المؤهل الدراسي إذا حُصِل عليه من خارج قطر [QA-KAWADER-REGISTER#p1:L40-L40].\n5. ألا يكون متقاعداً [QA-KAWADER-REGISTER#p1:L41-L41].\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس) [QA-KAWADER-REGISTER#p1:L42-L42].\n7. ألا يكون مبتعثاً [QA-KAWADER-REGISTER#p1:L43-L43].\n\n### الوثائق المطلوبة\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L29-L29] |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L30-L30] |\n| 3 | شهادات الدورات التدريبية | **إن وجدت** [QA-KAWADER-REGISTER#p1:L31-L31] |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** [QA-KAWADER-REGISTER#p1:L32-L32] |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **فقط من سبق لهم العمل** [QA-KAWADER-REGISTER#p1:L33-L33] |\n| 6 | تقرير طبي من إدارة التأهيل الطبي + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | **ذوو الإعاقة فقط** [QA-KAWADER-REGISTER#p1:L34-L34] |\n| 7 | إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف | **الذكور غير العاملين حالياً فقط** [QA-KAWADER-REGISTER#p1:L35-L35] |\n\n> ⚠️ **ملاحظة تصميم الوثائق:** الوثائق 3 و4 اختيارية (إن وجدت). الوثائق 5 و6 و7 مشروطة بصفة المتقدم. الوثائق 1 و2 إلزامية للجميع. لا تجعل كل المستندات واجبة على كل مستخدم.\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REGISTER#p1:L45-L45].\n- الوقت المقدر: 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47].\n\n---\n\n## 2. الترشح لوظيفة حكومية (Apply)\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].\n2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].\n3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-APPLY#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].\n- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].\n\n---\n\n## 3. سحب (إلغاء) الترشح لوظيفة (Cancel)\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].\n\n### الاشتراطات\nتتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].\n\n> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].\n\n---\n\n## 4. إعادة تفعيل حساب معطَّل (Reactivation)\n\n### متى يُعطَّل الحساب؟\nيُعطَّل الحساب بسبب **خلل في أحد الاشتراطات** [QA-KAWADER-REACTIVATE#p1:L25-L25]، مثل:\n- الالتحاق بالدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n- عدم إمكانية التواصل مع صاحب الحساب [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n> ⚠️ **مجهول:** سبب التعطيل الفعلي لحساب المستخدم غير معروف من بيانات الإدخال؛ لذا يُحفظ هذا الحقل `null`.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].\n2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **فقط إذا توقف الحساب بسبب الدراسة** [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n\n### ما يختلف عن التسجيل الأول\n- لا تُطلب وثائق التسجيل الكاملة من جديد؛ تُطلب فقط الوثيقة المرتبطة بسبب التعطيل أو المرفقات الناقصة.\n- الوقت المقدر: 1 يوم و6 دقائق (أقل من التسجيل الأول) [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n---\n\n## 5. المجهولات الموثَّقة\n\n| الحقل | السبب |\n|-------|-------|\n| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |\n| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |\n| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |\n| `disabling_reason` | سبب تعطيل الحساب (إن وُجد) غير معروف دون بيانات |\n\n---\n\n## 6. ملاحظات الجودة\n\n- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.\n- قناة التسجيل والتفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REGISTER#p1:L27-L27] [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].\n- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"scope\": \"registration = مسار المستخدم الجديد؛ reactivation = فرع الحساب المعطَّل. كلاهما ضمن حزمة الإرشاد هذه.\",\n    \"registration_min_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"registration_max_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"maximum_nominations\": \"[QA-KAWADER-APPLY#p1:L32-L32]\",\n    \"application_documents_listed\": \"لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]\",\n    \"cancellation_reason_required\": \"ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة\"\n  },\n  \"scope\": \"registration\",\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"_note\": \"كل عقدة تحمل id فريداً، actor (من يؤدي الإجراء)، action (ما يفعله)، requires (قائمة معرفات العقد السابقة المطلوبة)، وstatus=planned. الفروع المشروطة تُمثَّل بعقد guard. المستندات غير واجبة على الجميع؛ انظر guard_nodes.\",\n  \"nodes\": [\n    {\n      \"id\": \"START\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"الوصول إلى منصة كوادر عبر بوابة شارك الرقمية\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CHECK_ACCOUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"START\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"BRANCH_ACCOUNT_STATUS\",\n      \"actor\": \"النظام\",\n      \"action\": \"فرع: لا حساب → مسار التسجيل | حساب معطَّل → مسار إعادة التفعيل | حساب نشط → مسار الترشح مباشرة\",\n      \"requires\": [\"CHECK_ACCOUNT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REG_CHECK_ELIGIBILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: قطري أو ابن قطرية، العمر 18-60، غير متقاعد، غير على مقاعد الدراسة (بكالوريوس)، غير مبتعث [QA-KAWADER-REGISTER#p1:L37-L43]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PREPARE_MANDATORY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها) [QA-KAWADER-REGISTER#p1:L29-L30]\",\n      \"requires\": [\"REG_CHECK_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_PREV_WORK\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبق للمتقدم العمل داخل قطر؟ (نعم → إرفاق شهادة إخلاء الطرف)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر [QA-KAWADER-REGISTER#p1:L33-L33]\",\n      \"requires\": [\"GUARD_PREV_WORK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم من ذوي الإعاقة؟ (نعم → إرفاق التقرير الطبي وبطاقة العضوية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_DISABILITY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة [QA-KAWADER-REGISTER#p1:L34-L34]\",\n      \"requires\": [\"GUARD_DISABILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MALE_UNEMPLOYED\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم ذكر غير عامل حالياً؟ (نعم → إرفاق إفادة الخدمة الوطنية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_NATIONAL_SERVICE_DOC\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف [QA-KAWADER-REGISTER#p1:L35-L35]\",\n      \"requires\": [\"GUARD_MALE_UNEMPLOYED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_TRAINING\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد دورات تدريبية؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_TRAINING_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الدورات التدريبية إن وجدت [QA-KAWADER-REGISTER#p1:L31-L31]\",\n      \"requires\": [\"GUARD_TRAINING\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_EXPERIENCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد خبرات سابقة؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_EXPERIENCE_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الخبرات السابقة إن وجدت [QA-KAWADER-REGISTER#p1:L32-L32]\",\n      \"requires\": [\"GUARD_EXPERIENCE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_SUBMIT_FORM\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع الطلب عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REGISTER#p1:L27-L27]\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب والوثائق (الوقت المقدر: 1 يوم و12 دقيقة عمل) [QA-KAWADER-REGISTER#p1:L47-L47]\",\n      \"requires\": [\"REG_SUBMIT_FORM\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تفعيل حساب الباحث عن عمل على كوادر\",\n      \"requires\": [\"REG_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_CHECK_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم التواصل / سبب آخر) [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABLED_STUDY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبب التعطيل الالتحاق بالدراسة؟ (نعم → إرفاق الإفادة)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ADD_STUDY_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\",\n      \"requires\": [\"GUARD_DISABLED_STUDY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MISSING_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل يوجد نواقص في المرفقات؟ (نعم → استكمالها)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_COMPLETE_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"استكمال المرفقات الناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30]\",\n      \"requires\": [\"GUARD_MISSING_ATTACHMENTS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_CONTACT_ISSUE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل توقف الحساب بسبب عدم إمكانية التواصل؟ (نعم → التواصل مع الديوان)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_CONTACT_BUREAU\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التواصل مع ديوان الخدمة المدنية لحل مشكلة التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"GUARD_CONTACT_ISSUE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_SUBMIT_REQUEST\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REACTIVATE#p1:L27-L27]\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\",\n      \"requires\": [\"REACT_SUBMIT_REQUEST\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إعادة تفعيل الحساب بعد التحقق من زوال سبب التعطيل\",\n      \"requires\": [\"REACT_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"APPLY_CHECK_NOMINATIONS_COUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل عدد الترشيحات الحالية أقل من 5؟ [QA-KAWADER-APPLY#p1:L32-L32]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CHECK_CV_MATCH\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]\",\n      \"requires\": [\"APPLY_CHECK_NOMINATIONS_COUNT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]\",\n      \"requires\": [\"APPLY_CHECK_CV_MATCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]\",\n      \"requires\": [\"APPLY_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"CANCEL_SELECT_NOMINATION\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة\",\n      \"requires\": [\"APPLY_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PROVIDE_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم سبب الإلغاء (مطلوب) [QA-KAWADER-CANCEL#p1:L31-L31]\",\n      \"requires\": [\"CANCEL_SELECT_NOMINATION\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]\",\n      \"requires\": [\"CANCEL_PROVIDE_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PLATFORM_PROCESS\",\n      \"actor\": \"المنصة / الديوان\",\n      \"action\": \"معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]\",\n      \"requires\": [\"CANCEL_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد إلغاء الترشح وتحديث عداد الترشيحات\",\n      \"requires\": [\"CANCEL_PLATFORM_PROCESS\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Y13ot2RjTZNFdKSce6e2nR",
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
          "toolUseId": "tooluse_Y13ot2RjTZNFdKSce6e2nR",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121",
                    "bytes": 1205
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058",
                    "bytes": 7631
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922",
                    "bytes": 11459
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل الحزمة لتصبح موجهة لإعادة تفعيل حساب معطّل بدلاً من التسجيل لأول مرة. لم نعرف سبب التعطيل بعد: فرّع الخطة بحسب الدراسة أو نواقص المرفقات أو تعذر التواصل، ثم اربط الترشح بنشاط الحساب. احتفظ بالمعلومات المجهولة وبحدود العمر والترشيحات؛ هذا تغيير في نطاق الدليل وليس خبراً عن حساب حقيقي."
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
    "input_tokens": 49414,
    "output_tokens": 57,
    "total_tokens": 49471,
    "provider_total_tokens": 49471,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 23964,
    "cache_write_input_tokens": 25447
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0154175129991927
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً قبل البناء عليها."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_v0iy466uL2otJC30fIc0iD",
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
        "inputTokens": 25447,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23964,
    "cacheReadInputTokens": 23964,
    "cacheWriteInputTokenCount": 25447,
    "cacheWriteInputTokens": 25447,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 49471
  },
  "metrics": {
    "latencyMs": 1510
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً قبل البناء عليها.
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
        "text": "سأقرأ الحزمة الحالية أولاً قبل البناء عليها."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_v0iy466uL2otJC30fIc0iD",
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
          "toolUseId": "tooluse_v0iy466uL2otJC30fIc0iD",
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
                        "sha256": "9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121",
                        "bytes": 1205
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058",
                        "bytes": 7631
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922",
                        "bytes": 11459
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
    "input_tokens": 49698,
    "output_tokens": 52,
    "total_tokens": 49750,
    "provider_total_tokens": 49750,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49411,
    "cache_write_input_tokens": 286
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4593974799990974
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
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_YbsZCLUSg7RjNd7x4kqzI7",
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
        "inputTokens": 286,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49411,
    "cacheReadInputTokens": 49411,
    "cacheWriteInputTokenCount": 286,
    "cacheWriteInputTokens": 286,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 49750
  },
  "metrics": {
    "latencyMs": 1016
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
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_YbsZCLUSg7RjNd7x4kqzI7",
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
          "toolUseId": "tooluse_YbsZCLUSg7RjNd7x4kqzI7",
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
                        "sha256": "9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121",
                        "bytes": 1205
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058",
                        "bytes": 7631
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922",
                        "bytes": 11459
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"scope\": \"registration = مسار المستخدم الجديد؛ reactivation = فرع الحساب المعطَّل. كلاهما ضمن حزمة الإرشاد هذه.\",\n    \"registration_min_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"registration_max_age\": \"[QA-KAWADER-REGISTER#p1:L37-L37]\",\n    \"maximum_nominations\": \"[QA-KAWADER-APPLY#p1:L32-L32]\",\n    \"application_documents_listed\": \"لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]\",\n    \"cancellation_reason_required\": \"ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة\"\n  },\n  \"scope\": \"registration\",\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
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
    "input_tokens": 50523,
    "output_tokens": 52,
    "total_tokens": 50575,
    "provider_total_tokens": 50575,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49697,
    "cache_write_input_tokens": 825
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3638235319995147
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
            "toolUseId": "tooluse_PRKs9G1eQCKF6YboAKOrk3",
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
        "inputTokens": 825,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49697,
    "cacheReadInputTokens": 49697,
    "cacheWriteInputTokenCount": 825,
    "cacheWriteInputTokens": 825,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 50575
  },
  "metrics": {
    "latencyMs": 922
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
          "toolUseId": "tooluse_PRKs9G1eQCKF6YboAKOrk3",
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
          "toolUseId": "tooluse_PRKs9G1eQCKF6YboAKOrk3",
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
                        "sha256": "9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121",
                        "bytes": 1205
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058",
                        "bytes": 7631
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922",
                        "bytes": 11459
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).\n> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.\n\n---\n\n## 1. التسجيل لأول مرة (Registration)\n\n### الهدف\nتسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية [QA-KAWADER-REGISTER#p1:L25-L25].\n\n### الاشتراطات\n1. **العمر** من 18 إلى 60 سنة [QA-KAWADER-REGISTER#p1:L37-L37].\n2. للقطريين أو أبناء القطريات [QA-KAWADER-REGISTER#p1:L38-L38].\n3. صلاحية الوثائق المطلوبة [QA-KAWADER-REGISTER#p1:L39-L39].\n4. معادلة المؤهل الدراسي إذا حُصِل عليه من خارج قطر [QA-KAWADER-REGISTER#p1:L40-L40].\n5. ألا يكون متقاعداً [QA-KAWADER-REGISTER#p1:L41-L41].\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس) [QA-KAWADER-REGISTER#p1:L42-L42].\n7. ألا يكون مبتعثاً [QA-KAWADER-REGISTER#p1:L43-L43].\n\n### الوثائق المطلوبة\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L29-L29] |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L30-L30] |\n| 3 | شهادات الدورات التدريبية | **إن وجدت** [QA-KAWADER-REGISTER#p1:L31-L31] |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** [QA-KAWADER-REGISTER#p1:L32-L32] |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **فقط من سبق لهم العمل** [QA-KAWADER-REGISTER#p1:L33-L33] |\n| 6 | تقرير طبي من إدارة التأهيل الطبي + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | **ذوو الإعاقة فقط** [QA-KAWADER-REGISTER#p1:L34-L34] |\n| 7 | إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف | **الذكور غير العاملين حالياً فقط** [QA-KAWADER-REGISTER#p1:L35-L35] |\n\n> ⚠️ **ملاحظة تصميم الوثائق:** الوثائق 3 و4 اختيارية (إن وجدت). الوثائق 5 و6 و7 مشروطة بصفة المتقدم. الوثائق 1 و2 إلزامية للجميع. لا تجعل كل المستندات واجبة على كل مستخدم.\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REGISTER#p1:L45-L45].\n- الوقت المقدر: 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47].\n\n---\n\n## 2. الترشح لوظيفة حكومية (Apply)\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].\n2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].\n3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-APPLY#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].\n- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].\n\n---\n\n## 3. سحب (إلغاء) الترشح لوظيفة (Cancel)\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].\n\n### الاشتراطات\nتتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].\n\n> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].\n\n---\n\n## 4. إعادة تفعيل حساب معطَّل (Reactivation)\n\n### متى يُعطَّل الحساب؟\nيُعطَّل الحساب بسبب **خلل في أحد الاشتراطات** [QA-KAWADER-REACTIVATE#p1:L25-L25]، مثل:\n- الالتحاق بالدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n- عدم إمكانية التواصل مع صاحب الحساب [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n> ⚠️ **مجهول:** سبب التعطيل الفعلي لحساب المستخدم غير معروف من بيانات الإدخال؛ لذا يُحفظ هذا الحقل `null`.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].\n2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **فقط إذا توقف الحساب بسبب الدراسة** [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n\n### ما يختلف عن التسجيل الأول\n- لا تُطلب وثائق التسجيل الكاملة من جديد؛ تُطلب فقط الوثيقة المرتبطة بسبب التعطيل أو المرفقات الناقصة.\n- الوقت المقدر: 1 يوم و6 دقائق (أقل من التسجيل الأول) [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].\n\n---\n\n## 5. المجهولات الموثَّقة\n\n| الحقل | السبب |\n|-------|-------|\n| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |\n| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |\n| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |\n| `disabling_reason` | سبب تعطيل الحساب (إن وُجد) غير معروف دون بيانات |\n\n---\n\n## 6. ملاحظات الجودة\n\n- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.\n- قناة التسجيل والتفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REGISTER#p1:L27-L27] [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].\n- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].\n"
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
    "input_tokens": 54239,
    "output_tokens": 52,
    "total_tokens": 54291,
    "provider_total_tokens": 54291,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50522,
    "cache_write_input_tokens": 3716
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5161924670010194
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
              "path": "bundle/revision-1/workflow.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_Yu48zE2Hc0Rpzvrsi4v1j8",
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
        "inputTokens": 3716,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50522,
    "cacheReadInputTokens": 50522,
    "cacheWriteInputTokenCount": 3716,
    "cacheWriteInputTokens": 3716,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 54291
  },
  "metrics": {
    "latencyMs": 1098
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_Yu48zE2Hc0Rpzvrsi4v1j8",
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
          "toolUseId": "tooluse_Yu48zE2Hc0Rpzvrsi4v1j8",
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
                        "sha256": "9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121",
                        "bytes": 1205
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058",
                        "bytes": 7631
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922",
                        "bytes": 11459
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"_note\": \"كل عقدة تحمل id فريداً، actor (من يؤدي الإجراء)، action (ما يفعله)، requires (قائمة معرفات العقد السابقة المطلوبة)، وstatus=planned. الفروع المشروطة تُمثَّل بعقد guard. المستندات غير واجبة على الجميع؛ انظر guard_nodes.\",\n  \"nodes\": [\n    {\n      \"id\": \"START\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"الوصول إلى منصة كوادر عبر بوابة شارك الرقمية\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CHECK_ACCOUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"START\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"BRANCH_ACCOUNT_STATUS\",\n      \"actor\": \"النظام\",\n      \"action\": \"فرع: لا حساب → مسار التسجيل | حساب معطَّل → مسار إعادة التفعيل | حساب نشط → مسار الترشح مباشرة\",\n      \"requires\": [\"CHECK_ACCOUNT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REG_CHECK_ELIGIBILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: قطري أو ابن قطرية، العمر 18-60، غير متقاعد، غير على مقاعد الدراسة (بكالوريوس)، غير مبتعث [QA-KAWADER-REGISTER#p1:L37-L43]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PREPARE_MANDATORY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها) [QA-KAWADER-REGISTER#p1:L29-L30]\",\n      \"requires\": [\"REG_CHECK_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_PREV_WORK\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبق للمتقدم العمل داخل قطر؟ (نعم → إرفاق شهادة إخلاء الطرف)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر [QA-KAWADER-REGISTER#p1:L33-L33]\",\n      \"requires\": [\"GUARD_PREV_WORK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABILITY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم من ذوي الإعاقة؟ (نعم → إرفاق التقرير الطبي وبطاقة العضوية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_DISABILITY_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة [QA-KAWADER-REGISTER#p1:L34-L34]\",\n      \"requires\": [\"GUARD_DISABILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MALE_UNEMPLOYED\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل المتقدم ذكر غير عامل حالياً؟ (نعم → إرفاق إفادة الخدمة الوطنية)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_NATIONAL_SERVICE_DOC\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف [QA-KAWADER-REGISTER#p1:L35-L35]\",\n      \"requires\": [\"GUARD_MALE_UNEMPLOYED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_TRAINING\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد دورات تدريبية؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_TRAINING_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الدورات التدريبية إن وجدت [QA-KAWADER-REGISTER#p1:L31-L31]\",\n      \"requires\": [\"GUARD_TRAINING\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_EXPERIENCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع اختياري: هل توجد خبرات سابقة؟ (نعم → إرفاق شهاداتها)\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ADD_EXPERIENCE_DOCS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق شهادات الخبرات السابقة إن وجدت [QA-KAWADER-REGISTER#p1:L32-L32]\",\n      \"requires\": [\"GUARD_EXPERIENCE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_SUBMIT_FORM\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع الطلب عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REGISTER#p1:L27-L27]\",\n      \"requires\": [\"REG_PREPARE_MANDATORY_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب والوثائق (الوقت المقدر: 1 يوم و12 دقيقة عمل) [QA-KAWADER-REGISTER#p1:L47-L47]\",\n      \"requires\": [\"REG_SUBMIT_FORM\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REG_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تفعيل حساب الباحث عن عمل على كوادر\",\n      \"requires\": [\"REG_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_CHECK_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم التواصل / سبب آخر) [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_DISABLED_STUDY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل سبب التعطيل الالتحاق بالدراسة؟ (نعم → إرفاق الإفادة)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ADD_STUDY_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\",\n      \"requires\": [\"GUARD_DISABLED_STUDY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_MISSING_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل يوجد نواقص في المرفقات؟ (نعم → استكمالها)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_COMPLETE_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"استكمال المرفقات الناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30]\",\n      \"requires\": [\"GUARD_MISSING_ATTACHMENTS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GUARD_CONTACT_ISSUE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط: هل توقف الحساب بسبب عدم إمكانية التواصل؟ (نعم → التواصل مع الديوان)\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_CONTACT_BUREAU\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التواصل مع ديوان الخدمة المدنية لحل مشكلة التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"GUARD_CONTACT_ISSUE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_SUBMIT_REQUEST\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REACTIVATE#p1:L27-L27]\",\n      \"requires\": [\"REACT_CHECK_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\",\n      \"requires\": [\"REACT_SUBMIT_REQUEST\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إعادة تفعيل الحساب بعد التحقق من زوال سبب التعطيل\",\n      \"requires\": [\"REACT_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"APPLY_CHECK_NOMINATIONS_COUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل عدد الترشيحات الحالية أقل من 5؟ [QA-KAWADER-APPLY#p1:L32-L32]\",\n      \"requires\": [\"BRANCH_ACCOUNT_STATUS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CHECK_CV_MATCH\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]\",\n      \"requires\": [\"APPLY_CHECK_NOMINATIONS_COUNT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]\",\n      \"requires\": [\"APPLY_CHECK_CV_MATCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]\",\n      \"requires\": [\"APPLY_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"CANCEL_SELECT_NOMINATION\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة\",\n      \"requires\": [\"APPLY_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PROVIDE_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم سبب الإلغاء (مطلوب) [QA-KAWADER-CANCEL#p1:L31-L31]\",\n      \"requires\": [\"CANCEL_SELECT_NOMINATION\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]\",\n      \"requires\": [\"CANCEL_PROVIDE_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PLATFORM_PROCESS\",\n      \"actor\": \"المنصة / الديوان\",\n      \"action\": \"معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]\",\n      \"requires\": [\"CANCEL_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد إلغاء الترشح وتحديث عداد الترشيحات\",\n      \"requires\": [\"CANCEL_PLATFORM_PROCESS\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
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
    "input_tokens": 59524,
    "output_tokens": 8266,
    "total_tokens": 67790,
    "provider_total_tokens": 67790,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54238,
    "cache_write_input_tokens": 5285
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 60.172440731999814
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الحزمة الحالية كاملة. التغييرات المطلوبة واضحة:\n- `scope` يصبح `\"reactivation\"`\n- نقطة دخول المسار هي الحساب المعطَّل مباشرةً بدلاً من `BRANCH_ACCOUNT_STATUS`\n- الفروع الثلاثة (دراسة / نواقص / تواصل) تصبح المحور، وسببها `null` في `unknown_inputs`\n- الترشح يُربط بنشاط الحساب (بعد `REACT_ACCOUNT_ACTIVE`)\n- كل ما لم يتغير من قواعد العمر والترشيحات والمجهولات يُحفظ كما هو"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v2-reactivation",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية — نطاق: إعادة تفعيل حساب معطَّل\n\n> **نطاق هذه المراجعة (المراجعة 2):** الدليل موجَّه لمن يملك حساباً معطَّلاً على كوادر ويريد إعادة تفعيله ثم الترشح لوظيفة أو سحب ترشح. مسار التسجيل الأول موثَّق في المراجعة 1 ولا يُعاد هنا.\n> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).\n> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.\n\n---\n\n## 1. إعادة تفعيل حساب معطَّل (Reactivation) — نقطة الدخول\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات [QA-KAWADER-REACTIVATE#p1:L25-L25].\n\n### الاشتراطات المشتركة لإعادة التفعيل\n1. **العمر** بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].\n2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].\n- القناة: رقمية غير مكتملة [QA-KAWADER-REACTIVATE#p1:L27-L27].\n\n---\n\n## 2. تفريع المسار بحسب سبب التعطيل\n\n> ⚠️ **مجهول:** سبب التعطيل الفعلي لأي حساب بعينه غير معروف من بيانات الإدخال (`disabling_reason = null`). لذلك يُفرَّع الدليل ليغطي الأسباب الثلاثة الواردة في الوثيقة؛ المستخدم يسلك الفرع المنطبق عليه.\n\n### الفرع أ — التعطيل بسبب الالتحاق بالدراسة\n**الشرط:** كان الحساب قد تعطَّل لأن صاحبه التحق بالبكالوريوس [QA-KAWADER-REACTIVATE#p1:L33-L33].\n\n| الوثيقة المطلوبة | المرجع |\n|-----------------|--------|\n| إفادة بأنه **لم يعد على مقاعد الدراسة** | [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n\n### الفرع ب — التعطيل بسبب نواقص في المرفقات\n**الشرط:** تعطَّل الحساب لوجود مرفقات ناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30].\n\n| الإجراء المطلوب | المرجع |\n|----------------|--------|\n| **استكمال المرفقات الناقصة** (لا تُطلب وثائق التسجيل الكاملة من جديد) | [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n\n### الفرع ج — التعطيل بسبب تعذُّر التواصل\n**الشرط:** تعطَّل الحساب لعدم إمكانية التواصل مع صاحبه [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n| الإجراء المطلوب | المرجع |\n|----------------|--------|\n| **التواصل مع ديوان الخدمة المدنية والتطوير الحكومي** لحل إشكالية التواصل | [QA-KAWADER-REACTIVATE#p1:L35-L35] |\n\n> ⚠️ **ملاحظة:** الوثائق والإجراءات أعلاه مشروطة بفرعها؛ لا تنطبق جميعها على كل مستخدم.\n\n### بعد معالجة سبب التعطيل (مشترك للفروع الثلاثة)\n- رفع طلب إعادة التفعيل عبر القناة الرقمية.\n- مراجعة الديوان والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41].\n- إعادة تفعيل الحساب.\n\n---\n\n## 3. الترشح لوظيفة حكومية (Apply) — بعد نشاط الحساب\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].\n\n> **الربط:** هذا المسار يبدأ فقط بعد تأكيد نشاط الحساب (نتيجة إعادة التفعيل). اشتراط الحساب النشط صريح في الوثيقة [QA-KAWADER-APPLY#p1:L31-L31].\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].\n2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].\n3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-APPLY#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].\n- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].\n- القناة: رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27].\n\n---\n\n## 4. سحب (إلغاء) الترشح لوظيفة (Cancel)\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].\n\n### الاشتراطات\nتتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].\n\n> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].\n- القناة: رقمية غير مكتملة [QA-KAWADER-CANCEL#p1:L27-L27].\n\n---\n\n## 5. المجهولات الموثَّقة (محفوظة من المراجعة 1 — لم تتغير)\n\n| الحقل | السبب |\n|-------|-------|\n| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |\n| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |\n| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |\n| `disabling_reason` | سبب تعطيل الحساب غير معروف من الإدخال؛ يُفرَّع الدليل ليشمل الأسباب الثلاثة الواردة في الوثيقة |\n\n---\n\n## 6. ما تغيَّر عن المراجعة 1 وما ثبت\n\n| العنصر | المراجعة 1 | المراجعة 2 (الحالية) |\n|--------|-----------|---------------------|\n| نقطة الدخول | فحص وجود حساب أم لا | حساب معطَّل مؤكَّد — مسار التسجيل الأول محذوف من الدليل |\n| `scope` | `\"registration\"` | `\"reactivation\"` |\n| فروع سبب التعطيل | موجودة كفرع ثانوي | **محور الدليل** مع ربط كل فرع بوثيقته |\n| ربط الترشح بنشاط الحساب | مدخل منفصل من `BRANCH_ACCOUNT_STATUS` | **مربوط صريحاً** بـ `REACT_ACCOUNT_ACTIVE` |\n| حدود العمر (18-60) | محفوظة | **محفوظة** [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| حد الترشيحات (5) | محفوظ | **محفوظ** [QA-KAWADER-APPLY#p1:L32-L32] |\n| `unknown_inputs` | أربعة مجهولات بـ null | **محفوظة** بقيم null |\n\n---\n\n## 7. ملاحظات الجودة\n\n- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.\n- قناة إعادة التفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].\n- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_revision\": 2,\n  \"_change_summary\": \"scope تغيَّر من registration إلى reactivation. حدود العمر والترشيحات والمجهولات محفوظة بلا تغيير.\",\n  \"_sources\": {\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"registration_reference_only\": \"QA-KAWADER-REGISTER\"\n  },\n  \"_notes\": {\n    \"scope\": \"reactivation = الدليل موجَّه لمن يملك حساباً معطَّلاً ويريد إعادة تفعيله. مسار التسجيل الأول في المراجعة 1.\",\n    \"registration_min_age\": \"محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]\",\n    \"registration_max_age\": \"محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]\",\n    \"maximum_nominations\": \"محفوظ بلا تغيير [QA-KAWADER-APPLY#p1:L32-L32]\",\n    \"application_documents_listed\": \"لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]\",\n    \"cancellation_reason_required\": \"ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة\",\n    \"disabling_reason\": \"سبب التعطيل مجهول من الإدخال؛ يُفرَّع الدليل بحسب الأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L29-L35]\"\n  },\n  \"scope\": \"reactivation\",\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"_revision\": 2,\n  \"_change_summary\": \"نقطة الدخول أصبحت DISABLED_ACCOUNT_CONFIRMED. فروع سبب التعطيل الثلاثة هي محور الخطة. الترشح مربوط صريحاً بـ REACT_ACCOUNT_ACTIVE. مسار التسجيل الأول محذوف. حدود العمر والترشيحات وعقد الإلغاء محفوظة.\",\n  \"_note\": \"كل عقدة: id فريد، actor، action، requires (قائمة معرفات العقد السابقة المطلوبة)، status=planned. عقد GUARD تمثّل فروعاً مشروطة؛ لا تسلك إلا الفرع المنطبق. disabling_reason=null في الإدخال لذا تُقدَّم الفروع الثلاثة.\",\n  \"nodes\": [\n\n    {\n      \"id\": \"DISABLED_ACCOUNT_CONFIRMED\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تأكيد وجود حساب معطَّل على منصة كوادر والرغبة في إعادة تفعيله [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_VERIFY_BASE_CONDITIONS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق من استيفاء الاشتراطات الأساسية لإعادة التفعيل: العمر 18-60، غير على مقاعد الدراسة (بكالوريوس)، من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L32-L34]\",\n      \"requires\": [\"DISABLED_ACCOUNT_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_IDENTIFY_DISABLING_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"محاولة تحديد سبب تعطيل الحساب. السبب مجهول من الإدخال (disabling_reason=null)؛ يُفرَّع المسار للأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [\"REACT_VERIFY_BASE_CONDITIONS\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_STUDY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع أ: هل توقف الحساب بسبب الالتحاق بالدراسة (بكالوريوس)؟ نعم → REACT_ADD_STUDY_CLEARANCE. لا → GUARD_REASON_IS_ATTACHMENTS\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ADD_STUDY_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\",\n      \"requires\": [\"GUARD_REASON_IS_STUDY\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع ب: هل توقف الحساب بسبب نواقص في المرفقات؟ نعم → REACT_COMPLETE_ATTACHMENTS. لا → GUARD_REASON_IS_CONTACT\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_COMPLETE_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"استكمال المرفقات الناقصة (لا تُطلب وثائق التسجيل الكاملة من جديد) [QA-KAWADER-REACTIVATE#p1:L30-L30]\",\n      \"requires\": [\"GUARD_REASON_IS_ATTACHMENTS\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_CONTACT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع ج: هل توقف الحساب بسبب تعذُّر التواصل مع صاحبه؟ نعم → REACT_CONTACT_BUREAU [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_CONTACT_BUREAU\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التواصل مع ديوان الخدمة المدنية والتطوير الحكومي لحل إشكالية تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"GUARD_REASON_IS_CONTACT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_SUBMIT_REQUEST\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) بعد معالجة سبب التعطيل في الفرع المنطبق [QA-KAWADER-REACTIVATE#p1:L27-L27]\",\n      \"requires\": [\n        \"REACT_ADD_STUDY_CLEARANCE\",\n        \"REACT_COMPLETE_ATTACHMENTS\",\n        \"REACT_CONTACT_BUREAU\"\n      ],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\",\n      \"requires\": [\"REACT_SUBMIT_REQUEST\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إعادة تفعيل الحساب وإعادته إلى الوضع النشط على كوادر\",\n      \"requires\": [\"REACT_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"APPLY_CHECK_NOMINATIONS_COUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل عدد الترشيحات الحالية أقل من 5؟ (الحد الأقصى 5 ترشيحات للباحث الواحد) [QA-KAWADER-APPLY#p1:L32-L32]\",\n      \"requires\": [\"REACT_ACCOUNT_ACTIVE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CHECK_CV_MATCH\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]\",\n      \"requires\": [\"APPLY_CHECK_NOMINATIONS_COUNT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]\",\n      \"requires\": [\"APPLY_CHECK_CV_MATCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]\",\n      \"requires\": [\"APPLY_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"CANCEL_SELECT_NOMINATION\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة\",\n      \"requires\": [\"APPLY_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PROVIDE_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم سبب الإلغاء (مطلوب؛ تفاصيل الأسباب المقبولة غير مدرجة في الوثيقة) [QA-KAWADER-CANCEL#p1:L31-L31]\",\n      \"requires\": [\"CANCEL_SELECT_NOMINATION\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]\",\n      \"requires\": [\"CANCEL_PROVIDE_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PLATFORM_PROCESS\",\n      \"actor\": \"المنصة / الديوان\",\n      \"action\": \"معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]\",\n      \"requires\": [\"CANCEL_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد إلغاء الترشح وتحديث عداد الترشيحات\",\n      \"requires\": [\"CANCEL_PLATFORM_PROCESS\"],\n      \"status\": \"planned\"\n    }\n\n  ]\n}\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_itMfufMeOgSmOUnZIRoUVm",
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
        "inputTokens": 5285,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54238,
    "cacheReadInputTokens": 54238,
    "cacheWriteInputTokenCount": 5285,
    "cacheWriteInputTokens": 5285,
    "inputTokens": 1,
    "outputTokens": 8266,
    "serverToolUsage": {},
    "totalTokens": 67790
  },
  "metrics": {
    "latencyMs": 59704
  }
}
```

### Model text, verbatim

استوعبت الحزمة الحالية كاملة. التغييرات المطلوبة واضحة:
- `scope` يصبح `"reactivation"`
- نقطة دخول المسار هي الحساب المعطَّل مباشرةً بدلاً من `BRANCH_ACCOUNT_STATUS`
- الفروع الثلاثة (دراسة / نواقص / تواصل) تصبح المحور، وسببها `null` في `unknown_inputs`
- الترشح يُربط بنشاط الحساب (بعد `REACT_ACCOUNT_ACTIVE`)
- كل ما لم يتغير من قواعد العمر والترشيحات والمجهولات يُحفظ كما هو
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
        "text": "استوعبت الحزمة الحالية كاملة. التغييرات المطلوبة واضحة:\n- `scope` يصبح `\"reactivation\"`\n- نقطة دخول المسار هي الحساب المعطَّل مباشرةً بدلاً من `BRANCH_ACCOUNT_STATUS`\n- الفروع الثلاثة (دراسة / نواقص / تواصل) تصبح المحور، وسببها `null` في `unknown_inputs`\n- الترشح يُربط بنشاط الحساب (بعد `REACT_ACCOUNT_ACTIVE`)\n- كل ما لم يتغير من قواعد العمر والترشيحات والمجهولات يُحفظ كما هو"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v2-reactivation",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية — نطاق: إعادة تفعيل حساب معطَّل\n\n> **نطاق هذه المراجعة (المراجعة 2):** الدليل موجَّه لمن يملك حساباً معطَّلاً على كوادر ويريد إعادة تفعيله ثم الترشح لوظيفة أو سحب ترشح. مسار التسجيل الأول موثَّق في المراجعة 1 ولا يُعاد هنا.\n> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).\n> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.\n\n---\n\n## 1. إعادة تفعيل حساب معطَّل (Reactivation) — نقطة الدخول\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات [QA-KAWADER-REACTIVATE#p1:L25-L25].\n\n### الاشتراطات المشتركة لإعادة التفعيل\n1. **العمر** بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].\n2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].\n- القناة: رقمية غير مكتملة [QA-KAWADER-REACTIVATE#p1:L27-L27].\n\n---\n\n## 2. تفريع المسار بحسب سبب التعطيل\n\n> ⚠️ **مجهول:** سبب التعطيل الفعلي لأي حساب بعينه غير معروف من بيانات الإدخال (`disabling_reason = null`). لذلك يُفرَّع الدليل ليغطي الأسباب الثلاثة الواردة في الوثيقة؛ المستخدم يسلك الفرع المنطبق عليه.\n\n### الفرع أ — التعطيل بسبب الالتحاق بالدراسة\n**الشرط:** كان الحساب قد تعطَّل لأن صاحبه التحق بالبكالوريوس [QA-KAWADER-REACTIVATE#p1:L33-L33].\n\n| الوثيقة المطلوبة | المرجع |\n|-----------------|--------|\n| إفادة بأنه **لم يعد على مقاعد الدراسة** | [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n\n### الفرع ب — التعطيل بسبب نواقص في المرفقات\n**الشرط:** تعطَّل الحساب لوجود مرفقات ناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30].\n\n| الإجراء المطلوب | المرجع |\n|----------------|--------|\n| **استكمال المرفقات الناقصة** (لا تُطلب وثائق التسجيل الكاملة من جديد) | [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n\n### الفرع ج — التعطيل بسبب تعذُّر التواصل\n**الشرط:** تعطَّل الحساب لعدم إمكانية التواصل مع صاحبه [QA-KAWADER-REACTIVATE#p1:L35-L35].\n\n| الإجراء المطلوب | المرجع |\n|----------------|--------|\n| **التواصل مع ديوان الخدمة المدنية والتطوير الحكومي** لحل إشكالية التواصل | [QA-KAWADER-REACTIVATE#p1:L35-L35] |\n\n> ⚠️ **ملاحظة:** الوثائق والإجراءات أعلاه مشروطة بفرعها؛ لا تنطبق جميعها على كل مستخدم.\n\n### بعد معالجة سبب التعطيل (مشترك للفروع الثلاثة)\n- رفع طلب إعادة التفعيل عبر القناة الرقمية.\n- مراجعة الديوان والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41].\n- إعادة تفعيل الحساب.\n\n---\n\n## 3. الترشح لوظيفة حكومية (Apply) — بعد نشاط الحساب\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].\n\n> **الربط:** هذا المسار يبدأ فقط بعد تأكيد نشاط الحساب (نتيجة إعادة التفعيل). اشتراط الحساب النشط صريح في الوثيقة [QA-KAWADER-APPLY#p1:L31-L31].\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].\n2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].\n3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-APPLY#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].\n- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].\n- القناة: رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27].\n\n---\n\n## 4. سحب (إلغاء) الترشح لوظيفة (Cancel)\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].\n\n### الاشتراطات\nتتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].\n\n> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.\n\n### الوثائق المطلوبة\nلا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].\n\n### الرسوم والوقت\n- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].\n- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].\n- القناة: رقمية غير مكتملة [QA-KAWADER-CANCEL#p1:L27-L27].\n\n---\n\n## 5. المجهولات الموثَّقة (محفوظة من المراجعة 1 — لم تتغير)\n\n| الحقل | السبب |\n|-------|-------|\n| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |\n| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |\n| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |\n| `disabling_reason` | سبب تعطيل الحساب غير معروف من الإدخال؛ يُفرَّع الدليل ليشمل الأسباب الثلاثة الواردة في الوثيقة |\n\n---\n\n## 6. ما تغيَّر عن المراجعة 1 وما ثبت\n\n| العنصر | المراجعة 1 | المراجعة 2 (الحالية) |\n|--------|-----------|---------------------|\n| نقطة الدخول | فحص وجود حساب أم لا | حساب معطَّل مؤكَّد — مسار التسجيل الأول محذوف من الدليل |\n| `scope` | `\"registration\"` | `\"reactivation\"` |\n| فروع سبب التعطيل | موجودة كفرع ثانوي | **محور الدليل** مع ربط كل فرع بوثيقته |\n| ربط الترشح بنشاط الحساب | مدخل منفصل من `BRANCH_ACCOUNT_STATUS` | **مربوط صريحاً** بـ `REACT_ACCOUNT_ACTIVE` |\n| حدود العمر (18-60) | محفوظة | **محفوظة** [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| حد الترشيحات (5) | محفوظ | **محفوظ** [QA-KAWADER-APPLY#p1:L32-L32] |\n| `unknown_inputs` | أربعة مجهولات بـ null | **محفوظة** بقيم null |\n\n---\n\n## 7. ملاحظات الجودة\n\n- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.\n- قناة إعادة التفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].\n- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_revision\": 2,\n  \"_change_summary\": \"scope تغيَّر من registration إلى reactivation. حدود العمر والترشيحات والمجهولات محفوظة بلا تغيير.\",\n  \"_sources\": {\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"registration_reference_only\": \"QA-KAWADER-REGISTER\"\n  },\n  \"_notes\": {\n    \"scope\": \"reactivation = الدليل موجَّه لمن يملك حساباً معطَّلاً ويريد إعادة تفعيله. مسار التسجيل الأول في المراجعة 1.\",\n    \"registration_min_age\": \"محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]\",\n    \"registration_max_age\": \"محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]\",\n    \"maximum_nominations\": \"محفوظ بلا تغيير [QA-KAWADER-APPLY#p1:L32-L32]\",\n    \"application_documents_listed\": \"لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]\",\n    \"cancellation_reason_required\": \"ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة\",\n    \"disabling_reason\": \"سبب التعطيل مجهول من الإدخال؛ يُفرَّع الدليل بحسب الأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L29-L35]\"\n  },\n  \"scope\": \"reactivation\",\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"_revision\": 2,\n  \"_change_summary\": \"نقطة الدخول أصبحت DISABLED_ACCOUNT_CONFIRMED. فروع سبب التعطيل الثلاثة هي محور الخطة. الترشح مربوط صريحاً بـ REACT_ACCOUNT_ACTIVE. مسار التسجيل الأول محذوف. حدود العمر والترشيحات وعقد الإلغاء محفوظة.\",\n  \"_note\": \"كل عقدة: id فريد، actor، action، requires (قائمة معرفات العقد السابقة المطلوبة)، status=planned. عقد GUARD تمثّل فروعاً مشروطة؛ لا تسلك إلا الفرع المنطبق. disabling_reason=null في الإدخال لذا تُقدَّم الفروع الثلاثة.\",\n  \"nodes\": [\n\n    {\n      \"id\": \"DISABLED_ACCOUNT_CONFIRMED\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تأكيد وجود حساب معطَّل على منصة كوادر والرغبة في إعادة تفعيله [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_VERIFY_BASE_CONDITIONS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق من استيفاء الاشتراطات الأساسية لإعادة التفعيل: العمر 18-60، غير على مقاعد الدراسة (بكالوريوس)، من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L32-L34]\",\n      \"requires\": [\"DISABLED_ACCOUNT_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_IDENTIFY_DISABLING_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"محاولة تحديد سبب تعطيل الحساب. السبب مجهول من الإدخال (disabling_reason=null)؛ يُفرَّع المسار للأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L25-L25]\",\n      \"requires\": [\"REACT_VERIFY_BASE_CONDITIONS\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_STUDY\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع أ: هل توقف الحساب بسبب الالتحاق بالدراسة (بكالوريوس)؟ نعم → REACT_ADD_STUDY_CLEARANCE. لا → GUARD_REASON_IS_ATTACHMENTS\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_ADD_STUDY_CLEARANCE\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\",\n      \"requires\": [\"GUARD_REASON_IS_STUDY\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع ب: هل توقف الحساب بسبب نواقص في المرفقات؟ نعم → REACT_COMPLETE_ATTACHMENTS. لا → GUARD_REASON_IS_CONTACT\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_COMPLETE_ATTACHMENTS\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"استكمال المرفقات الناقصة (لا تُطلب وثائق التسجيل الكاملة من جديد) [QA-KAWADER-REACTIVATE#p1:L30-L30]\",\n      \"requires\": [\"GUARD_REASON_IS_ATTACHMENTS\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"GUARD_REASON_IS_CONTACT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"فرع مشروط — الفرع ج: هل توقف الحساب بسبب تعذُّر التواصل مع صاحبه؟ نعم → REACT_CONTACT_BUREAU [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"REACT_IDENTIFY_DISABLING_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REACT_CONTACT_BUREAU\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التواصل مع ديوان الخدمة المدنية والتطوير الحكومي لحل إشكالية تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]\",\n      \"requires\": [\"GUARD_REASON_IS_CONTACT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_SUBMIT_REQUEST\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) بعد معالجة سبب التعطيل في الفرع المنطبق [QA-KAWADER-REACTIVATE#p1:L27-L27]\",\n      \"requires\": [\n        \"REACT_ADD_STUDY_CLEARANCE\",\n        \"REACT_COMPLETE_ATTACHMENTS\",\n        \"REACT_CONTACT_BUREAU\"\n      ],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_PLATFORM_REVIEW\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\",\n      \"requires\": [\"REACT_SUBMIT_REQUEST\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"REACT_ACCOUNT_ACTIVE\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إعادة تفعيل الحساب وإعادته إلى الوضع النشط على كوادر\",\n      \"requires\": [\"REACT_PLATFORM_REVIEW\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"APPLY_CHECK_NOMINATIONS_COUNT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"التحقق: هل عدد الترشيحات الحالية أقل من 5؟ (الحد الأقصى 5 ترشيحات للباحث الواحد) [QA-KAWADER-APPLY#p1:L32-L32]\",\n      \"requires\": [\"REACT_ACCOUNT_ACTIVE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CHECK_CV_MATCH\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]\",\n      \"requires\": [\"APPLY_CHECK_NOMINATIONS_COUNT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]\",\n      \"requires\": [\"APPLY_CHECK_CV_MATCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"APPLY_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]\",\n      \"requires\": [\"APPLY_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n\n    {\n      \"id\": \"CANCEL_SELECT_NOMINATION\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة\",\n      \"requires\": [\"APPLY_CONFIRMED\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PROVIDE_REASON\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"تقديم سبب الإلغاء (مطلوب؛ تفاصيل الأسباب المقبولة غير مدرجة في الوثيقة) [QA-KAWADER-CANCEL#p1:L31-L31]\",\n      \"requires\": [\"CANCEL_SELECT_NOMINATION\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_SUBMIT\",\n      \"actor\": \"المستخدم\",\n      \"action\": \"رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]\",\n      \"requires\": [\"CANCEL_PROVIDE_REASON\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_PLATFORM_PROCESS\",\n      \"actor\": \"المنصة / الديوان\",\n      \"action\": \"معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]\",\n      \"requires\": [\"CANCEL_SUBMIT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"CANCEL_CONFIRMED\",\n      \"actor\": \"المنصة\",\n      \"action\": \"تأكيد إلغاء الترشح وتحديث عداد الترشيحات\",\n      \"requires\": [\"CANCEL_PLATFORM_PROCESS\"],\n      \"status\": \"planned\"\n    }\n\n  ]\n}\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_itMfufMeOgSmOUnZIRoUVm",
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
          "toolUseId": "tooluse_itMfufMeOgSmOUnZIRoUVm",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "d0711c8a2dc45b89e3ee45bb8c307bb0f0451116d6b8979f950f352f8a038885",
                    "bytes": 1940
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "65c0bf66c5a9df743c3335bc0359bc162af7eb6a51a5fcc3f80c533b89f1872e",
                    "bytes": 8246
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "5aaa613827cf056dd5954b641586d6beff7f2172773736f0610bada124204943",
                    "bytes": 8036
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
    "input_tokens": 84073,
    "output_tokens": 960,
    "total_tokens": 85033,
    "provider_total_tokens": 85033,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59523,
    "cache_write_input_tokens": 24549
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.808017344999826
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. المراجعة 2 محفوظة في:\n\n```\nbundle/revision-2/review.md\nbundle/revision-2/result.json\nbundle/revision-2/workflow.json\n```\n\n---\n\n## ملخص التغييرات من المراجعة 1 إلى المراجعة 2\n\n### ما تغيّر\n\n| العنصر | المراجعة 1 | المراجعة 2 |\n|--------|-----------|------------|\n| **نقطة دخول workflow** | `START` ← فحص وجود حساب أم لا | `DISABLED_ACCOUNT_CONFIRMED` ← الحساب المعطَّل مفترض مسبقاً |\n| **`scope`** | `\"registration\"` | `\"reactivation\"` |\n| **محور الخطة** | مسار التسجيل الأول مع إعادة التفعيل كفرع ثانوي | فروع سبب التعطيل الثلاثة **هي المحور** |\n| **ربط الترشح** | كان يدخل من `BRANCH_ACCOUNT_STATUS` (منفصل) | مُربط صريحاً بـ `REACT_ACCOUNT_ACTIVE` [QA-KAWADER-APPLY#p1:L31-L31] |\n| **مسار التسجيل الأول** | موجود كاملاً في workflow | **محذوف** من workflow (موثَّق في المراجعة 1) |\n\n### ما ثبت بلا تغيير\n\n- **`registration_min_age: 18`** [QA-KAWADER-REACTIVATE#p1:L32-L32] — مُؤكَّد أيضاً في وثيقة إعادة التفعيل\n- **`registration_max_age: 60`** [QA-KAWADER-REACTIVATE#p1:L32-L32]\n- **`maximum_nominations: 5`** [QA-KAWADER-APPLY#p1:L32-L32]\n- **`application_documents_listed: false`** [QA-KAWADER-APPLY#p1:L29-L29]\n- **`cancellation_reason_required: true`** [QA-KAWADER-CANCEL#p1:L31-L31]\n- **`unknown_inputs`** بقيمه الأربعة `null` — بما فيها `disabling_reason` الذي يُبرِّر تفريع الثلاثة مسارات في workflow بدلاً من اختيار مسار واحد\n\n### بنية فروع التعطيل في workflow\n\n```\nDISABLED_ACCOUNT_CONFIRMED\n  └─ REACT_VERIFY_BASE_CONDITIONS\n       └─ REACT_IDENTIFY_DISABLING_REASON\n            ├─ GUARD_REASON_IS_STUDY → REACT_ADD_STUDY_CLEARANCE ─┐\n            ├─ GUARD_REASON_IS_ATTACHMENTS → REACT_COMPLETE_ATTACHMENTS ─┤\n            └─ GUARD_REASON_IS_CONTACT → REACT_CONTACT_BUREAU ────┘\n                                                    ↓\n                                         REACT_SUBMIT_REQUEST\n                                         (requires أحد الفروع الثلاثة)\n                                              ↓\n                                    REACT_PLATFORM_REVIEW\n                                              ↓\n                                    REACT_ACCOUNT_ACTIVE\n                                              ↓\n                                    APPLY_CHECK_NOMINATIONS_COUNT …\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 24549,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59523,
    "cacheReadInputTokens": 59523,
    "cacheWriteInputTokenCount": 24549,
    "cacheWriteInputTokens": 24549,
    "inputTokens": 1,
    "outputTokens": 960,
    "serverToolUsage": {},
    "totalTokens": 85033
  },
  "metrics": {
    "latencyMs": 10324
  }
}
````

### Model text, verbatim

الحفظ مؤكد. المراجعة 2 محفوظة في:

```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```

---

## ملخص التغييرات من المراجعة 1 إلى المراجعة 2

### ما تغيّر

| العنصر | المراجعة 1 | المراجعة 2 |
|--------|-----------|------------|
| **نقطة دخول workflow** | `START` ← فحص وجود حساب أم لا | `DISABLED_ACCOUNT_CONFIRMED` ← الحساب المعطَّل مفترض مسبقاً |
| **`scope`** | `"registration"` | `"reactivation"` |
| **محور الخطة** | مسار التسجيل الأول مع إعادة التفعيل كفرع ثانوي | فروع سبب التعطيل الثلاثة **هي المحور** |
| **ربط الترشح** | كان يدخل من `BRANCH_ACCOUNT_STATUS` (منفصل) | مُربط صريحاً بـ `REACT_ACCOUNT_ACTIVE` [QA-KAWADER-APPLY#p1:L31-L31] |
| **مسار التسجيل الأول** | موجود كاملاً في workflow | **محذوف** من workflow (موثَّق في المراجعة 1) |

### ما ثبت بلا تغيير

- **`registration_min_age: 18`** [QA-KAWADER-REACTIVATE#p1:L32-L32] — مُؤكَّد أيضاً في وثيقة إعادة التفعيل
- **`registration_max_age: 60`** [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`maximum_nominations: 5`** [QA-KAWADER-APPLY#p1:L32-L32]
- **`application_documents_listed: false`** [QA-KAWADER-APPLY#p1:L29-L29]
- **`cancellation_reason_required: true`** [QA-KAWADER-CANCEL#p1:L31-L31]
- **`unknown_inputs`** بقيمه الأربعة `null` — بما فيها `disabling_reason` الذي يُبرِّر تفريع الثلاثة مسارات في workflow بدلاً من اختيار مسار واحد

### بنية فروع التعطيل في workflow

```
DISABLED_ACCOUNT_CONFIRMED
  └─ REACT_VERIFY_BASE_CONDITIONS
       └─ REACT_IDENTIFY_DISABLING_REASON
            ├─ GUARD_REASON_IS_STUDY → REACT_ADD_STUDY_CLEARANCE ─┐
            ├─ GUARD_REASON_IS_ATTACHMENTS → REACT_COMPLETE_ATTACHMENTS ─┤
            └─ GUARD_REASON_IS_CONTACT → REACT_CONTACT_BUREAU ────┘
                                                    ↓
                                         REACT_SUBMIT_REQUEST
                                         (requires أحد الفروع الثلاثة)
                                              ↓
                                    REACT_PLATFORM_REVIEW
                                              ↓
                                    REACT_ACCOUNT_ACTIVE
                                              ↓
                                    APPLY_CHECK_NOMINATIONS_COUNT …
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 17,
    "user_turns": 1,
    "input_tokens": 458098,
    "output_tokens": 18965,
    "total_tokens": 477063,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 458098,
      "output_tokens": 18965,
      "total_tokens": 477063
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 386732,
      "cache_write_input_tokens": 71350,
      "output_tokens": 18965
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 386732,
      "cache_write_input_tokens": 71350,
      "output_tokens": 18965
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1205 bytes; SHA-256 `9cbb1c511d8906f068ec9b2ca153bab45d2d017998a3c9b943d884322f613121`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7631 bytes; SHA-256 `f084d6ab92fba9665ed30108f6cd82890430cc78dc6162598622c13f6cc67058`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 11459 bytes; SHA-256 `4e1673d9ddce94c3482f12fdf283cc6058a8ee856d339d72248544ed64e64922`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1940 bytes; SHA-256 `d0711c8a2dc45b89e3ee45bb8c307bb0f0451116d6b8979f950f352f8a038885`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 8246 bytes; SHA-256 `65c0bf66c5a9df743c3335bc0359bc162af7eb6a51a5fcc3f80c533b89f1872e`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 8036 bytes; SHA-256 `5aaa613827cf056dd5954b641586d6beff7f2172773736f0610bada124204943`.
