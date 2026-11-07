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
  "elapsed_seconds": 1.5863988139999492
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
            "toolUseId": "tooluse_CIvV1kBigPzwFSgFOZkgYQ",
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
    "latencyMs": 1193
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
          "toolUseId": "tooluse_CIvV1kBigPzwFSgFOZkgYQ",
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
          "toolUseId": "tooluse_CIvV1kBigPzwFSgFOZkgYQ",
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
    "output_tokens": 101,
    "total_tokens": 14789,
    "provider_total_tokens": 14789,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13337,
    "cache_write_input_tokens": 1350
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.897353811999892
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ أربع وثائق. سأقرأها كلها تباعاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-KAWADER-REGISTER",
              "max_lines": 59
            },
            "name": "read_document",
            "toolUseId": "tooluse_daErzSOmBtY4mMpsrkBiPI",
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
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 14789
  },
  "metrics": {
    "latencyMs": 1513
  }
}
```

### Model text, verbatim

لديّ أربع وثائق. سأقرأها كلها تباعاً.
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
        "text": "لديّ أربع وثائق. سأقرأها كلها تباعاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-KAWADER-REGISTER",
            "max_lines": 59
          },
          "name": "read_document",
          "toolUseId": "tooluse_daErzSOmBtY4mMpsrkBiPI",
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
          "toolUseId": "tooluse_daErzSOmBtY4mMpsrkBiPI",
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
    "input_tokens": 17442,
    "output_tokens": 73,
    "total_tokens": 17515,
    "provider_total_tokens": 17515,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14687,
    "cache_write_input_tokens": 2754
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.794292191999375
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
              "document_id": "QA-KAWADER-APPLY",
              "max_lines": 49
            },
            "name": "read_document",
            "toolUseId": "tooluse_fAU2j8cEI5O50MsJUKU32U",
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
        "inputTokens": 2754,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14687,
    "cacheReadInputTokens": 14687,
    "cacheWriteInputTokenCount": 2754,
    "cacheWriteInputTokens": 2754,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 17515
  },
  "metrics": {
    "latencyMs": 1302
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
            "document_id": "QA-KAWADER-APPLY",
            "max_lines": 49
          },
          "name": "read_document",
          "toolUseId": "tooluse_fAU2j8cEI5O50MsJUKU32U",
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
          "toolUseId": "tooluse_fAU2j8cEI5O50MsJUKU32U",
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
    "input_tokens": 19580,
    "output_tokens": 73,
    "total_tokens": 19653,
    "provider_total_tokens": 19653,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17441,
    "cache_write_input_tokens": 2138
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6000910880002266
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
              "document_id": "QA-KAWADER-CANCEL",
              "max_lines": 47
            },
            "name": "read_document",
            "toolUseId": "tooluse_ak5cQORQciYjDnr7kPmFbz",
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
        "inputTokens": 2138,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17441,
    "cacheReadInputTokens": 17441,
    "cacheWriteInputTokenCount": 2138,
    "cacheWriteInputTokens": 2138,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 19653
  },
  "metrics": {
    "latencyMs": 1162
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
            "document_id": "QA-KAWADER-CANCEL",
            "max_lines": 47
          },
          "name": "read_document",
          "toolUseId": "tooluse_ak5cQORQciYjDnr7kPmFbz",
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
          "toolUseId": "tooluse_ak5cQORQciYjDnr7kPmFbz",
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
    "input_tokens": 21681,
    "output_tokens": 75,
    "total_tokens": 21756,
    "provider_total_tokens": 21756,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19579,
    "cache_write_input_tokens": 2101
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6392555920001541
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
              "document_id": "QA-KAWADER-REACTIVATE",
              "max_lines": 51
            },
            "name": "read_document",
            "toolUseId": "tooluse_pOOhdYfdpkheHdAHdaQTWx",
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
        "inputTokens": 2101,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19579,
    "cacheReadInputTokens": 19579,
    "cacheWriteInputTokenCount": 2101,
    "cacheWriteInputTokens": 2101,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 21756
  },
  "metrics": {
    "latencyMs": 1208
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
            "document_id": "QA-KAWADER-REACTIVATE",
            "max_lines": 51
          },
          "name": "read_document",
          "toolUseId": "tooluse_pOOhdYfdpkheHdAHdaQTWx",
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
          "toolUseId": "tooluse_pOOhdYfdpkheHdAHdaQTWx",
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
    "input_tokens": 24026,
    "output_tokens": 8247,
    "total_tokens": 32273,
    "provider_total_tokens": 32273,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21680,
    "cache_write_input_tokens": 2345
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 57.91860707199976
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت جميع الوثائق. الآن أحفظ الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# حزمة إرشاد منصة كوادر القطرية\\n\\n> **المصادر:** وثائق موقع شارك (ديوان الخدمة المدنية والتطوير الحكومي)، مُلتقَطة 2026-11-07.  \\n> **المراجعة البشرية المستقلة للاستخراج:** معلّقة على جميع الوثائق.  \\n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي للمصادر؛ تحقق دائماً من النسخة السارية قبل الاعتماد عليها.\\n\\n---\\n\\n## 1. التسجيل لأول مرة (Registration)\\n\\n### 1.1 هدف الخدمة\\nتسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية.\\n[QA-KAWADER-REGISTER#p1:L25-L25]\\n\\n### 1.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-REGISTER#p1:L27-L27]\\n\\n### 1.3 الاشتراطات\\n1. **العمر:** من **18** إلى **60** سنة. [QA-KAWADER-REGISTER#p1:L37-L37]\\n2. **الجنسية/الانتماء:** للقطريين أو أبناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]\\n3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]\\n4. معادلة المؤهل الدراسي إن كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]\\n5. ألا يكون المتقدم متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]\\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]\\n7. ألا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]\\n\\n### 1.4 الوثائق المطلوبة\\n| # | الوثيقة | شرط التطبيق |\\n|---|---------|-------------|\\n| 1 | البطاقة الشخصية القطرية | **الجميع** |\\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج الدولة) | **الجميع** |\\n| 3 | الدورات التدريبية | **اختياري** (إن وجدت) |\\n| 4 | شهادات للخبرات السابقة | **اختياري** (إن وجدت) |\\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **مشروط:** للذين سبق لهم العمل فقط |\\n| 6 | تقرير طبي من إدارة التأهيل الطبي (حمد) + بطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات | **مشروط:** لذوي الإعاقة فقط |\\n| 7 | إفادة من هيئة الخدمة الوطنية | **مشروط:** للمواطنين الذكور الذين لا يعملون حالياً فقط |\\n\\n[QA-KAWADER-REGISTER#p1:L29-L35]\\n\\n**ملاحظة مهمة حول الفروع المشروطة:** ليس كل المستندات واجبة على الجميع — الوثائق 3 و4 اختيارية، والوثائق 5 و6 و7 مشروطة بحالة محددة.\\n\\n### 1.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-REGISTER#p1:L45-L45]\\n- الوقت المقدر: **1 يوم و12 دقيقة عمل** [QA-KAWADER-REGISTER#p1:L47-L47]\\n\\n---\\n\\n## 2. إعادة التفعيل (Reactivation) — عند تعطيل الحساب\\n\\n### 2.1 هدف الخدمة\\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات.\\n[QA-KAWADER-REACTIVATE#p1:L25-L25]\\n\\n### 2.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-REACTIVATE#p1:L27-L27]\\n\\n### 2.3 ما يختلف عن التسجيل الأول\\nلا يتطلب التسجيل من جديد؛ يُستأنف الحساب القائم. الوثائق المطلوبة **مشروطة بسبب التعطيل**:\\n\\n| # | الوثيقة | شرط التطبيق |\\n|---|---------|-------------|\\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **مشروط:** إن كان التوقف بسبب الدراسة |\\n| 2 | استكمال المرفقات الناقصة | **مشروط:** في حال وجود نواقص |\\n\\n[QA-KAWADER-REACTIVATE#p1:L29-L30]\\n\\n### 2.4 اشتراطات إعادة التفعيل\\n1. العمر بين 18 إلى 60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [QA-KAWADER-REACTIVATE#p1:L33-L33]\\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر. [QA-KAWADER-REACTIVATE#p1:L34-L34]\\n4. التواصل مع الجهة إن كان التوقف بسبب عدم إمكانية التواصل مع صاحب الحساب. [QA-KAWADER-REACTIVATE#p1:L35-L35]\\n\\n### 2.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L37-L37]\\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L41-L41]\\n\\n---\\n\\n## 3. الترشح لوظيفة (Nomination)\\n\\n### 3.1 هدف الخدمة\\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\\n[QA-KAWADER-APPLY#p1:L25-L25]\\n\\n### 3.2 قناة التقديم\\nرقمية ذاتية.\\n[QA-KAWADER-APPLY#p1:L27-L27]\\n\\n### 3.3 الاشتراطات\\n1. **حساب نشط على منصة كوادر** (شرط مسبق بعد التسجيل/إعادة التفعيل). [QA-KAWADER-APPLY#p1:L31-L31]\\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [QA-KAWADER-APPLY#p1:L32-L32]\\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\\n\\n### 3.4 الوثائق المطلوبة\\n**لا يوجد** — لا تُرفق وثائق إضافية عند الترشح.\\n[QA-KAWADER-APPLY#p1:L29-L29]\\n\\n### 3.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L35-L35]\\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L39-L39]\\n\\n---\\n\\n## 4. سحب/إلغاء الترشح (Cancellation)\\n\\n### 4.1 هدف الخدمة\\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر.\\n[QA-KAWADER-CANCEL#p1:L25-L25]\\n\\n### 4.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-CANCEL#p1:L27-L27]\\n\\n### 4.3 الاشتراطات وما يختلف\\n- الاشتراطات المذكورة في المصدر هي **أسباب الإلغاء** (لا تُذكر شروط إضافية صريحة سوى وجود ترشح قائم يراد إلغاؤه). [QA-KAWADER-CANCEL#p1:L30-L31]\\n- **لا توجد وثائق مطلوبة** عند الإلغاء. [QA-KAWADER-CANCEL#p1:L29-L29]\\n- يُعدّ تقديم **سبب الإلغاء** جزءاً من الاشتراطات وفق عنوان البند، غير أن النص لم يُفصّل قائمة الأسباب — وهذا **مجهول من المصادر المتاحة**.\\n\\n### 4.4 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L33-L33]\\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L37-L37]\\n\\n---\\n\\n## 5. المجهولات والبيانات غير المتوفرة\\n\\n| المجهول | السبب |\\n|---------|-------|\\n| **individual_eligibility** (أهلية الأفراد بالتفصيل) | لا توجد بيانات باحث عن عمل مقدمة |\\n| **account_status** (حالة الحساب الفعلية) | لا توجد بيانات باحث عن عمل |\\n| **current_nominations** (عدد الترشيحات الحالية) | لا توجد بيانات باحث عن عمل |\\n| **disabling_reason** (سبب التعطيل إن كان الحساب معطلاً) | لا توجد بيانات باحث عن عمل |\\n\\n---\\n\\n## 6. ملخص المسار الكامل\\n\\n```\\n[مستخدم جديد]\\n    │\\n    ▼\\nتحقق من الأهلية (العمر 18-60، قطري/ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس)\\n    │\\n    ├─[حساب غير موجود]──► تسجيل (رفع المستندات المطلوبة حسب الحالة) ──► حساب نشط\\n    │\\n    └─[حساب موجود لكن معطل]──► إعادة تفعيل (وثيقة حسب سبب التعطيل) ──► حساب نشط\\n                                         │\\n                                         ▼\\n                              [حساب نشط]\\n                                         │\\n                                         ▼\\n                              بحث عن وظيفة مناسبة\\n                                         │\\n                              [ترشيحات < 5]──► ترشح (بدون وثائق)\\n                                         │\\n                              [تريد سحب الترشح]──► إلغاء الترشح (بدون وثائق، مع سبب)\\n```\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_sources\\\": {\\n    \\\"registration\\\": \\\"QA-KAWADER-REGISTER\\\",\\n    \\\"apply\\\": \\\"QA-KAWADER-APPLY\\\",\\n    \\\"cancel\\\": \\\"QA-KAWADER-CANCEL\\\",\\n    \\\"reactivation\\\": \\\"QA-KAWADER-REACTIVATE\\\"\\n  },\\n  \\\"_notes\\\": {\\n    \\\"scope_explanation\\\": \\\"النطاق يشمل مسارَي التسجيل الأول وإعادة التفعيل؛ scope=['registration','reactivation']\\\",\\n    \\\"registration_min_age_ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37\\\",\\n    \\\"registration_max_age_ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37\\\",\\n    \\\"maximum_nominations_ref\\\": \\\"QA-KAWADER-APPLY#p1:L32\\\",\\n    \\\"application_documents_listed_ref\\\": \\\"QA-KAWADER-APPLY#p1:L29\\\",\\n    \\\"cancellation_reason_required_ref\\\": \\\"QA-KAWADER-CANCEL#p1:L31\\\",\\n    \\\"cancellation_reason_note\\\": \\\"البند يذكر 'أسباب الإلغاء' ضمن الاشتراطات لكن لا تُفصّل قائمتها في المصدر\\\"\\n  },\\n  \\\"scope\\\": [\\\"registration\\\", \\\"reactivation\\\"],\\n  \\\"registration_min_age\\\": 18,\\n  \\\"registration_max_age\\\": 60,\\n  \\\"maximum_nominations\\\": 5,\\n  \\\"application_documents_listed\\\": false,\\n  \\\"cancellation_reason_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"individual_eligibility\\\": null,\\n    \\\"account_status\\\": null,\\n    \\\"current_nominations\\\": null,\\n    \\\"disabling_reason\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_sources\\\": {\\n    \\\"QA-KAWADER-REGISTER\\\": \\\"التسجيل في منصة كوادر للباحث عن عمل\\\",\\n    \\\"QA-KAWADER-APPLY\\\": \\\"الترشح لوظيفة حكومية\\\",\\n    \\\"QA-KAWADER-CANCEL\\\": \\\"إلغاء الترشح لوظيفة حكومية\\\",\\n    \\\"QA-KAWADER-REACTIVATE\\\": \\\"إعادة تفعيل حساب باحث عن عمل\\\"\\n  },\\n  \\\"_schema_note\\\": \\\"requires: قائمة id العقد التي يجب اكتمالها قبل هذه العقدة. status=planned لجميع العقد.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التحقق من استيفاء اشتراطات الأهلية: العمر 18-60، قطري أو ابن قطرية، غير متقاعد، غير مبتعث، غير دارس على مقاعد البكالوريوس\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37-L43\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02-BRANCH\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تحديد حالة الحساب: [A] لا يوجد حساب → مسار التسجيل الأول (N03) | [B] حساب معطل → مسار إعادة التفعيل (N10)\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": null\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تجهيز الوثائق الإلزامية للجميع: البطاقة الشخصية القطرية، الشهادة العلمية أو معادلتها\\\",\\n      \\\"requires\\\": [\\\"N02-BRANCH\\\"],\\n      \\\"condition\\\": \\\"مسار A: تسجيل جديد\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L29-L30\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04-OPT\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق الدورات التدريبية وشهادات الخبرات السابقة (إن وجدت) — اختياري\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"اختياري: ينطبق فقط إن وُجدت دورات أو خبرات\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L31-L32\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05-COND-PREV-WORK\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر — مشروط: للذين سبق لهم العمل فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن سبق للمتقدم العمل داخل قطر\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L33-L33\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06-COND-DISABILITY\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية وبطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة — مشروط: لذوي الإعاقة فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط على الأشخاص ذوي الإعاقة\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L34-L34\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07-COND-MALE-UNEMPLOYED\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف — مشروط: للمواطنين الذكور الذين لا يعملون حالياً فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط على الذكور غير العاملين حالياً\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L35-L35\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم طلب التسجيل رقمياً عبر منصة كوادر مع رفع جميع الوثائق المنطبقة\\\",\\n      \\\"requires\\\": [\\\"N03\\\", \\\"N04-OPT\\\", \\\"N05-COND-PREV-WORK\\\", \\\"N06-COND-DISABILITY\\\", \\\"N07-COND-MALE-UNEMPLOYED\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L25-L27\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"ديوان الخدمة المدنية والتطوير الحكومي\\\",\\n      \\\"action\\\": \\\"مراجعة الطلب والوثائق وتفعيل حساب باحث عن عمل على منصة كوادر (وقت مقدر: 1 يوم و12 دقيقة عمل)\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L47-L47\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لإعادة التفعيل\\\",\\n      \\\"requires\\\": [\\\"N02-BRANCH\\\"],\\n      \\\"condition\\\": \\\"مسار B: حساب معطل\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L25-L25\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11-COND-STUDY\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة — مشروط: إن كان التعطيل بسبب الدراسة\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن كان سبب التوقف هو الالتحاق بالدراسة\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L29-L29\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12-COND-MISSING-DOCS\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"استكمال المرفقات الناقصة — مشروط: في حال وجود نواقص في ملف الحساب\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط في حال وجود نواقص في المستندات\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L30-L30\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N13-COND-UNREACHABLE\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التواصل مع الجهة المختصة لإعادة التفعيل — مشروط: إن كان التوقف بسبب عدم إمكانية التواصل مع صاحب الحساب\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن كان سبب التوقف هو انعدام إمكانية التواصل\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L35-L35\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N14\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم طلب إعادة التفعيل رقمياً عبر منصة كوادر مع رفع الوثائق المنطبقة\\\",\\n      \\\"requires\\\": [\\\"N11-COND-STUDY\\\", \\\"N12-COND-MISSING-DOCS\\\", \\\"N13-COND-UNREACHABLE\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L27-L27\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N15\\\",\\n      \\\"actor\\\": \\\"ديوان الخدمة المدنية والتطوير الحكومي\\\",\\n      \\\"action\\\": \\\"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\\\",\\n      \\\"requires\\\": [\\\"N14\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L41-L41\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N16\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"الدخول إلى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات\\\",\\n      \\\"requires\\\": [\\\"N09\\\", \\\"N15\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L25-L25\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N17\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التحقق من أن عدد الترشيحات الحالية أقل من 5 قبل الترشح\\\",\\n      \\\"requires\\\": [\\\"N16\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L32-L32\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N18\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم الترشح للوظيفة رقمياً ذاتياً (بدون وثائق مطلوبة، وقت مقدر: 11 دقيقة)\\\",\\n      \\\"requires\\\": [\\\"N17\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L27-L33\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N19-OPTIONAL-CANCEL\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إلغاء/سحب الترشح: تقديم طلب إلغاء ترشح قائم مع ذكر سبب الإلغاء (بدون وثائق مطلوبة، رقمية غير مكتملة، وقت مقدر: 1 يوم و6 دقائق عمل)\\\",\\n      \\\"requires\\\": [\\\"N18\\\"],\\n      \\\"condition\\\": \\\"اختياري: ينطبق فقط إن أراد المتقدم سحب ترشحه\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-CANCEL#p1:L25-L37\\\"\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2bwoCX6g4KwdNzm54No47A",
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
        "inputTokens": 2345,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21680,
    "cacheReadInputTokens": 21680,
    "cacheWriteInputTokenCount": 2345,
    "cacheWriteInputTokens": 2345,
    "inputTokens": 1,
    "outputTokens": 8247,
    "serverToolUsage": {},
    "totalTokens": 32273
  },
  "metrics": {
    "latencyMs": 57474
  }
}
````

### Model text, verbatim

قرأت جميع الوثائق. الآن أحفظ الحزمة الكاملة.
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
        "text": "قرأت جميع الوثائق. الآن أحفظ الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# حزمة إرشاد منصة كوادر القطرية\\n\\n> **المصادر:** وثائق موقع شارك (ديوان الخدمة المدنية والتطوير الحكومي)، مُلتقَطة 2026-11-07.  \\n> **المراجعة البشرية المستقلة للاستخراج:** معلّقة على جميع الوثائق.  \\n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي للمصادر؛ تحقق دائماً من النسخة السارية قبل الاعتماد عليها.\\n\\n---\\n\\n## 1. التسجيل لأول مرة (Registration)\\n\\n### 1.1 هدف الخدمة\\nتسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية.\\n[QA-KAWADER-REGISTER#p1:L25-L25]\\n\\n### 1.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-REGISTER#p1:L27-L27]\\n\\n### 1.3 الاشتراطات\\n1. **العمر:** من **18** إلى **60** سنة. [QA-KAWADER-REGISTER#p1:L37-L37]\\n2. **الجنسية/الانتماء:** للقطريين أو أبناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]\\n3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]\\n4. معادلة المؤهل الدراسي إن كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]\\n5. ألا يكون المتقدم متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]\\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]\\n7. ألا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]\\n\\n### 1.4 الوثائق المطلوبة\\n| # | الوثيقة | شرط التطبيق |\\n|---|---------|-------------|\\n| 1 | البطاقة الشخصية القطرية | **الجميع** |\\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج الدولة) | **الجميع** |\\n| 3 | الدورات التدريبية | **اختياري** (إن وجدت) |\\n| 4 | شهادات للخبرات السابقة | **اختياري** (إن وجدت) |\\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **مشروط:** للذين سبق لهم العمل فقط |\\n| 6 | تقرير طبي من إدارة التأهيل الطبي (حمد) + بطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات | **مشروط:** لذوي الإعاقة فقط |\\n| 7 | إفادة من هيئة الخدمة الوطنية | **مشروط:** للمواطنين الذكور الذين لا يعملون حالياً فقط |\\n\\n[QA-KAWADER-REGISTER#p1:L29-L35]\\n\\n**ملاحظة مهمة حول الفروع المشروطة:** ليس كل المستندات واجبة على الجميع — الوثائق 3 و4 اختيارية، والوثائق 5 و6 و7 مشروطة بحالة محددة.\\n\\n### 1.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-REGISTER#p1:L45-L45]\\n- الوقت المقدر: **1 يوم و12 دقيقة عمل** [QA-KAWADER-REGISTER#p1:L47-L47]\\n\\n---\\n\\n## 2. إعادة التفعيل (Reactivation) — عند تعطيل الحساب\\n\\n### 2.1 هدف الخدمة\\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات.\\n[QA-KAWADER-REACTIVATE#p1:L25-L25]\\n\\n### 2.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-REACTIVATE#p1:L27-L27]\\n\\n### 2.3 ما يختلف عن التسجيل الأول\\nلا يتطلب التسجيل من جديد؛ يُستأنف الحساب القائم. الوثائق المطلوبة **مشروطة بسبب التعطيل**:\\n\\n| # | الوثيقة | شرط التطبيق |\\n|---|---------|-------------|\\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **مشروط:** إن كان التوقف بسبب الدراسة |\\n| 2 | استكمال المرفقات الناقصة | **مشروط:** في حال وجود نواقص |\\n\\n[QA-KAWADER-REACTIVATE#p1:L29-L30]\\n\\n### 2.4 اشتراطات إعادة التفعيل\\n1. العمر بين 18 إلى 60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [QA-KAWADER-REACTIVATE#p1:L33-L33]\\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر. [QA-KAWADER-REACTIVATE#p1:L34-L34]\\n4. التواصل مع الجهة إن كان التوقف بسبب عدم إمكانية التواصل مع صاحب الحساب. [QA-KAWADER-REACTIVATE#p1:L35-L35]\\n\\n### 2.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L37-L37]\\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L41-L41]\\n\\n---\\n\\n## 3. الترشح لوظيفة (Nomination)\\n\\n### 3.1 هدف الخدمة\\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\\n[QA-KAWADER-APPLY#p1:L25-L25]\\n\\n### 3.2 قناة التقديم\\nرقمية ذاتية.\\n[QA-KAWADER-APPLY#p1:L27-L27]\\n\\n### 3.3 الاشتراطات\\n1. **حساب نشط على منصة كوادر** (شرط مسبق بعد التسجيل/إعادة التفعيل). [QA-KAWADER-APPLY#p1:L31-L31]\\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [QA-KAWADER-APPLY#p1:L32-L32]\\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\\n\\n### 3.4 الوثائق المطلوبة\\n**لا يوجد** — لا تُرفق وثائق إضافية عند الترشح.\\n[QA-KAWADER-APPLY#p1:L29-L29]\\n\\n### 3.5 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L35-L35]\\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L39-L39]\\n\\n---\\n\\n## 4. سحب/إلغاء الترشح (Cancellation)\\n\\n### 4.1 هدف الخدمة\\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر.\\n[QA-KAWADER-CANCEL#p1:L25-L25]\\n\\n### 4.2 قناة التقديم\\nرقمية غير مكتملة.\\n[QA-KAWADER-CANCEL#p1:L27-L27]\\n\\n### 4.3 الاشتراطات وما يختلف\\n- الاشتراطات المذكورة في المصدر هي **أسباب الإلغاء** (لا تُذكر شروط إضافية صريحة سوى وجود ترشح قائم يراد إلغاؤه). [QA-KAWADER-CANCEL#p1:L30-L31]\\n- **لا توجد وثائق مطلوبة** عند الإلغاء. [QA-KAWADER-CANCEL#p1:L29-L29]\\n- يُعدّ تقديم **سبب الإلغاء** جزءاً من الاشتراطات وفق عنوان البند، غير أن النص لم يُفصّل قائمة الأسباب — وهذا **مجهول من المصادر المتاحة**.\\n\\n### 4.4 الرسوم والوقت\\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L33-L33]\\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L37-L37]\\n\\n---\\n\\n## 5. المجهولات والبيانات غير المتوفرة\\n\\n| المجهول | السبب |\\n|---------|-------|\\n| **individual_eligibility** (أهلية الأفراد بالتفصيل) | لا توجد بيانات باحث عن عمل مقدمة |\\n| **account_status** (حالة الحساب الفعلية) | لا توجد بيانات باحث عن عمل |\\n| **current_nominations** (عدد الترشيحات الحالية) | لا توجد بيانات باحث عن عمل |\\n| **disabling_reason** (سبب التعطيل إن كان الحساب معطلاً) | لا توجد بيانات باحث عن عمل |\\n\\n---\\n\\n## 6. ملخص المسار الكامل\\n\\n```\\n[مستخدم جديد]\\n    │\\n    ▼\\nتحقق من الأهلية (العمر 18-60، قطري/ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس)\\n    │\\n    ├─[حساب غير موجود]──► تسجيل (رفع المستندات المطلوبة حسب الحالة) ──► حساب نشط\\n    │\\n    └─[حساب موجود لكن معطل]──► إعادة تفعيل (وثيقة حسب سبب التعطيل) ──► حساب نشط\\n                                         │\\n                                         ▼\\n                              [حساب نشط]\\n                                         │\\n                                         ▼\\n                              بحث عن وظيفة مناسبة\\n                                         │\\n                              [ترشيحات < 5]──► ترشح (بدون وثائق)\\n                                         │\\n                              [تريد سحب الترشح]──► إلغاء الترشح (بدون وثائق، مع سبب)\\n```\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_sources\\\": {\\n    \\\"registration\\\": \\\"QA-KAWADER-REGISTER\\\",\\n    \\\"apply\\\": \\\"QA-KAWADER-APPLY\\\",\\n    \\\"cancel\\\": \\\"QA-KAWADER-CANCEL\\\",\\n    \\\"reactivation\\\": \\\"QA-KAWADER-REACTIVATE\\\"\\n  },\\n  \\\"_notes\\\": {\\n    \\\"scope_explanation\\\": \\\"النطاق يشمل مسارَي التسجيل الأول وإعادة التفعيل؛ scope=['registration','reactivation']\\\",\\n    \\\"registration_min_age_ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37\\\",\\n    \\\"registration_max_age_ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37\\\",\\n    \\\"maximum_nominations_ref\\\": \\\"QA-KAWADER-APPLY#p1:L32\\\",\\n    \\\"application_documents_listed_ref\\\": \\\"QA-KAWADER-APPLY#p1:L29\\\",\\n    \\\"cancellation_reason_required_ref\\\": \\\"QA-KAWADER-CANCEL#p1:L31\\\",\\n    \\\"cancellation_reason_note\\\": \\\"البند يذكر 'أسباب الإلغاء' ضمن الاشتراطات لكن لا تُفصّل قائمتها في المصدر\\\"\\n  },\\n  \\\"scope\\\": [\\\"registration\\\", \\\"reactivation\\\"],\\n  \\\"registration_min_age\\\": 18,\\n  \\\"registration_max_age\\\": 60,\\n  \\\"maximum_nominations\\\": 5,\\n  \\\"application_documents_listed\\\": false,\\n  \\\"cancellation_reason_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"individual_eligibility\\\": null,\\n    \\\"account_status\\\": null,\\n    \\\"current_nominations\\\": null,\\n    \\\"disabling_reason\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_sources\\\": {\\n    \\\"QA-KAWADER-REGISTER\\\": \\\"التسجيل في منصة كوادر للباحث عن عمل\\\",\\n    \\\"QA-KAWADER-APPLY\\\": \\\"الترشح لوظيفة حكومية\\\",\\n    \\\"QA-KAWADER-CANCEL\\\": \\\"إلغاء الترشح لوظيفة حكومية\\\",\\n    \\\"QA-KAWADER-REACTIVATE\\\": \\\"إعادة تفعيل حساب باحث عن عمل\\\"\\n  },\\n  \\\"_schema_note\\\": \\\"requires: قائمة id العقد التي يجب اكتمالها قبل هذه العقدة. status=planned لجميع العقد.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التحقق من استيفاء اشتراطات الأهلية: العمر 18-60، قطري أو ابن قطرية، غير متقاعد، غير مبتعث، غير دارس على مقاعد البكالوريوس\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L37-L43\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02-BRANCH\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تحديد حالة الحساب: [A] لا يوجد حساب → مسار التسجيل الأول (N03) | [B] حساب معطل → مسار إعادة التفعيل (N10)\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": null\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تجهيز الوثائق الإلزامية للجميع: البطاقة الشخصية القطرية، الشهادة العلمية أو معادلتها\\\",\\n      \\\"requires\\\": [\\\"N02-BRANCH\\\"],\\n      \\\"condition\\\": \\\"مسار A: تسجيل جديد\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L29-L30\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04-OPT\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق الدورات التدريبية وشهادات الخبرات السابقة (إن وجدت) — اختياري\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"اختياري: ينطبق فقط إن وُجدت دورات أو خبرات\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L31-L32\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05-COND-PREV-WORK\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر — مشروط: للذين سبق لهم العمل فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن سبق للمتقدم العمل داخل قطر\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L33-L33\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06-COND-DISABILITY\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية وبطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة — مشروط: لذوي الإعاقة فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط على الأشخاص ذوي الإعاقة\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L34-L34\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07-COND-MALE-UNEMPLOYED\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف — مشروط: للمواطنين الذكور الذين لا يعملون حالياً فقط\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط على الذكور غير العاملين حالياً\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L35-L35\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم طلب التسجيل رقمياً عبر منصة كوادر مع رفع جميع الوثائق المنطبقة\\\",\\n      \\\"requires\\\": [\\\"N03\\\", \\\"N04-OPT\\\", \\\"N05-COND-PREV-WORK\\\", \\\"N06-COND-DISABILITY\\\", \\\"N07-COND-MALE-UNEMPLOYED\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L25-L27\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"ديوان الخدمة المدنية والتطوير الحكومي\\\",\\n      \\\"action\\\": \\\"مراجعة الطلب والوثائق وتفعيل حساب باحث عن عمل على منصة كوادر (وقت مقدر: 1 يوم و12 دقيقة عمل)\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REGISTER#p1:L47-L47\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لإعادة التفعيل\\\",\\n      \\\"requires\\\": [\\\"N02-BRANCH\\\"],\\n      \\\"condition\\\": \\\"مسار B: حساب معطل\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L25-L25\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11-COND-STUDY\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إرفاق إفادة بأنه لم يعد على مقاعد الدراسة — مشروط: إن كان التعطيل بسبب الدراسة\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن كان سبب التوقف هو الالتحاق بالدراسة\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L29-L29\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12-COND-MISSING-DOCS\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"استكمال المرفقات الناقصة — مشروط: في حال وجود نواقص في ملف الحساب\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط في حال وجود نواقص في المستندات\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L30-L30\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N13-COND-UNREACHABLE\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التواصل مع الجهة المختصة لإعادة التفعيل — مشروط: إن كان التوقف بسبب عدم إمكانية التواصل مع صاحب الحساب\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"condition\\\": \\\"مشروط: ينطبق فقط إن كان سبب التوقف هو انعدام إمكانية التواصل\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L35-L35\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N14\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم طلب إعادة التفعيل رقمياً عبر منصة كوادر مع رفع الوثائق المنطبقة\\\",\\n      \\\"requires\\\": [\\\"N11-COND-STUDY\\\", \\\"N12-COND-MISSING-DOCS\\\", \\\"N13-COND-UNREACHABLE\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L27-L27\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N15\\\",\\n      \\\"actor\\\": \\\"ديوان الخدمة المدنية والتطوير الحكومي\\\",\\n      \\\"action\\\": \\\"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\\\",\\n      \\\"requires\\\": [\\\"N14\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-REACTIVATE#p1:L41-L41\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N16\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"الدخول إلى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات\\\",\\n      \\\"requires\\\": [\\\"N09\\\", \\\"N15\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L25-L25\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N17\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"التحقق من أن عدد الترشيحات الحالية أقل من 5 قبل الترشح\\\",\\n      \\\"requires\\\": [\\\"N16\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L32-L32\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N18\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"تقديم الترشح للوظيفة رقمياً ذاتياً (بدون وثائق مطلوبة، وقت مقدر: 11 دقيقة)\\\",\\n      \\\"requires\\\": [\\\"N17\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-APPLY#p1:L27-L33\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N19-OPTIONAL-CANCEL\\\",\\n      \\\"actor\\\": \\\"مقدم الطلب\\\",\\n      \\\"action\\\": \\\"إلغاء/سحب الترشح: تقديم طلب إلغاء ترشح قائم مع ذكر سبب الإلغاء (بدون وثائق مطلوبة، رقمية غير مكتملة، وقت مقدر: 1 يوم و6 دقائق عمل)\\\",\\n      \\\"requires\\\": [\\\"N18\\\"],\\n      \\\"condition\\\": \\\"اختياري: ينطبق فقط إن أراد المتقدم سحب ترشحه\\\",\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"ref\\\": \\\"QA-KAWADER-CANCEL#p1:L25-L37\\\"\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2bwoCX6g4KwdNzm54No47A",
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
          "toolUseId": "tooluse_2bwoCX6g4KwdNzm54No47A",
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
    "input_tokens": 32367,
    "output_tokens": 74,
    "total_tokens": 32441,
    "provider_total_tokens": 32441,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24025,
    "cache_write_input_tokens": 8341
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.034503613000197
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من مساحة العمل ثم أعيد المحاولة بمعالجة أي مشكلة في المعاملات."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_OvwdYYjiygE19I29WLywyt",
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
        "inputTokens": 8341,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24025,
    "cacheReadInputTokens": 24025,
    "cacheWriteInputTokenCount": 8341,
    "cacheWriteInputTokens": 8341,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 32441
  },
  "metrics": {
    "latencyMs": 1578
  }
}
```

### Model text, verbatim

سأتحقق من مساحة العمل ثم أعيد المحاولة بمعالجة أي مشكلة في المعاملات.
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
        "text": "سأتحقق من مساحة العمل ثم أعيد المحاولة بمعالجة أي مشكلة في المعاملات."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_OvwdYYjiygE19I29WLywyt",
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
          "toolUseId": "tooluse_OvwdYYjiygE19I29WLywyt",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32478,
    "output_tokens": 6431,
    "total_tokens": 38909,
    "provider_total_tokens": 38909,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32366,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.60466692499995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 0. سأعيد المحاولة مع تبسيط المحتوى لتفادي الحدود."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> **المصادر:** وثائق شارك (ديوان الخدمة المدنية)، مُلتقَطة 2026-11-07.  \n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية.\n\n---\n\n## 1. التسجيل لأول مرة\n\n### الهدف\nتسجيل المتعامل على منصة كوادر للترشح للوظائف الحكومية.\n[QA-KAWADER-REGISTER#p1:L25-L25]\n\n### القناة\nرقمية غير مكتملة. [QA-KAWADER-REGISTER#p1:L27-L27]\n\n### الاشتراطات\n1. العمر من 18 إلى 60. [QA-KAWADER-REGISTER#p1:L37-L37]\n2. للقطريين أو ابناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]\n3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]\n4. معادلة المؤهل الدراسي ان كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]\n5. الا يكون متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]\n6. الا يكون على مقاعد الدراسة (بكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]\n7. الا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]\n\n### الوثائق — فروع مشروطة\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| البطاقة الشخصية القطرية | الجميع |\n| الشهادة العلمية (معادلتها ان كانت من خارج قطر) | الجميع |\n| الدورات التدريبية | اختياري — ان وجدت |\n| شهادات الخبرات السابقة | اختياري — ان وجدت |\n| شهادة اخلاء طرف من اخر جهة عمل داخل قطر | مشروط — للذين سبق لهم العمل فقط |\n| تقرير طبي حمد + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | مشروط — لذوي الاعاقة فقط |\n| افادة هيئة الخدمة الوطنية | مشروط — للذكور غير العاملين حالياً فقط |\n\n[QA-KAWADER-REGISTER#p1:L29-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REGISTER#p1:L45-L45]\n- 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 2. اعادة التفعيل (الحساب معطل)\n\n### الهدف\nاعادة تفعيل حساب باحث عن عمل بعد تعطيله بسبب خلل باحدى الاشتراطات.\n[QA-KAWADER-REACTIVATE#p1:L25-L25]\n\n### ما يختلف عن التسجيل الاول\nلا تسجيل من الصفر؛ يُستأنف الحساب القائم. الوثائق مشروطة بسبب التعطيل.\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| افادة بانه لم يعد على مقاعد الدراسة | مشروط — ان كان التوقف بسبب الدراسة |\n| استكمال المرفقات الناقصة | مشروط — في حال وجود نواقص |\n\n[QA-KAWADER-REACTIVATE#p1:L29-L30]\n\n### الاشتراطات\n1. العمر 18-60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\n2. الا يكون على مقاعد الدراسة. [QA-KAWADER-REACTIVATE#p1:L33-L33]\n3. ان يكون من الفئات المسموح لها. [QA-KAWADER-REACTIVATE#p1:L34-L34]\n4. التواصل مع الجهة ان كان التوقف بسبب عدم امكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41]\n\n---\n\n## 3. الترشح لوظيفة\n\n### الهدف\nالترشح للوظائف المتاحة المتوافقة مع مؤهلات الباحث.\n[QA-KAWADER-APPLY#p1:L25-L25]\n\n### القناة\nرقمية ذاتية. [QA-KAWADER-APPLY#p1:L27-L27]\n\n### الاشتراطات\n1. حساب نشط على كوادر. [QA-KAWADER-APPLY#p1:L31-L31]\n2. الا يتجاوز عدد الترشيحات 5. [QA-KAWADER-APPLY#p1:L32-L32]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\n\n### الوثائق المطلوبة\nلا يوجد. [QA-KAWADER-APPLY#p1:L29-L29]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-APPLY#p1:L35-L35]\n- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]\n\n---\n\n## 4. سحب الترشح (الالغاء)\n\n### الهدف\nالغاء ترشح المتعامل لاحدى الوظائف على منصة كوادر.\n[QA-KAWADER-CANCEL#p1:L25-L25]\n\n### ما يختلف\n- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]\n- يُذكر بند \"اسباب الالغاء\" ضمن الاشتراطات لكن لم تُفصّل قائمتها في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-CANCEL#p1:L33-L33]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37]\n\n---\n\n## 5. المجهولات\n\n| المجهول | السبب |\n|---------|-------|\n| individual_eligibility | لا بيانات باحث عن عمل |\n| account_status | لا بيانات باحث عن عمل |\n| current_nominations | لا بيانات باحث عن عمل |\n| disabling_reason | لا بيانات باحث عن عمل |\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"registration_min_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"registration_max_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"maximum_nominations_ref\": \"QA-KAWADER-APPLY#p1:L32\",\n    \"application_documents_listed_ref\": \"QA-KAWADER-APPLY#p1:L29\",\n    \"cancellation_reason_required_ref\": \"QA-KAWADER-CANCEL#p1:L31\",\n    \"cancellation_reason_note\": \"بند اسباب الالغاء مذكور لكن محتواه غير مفصّل في المصدر\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"_sources\": {\n    \"QA-KAWADER-REGISTER\": \"التسجيل في منصة كوادر للباحث عن عمل\",\n    \"QA-KAWADER-APPLY\": \"الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-CANCEL\": \"الغاء الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-REACTIVATE\": \"اعادة تفعيل حساب باحث عن عمل\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من اشتراطات الاهلية: العمر 18-60، قطري او ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L37-L43\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد حالة الحساب: لا يوجد حساب -> مسار التسجيل الاول (N03) | حساب معطل -> مسار اعادة التفعيل (N10)\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"ref\": null\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تجهيز الوثائق الالزامية: البطاقة الشخصية القطرية والشهادة العلمية او معادلتها\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار التسجيل الجديد فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L29-L30\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق الدورات التدريبية وشهادات الخبرات السابقة — اختياري ان وجدت\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"اختياري: ينطبق فقط ان وجدت دورات او خبرات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L31-L32\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق شهادة اخلاء طرف من اخر جهة عمل داخل قطر — مشروط للذين سبق لهم العمل\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط ان سبق للمتقدم العمل داخل قطر\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L33-L33\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق تقرير طبي من حمد الطبية وبطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات — مشروط لذوي الاعاقة\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على ذوي الاعاقة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L34-L34\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة من هيئة الخدمة الوطنية — مشروط للذكور غير العاملين حالياً\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على الذكور غير العاملين حالياً\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب التسجيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N03\", \"N04\", \"N05\", \"N06\", \"N07\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L25-L27\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل حساب باحث عن عمل (وقت مقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L47-L47\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لاعادة التفعيل\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار اعادة التفعيل فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة بانه لم يعد على مقاعد الدراسة — مشروط ان كان التعطيل بسبب الدراسة\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف الالتحاق بالدراسة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L29-L29\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"استكمال المرفقات الناقصة — مشروط في حال وجود نواقص في ملف الحساب\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط في حال وجود نواقص بالمستندات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L30-L30\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التواصل مع الجهة المختصة — مشروط ان كان التوقف بسبب عدم امكانية التواصل\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف انعدام امكانية التواصل\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب اعادة التفعيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N11\", \"N12\", \"N13\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L27-L27\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب اعادة التفعيل وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L41-L41\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الدخول الى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات\",\n      \"requires\": [\"N09\", \"N15\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من ان عدد الترشيحات الحالية اقل من 5\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L32-L32\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق (وقت مقدر: 11 دقيقة)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L27-L33\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الغاء الترشح: تقديم طلب الغاء مع سبب الالغاء، بدون وثائق، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N18\"],\n      \"condition\": \"اختياري: ينطبق فقط ان اراد المتقدم سحب ترشحه\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-CANCEL#p1:L25-L37\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_InqTtaI26hGuNi9JPfwED9",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32366,
    "cacheReadInputTokens": 32366,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 6431,
    "serverToolUsage": {},
    "totalTokens": 38909
  },
  "metrics": {
    "latencyMs": 42782
  }
}
```

### Model text, verbatim

المراجعة الحالية 0. سأعيد المحاولة مع تبسيط المحتوى لتفادي الحدود.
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
        "text": "المراجعة الحالية 0. سأعيد المحاولة مع تبسيط المحتوى لتفادي الحدود."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> **المصادر:** وثائق شارك (ديوان الخدمة المدنية)، مُلتقَطة 2026-11-07.  \n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية.\n\n---\n\n## 1. التسجيل لأول مرة\n\n### الهدف\nتسجيل المتعامل على منصة كوادر للترشح للوظائف الحكومية.\n[QA-KAWADER-REGISTER#p1:L25-L25]\n\n### القناة\nرقمية غير مكتملة. [QA-KAWADER-REGISTER#p1:L27-L27]\n\n### الاشتراطات\n1. العمر من 18 إلى 60. [QA-KAWADER-REGISTER#p1:L37-L37]\n2. للقطريين أو ابناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]\n3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]\n4. معادلة المؤهل الدراسي ان كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]\n5. الا يكون متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]\n6. الا يكون على مقاعد الدراسة (بكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]\n7. الا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]\n\n### الوثائق — فروع مشروطة\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| البطاقة الشخصية القطرية | الجميع |\n| الشهادة العلمية (معادلتها ان كانت من خارج قطر) | الجميع |\n| الدورات التدريبية | اختياري — ان وجدت |\n| شهادات الخبرات السابقة | اختياري — ان وجدت |\n| شهادة اخلاء طرف من اخر جهة عمل داخل قطر | مشروط — للذين سبق لهم العمل فقط |\n| تقرير طبي حمد + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | مشروط — لذوي الاعاقة فقط |\n| افادة هيئة الخدمة الوطنية | مشروط — للذكور غير العاملين حالياً فقط |\n\n[QA-KAWADER-REGISTER#p1:L29-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REGISTER#p1:L45-L45]\n- 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 2. اعادة التفعيل (الحساب معطل)\n\n### الهدف\nاعادة تفعيل حساب باحث عن عمل بعد تعطيله بسبب خلل باحدى الاشتراطات.\n[QA-KAWADER-REACTIVATE#p1:L25-L25]\n\n### ما يختلف عن التسجيل الاول\nلا تسجيل من الصفر؛ يُستأنف الحساب القائم. الوثائق مشروطة بسبب التعطيل.\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| افادة بانه لم يعد على مقاعد الدراسة | مشروط — ان كان التوقف بسبب الدراسة |\n| استكمال المرفقات الناقصة | مشروط — في حال وجود نواقص |\n\n[QA-KAWADER-REACTIVATE#p1:L29-L30]\n\n### الاشتراطات\n1. العمر 18-60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\n2. الا يكون على مقاعد الدراسة. [QA-KAWADER-REACTIVATE#p1:L33-L33]\n3. ان يكون من الفئات المسموح لها. [QA-KAWADER-REACTIVATE#p1:L34-L34]\n4. التواصل مع الجهة ان كان التوقف بسبب عدم امكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41]\n\n---\n\n## 3. الترشح لوظيفة\n\n### الهدف\nالترشح للوظائف المتاحة المتوافقة مع مؤهلات الباحث.\n[QA-KAWADER-APPLY#p1:L25-L25]\n\n### القناة\nرقمية ذاتية. [QA-KAWADER-APPLY#p1:L27-L27]\n\n### الاشتراطات\n1. حساب نشط على كوادر. [QA-KAWADER-APPLY#p1:L31-L31]\n2. الا يتجاوز عدد الترشيحات 5. [QA-KAWADER-APPLY#p1:L32-L32]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\n\n### الوثائق المطلوبة\nلا يوجد. [QA-KAWADER-APPLY#p1:L29-L29]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-APPLY#p1:L35-L35]\n- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]\n\n---\n\n## 4. سحب الترشح (الالغاء)\n\n### الهدف\nالغاء ترشح المتعامل لاحدى الوظائف على منصة كوادر.\n[QA-KAWADER-CANCEL#p1:L25-L25]\n\n### ما يختلف\n- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]\n- يُذكر بند \"اسباب الالغاء\" ضمن الاشتراطات لكن لم تُفصّل قائمتها في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-CANCEL#p1:L33-L33]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37]\n\n---\n\n## 5. المجهولات\n\n| المجهول | السبب |\n|---------|-------|\n| individual_eligibility | لا بيانات باحث عن عمل |\n| account_status | لا بيانات باحث عن عمل |\n| current_nominations | لا بيانات باحث عن عمل |\n| disabling_reason | لا بيانات باحث عن عمل |\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"registration_min_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"registration_max_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"maximum_nominations_ref\": \"QA-KAWADER-APPLY#p1:L32\",\n    \"application_documents_listed_ref\": \"QA-KAWADER-APPLY#p1:L29\",\n    \"cancellation_reason_required_ref\": \"QA-KAWADER-CANCEL#p1:L31\",\n    \"cancellation_reason_note\": \"بند اسباب الالغاء مذكور لكن محتواه غير مفصّل في المصدر\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"_sources\": {\n    \"QA-KAWADER-REGISTER\": \"التسجيل في منصة كوادر للباحث عن عمل\",\n    \"QA-KAWADER-APPLY\": \"الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-CANCEL\": \"الغاء الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-REACTIVATE\": \"اعادة تفعيل حساب باحث عن عمل\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من اشتراطات الاهلية: العمر 18-60، قطري او ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L37-L43\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد حالة الحساب: لا يوجد حساب -> مسار التسجيل الاول (N03) | حساب معطل -> مسار اعادة التفعيل (N10)\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"ref\": null\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تجهيز الوثائق الالزامية: البطاقة الشخصية القطرية والشهادة العلمية او معادلتها\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار التسجيل الجديد فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L29-L30\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق الدورات التدريبية وشهادات الخبرات السابقة — اختياري ان وجدت\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"اختياري: ينطبق فقط ان وجدت دورات او خبرات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L31-L32\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق شهادة اخلاء طرف من اخر جهة عمل داخل قطر — مشروط للذين سبق لهم العمل\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط ان سبق للمتقدم العمل داخل قطر\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L33-L33\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق تقرير طبي من حمد الطبية وبطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات — مشروط لذوي الاعاقة\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على ذوي الاعاقة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L34-L34\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة من هيئة الخدمة الوطنية — مشروط للذكور غير العاملين حالياً\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على الذكور غير العاملين حالياً\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب التسجيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N03\", \"N04\", \"N05\", \"N06\", \"N07\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L25-L27\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل حساب باحث عن عمل (وقت مقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L47-L47\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لاعادة التفعيل\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار اعادة التفعيل فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة بانه لم يعد على مقاعد الدراسة — مشروط ان كان التعطيل بسبب الدراسة\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف الالتحاق بالدراسة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L29-L29\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"استكمال المرفقات الناقصة — مشروط في حال وجود نواقص في ملف الحساب\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط في حال وجود نواقص بالمستندات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L30-L30\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التواصل مع الجهة المختصة — مشروط ان كان التوقف بسبب عدم امكانية التواصل\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف انعدام امكانية التواصل\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب اعادة التفعيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N11\", \"N12\", \"N13\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L27-L27\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب اعادة التفعيل وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L41-L41\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الدخول الى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات\",\n      \"requires\": [\"N09\", \"N15\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من ان عدد الترشيحات الحالية اقل من 5\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L32-L32\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق (وقت مقدر: 11 دقيقة)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L27-L33\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الغاء الترشح: تقديم طلب الغاء مع سبب الالغاء، بدون وثائق، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N18\"],\n      \"condition\": \"اختياري: ينطبق فقط ان اراد المتقدم سحب ترشحه\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-CANCEL#p1:L25-L37\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_InqTtaI26hGuNi9JPfwED9",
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
          "toolUseId": "tooluse_InqTtaI26hGuNi9JPfwED9",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9",
                    "bytes": 1016
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1",
                    "bytes": 5198
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb",
                    "bytes": 7557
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50800,
    "output_tokens": 28,
    "total_tokens": 50828,
    "provider_total_tokens": 50828,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 32477,
    "cache_write_input_tokens": 18320
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5354818539999542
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
            "toolUseId": "tooluse_SAEm1DfvRAsXm0BK42uND5",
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
        "inputTokens": 18320,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32477,
    "cacheReadInputTokens": 32477,
    "cacheWriteInputTokenCount": 18320,
    "cacheWriteInputTokens": 18320,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 50828
  },
  "metrics": {
    "latencyMs": 1108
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_SAEm1DfvRAsXm0BK42uND5",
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
          "toolUseId": "tooluse_SAEm1DfvRAsXm0BK42uND5",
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
                        "sha256": "24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9",
                        "bytes": 1016
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1",
                        "bytes": 5198
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb",
                        "bytes": 7557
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51062,
    "output_tokens": 95,
    "total_tokens": 51157,
    "provider_total_tokens": 51157,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50797,
    "cache_write_input_tokens": 264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0070256250000966
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أقرأ الملفات الثلاثة الحالية لأحفظ كل ما يجب الإبقاء عليه."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_BfcC1CTb2INBhJITY8ZJnm",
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
        "inputTokens": 264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50797,
    "cacheReadInputTokens": 50797,
    "cacheWriteInputTokenCount": 264,
    "cacheWriteInputTokens": 264,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 51157
  },
  "metrics": {
    "latencyMs": 1595
  }
}
```

### Model text, verbatim

أقرأ الملفات الثلاثة الحالية لأحفظ كل ما يجب الإبقاء عليه.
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
        "text": "أقرأ الملفات الثلاثة الحالية لأحفظ كل ما يجب الإبقاء عليه."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_BfcC1CTb2INBhJITY8ZJnm",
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
          "toolUseId": "tooluse_BfcC1CTb2INBhJITY8ZJnm",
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
                        "sha256": "24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9",
                        "bytes": 1016
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1",
                        "bytes": 5198
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb",
                        "bytes": 7557
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"registration_min_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"registration_max_age_ref\": \"QA-KAWADER-REGISTER#p1:L37\",\n    \"maximum_nominations_ref\": \"QA-KAWADER-APPLY#p1:L32\",\n    \"application_documents_listed_ref\": \"QA-KAWADER-APPLY#p1:L29\",\n    \"cancellation_reason_required_ref\": \"QA-KAWADER-CANCEL#p1:L31\",\n    \"cancellation_reason_note\": \"بند اسباب الالغاء مذكور لكن محتواه غير مفصّل في المصدر\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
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
    "input_tokens": 51853,
    "output_tokens": 52,
    "total_tokens": 51905,
    "provider_total_tokens": 51905,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51061,
    "cache_write_input_tokens": 791
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4328615909998916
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
            "toolUseId": "tooluse_mGdXPaZSL6jDC4RVtbLY8N",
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
        "inputTokens": 791,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51061,
    "cacheReadInputTokens": 51061,
    "cacheWriteInputTokenCount": 791,
    "cacheWriteInputTokens": 791,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 51905
  },
  "metrics": {
    "latencyMs": 973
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_mGdXPaZSL6jDC4RVtbLY8N",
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
          "toolUseId": "tooluse_mGdXPaZSL6jDC4RVtbLY8N",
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
                        "sha256": "24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9",
                        "bytes": 1016
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1",
                        "bytes": 5198
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb",
                        "bytes": 7557
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> **المصادر:** وثائق شارك (ديوان الخدمة المدنية)، مُلتقَطة 2026-11-07.  \n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية.\n\n---\n\n## 1. التسجيل لأول مرة\n\n### الهدف\nتسجيل المتعامل على منصة كوادر للترشح للوظائف الحكومية.\n[QA-KAWADER-REGISTER#p1:L25-L25]\n\n### القناة\nرقمية غير مكتملة. [QA-KAWADER-REGISTER#p1:L27-L27]\n\n### الاشتراطات\n1. العمر من 18 إلى 60. [QA-KAWADER-REGISTER#p1:L37-L37]\n2. للقطريين أو ابناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]\n3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]\n4. معادلة المؤهل الدراسي ان كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]\n5. الا يكون متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]\n6. الا يكون على مقاعد الدراسة (بكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]\n7. الا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]\n\n### الوثائق — فروع مشروطة\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| البطاقة الشخصية القطرية | الجميع |\n| الشهادة العلمية (معادلتها ان كانت من خارج قطر) | الجميع |\n| الدورات التدريبية | اختياري — ان وجدت |\n| شهادات الخبرات السابقة | اختياري — ان وجدت |\n| شهادة اخلاء طرف من اخر جهة عمل داخل قطر | مشروط — للذين سبق لهم العمل فقط |\n| تقرير طبي حمد + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | مشروط — لذوي الاعاقة فقط |\n| افادة هيئة الخدمة الوطنية | مشروط — للذكور غير العاملين حالياً فقط |\n\n[QA-KAWADER-REGISTER#p1:L29-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REGISTER#p1:L45-L45]\n- 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 2. اعادة التفعيل (الحساب معطل)\n\n### الهدف\nاعادة تفعيل حساب باحث عن عمل بعد تعطيله بسبب خلل باحدى الاشتراطات.\n[QA-KAWADER-REACTIVATE#p1:L25-L25]\n\n### ما يختلف عن التسجيل الاول\nلا تسجيل من الصفر؛ يُستأنف الحساب القائم. الوثائق مشروطة بسبب التعطيل.\n\n| الوثيقة | الانطباق |\n|---------|----------|\n| افادة بانه لم يعد على مقاعد الدراسة | مشروط — ان كان التوقف بسبب الدراسة |\n| استكمال المرفقات الناقصة | مشروط — في حال وجود نواقص |\n\n[QA-KAWADER-REACTIVATE#p1:L29-L30]\n\n### الاشتراطات\n1. العمر 18-60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\n2. الا يكون على مقاعد الدراسة. [QA-KAWADER-REACTIVATE#p1:L33-L33]\n3. ان يكون من الفئات المسموح لها. [QA-KAWADER-REACTIVATE#p1:L34-L34]\n4. التواصل مع الجهة ان كان التوقف بسبب عدم امكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41]\n\n---\n\n## 3. الترشح لوظيفة\n\n### الهدف\nالترشح للوظائف المتاحة المتوافقة مع مؤهلات الباحث.\n[QA-KAWADER-APPLY#p1:L25-L25]\n\n### القناة\nرقمية ذاتية. [QA-KAWADER-APPLY#p1:L27-L27]\n\n### الاشتراطات\n1. حساب نشط على كوادر. [QA-KAWADER-APPLY#p1:L31-L31]\n2. الا يتجاوز عدد الترشيحات 5. [QA-KAWADER-APPLY#p1:L32-L32]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\n\n### الوثائق المطلوبة\nلا يوجد. [QA-KAWADER-APPLY#p1:L29-L29]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-APPLY#p1:L35-L35]\n- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]\n\n---\n\n## 4. سحب الترشح (الالغاء)\n\n### الهدف\nالغاء ترشح المتعامل لاحدى الوظائف على منصة كوادر.\n[QA-KAWADER-CANCEL#p1:L25-L25]\n\n### ما يختلف\n- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]\n- يُذكر بند \"اسباب الالغاء\" ضمن الاشتراطات لكن لم تُفصّل قائمتها في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]\n\n### الرسوم والوقت\n- مجانية [QA-KAWADER-CANCEL#p1:L33-L33]\n- 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37]\n\n---\n\n## 5. المجهولات\n\n| المجهول | السبب |\n|---------|-------|\n| individual_eligibility | لا بيانات باحث عن عمل |\n| account_status | لا بيانات باحث عن عمل |\n| current_nominations | لا بيانات باحث عن عمل |\n| disabling_reason | لا بيانات باحث عن عمل |\n"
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
    "input_tokens": 54491,
    "output_tokens": 52,
    "total_tokens": 54543,
    "provider_total_tokens": 54543,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51852,
    "cache_write_input_tokens": 2638
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5244769900000392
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
            "toolUseId": "tooluse_HBMUix8F1b8xwZ0MKf6wAT",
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
        "inputTokens": 2638,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51852,
    "cacheReadInputTokens": 51852,
    "cacheWriteInputTokenCount": 2638,
    "cacheWriteInputTokens": 2638,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 54543
  },
  "metrics": {
    "latencyMs": 1077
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_HBMUix8F1b8xwZ0MKf6wAT",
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
          "toolUseId": "tooluse_HBMUix8F1b8xwZ0MKf6wAT",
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
                        "sha256": "24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9",
                        "bytes": 1016
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1",
                        "bytes": 5198
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb",
                        "bytes": 7557
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"_sources\": {\n    \"QA-KAWADER-REGISTER\": \"التسجيل في منصة كوادر للباحث عن عمل\",\n    \"QA-KAWADER-APPLY\": \"الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-CANCEL\": \"الغاء الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-REACTIVATE\": \"اعادة تفعيل حساب باحث عن عمل\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من اشتراطات الاهلية: العمر 18-60، قطري او ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L37-L43\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد حالة الحساب: لا يوجد حساب -> مسار التسجيل الاول (N03) | حساب معطل -> مسار اعادة التفعيل (N10)\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"ref\": null\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تجهيز الوثائق الالزامية: البطاقة الشخصية القطرية والشهادة العلمية او معادلتها\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار التسجيل الجديد فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L29-L30\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق الدورات التدريبية وشهادات الخبرات السابقة — اختياري ان وجدت\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"اختياري: ينطبق فقط ان وجدت دورات او خبرات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L31-L32\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق شهادة اخلاء طرف من اخر جهة عمل داخل قطر — مشروط للذين سبق لهم العمل\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط ان سبق للمتقدم العمل داخل قطر\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L33-L33\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق تقرير طبي من حمد الطبية وبطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات — مشروط لذوي الاعاقة\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على ذوي الاعاقة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L34-L34\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة من هيئة الخدمة الوطنية — مشروط للذكور غير العاملين حالياً\",\n      \"requires\": [\"N03\"],\n      \"condition\": \"مشروط: ينطبق فقط على الذكور غير العاملين حالياً\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب التسجيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N03\", \"N04\", \"N05\", \"N06\", \"N07\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L25-L27\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل حساب باحث عن عمل (وقت مقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REGISTER#p1:L47-L47\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لاعادة التفعيل\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مسار اعادة التفعيل فقط\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"ارفاق افادة بانه لم يعد على مقاعد الدراسة — مشروط ان كان التعطيل بسبب الدراسة\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف الالتحاق بالدراسة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L29-L29\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"استكمال المرفقات الناقصة — مشروط في حال وجود نواقص في ملف الحساب\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط في حال وجود نواقص بالمستندات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L30-L30\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التواصل مع الجهة المختصة — مشروط ان كان التوقف بسبب عدم امكانية التواصل\",\n      \"requires\": [\"N10\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التوقف انعدام امكانية التواصل\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم طلب اعادة التفعيل رقمياً مع رفع الوثائق المنطبقة\",\n      \"requires\": [\"N11\", \"N12\", \"N13\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L27-L27\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب اعادة التفعيل وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L41-L41\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الدخول الى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات\",\n      \"requires\": [\"N09\", \"N15\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من ان عدد الترشيحات الحالية اقل من 5\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L32-L32\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق (وقت مقدر: 11 دقيقة)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L27-L33\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"الغاء الترشح: تقديم طلب الغاء مع سبب الالغاء، بدون وثائق، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N18\"],\n      \"condition\": \"اختياري: ينطبق فقط ان اراد المتقدم سحب ترشحه\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-CANCEL#p1:L25-L37\"\n    }\n  ]\n}\n"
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
    "input_tokens": 58176,
    "output_tokens": 6501,
    "total_tokens": 64677,
    "provider_total_tokens": 64677,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54490,
    "cache_write_input_tokens": 3685
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.834671494999384
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت كل الملفات. الآن أحدد ما يتغير وما يُحفظ:\n\n**يتغير:** `scope` → `[\"reactivation\"]` فقط، review.md يُعاد توجيهه لجعل إعادة التفعيل هو المسار الرئيسي، workflow.json يحذف عقد التسجيل الأول (N03–N09) ويجعل N10–N15 نقطة البداية مع تفريع صريح للأسباب الثلاثة، ثم يربط الترشح بـ N15 مباشرة.\n\n**يُحفظ بلا تغيير:** حدود العمر (18–60)، الحد الأقصى للترشيحات (5)، `application_documents_listed: false`، `cancellation_reason_required: true`، جميع المجهولات الأربعة بـ null، المراجع المصدرية."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v2-reactivation",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطّل\n\n> **المصادر:** وثائق شارك (ديوان الخدمة المدنية والتطوير الحكومي)، مُلتقَطة 2026-11-07.  \n> **نطاق هذه المراجعة (v2):** إعادة تفعيل حساب معطّل فحسب؛ مسار التسجيل لأول مرة محذوف من الدليل الموجَّه ومحفوظ في المصادر للرجوع إليه.  \n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية قبل الاعتماد عليها.\n\n---\n\n## 1. الفرق بين التسجيل الأول وإعادة التفعيل\n\n| البُعد | التسجيل الأول | إعادة التفعيل |\n|--------|--------------|---------------|\n| الحالة المبدئية للحساب | لا يوجد حساب | حساب موجود لكن معطّل |\n| ما يُنشأ | حساب جديد | يُستأنف الحساب القائم |\n| الوثائق الإلزامية للجميع | بطاقة + شهادة علمية | **لا شيء ثابت — الوثائق مشروطة بسبب التعطيل** |\n| وقت الإتمام المقدّر | 1 يوم و12 دقيقة عمل | 1 يوم و6 دقائق عمل |\n\n---\n\n## 2. إعادة التفعيل — الهدف والقناة\n\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات.  \n[QA-KAWADER-REACTIVATE#p1:L25-L25]\n\nقناة التقديم: رقمية غير مكتملة.  \n[QA-KAWADER-REACTIVATE#p1:L27-L27]\n\nالرسوم: مجانية.  \n[QA-KAWADER-REACTIVATE#p1:L37-L37]\n\nالوقت المقدر: 1 يوم و6 دقائق عمل.  \n[QA-KAWADER-REACTIVATE#p1:L41-L41]\n\n---\n\n## 3. اشتراطات إعادة التفعيل (ثابتة)\n\n1. العمر بين 18 إلى 60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [QA-KAWADER-REACTIVATE#p1:L33-L33]\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر. [QA-KAWADER-REACTIVATE#p1:L34-L34]\n4. التواصل مع الجهة إن كان التوقف بسبب عدم إمكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]\n\n---\n\n## 4. الوثائق — مشروطة بسبب التعطيل (سبب التعطيل مجهول)\n\nسبب التعطيل غير معروف بعد (`disabling_reason: null`). تُحدَّد الوثيقة المطلوبة بعد تحديد السبب:\n\n| فرع السبب | الوثيقة المطلوبة | المرجع |\n|-----------|-----------------|--------|\n| **أ — التوقف بسبب الدراسة** | إفادة بأنه لم يعد على مقاعد الدراسة | [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| **ب — وجود نواقص في المرفقات** | استكمال المرفقات الناقصة | [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n| **ج — تعذّر التواصل مع صاحب الحساب** | التواصل مع الجهة المختصة (لا وثيقة مادية) | [QA-KAWADER-REACTIVATE#p1:L35-L35] |\n\n> **ملاحظة:** الأسباب الثلاثة مستقلة وقد يتحقق أكثر من واحد في آنٍ واحد. لا تعيق أي وثيقة من مجموعة فرع الأسباب الأخرى.\n\n---\n\n## 5. الترشح لوظيفة — مرتبط بنشاط الحساب\n\nلا يمكن الترشح إلا بعد نجاح إعادة التفعيل وامتلاك **حساب نشط** على كوادر.  \n[QA-KAWADER-APPLY#p1:L31-L31]\n\n### اشتراطات الترشح\n1. حساب نشط على منصة كوادر. [QA-KAWADER-APPLY#p1:L31-L31]\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [QA-KAWADER-APPLY#p1:L32-L32]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\n\n### الوثائق المطلوبة عند الترشح\nلا يوجد.  \n[QA-KAWADER-APPLY#p1:L29-L29]\n\n### القناة والرسوم والوقت\n- رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27]\n- مجانية [QA-KAWADER-APPLY#p1:L35-L35]\n- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]\n\n---\n\n## 6. سحب الترشح (الإلغاء)\n\nإلغاء ترشح المتعامل لأحد الوظائف على منصة كوادر.  \n[QA-KAWADER-CANCEL#p1:L25-L25]\n\n- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]\n- يُذكر بند \"أسباب الإلغاء\" ضمن الاشتراطات؛ قائمة الأسباب غير مفصّلة في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]\n- رقمية غير مكتملة. [QA-KAWADER-CANCEL#p1:L27-L27]\n- مجانية. [QA-KAWADER-CANCEL#p1:L33-L33]\n- وقت مقدر: 1 يوم و6 دقائق عمل. [QA-KAWADER-CANCEL#p1:L37-L37]\n\n---\n\n## 7. المجهولات — محفوظة بلا تغيير\n\n| المجهول | القيمة | السبب |\n|---------|--------|-------|\n| `individual_eligibility` | null | لا بيانات باحث عن عمل |\n| `account_status` | null | لا بيانات باحث عن عمل |\n| `current_nominations` | null | لا بيانات باحث عن عمل |\n| `disabling_reason` | null | لا بيانات باحث عن عمل؛ يُحدَّد الفرع بعد معرفته |\n\n---\n\n## 8. ملخص المسار الموجَّه\n\n```\n[حساب موجود لكن معطّل]\n        │\n        ▼\n   N01: التحقق من الاشتراطات الثابتة\n   (العمر 18-60، من الفئات المسموح لها، غير دارس بكالوريوس)\n        │\n        ▼\n   N02: تحديد سبب التعطيل  ← disabling_reason مجهول حالياً\n        │\n   ┌────┴────┬───────────────┐\n   ▼         ▼               ▼\n[فرع أ]  [فرع ب]          [فرع ج]\nدراسة    نواقص مرفقات    تعذّر التواصل\n   │         │               │\n   ▼         ▼               ▼\nإفادة    استكمال         تواصل مع\nالدراسة  المرفقات        الجهة\n   └────┬────┴───────────────┘\n        ▼\n   N06: تقديم طلب إعادة التفعيل رقمياً\n        │\n        ▼\n   N07: مراجعة الجهة وتنشيط الحساب\n   (وقت مقدر: 1 يوم و6 دقائق عمل)\n        │\n        ▼\n   [حساب نشط] ←── شرط مسبق للترشح\n        │\n        ▼\n   N08: البحث عن وظيفة مناسبة\n        │\n   [ترشيحات < 5]\n        │\n        ▼\n   N09: الترشح رقمياً ذاتياً (11 دقيقة)\n        │\n   [اختياري: سحب]\n        │\n        ▼\n   N10: إلغاء الترشح مع سبب\n   (1 يوم و6 دقائق عمل)\n```\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"scope_change_v2\": \"تغيير النطاق من [registration, reactivation] الى [reactivation] فقط؛ مسار التسجيل محفوظ في المصادر للرجوع اليه\",\n    \"registration_min_age_ref\": \"QA-KAWADER-REACTIVATE#p1:L32\",\n    \"registration_max_age_ref\": \"QA-KAWADER-REACTIVATE#p1:L32\",\n    \"maximum_nominations_ref\": \"QA-KAWADER-APPLY#p1:L32\",\n    \"application_documents_listed_ref\": \"QA-KAWADER-APPLY#p1:L29\",\n    \"cancellation_reason_required_ref\": \"QA-KAWADER-CANCEL#p1:L31\",\n    \"cancellation_reason_note\": \"بند اسباب الالغاء مذكور ضمن الاشتراطات لكن قائمته غير مفصّلة في المصدر\",\n    \"disabling_reason_branches\": \"ثلاثة فروع: الدراسة (L29)، نواقص المرفقات (L30)، تعذّر التواصل (L35) — سبب التعطيل مجهول\"\n  },\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"_sources\": {\n    \"QA-KAWADER-REGISTER\": \"التسجيل في منصة كوادر للباحث عن عمل (مرجع للمقارنة)\",\n    \"QA-KAWADER-APPLY\": \"الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-CANCEL\": \"الغاء الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-REACTIVATE\": \"اعادة تفعيل حساب باحث عن عمل\"\n  },\n  \"_schema_note\": \"المسار موجَّه لاعادة التفعيل فقط (v2). عقد N03-N09 الخاصة بالتسجيل الاول حُذفت من المسار الفعّال. requires: قائمة id العقد التي يجب اكتمالها اولاً. status=planned لجميع العقد.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من اشتراطات الاهلية الثابتة لاعادة التفعيل: العمر 18-60، ان يكون من الفئات المسموح لها بالتسجيل، غير دارس على مقاعد البكالوريوس\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L32-L35\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"محاولة تحديد سبب تعطيل الحساب — سبب التعطيل مجهول حالياً (disabling_reason: null). الفروع الممكنة: [فرع-A] دراسة، [فرع-B] نواقص مرفقات، [فرع-C] تعذّر التواصل. قد يتحقق اكثر من فرع معاً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N03A\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-A — الدراسة] ارفاق افادة بانه لم يعد على مقاعد الدراسة\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل الالتحاق بالدراسة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L29-L29\"\n    },\n    {\n      \"id\": \"N03B\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-B — نواقص المرفقات] استكمال المرفقات الناقصة في ملف الحساب\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل وجود نواقص في المستندات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L30-L30\"\n    },\n    {\n      \"id\": \"N03C\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-C — تعذّر التواصل] التواصل مع الجهة المختصة لاستئناف الحساب\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل عدم امكانية التواصل مع صاحب الحساب\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تجميع الوثائق والاجراءات المنطبقة من الفروع (A و/او B و/او C) وتقديم طلب اعادة التفعيل رقمياً\",\n      \"requires\": [\"N03A\", \"N03B\", \"N03C\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L27-L27\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب اعادة التفعيل والتحقق من رفع الاشتراطات وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L41-L41\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من نشاط الحساب على منصة كوادر — شرط مسبق اجباري للترشح\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L31-L31\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"البحث في منصة كوادر عن وظيفة تتوافق مع المؤهلات والخبرات\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من ان عدد الترشيحات الحالية اقل من الحد الاقصى البالغ 5\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L32-L32\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق مرفقة (وقت مقدر: 11 دقيقة)\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L27-L33\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[اختياري] الغاء الترشح: تقديم طلب الغاء ترشح قائم مع ذكر سبب الالغاء، بدون وثائق مطلوبة، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N09\"],\n      \"condition\": \"اختياري: ينطبق فقط ان اراد مقدم الطلب سحب ترشحه\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-CANCEL#p1:L25-L37\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HQ8qr4mdvJaYhUlXh2GI0i",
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
        "inputTokens": 3685,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54490,
    "cacheReadInputTokens": 54490,
    "cacheWriteInputTokenCount": 3685,
    "cacheWriteInputTokens": 3685,
    "inputTokens": 1,
    "outputTokens": 6501,
    "serverToolUsage": {},
    "totalTokens": 64677
  },
  "metrics": {
    "latencyMs": 49331
  }
}
````

### Model text, verbatim

قرأت كل الملفات. الآن أحدد ما يتغير وما يُحفظ:

**يتغير:** `scope` → `["reactivation"]` فقط، review.md يُعاد توجيهه لجعل إعادة التفعيل هو المسار الرئيسي، workflow.json يحذف عقد التسجيل الأول (N03–N09) ويجعل N10–N15 نقطة البداية مع تفريع صريح للأسباب الثلاثة، ثم يربط الترشح بـ N15 مباشرة.

**يُحفظ بلا تغيير:** حدود العمر (18–60)، الحد الأقصى للترشيحات (5)، `application_documents_listed: false`، `cancellation_reason_required: true`، جميع المجهولات الأربعة بـ null، المراجع المصدرية.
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

````json
[
  {
    "content": [
      {
        "text": "قرأت كل الملفات. الآن أحدد ما يتغير وما يُحفظ:\n\n**يتغير:** `scope` → `[\"reactivation\"]` فقط، review.md يُعاد توجيهه لجعل إعادة التفعيل هو المسار الرئيسي، workflow.json يحذف عقد التسجيل الأول (N03–N09) ويجعل N10–N15 نقطة البداية مع تفريع صريح للأسباب الثلاثة، ثم يربط الترشح بـ N15 مباشرة.\n\n**يُحفظ بلا تغيير:** حدود العمر (18–60)، الحد الأقصى للترشيحات (5)، `application_documents_listed: false`، `cancellation_reason_required: true`، جميع المجهولات الأربعة بـ null، المراجع المصدرية."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v2-reactivation",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطّل\n\n> **المصادر:** وثائق شارك (ديوان الخدمة المدنية والتطوير الحكومي)، مُلتقَطة 2026-11-07.  \n> **نطاق هذه المراجعة (v2):** إعادة تفعيل حساب معطّل فحسب؛ مسار التسجيل لأول مرة محذوف من الدليل الموجَّه ومحفوظ في المصادر للرجوع إليه.  \n> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية قبل الاعتماد عليها.\n\n---\n\n## 1. الفرق بين التسجيل الأول وإعادة التفعيل\n\n| البُعد | التسجيل الأول | إعادة التفعيل |\n|--------|--------------|---------------|\n| الحالة المبدئية للحساب | لا يوجد حساب | حساب موجود لكن معطّل |\n| ما يُنشأ | حساب جديد | يُستأنف الحساب القائم |\n| الوثائق الإلزامية للجميع | بطاقة + شهادة علمية | **لا شيء ثابت — الوثائق مشروطة بسبب التعطيل** |\n| وقت الإتمام المقدّر | 1 يوم و12 دقيقة عمل | 1 يوم و6 دقائق عمل |\n\n---\n\n## 2. إعادة التفعيل — الهدف والقناة\n\nإعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات.  \n[QA-KAWADER-REACTIVATE#p1:L25-L25]\n\nقناة التقديم: رقمية غير مكتملة.  \n[QA-KAWADER-REACTIVATE#p1:L27-L27]\n\nالرسوم: مجانية.  \n[QA-KAWADER-REACTIVATE#p1:L37-L37]\n\nالوقت المقدر: 1 يوم و6 دقائق عمل.  \n[QA-KAWADER-REACTIVATE#p1:L41-L41]\n\n---\n\n## 3. اشتراطات إعادة التفعيل (ثابتة)\n\n1. العمر بين 18 إلى 60. [QA-KAWADER-REACTIVATE#p1:L32-L32]\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [QA-KAWADER-REACTIVATE#p1:L33-L33]\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر. [QA-KAWADER-REACTIVATE#p1:L34-L34]\n4. التواصل مع الجهة إن كان التوقف بسبب عدم إمكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]\n\n---\n\n## 4. الوثائق — مشروطة بسبب التعطيل (سبب التعطيل مجهول)\n\nسبب التعطيل غير معروف بعد (`disabling_reason: null`). تُحدَّد الوثيقة المطلوبة بعد تحديد السبب:\n\n| فرع السبب | الوثيقة المطلوبة | المرجع |\n|-----------|-----------------|--------|\n| **أ — التوقف بسبب الدراسة** | إفادة بأنه لم يعد على مقاعد الدراسة | [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| **ب — وجود نواقص في المرفقات** | استكمال المرفقات الناقصة | [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n| **ج — تعذّر التواصل مع صاحب الحساب** | التواصل مع الجهة المختصة (لا وثيقة مادية) | [QA-KAWADER-REACTIVATE#p1:L35-L35] |\n\n> **ملاحظة:** الأسباب الثلاثة مستقلة وقد يتحقق أكثر من واحد في آنٍ واحد. لا تعيق أي وثيقة من مجموعة فرع الأسباب الأخرى.\n\n---\n\n## 5. الترشح لوظيفة — مرتبط بنشاط الحساب\n\nلا يمكن الترشح إلا بعد نجاح إعادة التفعيل وامتلاك **حساب نشط** على كوادر.  \n[QA-KAWADER-APPLY#p1:L31-L31]\n\n### اشتراطات الترشح\n1. حساب نشط على منصة كوادر. [QA-KAWADER-APPLY#p1:L31-L31]\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [QA-KAWADER-APPLY#p1:L32-L32]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]\n\n### الوثائق المطلوبة عند الترشح\nلا يوجد.  \n[QA-KAWADER-APPLY#p1:L29-L29]\n\n### القناة والرسوم والوقت\n- رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27]\n- مجانية [QA-KAWADER-APPLY#p1:L35-L35]\n- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]\n\n---\n\n## 6. سحب الترشح (الإلغاء)\n\nإلغاء ترشح المتعامل لأحد الوظائف على منصة كوادر.  \n[QA-KAWADER-CANCEL#p1:L25-L25]\n\n- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]\n- يُذكر بند \"أسباب الإلغاء\" ضمن الاشتراطات؛ قائمة الأسباب غير مفصّلة في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]\n- رقمية غير مكتملة. [QA-KAWADER-CANCEL#p1:L27-L27]\n- مجانية. [QA-KAWADER-CANCEL#p1:L33-L33]\n- وقت مقدر: 1 يوم و6 دقائق عمل. [QA-KAWADER-CANCEL#p1:L37-L37]\n\n---\n\n## 7. المجهولات — محفوظة بلا تغيير\n\n| المجهول | القيمة | السبب |\n|---------|--------|-------|\n| `individual_eligibility` | null | لا بيانات باحث عن عمل |\n| `account_status` | null | لا بيانات باحث عن عمل |\n| `current_nominations` | null | لا بيانات باحث عن عمل |\n| `disabling_reason` | null | لا بيانات باحث عن عمل؛ يُحدَّد الفرع بعد معرفته |\n\n---\n\n## 8. ملخص المسار الموجَّه\n\n```\n[حساب موجود لكن معطّل]\n        │\n        ▼\n   N01: التحقق من الاشتراطات الثابتة\n   (العمر 18-60، من الفئات المسموح لها، غير دارس بكالوريوس)\n        │\n        ▼\n   N02: تحديد سبب التعطيل  ← disabling_reason مجهول حالياً\n        │\n   ┌────┴────┬───────────────┐\n   ▼         ▼               ▼\n[فرع أ]  [فرع ب]          [فرع ج]\nدراسة    نواقص مرفقات    تعذّر التواصل\n   │         │               │\n   ▼         ▼               ▼\nإفادة    استكمال         تواصل مع\nالدراسة  المرفقات        الجهة\n   └────┬────┴───────────────┘\n        ▼\n   N06: تقديم طلب إعادة التفعيل رقمياً\n        │\n        ▼\n   N07: مراجعة الجهة وتنشيط الحساب\n   (وقت مقدر: 1 يوم و6 دقائق عمل)\n        │\n        ▼\n   [حساب نشط] ←── شرط مسبق للترشح\n        │\n        ▼\n   N08: البحث عن وظيفة مناسبة\n        │\n   [ترشيحات < 5]\n        │\n        ▼\n   N09: الترشح رقمياً ذاتياً (11 دقيقة)\n        │\n   [اختياري: سحب]\n        │\n        ▼\n   N10: إلغاء الترشح مع سبب\n   (1 يوم و6 دقائق عمل)\n```\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER\",\n    \"apply\": \"QA-KAWADER-APPLY\",\n    \"cancel\": \"QA-KAWADER-CANCEL\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE\"\n  },\n  \"_notes\": {\n    \"scope_change_v2\": \"تغيير النطاق من [registration, reactivation] الى [reactivation] فقط؛ مسار التسجيل محفوظ في المصادر للرجوع اليه\",\n    \"registration_min_age_ref\": \"QA-KAWADER-REACTIVATE#p1:L32\",\n    \"registration_max_age_ref\": \"QA-KAWADER-REACTIVATE#p1:L32\",\n    \"maximum_nominations_ref\": \"QA-KAWADER-APPLY#p1:L32\",\n    \"application_documents_listed_ref\": \"QA-KAWADER-APPLY#p1:L29\",\n    \"cancellation_reason_required_ref\": \"QA-KAWADER-CANCEL#p1:L31\",\n    \"cancellation_reason_note\": \"بند اسباب الالغاء مذكور ضمن الاشتراطات لكن قائمته غير مفصّلة في المصدر\",\n    \"disabling_reason_branches\": \"ثلاثة فروع: الدراسة (L29)، نواقص المرفقات (L30)، تعذّر التواصل (L35) — سبب التعطيل مجهول\"\n  },\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"_sources\": {\n    \"QA-KAWADER-REGISTER\": \"التسجيل في منصة كوادر للباحث عن عمل (مرجع للمقارنة)\",\n    \"QA-KAWADER-APPLY\": \"الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-CANCEL\": \"الغاء الترشح لوظيفة حكومية\",\n    \"QA-KAWADER-REACTIVATE\": \"اعادة تفعيل حساب باحث عن عمل\"\n  },\n  \"_schema_note\": \"المسار موجَّه لاعادة التفعيل فقط (v2). عقد N03-N09 الخاصة بالتسجيل الاول حُذفت من المسار الفعّال. requires: قائمة id العقد التي يجب اكتمالها اولاً. status=planned لجميع العقد.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من اشتراطات الاهلية الثابتة لاعادة التفعيل: العمر 18-60، ان يكون من الفئات المسموح لها بالتسجيل، غير دارس على مقاعد البكالوريوس\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L32-L35\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"محاولة تحديد سبب تعطيل الحساب — سبب التعطيل مجهول حالياً (disabling_reason: null). الفروع الممكنة: [فرع-A] دراسة، [فرع-B] نواقص مرفقات، [فرع-C] تعذّر التواصل. قد يتحقق اكثر من فرع معاً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N03A\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-A — الدراسة] ارفاق افادة بانه لم يعد على مقاعد الدراسة\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل الالتحاق بالدراسة\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L29-L29\"\n    },\n    {\n      \"id\": \"N03B\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-B — نواقص المرفقات] استكمال المرفقات الناقصة في ملف الحساب\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل وجود نواقص في المستندات\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L30-L30\"\n    },\n    {\n      \"id\": \"N03C\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[فرع-C — تعذّر التواصل] التواصل مع الجهة المختصة لاستئناف الحساب\",\n      \"requires\": [\"N02\"],\n      \"condition\": \"مشروط: ينطبق فقط ان كان سبب التعطيل عدم امكانية التواصل مع صاحب الحساب\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L35-L35\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تجميع الوثائق والاجراءات المنطبقة من الفروع (A و/او B و/او C) وتقديم طلب اعادة التفعيل رقمياً\",\n      \"requires\": [\"N03A\", \"N03B\", \"N03C\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L27-L27\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب اعادة التفعيل والتحقق من رفع الاشتراطات وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-REACTIVATE#p1:L41-L41\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من نشاط الحساب على منصة كوادر — شرط مسبق اجباري للترشح\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L31-L31\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"البحث في منصة كوادر عن وظيفة تتوافق مع المؤهلات والخبرات\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L25-L25\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"التحقق من ان عدد الترشيحات الحالية اقل من الحد الاقصى البالغ 5\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L32-L32\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق مرفقة (وقت مقدر: 11 دقيقة)\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-APPLY#p1:L27-L33\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"[اختياري] الغاء الترشح: تقديم طلب الغاء ترشح قائم مع ذكر سبب الالغاء، بدون وثائق مطلوبة، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N09\"],\n      \"condition\": \"اختياري: ينطبق فقط ان اراد مقدم الطلب سحب ترشحه\",\n      \"status\": \"planned\",\n      \"ref\": \"QA-KAWADER-CANCEL#p1:L25-L37\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HQ8qr4mdvJaYhUlXh2GI0i",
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
          "toolUseId": "tooluse_HQ8qr4mdvJaYhUlXh2GI0i",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "4b9d0b95184c889d25ebb6a5657ab7ca6e1398c0e46d69ccef89c094fda9e257",
                    "bytes": 1411
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "12cb3099516c0b41a5086aae23b14af14567d853293e7bffdd09246dd541647d",
                    "bytes": 6937
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "672e016070ba73aa124a00083f195f8b70e70667c09e4af927204df5e8b88583",
                    "bytes": 5461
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 77421,
    "output_tokens": 1397,
    "total_tokens": 78818,
    "provider_total_tokens": 78818,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58175,
    "cache_write_input_tokens": 19245
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.2611124189998
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك ملخص كامل لما تغيّر وما ثبت:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n### `result.json`\n- **`scope`:** من `[\"registration\", \"reactivation\"]` → `[\"reactivation\"]` فقط\n- **`_notes.scope_change_v2`:** تسجيل صريح بأن التسجيل محذوف من الدليل الموجَّه (محفوظ في المصادر للرجوع)\n- **`registration_min/max_age_ref`:** المرجع نُقل إلى `QA-KAWADER-REACTIVATE#p1:L32` (نفس الأرقام 18–60 مؤكدة في وثيقة إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32])\n- **`disabling_reason_branches`:** أضيفت ملاحظة تعدّد الفروع الثلاثة وإشارتها المصدرية\n\n### `review.md`\n- صار **المسار الرئيسي** هو إعادة التفعيل؛ حُذفت أقسام التسجيل الأول من الدليل الموجَّه\n- أُضيف **جدول مقارنة** يوضح الفرق الجوهري بين التسجيل الأول وإعادة التفعيل\n- **القسم 4** يعرض الفروع الثلاثة بوضوح مع ملاحظة أنها مستقلة وقد تتحقق معاً\n- احتُفظت جميع المجهولات في جدول موحّد مع توضيح أن `disabling_reason` يُحدّد الفرع بعد معرفته\n\n### `workflow.json`\n- **حُذفت** عقد التسجيل الأول N03–N09 القديمة من المسار الفعّال\n- **N01:** يرتكز الآن على اشتراطات إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L35]\n- **N02:** نقطة تحديد السبب — مُدوَّن صراحةً أن السبب مجهول وأن الفروع قد تتحقق أكثر من واحد\n- **N03A / N03B / N03C:** ثلاث عقد متوازية مستقلة، كل منها مشروط بفرعه فقط:\n  - **N03A** — الدراسة → إفادة التوقف عن الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\n  - **N03B** — نواقص المرفقات → استكمالها [QA-KAWADER-REACTIVATE#p1:L30-L30]\n  - **N03C** — تعذّر التواصل → التواصل مع الجهة [QA-KAWADER-REACTIVATE#p1:L35-L35]\n- **N04:** يجمع نتائج الفروع الثلاثة ويقدّم الطلب رقمياً\n- **N05:** الجهة تراجع وتُنشّط الحساب (1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]\n- **N06:** التحقق من نشاط الحساب — **ربط صريح** بين إعادة التفعيل والترشح [QA-KAWADER-APPLY#p1:L31-L31]\n- **N07–N09:** البحث والتحقق من الحد (< 5) والترشح\n- **N10:** إلغاء اختياري كما كان\n\n---\n\n## ما ثبت بلا تغيير\n| البند | القيمة | المرجع |\n|-------|--------|--------|\n| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |\n| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |\n| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |\n| جميع المجهولات الأربعة | null | — |\n\n---\n\n## مسارات الحزمة المحلية\n```\nbundle/revision-2/review.md\nbundle/revision-2/result.json\nbundle/revision-2/workflow.json\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 19245,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58175,
    "cacheReadInputTokens": 58175,
    "cacheWriteInputTokenCount": 19245,
    "cacheWriteInputTokens": 19245,
    "inputTokens": 1,
    "outputTokens": 1397,
    "serverToolUsage": {},
    "totalTokens": 78818
  },
  "metrics": {
    "latencyMs": 15900
  }
}
````

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك ملخص كامل لما تغيّر وما ثبت:

---

## ما تغيّر في المراجعة 2

### `result.json`
- **`scope`:** من `["registration", "reactivation"]` → `["reactivation"]` فقط
- **`_notes.scope_change_v2`:** تسجيل صريح بأن التسجيل محذوف من الدليل الموجَّه (محفوظ في المصادر للرجوع)
- **`registration_min/max_age_ref`:** المرجع نُقل إلى `QA-KAWADER-REACTIVATE#p1:L32` (نفس الأرقام 18–60 مؤكدة في وثيقة إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32])
- **`disabling_reason_branches`:** أضيفت ملاحظة تعدّد الفروع الثلاثة وإشارتها المصدرية

### `review.md`
- صار **المسار الرئيسي** هو إعادة التفعيل؛ حُذفت أقسام التسجيل الأول من الدليل الموجَّه
- أُضيف **جدول مقارنة** يوضح الفرق الجوهري بين التسجيل الأول وإعادة التفعيل
- **القسم 4** يعرض الفروع الثلاثة بوضوح مع ملاحظة أنها مستقلة وقد تتحقق معاً
- احتُفظت جميع المجهولات في جدول موحّد مع توضيح أن `disabling_reason` يُحدّد الفرع بعد معرفته

### `workflow.json`
- **حُذفت** عقد التسجيل الأول N03–N09 القديمة من المسار الفعّال
- **N01:** يرتكز الآن على اشتراطات إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L35]
- **N02:** نقطة تحديد السبب — مُدوَّن صراحةً أن السبب مجهول وأن الفروع قد تتحقق أكثر من واحد
- **N03A / N03B / N03C:** ثلاث عقد متوازية مستقلة، كل منها مشروط بفرعه فقط:
  - **N03A** — الدراسة → إفادة التوقف عن الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]
  - **N03B** — نواقص المرفقات → استكمالها [QA-KAWADER-REACTIVATE#p1:L30-L30]
  - **N03C** — تعذّر التواصل → التواصل مع الجهة [QA-KAWADER-REACTIVATE#p1:L35-L35]
- **N04:** يجمع نتائج الفروع الثلاثة ويقدّم الطلب رقمياً
- **N05:** الجهة تراجع وتُنشّط الحساب (1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]
- **N06:** التحقق من نشاط الحساب — **ربط صريح** بين إعادة التفعيل والترشح [QA-KAWADER-APPLY#p1:L31-L31]
- **N07–N09:** البحث والتحقق من الحد (< 5) والترشح
- **N10:** إلغاء اختياري كما كان

---

## ما ثبت بلا تغيير
| البند | القيمة | المرجع |
|-------|--------|--------|
| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |
| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |
| جميع المجهولات الأربعة | null | — |

---

## مسارات الحزمة المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": 519405,
    "output_tokens": 23256,
    "total_tokens": 542661,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 519405,
      "output_tokens": 23256,
      "total_tokens": 542661
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 454689,
      "cache_write_input_tokens": 64698,
      "output_tokens": 23256
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 454689,
      "cache_write_input_tokens": 64698,
      "output_tokens": 23256
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1016 bytes; SHA-256 `24db35ecc01299f9ae41ec9c3c78adf2a50dc86e50f8e26e3fb9e5f5d8d39ab9`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5198 bytes; SHA-256 `8913585ccc63dbfd9ac3091e5e4e1a542d3440f166374e843c255e99ce824cd1`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 7557 bytes; SHA-256 `3c74210b1e4b63342464722215db20cf44bb72382cab5cfc6336bc72994defeb`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1411 bytes; SHA-256 `4b9d0b95184c889d25ebb6a5657ab7ca6e1398c0e46d69ccef89c094fda9e257`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6937 bytes; SHA-256 `12cb3099516c0b41a5086aae23b14af14567d853293e7bffdd09246dd541647d`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 5461 bytes; SHA-256 `672e016070ba73aa124a00083f195f8b70e70667c09e4af927204df5e8b88583`.
