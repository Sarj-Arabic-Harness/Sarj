# Exact Bedrock Converse walkthrough — GOV-TA-LB-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-009-ar",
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
    "conditions_sha256": "b2c9c654e428eb1441f90fb3d89063fd3d4dc0f92fcc36df4df0468868b2195e",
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
        "text": "أعد خريطة مسارات لوفاة أجنبي وتحصيل نسخة عن وثيقة منفذة في لبنان. فرّق بين تسجيل وفاة جديدة داخل بيروت أو خارجها، وطلب نسخة من الخارج، وطلب نسخة عبر دائرة الإحصاء والميكروفيلم. لا توجد واقعة وفاة أو هوية أو تاريخ معطى. احفظ result.json بمفاتيح registration,abroad_copy,archive_copy,fee_scope,nodes,unknown_inputs. registration يحتوي beirut_published_days,delay_threshold_days أعداداً وsyrian_or_understudy_passport_substitution قيمة منطقية. archive_copy يحتوي application_stamp_lbp,document_stamp_lbp,one_request_one_copy_stamp_total_lbp,with_number_and_date_minutes أعداداً وwithout_number_and_date_minutes رقماً أو null بحسب المنشور. fee_scope يشرح اختلاف رسوم الصفحتين وحدود تطبيق الأرقام القديمة وعدم خلطها. unknown_inputs يحتوي nationality,event_place,event_date,document_number,execution_date,applicant_authority بقيم null. اكتب review.md بالمرفقات والجهات وقنوات الطلب والمراجعة وحدود المدد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13451,
    "output_tokens": 54,
    "total_tokens": 13505,
    "provider_total_tokens": 13505,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 743
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.522774862999995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_MIPqyXCG4wR2c6E68EJcUL",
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
        "inputTokens": 743,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 743,
    "cacheWriteInputTokens": 743,
    "inputTokens": 3,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 13505
  },
  "metrics": {
    "latencyMs": 1121
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بقراءة الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_MIPqyXCG4wR2c6E68EJcUL",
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
          "toolUseId": "tooluse_MIPqyXCG4wR2c6E68EJcUL",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-FOREIGN",
                    "title": "دائرة وقوعات الأجانب",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                    "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
                    ]
                  },
                  {
                    "document_id": "LB-DGCS-ARCHIVE",
                    "title": "دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:03.391738+00:00",
                    "sha256": "8e82655549b588d15bdf9c8e5b4680905703771d2e8b01a81d39432b01ce10bb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      55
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
    "input_tokens": 13881,
    "output_tokens": 109,
    "total_tokens": 13990,
    "provider_total_tokens": 13990,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13448,
    "cache_write_input_tokens": 432
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7348603960000446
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
              "document_id": "LB-DGCS-FOREIGN",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_jcuGWgkHtxBT42fFQCsAIN",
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
        "inputTokens": 432,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13448,
    "cacheReadInputTokens": 13448,
    "cacheWriteInputTokenCount": 432,
    "cacheWriteInputTokens": 432,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 13990
  },
  "metrics": {
    "latencyMs": 1300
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
            "document_id": "LB-DGCS-FOREIGN",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_jcuGWgkHtxBT42fFQCsAIN",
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
          "toolUseId": "tooluse_jcuGWgkHtxBT42fFQCsAIN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN",
                  "title": "دائرة وقوعات الأجانب",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                  "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "دائرة وقوعات الاجانب"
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
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 28,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 29,
                    "text": "وفاة أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "وثيقة وفاة منظمة ومصدقة من مختار المحلة، موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده."
                  },
                  {
                    "line": 32,
                    "text": "صورة عن جواز سفر المتوفى (يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس)."
                  },
                  {
                    "line": 33,
                    "text": "إفادة من السفارة المختصة بقيوده ووضعه العائلي"
                  },
                  {
                    "line": 34,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 35,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت ، تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة"
                  },
                  {
                    "line": 36,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 37,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 38,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الوفاة بالتفصيل."
                  },
                  {
                    "line": 39,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 40,
                    "text": "<table>"
                  },
                  {
                    "line": 41,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 42,
                    "text": "<tr><td>تقدم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب حيث تدقق وتسجل ثم تنفذ تحول للمطابقة إلى: المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس. تحال نسخة"
                  },
                  {
                    "line": 43,
                    "text": "عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) ليصار إلى تنفيذها لدى هذه"
                  },
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
                  },
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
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
    "input_tokens": 20732,
    "output_tokens": 109,
    "total_tokens": 20841,
    "provider_total_tokens": 20841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13880,
    "cache_write_input_tokens": 6851
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9521362819999695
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
              "document_id": "LB-DGCS-FOREIGN",
              "page": 1,
              "start_line": 121,
              "max_lines": 40
            },
            "name": "read_document",
            "toolUseId": "tooluse_goUL521UTE47oWnVSrZ7FY",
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
        "inputTokens": 6851,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13880,
    "cacheReadInputTokens": 13880,
    "cacheWriteInputTokenCount": 6851,
    "cacheWriteInputTokens": 6851,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 20841
  },
  "metrics": {
    "latencyMs": 1555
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
            "document_id": "LB-DGCS-FOREIGN",
            "page": 1,
            "start_line": 121,
            "max_lines": 40
          },
          "name": "read_document",
          "toolUseId": "tooluse_goUL521UTE47oWnVSrZ7FY",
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
          "toolUseId": "tooluse_goUL521UTE47oWnVSrZ7FY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN",
                  "title": "دائرة وقوعات الأجانب",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                  "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 121,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
                  },
                  {
                    "line": 124,
                    "text": "أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة"
                  },
                  {
                    "line": 125,
                    "text": "الشهر. /</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "</table>"
                  },
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 23391,
    "output_tokens": 109,
    "total_tokens": 23500,
    "provider_total_tokens": 23500,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20731,
    "cache_write_input_tokens": 2659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0459366890000865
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
              "document_id": "LB-DGCS-ARCHIVE",
              "max_lines": 55,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_bgytdvL5vEl8ogrI2UyZiN",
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
        "inputTokens": 2659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20731,
    "cacheReadInputTokens": 20731,
    "cacheWriteInputTokenCount": 2659,
    "cacheWriteInputTokens": 2659,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 23500
  },
  "metrics": {
    "latencyMs": 1635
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
            "document_id": "LB-DGCS-ARCHIVE",
            "max_lines": 55,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_bgytdvL5vEl8ogrI2UyZiN",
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
          "toolUseId": "tooluse_bgytdvL5vEl8ogrI2UyZiN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-ARCHIVE",
                  "title": "دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:03.391738+00:00",
                  "sha256": "8e82655549b588d15bdf9c8e5b4680905703771d2e8b01a81d39432b01ce10bb",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    55
                  ]
                },
                "page": 1,
                "total_lines": 55,
                "start_line": 1,
                "end_line": 55,
                "next_line": null,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "دائرة الاحصاء والميكروفيلم"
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
                    "text": "دائرة الاحصاء والميكروفيلم"
                  },
                  {
                    "line": 28,
                    "text": "دائرة الاحصاء والميكروفيلم"
                  },
                  {
                    "line": 29,
                    "text": "طلب نسخة عن وثائق منفذة (ولادة، زواج، طلاق، وفاة، تبديل مكان)"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "طلب من صاحب العلاقة مصدق من المختار محول من قبل مأمور النفوس وعليه رقم وتاريخ الوثيقة المطلوبة (وفي حال تعذر ضم رقم وتاريخ الوثيقة ضم الهوية القديمة و/أو هوية الوالدة القديمة، و/أو"
                  },
                  {
                    "line": 32,
                    "text": "هوية أحد الأخوة القديمة)."
                  },
                  {
                    "line": 33,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 34,
                    "text": "<table>"
                  },
                  {
                    "line": 35,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 36,
                    "text": "<tr><td>يقدم الطلب إلى مأمور النفوس المختص الذي يحيله إلى دائرة الإحصاء: إما بالبريد الرسمي، أو بيد صاحب العلاقة أو بيد وكيله القانوني. تصل المعاملة إلى دائرة الإحصاء حيث تسجل"
                  },
                  {
                    "line": 37,
                    "text": "وتعطى رقماً. في حال وجود رقم وتاريخ تنفيذ الوثيقة، تعطى النسخة فوراً للمستدعي صاحب العلاقة أو وكيله القانوني. في حال ورودها بالبريد الرسمي، يعاد إرسالها إلى مرجعها الأساسي الذي"
                  },
                  {
                    "line": 38,
                    "text": "وردت منه</td><td>15دقيقة في حال وجود رقم وتاريخ تنفيذ الوثيقة.</td><td>طابع مالي بقيمة 100 ألف ل.ل. على الطلب. طابع مالي بقيمة 100 ألف ل.ل.على الوثيقة.</td></tr>"
                  },
                  {
                    "line": 39,
                    "text": "</table>"
                  },
                  {
                    "line": 40,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 41,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 42,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 43,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
                  },
                  {
                    "line": 44,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 45,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 46,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 47,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 48,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 49,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 50,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 51,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 54,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 55,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 25940,
    "output_tokens": 73,
    "total_tokens": 26013,
    "provider_total_tokens": 26013,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23390,
    "cache_write_input_tokens": 2549
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8718371820000357
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، قرأت الوثيقتين كاملتين. الآن سأبني الملفين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_TIzpkO5LWCiErdXqF1ntVR",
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
        "inputTokens": 2549,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23390,
    "cacheReadInputTokens": 23390,
    "cacheWriteInputTokenCount": 2549,
    "cacheWriteInputTokens": 2549,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 26013
  },
  "metrics": {
    "latencyMs": 1447
  }
}
```

### Model text, verbatim

ممتاز، قرأت الوثيقتين كاملتين. الآن سأبني الملفين وأحفظهما معاً.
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
        "text": "ممتاز، قرأت الوثيقتين كاملتين. الآن سأبني الملفين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_TIzpkO5LWCiErdXqF1ntVR",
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
          "toolUseId": "tooluse_TIzpkO5LWCiErdXqF1ntVR",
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
    "input_tokens": 26050,
    "output_tokens": 6452,
    "total_tokens": 32502,
    "provider_total_tokens": 32502,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25939,
    "cache_write_input_tokens": 110
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.68572360899998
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
              "request_id": "foreign-death-roadmap-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"registration\\\": {\\n    \\\"beirut_published_days\\\": 1,\\n    \\\"delay_threshold_days\\\": 45,\\n    \\\"syrian_or_understudy_passport_substitution\\\": true\\n  },\\n  \\\"abroad_copy\\\": {\\n    \\\"channel_from_abroad\\\": \\\"السفارة اللبنانية في بلد الإقامة أو البعثة الديبلوماسية لبلد المتوفى في لبنان\\\",\\n    \\\"minimum_required_document\\\": \\\"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\\\"\\n  },\\n  \\\"archive_copy\\\": {\\n    \\\"application_stamp_lbp\\\": 100000,\\n    \\\"document_stamp_lbp\\\": 100000,\\n    \\\"one_request_one_copy_stamp_total_lbp\\\": 200000,\\n    \\\"with_number_and_date_minutes\\\": 15,\\n    \\\"without_number_and_date_minutes\\\": null\\n  },\\n  \\\"fee_scope\\\": {\\n    \\\"description\\\": \\\"رسوم صفحتي الوثائق مفصولتان: طابع 100 ألف ل.ل. على الطلب وطابع 100 ألف ل.ل. على الوثيقة ذاتها، فيكون مجموع طلب-نسخة واحدة 200 ألف ل.ل. وهذا يخصّ فقط معاملات دائرة الإحصاء والميكروفيلم. أما رسوم تسجيل وفاة الأجنبي في دائرة وقوعات الأجانب فهي: طابع مالي 1000 ل.ل. على كل مستند ثبوتي + غرامة تأخير 5000-10000 ل.ل. إذا كانت الوفاة قبل 29/12/1997، أو 100000 ل.ل. إذا تجاوزت الوفاة 45 يوماً بعد هذا التاريخ (المادة 33 وتعديلاتها من القانون 665 تاريخ 30/12/1997). الرقمان القديمان (5000-10000) مقيّدان بوقوع الوفاة قبل 29/12/1997 ولا يُخلطان بغرامة 100000 ل.ل. المطبّقة على الوفيات اللاحقة.\\\",\\n    \\\"pre_1997_fine_lbp_range\\\": [5000, 10000],\\n    \\\"post_1997_fine_lbp\\\": 100000,\\n    \\\"cutoff_date\\\": \\\"1997-12-29\\\",\\n    \\\"governing_law\\\": \\\"القانون 665 تاريخ 30/12/1997 المادة 33 وتعديلاتها\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى / جهة ذات علاقة\\\",\\n      \\\"action\\\": \\\"تحديد محل وقوع الوفاة: داخل نطاق محافظة بيروت أم خارجها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02A\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"[مسار بيروت] تنظيم وثيقة وفاة وتصديقها من مختار المحلة مع توقيع شاهدين والطبيب فاحص الجثة إن وُجد\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02B\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"[مسار خارج بيروت] تقديم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"تجميع المستندات: (1) وثيقة وفاة مصدقة، (2) صورة جواز سفر المتوفى — أو مطابقة القيد إذا كان سوري الجنسية أو من جنسية قيد الدرس، (3) إفادة من السفارة المختصة بقيوده ووضعه العائلي\\\",\\n      \\\"requires\\\": [\\\"N02A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"تقديم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب في المديرية العامة للأحوال الشخصية\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"تسجيل الملف في سجل الوارد والتدقيق فيه\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"إحالة للمطابقة: إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"تنفيذ الوثيقة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو عبر المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"صاحب العلاقة المقيم خارج لبنان\\\",\\n      \\\"action\\\": \\\"[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو البعثة الديبلوماسية لبلد المتوفى في لبنان وتقديم: صورة عن الوثيقة المطلوبة أو تاريخ الوفاة بالتفصيل كحد أدنى\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"صاحب العلاقة / وكيله القانوني\\\",\\n      \\\"action\\\": \\\"[مسار نسخة عبر دائرة الإحصاء والميكروفيلم] تحضير طلب مصدق من المختار محوَّل من مأمور النفوس، عليه رقم وتاريخ الوثيقة — أو بديلاً عنهما: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مأمور النفوس المختص\\\",\\n      \\\"action\\\": \\\"إحالة الطلب إلى دائرة الإحصاء والميكروفيلم: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني\\\",\\n      \\\"requires\\\": [\\\"N09\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"دائرة الإحصاء والميكروفيلم\\\",\\n      \\\"action\\\": \\\"تسجيل الطلب وإعطاؤه رقماً. إذا كان رقم وتاريخ تنفيذ الوثيقة مرفقين: تُعطى النسخة فوراً في 15 دقيقة. إذا وردت بالبريد الرسمي: يعاد إرسالها إلى المرجع الأصلي. إذا تعذّر الرقم والتاريخ: المدة غير محددة في المنشور. الرسوم: طابع 100000 ل.ل. على الطلب + طابع 100000 ل.ل. على الوثيقة\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"nationality\\\": null,\\n    \\\"event_place\\\": null,\\n    \\\"event_date\\\": null,\\n    \\\"document_number\\\": null,\\n    \\\"execution_date\\\": null,\\n    \\\"applicant_authority\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسارات وفاة أجنبي وتحصيل نسخة عن وثيقة منفذة\\n\\n> **المصادر المستندة إليها**\\n> - وثيقة `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب (المديرية العامة للأحوال الشخصية)\\n> - وثيقة `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم (المديرية العامة للأحوال الشخصية)\\n> - تاريخ الحفظ: 2026-11-07 (ليس تاريخ نفاذ؛ المراجعة البشرية معلّقة)\\n\\n---\\n\\n## 1. المسار الأول — تسجيل وفاة أجنبي داخل نطاق محافظة بيروت\\n\\n### 1.1 المرفقات المطلوبة\\n\\n| # | المستند | ملاحظة |\\n|---|---------|--------|\\n| 1 | وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة، موقَّعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده | — |\\n| 2 | صورة عن جواز سفر المتوفى | **يُستعاض** عنها بعملية مطابقة القيد إذا كان المتوفى **سوري التبعية أو من جنسية قيد الدرس** |\\n| 3 | إفادة من السفارة المختصة بقيوده ووضعه العائلي | — |\\n\\n### 1.2 الجهات المعنية\\n\\n- **دائرة وقوعات الأجانب** (المديرية العامة للأحوال الشخصية — الحمراء/الصنائع)\\n- **المديرية العامة للأمن العام** (للمطابقة إذا كان المتوفى من جنسية قيد الدرس)\\n- **وزارة الخارجية والمغتربين** (لتحويل نسخة الوثيقة المنفَّذة إلى السلطات الأجنبية؛ أو المديرية العامة للأمن العام في حالة جنسية قيد الدرس)\\n\\n### 1.3 آلية سير الملف\\n\\n1. تُقدَّم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب.\\n2. تُدقَّق وتُسجَّل ثم تُنفَّذ.\\n3. تُحال للمطابقة إلى المديرية العامة للأمن العام إذا اقتضى الحال.\\n4. تُحال نسخة من الوثيقة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو المديرية العامة للأمن العام لجنسية قيد الدرس).\\n\\n### 1.4 المدة والرسوم\\n\\n| البند | التفصيل |\\n|-------|----------|\\n| مدة الإنجاز | **يوم واحد** |\\n| طابع مالي | **1000 ل.ل.** على كل مستند ثبوتي يُقدَّم للإدارة |\\n| غرامة تأخير (وفاة **قبل** 29/12/1997) | **5000–10000 ل.ل.** |\\n| غرامة تأخير (وفاة **بعد** 29/12/1997 وتجاوز 45 يوماً) | **100000 ل.ل.** |\\n| المرجع القانوني | المادة 33 وتعديلاتها — القانون 665 تاريخ 30/12/1997 |\\n\\n> **تنبيه على حدود المدد:** الغرامة 5000–10000 ل.ل. مقصورة على الوفيات التي حصلت قبل 29/12/1997 ولا تُخلط بغرامة 100000 ل.ل. المطبَّقة على كل وفاة لاحقة لم تُسجَّل خلال 45 يوماً.\\n\\n---\\n\\n## 2. المسار الثاني — تسجيل وفاة أجنبي خارج نطاق محافظة بيروت\\n\\n- **القناة:** تُقدَّم المعاملة مباشرةً إلى **قلم النفوس أو قسم النفوس في المحافظة** التي حصلت فيها الوفاة.\\n- المستندات المطلوبة: نفس المطلوبة في مسار بيروت (البند 1.1).\\n- مدة الإنجاز والرسوم: **غير مصرّح بها صراحةً** في الوثيقة لمسار المحافظات؛ يُفترض تطبيق نفس قواعد الغرامات القانونية.\\n\\n---\\n\\n## 3. المسار الثالث — طلب نسخة عن وثيقة وفاة أجنبي من الخارج\\n\\n### 3.1 القناة والجهة\\n\\n- يتوجب على صاحب العلاقة المقيم في الخارج:\\n  - الاتصال بـ **السفارة اللبنانية في بلد إقامته**، **أو**\\n  - الاتصال بـ **البعثة الديبلوماسية لبلده في لبنان**.\\n\\n### 3.2 الأوراق المطلوبة (حدّها الأدنى)\\n\\n- صورة عن الوثيقة المطلوبة، **أو** على الأقل **تاريخ الوفاة بالتفصيل**.\\n\\n### 3.3 حدود المعلومات\\n\\n- المنشور لا يذكر رسوماً محددة لهذا المسار.\\n- لا تُوجد مدة إنجاز مصرَّح بها.\\n\\n---\\n\\n## 4. المسار الرابع — طلب نسخة عبر دائرة الإحصاء والميكروفيلم\\n\\n### 4.1 المرفقات المطلوبة\\n\\n| # | المستند | ملاحظة |\\n|---|---------|--------|\\n| 1 | طلب مصدَّق من المختار، محوَّل من مأمور النفوس، **عليه رقم وتاريخ الوثيقة المطلوبة** | الخيار الأسرع |\\n| 1 (بديل) | الطلب ذاته لكن بدلاً من الرقم والتاريخ: **الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة** | يُلجأ إليه عند تعذّر الرقم والتاريخ |\\n\\n### 4.2 الجهات والقنوات\\n\\n1. **مأمور النفوس المختص** ← يستلم الطلب ويحيله إلى دائرة الإحصاء.\\n2. **دائرة الإحصاء والميكروفيلم** ← تستلم الطلب وتسجّله وتعطيه رقماً.\\n\\nقنوات الإحالة من مأمور النفوس إلى الدائرة:\\n- بالبريد الرسمي\\n- بيد صاحب العلاقة\\n- بيد وكيله القانوني\\n\\n### 4.3 المدة والرسوم\\n\\n| الحالة | المدة | الرسم |\\n|--------|-------|-------|\\n| **مع رقم وتاريخ تنفيذ الوثيقة** | **15 دقيقة** (تُعطى النسخة فوراً) | طابع **100000 ل.ل.** على الطلب + طابع **100000 ل.ل.** على الوثيقة |\\n| **بدون رقم وتاريخ** | **غير محددة** في المنشور | — |\\n| إذا وردت بالبريد الرسمي | يُعاد إرسالها إلى مرجعها الأصلي | — |\\n\\n> **تنبيه على الرسوم:** يبلغ مجموع طابعَي طلب-نسخة واحدة **200000 ل.ل.** (100000 على الطلب + 100000 على الوثيقة). هذا الرقم خاص بمسار الإحصاء والميكروفيلم ولا يُخلط برسوم تسجيل الوقائع في دائرة وقوعات الأجانب.\\n\\n---\\n\\n## 5. حدود الأدلة والمدخلات غير المعروفة\\n\\n| المدخل | الحالة |\\n|--------|--------|\\n| جنسية المتوفى | **غير معلومة** — تؤثر في: استبدال جواز السفر بمطابقة القيد، وجهة المطابقة، وقناة إحالة الوثيقة المنفّذة |\\n| مكان الوفاة | **غير معلوم** — يحدد بيروت أم المحافظة |\\n| تاريخ الوفاة | **غير معلوم** — يحدد نوع الغرامة (ما قبل/بعد 1997، و45 يوماً) |\\n| رقم الوثيقة المنفّذة وتاريخها | **غير معلوم** — يحدد سرعة مسار الإحصاء (15 دقيقة أو مدة مفتوحة) |\\n| تاريخ تنفيذ الوثيقة | **غير معلوم** |\\n| جهة مقدّم الطلب (ذو علاقة / وكيل قانوني / سفارة) | **غير معلومة** |\\n\\n---\\n\\n## 6. ملاحظات المراجعة العامة\\n\\n- الوثائق **لا تتضمن تاريخ نفاذ محدداً**؛ تاريخ الحفظ (2026-11-07) ليس تاريخ سريان.\\n- المراجعة البشرية المستقلة للاستخراج **لا تزال معلّقة** وفق بيانات المجموعة.\\n- الرسوم المذكورة بالليرة اللبنانية (ل.ل.) قابلة للتغيّر بقرارات وزارية؛ يُنصح بالتحقق منها عند التطبيق.\\n- مسار المحافظات (خارج بيروت) لم يتضمن جدول رسوم أو مدة صريحة في المنشور — ينبغي استيضاح ذلك من القلم المختص.\\n- طلب نسخة من الخارج: المنشور لا يذكر رسوماً ولا مدة إنجاز لهذا المسار.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_dS2EFV6NX2Wt21O4stEocc",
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
        "inputTokens": 110,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25939,
    "cacheReadInputTokens": 25939,
    "cacheWriteInputTokenCount": 110,
    "cacheWriteInputTokens": 110,
    "inputTokens": 1,
    "outputTokens": 6452,
    "serverToolUsage": {},
    "totalTokens": 32502
  },
  "metrics": {
    "latencyMs": 55226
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
            "request_id": "foreign-death-roadmap-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"registration\\\": {\\n    \\\"beirut_published_days\\\": 1,\\n    \\\"delay_threshold_days\\\": 45,\\n    \\\"syrian_or_understudy_passport_substitution\\\": true\\n  },\\n  \\\"abroad_copy\\\": {\\n    \\\"channel_from_abroad\\\": \\\"السفارة اللبنانية في بلد الإقامة أو البعثة الديبلوماسية لبلد المتوفى في لبنان\\\",\\n    \\\"minimum_required_document\\\": \\\"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\\\"\\n  },\\n  \\\"archive_copy\\\": {\\n    \\\"application_stamp_lbp\\\": 100000,\\n    \\\"document_stamp_lbp\\\": 100000,\\n    \\\"one_request_one_copy_stamp_total_lbp\\\": 200000,\\n    \\\"with_number_and_date_minutes\\\": 15,\\n    \\\"without_number_and_date_minutes\\\": null\\n  },\\n  \\\"fee_scope\\\": {\\n    \\\"description\\\": \\\"رسوم صفحتي الوثائق مفصولتان: طابع 100 ألف ل.ل. على الطلب وطابع 100 ألف ل.ل. على الوثيقة ذاتها، فيكون مجموع طلب-نسخة واحدة 200 ألف ل.ل. وهذا يخصّ فقط معاملات دائرة الإحصاء والميكروفيلم. أما رسوم تسجيل وفاة الأجنبي في دائرة وقوعات الأجانب فهي: طابع مالي 1000 ل.ل. على كل مستند ثبوتي + غرامة تأخير 5000-10000 ل.ل. إذا كانت الوفاة قبل 29/12/1997، أو 100000 ل.ل. إذا تجاوزت الوفاة 45 يوماً بعد هذا التاريخ (المادة 33 وتعديلاتها من القانون 665 تاريخ 30/12/1997). الرقمان القديمان (5000-10000) مقيّدان بوقوع الوفاة قبل 29/12/1997 ولا يُخلطان بغرامة 100000 ل.ل. المطبّقة على الوفيات اللاحقة.\\\",\\n    \\\"pre_1997_fine_lbp_range\\\": [5000, 10000],\\n    \\\"post_1997_fine_lbp\\\": 100000,\\n    \\\"cutoff_date\\\": \\\"1997-12-29\\\",\\n    \\\"governing_law\\\": \\\"القانون 665 تاريخ 30/12/1997 المادة 33 وتعديلاتها\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى / جهة ذات علاقة\\\",\\n      \\\"action\\\": \\\"تحديد محل وقوع الوفاة: داخل نطاق محافظة بيروت أم خارجها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02A\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"[مسار بيروت] تنظيم وثيقة وفاة وتصديقها من مختار المحلة مع توقيع شاهدين والطبيب فاحص الجثة إن وُجد\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02B\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"[مسار خارج بيروت] تقديم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"تجميع المستندات: (1) وثيقة وفاة مصدقة، (2) صورة جواز سفر المتوفى — أو مطابقة القيد إذا كان سوري الجنسية أو من جنسية قيد الدرس، (3) إفادة من السفارة المختصة بقيوده ووضعه العائلي\\\",\\n      \\\"requires\\\": [\\\"N02A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"ذوو المتوفى\\\",\\n      \\\"action\\\": \\\"تقديم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب في المديرية العامة للأحوال الشخصية\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"تسجيل الملف في سجل الوارد والتدقيق فيه\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"إحالة للمطابقة: إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"دائرة وقوعات الأجانب\\\",\\n      \\\"action\\\": \\\"تنفيذ الوثيقة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو عبر المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"صاحب العلاقة المقيم خارج لبنان\\\",\\n      \\\"action\\\": \\\"[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو البعثة الديبلوماسية لبلد المتوفى في لبنان وتقديم: صورة عن الوثيقة المطلوبة أو تاريخ الوفاة بالتفصيل كحد أدنى\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"صاحب العلاقة / وكيله القانوني\\\",\\n      \\\"action\\\": \\\"[مسار نسخة عبر دائرة الإحصاء والميكروفيلم] تحضير طلب مصدق من المختار محوَّل من مأمور النفوس، عليه رقم وتاريخ الوثيقة — أو بديلاً عنهما: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مأمور النفوس المختص\\\",\\n      \\\"action\\\": \\\"إحالة الطلب إلى دائرة الإحصاء والميكروفيلم: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني\\\",\\n      \\\"requires\\\": [\\\"N09\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"دائرة الإحصاء والميكروفيلم\\\",\\n      \\\"action\\\": \\\"تسجيل الطلب وإعطاؤه رقماً. إذا كان رقم وتاريخ تنفيذ الوثيقة مرفقين: تُعطى النسخة فوراً في 15 دقيقة. إذا وردت بالبريد الرسمي: يعاد إرسالها إلى المرجع الأصلي. إذا تعذّر الرقم والتاريخ: المدة غير محددة في المنشور. الرسوم: طابع 100000 ل.ل. على الطلب + طابع 100000 ل.ل. على الوثيقة\\\",\\n      \\\"requires\\\": [\\\"N10\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"nationality\\\": null,\\n    \\\"event_place\\\": null,\\n    \\\"event_date\\\": null,\\n    \\\"document_number\\\": null,\\n    \\\"execution_date\\\": null,\\n    \\\"applicant_authority\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسارات وفاة أجنبي وتحصيل نسخة عن وثيقة منفذة\\n\\n> **المصادر المستندة إليها**\\n> - وثيقة `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب (المديرية العامة للأحوال الشخصية)\\n> - وثيقة `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم (المديرية العامة للأحوال الشخصية)\\n> - تاريخ الحفظ: 2026-11-07 (ليس تاريخ نفاذ؛ المراجعة البشرية معلّقة)\\n\\n---\\n\\n## 1. المسار الأول — تسجيل وفاة أجنبي داخل نطاق محافظة بيروت\\n\\n### 1.1 المرفقات المطلوبة\\n\\n| # | المستند | ملاحظة |\\n|---|---------|--------|\\n| 1 | وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة، موقَّعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده | — |\\n| 2 | صورة عن جواز سفر المتوفى | **يُستعاض** عنها بعملية مطابقة القيد إذا كان المتوفى **سوري التبعية أو من جنسية قيد الدرس** |\\n| 3 | إفادة من السفارة المختصة بقيوده ووضعه العائلي | — |\\n\\n### 1.2 الجهات المعنية\\n\\n- **دائرة وقوعات الأجانب** (المديرية العامة للأحوال الشخصية — الحمراء/الصنائع)\\n- **المديرية العامة للأمن العام** (للمطابقة إذا كان المتوفى من جنسية قيد الدرس)\\n- **وزارة الخارجية والمغتربين** (لتحويل نسخة الوثيقة المنفَّذة إلى السلطات الأجنبية؛ أو المديرية العامة للأمن العام في حالة جنسية قيد الدرس)\\n\\n### 1.3 آلية سير الملف\\n\\n1. تُقدَّم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب.\\n2. تُدقَّق وتُسجَّل ثم تُنفَّذ.\\n3. تُحال للمطابقة إلى المديرية العامة للأمن العام إذا اقتضى الحال.\\n4. تُحال نسخة من الوثيقة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو المديرية العامة للأمن العام لجنسية قيد الدرس).\\n\\n### 1.4 المدة والرسوم\\n\\n| البند | التفصيل |\\n|-------|----------|\\n| مدة الإنجاز | **يوم واحد** |\\n| طابع مالي | **1000 ل.ل.** على كل مستند ثبوتي يُقدَّم للإدارة |\\n| غرامة تأخير (وفاة **قبل** 29/12/1997) | **5000–10000 ل.ل.** |\\n| غرامة تأخير (وفاة **بعد** 29/12/1997 وتجاوز 45 يوماً) | **100000 ل.ل.** |\\n| المرجع القانوني | المادة 33 وتعديلاتها — القانون 665 تاريخ 30/12/1997 |\\n\\n> **تنبيه على حدود المدد:** الغرامة 5000–10000 ل.ل. مقصورة على الوفيات التي حصلت قبل 29/12/1997 ولا تُخلط بغرامة 100000 ل.ل. المطبَّقة على كل وفاة لاحقة لم تُسجَّل خلال 45 يوماً.\\n\\n---\\n\\n## 2. المسار الثاني — تسجيل وفاة أجنبي خارج نطاق محافظة بيروت\\n\\n- **القناة:** تُقدَّم المعاملة مباشرةً إلى **قلم النفوس أو قسم النفوس في المحافظة** التي حصلت فيها الوفاة.\\n- المستندات المطلوبة: نفس المطلوبة في مسار بيروت (البند 1.1).\\n- مدة الإنجاز والرسوم: **غير مصرّح بها صراحةً** في الوثيقة لمسار المحافظات؛ يُفترض تطبيق نفس قواعد الغرامات القانونية.\\n\\n---\\n\\n## 3. المسار الثالث — طلب نسخة عن وثيقة وفاة أجنبي من الخارج\\n\\n### 3.1 القناة والجهة\\n\\n- يتوجب على صاحب العلاقة المقيم في الخارج:\\n  - الاتصال بـ **السفارة اللبنانية في بلد إقامته**، **أو**\\n  - الاتصال بـ **البعثة الديبلوماسية لبلده في لبنان**.\\n\\n### 3.2 الأوراق المطلوبة (حدّها الأدنى)\\n\\n- صورة عن الوثيقة المطلوبة، **أو** على الأقل **تاريخ الوفاة بالتفصيل**.\\n\\n### 3.3 حدود المعلومات\\n\\n- المنشور لا يذكر رسوماً محددة لهذا المسار.\\n- لا تُوجد مدة إنجاز مصرَّح بها.\\n\\n---\\n\\n## 4. المسار الرابع — طلب نسخة عبر دائرة الإحصاء والميكروفيلم\\n\\n### 4.1 المرفقات المطلوبة\\n\\n| # | المستند | ملاحظة |\\n|---|---------|--------|\\n| 1 | طلب مصدَّق من المختار، محوَّل من مأمور النفوس، **عليه رقم وتاريخ الوثيقة المطلوبة** | الخيار الأسرع |\\n| 1 (بديل) | الطلب ذاته لكن بدلاً من الرقم والتاريخ: **الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة** | يُلجأ إليه عند تعذّر الرقم والتاريخ |\\n\\n### 4.2 الجهات والقنوات\\n\\n1. **مأمور النفوس المختص** ← يستلم الطلب ويحيله إلى دائرة الإحصاء.\\n2. **دائرة الإحصاء والميكروفيلم** ← تستلم الطلب وتسجّله وتعطيه رقماً.\\n\\nقنوات الإحالة من مأمور النفوس إلى الدائرة:\\n- بالبريد الرسمي\\n- بيد صاحب العلاقة\\n- بيد وكيله القانوني\\n\\n### 4.3 المدة والرسوم\\n\\n| الحالة | المدة | الرسم |\\n|--------|-------|-------|\\n| **مع رقم وتاريخ تنفيذ الوثيقة** | **15 دقيقة** (تُعطى النسخة فوراً) | طابع **100000 ل.ل.** على الطلب + طابع **100000 ل.ل.** على الوثيقة |\\n| **بدون رقم وتاريخ** | **غير محددة** في المنشور | — |\\n| إذا وردت بالبريد الرسمي | يُعاد إرسالها إلى مرجعها الأصلي | — |\\n\\n> **تنبيه على الرسوم:** يبلغ مجموع طابعَي طلب-نسخة واحدة **200000 ل.ل.** (100000 على الطلب + 100000 على الوثيقة). هذا الرقم خاص بمسار الإحصاء والميكروفيلم ولا يُخلط برسوم تسجيل الوقائع في دائرة وقوعات الأجانب.\\n\\n---\\n\\n## 5. حدود الأدلة والمدخلات غير المعروفة\\n\\n| المدخل | الحالة |\\n|--------|--------|\\n| جنسية المتوفى | **غير معلومة** — تؤثر في: استبدال جواز السفر بمطابقة القيد، وجهة المطابقة، وقناة إحالة الوثيقة المنفّذة |\\n| مكان الوفاة | **غير معلوم** — يحدد بيروت أم المحافظة |\\n| تاريخ الوفاة | **غير معلوم** — يحدد نوع الغرامة (ما قبل/بعد 1997، و45 يوماً) |\\n| رقم الوثيقة المنفّذة وتاريخها | **غير معلوم** — يحدد سرعة مسار الإحصاء (15 دقيقة أو مدة مفتوحة) |\\n| تاريخ تنفيذ الوثيقة | **غير معلوم** |\\n| جهة مقدّم الطلب (ذو علاقة / وكيل قانوني / سفارة) | **غير معلومة** |\\n\\n---\\n\\n## 6. ملاحظات المراجعة العامة\\n\\n- الوثائق **لا تتضمن تاريخ نفاذ محدداً**؛ تاريخ الحفظ (2026-11-07) ليس تاريخ سريان.\\n- المراجعة البشرية المستقلة للاستخراج **لا تزال معلّقة** وفق بيانات المجموعة.\\n- الرسوم المذكورة بالليرة اللبنانية (ل.ل.) قابلة للتغيّر بقرارات وزارية؛ يُنصح بالتحقق منها عند التطبيق.\\n- مسار المحافظات (خارج بيروت) لم يتضمن جدول رسوم أو مدة صريحة في المنشور — ينبغي استيضاح ذلك من القلم المختص.\\n- طلب نسخة من الخارج: المنشور لا يذكر رسوماً ولا مدة إنجاز لهذا المسار.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_dS2EFV6NX2Wt21O4stEocc",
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
          "toolUseId": "tooluse_dS2EFV6NX2Wt21O4stEocc",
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
    "input_tokens": 32596,
    "output_tokens": 5009,
    "total_tokens": 37605,
    "provider_total_tokens": 37605,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26049,
    "cache_write_input_tokens": 6546
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.35700455900019
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأراجع المحتوى وأحاول من جديد مع تبسيط بعض الأجزاء:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "foreign-death-roadmap-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel_from_abroad\": \"السفارة اللبنانية في بلد الاقامة او البعثة الديبلوماسية لبلد المتوفى في لبنان\",\n    \"minimum_required_document\": \"صورة عن الوثيقة المطلوبة او على الاقل تاريخ الوفاة بالتفصيل\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null\n  },\n  \"fee_scope\": {\n    \"description\": \"رسوم دائرة الاحصاء والميكروفيلم: طابع 100000 ل.ل. على الطلب وطابع 100000 ل.ل. على الوثيقة؛ المجموع 200000 ل.ل. لطلب-نسخة واحدة. رسوم تسجيل وفاة الاجنبي في دائرة وقوعات الاجانب: طابع 1000 ل.ل. على كل مستند ثبوتي. غرامة تاخير: 5000-10000 ل.ل. اذا كانت الوفاة قبل 29/12/1997، او 100000 ل.ل. اذا تجاوزت الوفاة 45 يوما بعد هذا التاريخ. الرقمان القديمان مقيدان بما قبل 29/12/1997 ولا يخلطان بغرامة ما بعده.\",\n    \"pre_1997_fine_lbp_range\": [5000, 10000],\n    \"post_1997_fine_lbp\": 100000,\n    \"cutoff_date\": \"1997-12-29\",\n    \"governing_law\": \"القانون 665 تاريخ 30/12/1997 المادة 33 وتعديلاتها\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ذوو المتوفى او جهة ذات علاقة\",\n      \"action\": \"تحديد محل وقوع الوفاة: داخل نطاق محافظة بيروت ام خارجها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02A\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"[بيروت] تنظيم وثيقة الوفاة وتصديقها من مختار المحلة مع توقيع شاهدين والطبيب فاحص الجثة ان وجد\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02B\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"[خارج بيروت] تقديم المعاملة الى قلم النفوس او قسم النفوس في المحافظة المختصة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"تجميع المستندات: وثيقة وفاة مصدقة، صورة جواز السفر او مطابقة القيد للسوري وقيد الدرس، افادة من السفارة المختصة بقيوده ووضعه العائلي\",\n      \"requires\": [\"N02A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"تقديم الوثيقة مع المستندات الى دائرة وقوعات الاجانب\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"تسجيل الملف في سجل الوارد والتدقيق فيه\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"احالة للمطابقة: الى المديرية العامة للامن العام اذا كان المتوفى من جنسية قيد الدرس\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"تنفيذ الوثيقة واحالة نسخة منها الى السلطات الاجنبية عبر وزارة الخارجية والمغتربين او عبر المديرية العامة للامن العام لجنسية قيد الدرس. المدة: يوم واحد\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"صاحب العلاقة المقيم خارج لبنان\",\n      \"action\": \"[نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الاقامة او البعثة الديبلوماسية لبلد المتوفى في لبنان وتقديم صورة الوثيقة او تاريخ الوفاة بالتفصيل كحد ادنى\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"صاحب العلاقة او وكيله القانوني\",\n      \"action\": \"[نسخة عبر دائرة الاحصاء] تحضير طلب مصدق من المختار محول من مامور النفوس عليه رقم وتاريخ الوثيقة؛ او بديلا: الهوية القديمة و/او هوية الوالدة القديمة و/او هوية احد الاخوة القديمة\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مامور النفوس المختص\",\n      \"action\": \"احالة الطلب الى دائرة الاحصاء والميكروفيلم: بالبريد الرسمي او بيد صاحب العلاقة او وكيله القانوني\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"دائرة الاحصاء والميكروفيلم\",\n      \"action\": \"تسجيل الطلب واعطاؤه رقما. مع رقم وتاريخ: النسخة خلال 15 دقيقة. بالبريد الرسمي: يعاد ارسالها الى المرجع الاصلي. بدون رقم وتاريخ: المدة غير محددة في المنشور. الرسوم: 100000 ل.ل. طابع على الطلب + 100000 ل.ل. طابع على الوثيقة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسارات وفاة اجنبي وتحصيل نسخة عن وثيقة منفذة\n\n## المصادر\n- LB-DGCS-FOREIGN: دائرة وقوعات الاجانب (المديرية العامة للاحوال الشخصية)\n- LB-DGCS-ARCHIVE: دائرة الاحصاء والميكروفيلم (المديرية العامة للاحوال الشخصية)\n- تاريخ الحفظ: 2026-11-07 (ليس تاريخ نفاذ؛ المراجعة البشرية معلقة)\n\n---\n\n## 1. تسجيل وفاة اجنبي داخل بيروت\n\n### المرفقات\n1. وثيقة وفاة منظمة مصدقة من مختار المحلة + توقيع شاهدين + الطبيب فاحص الجثة ان وجد\n2. صورة جواز سفر المتوفى -- يستعاض عنها بمطابقة القيد اذا كان سوري التبعية او من جنسية قيد الدرس\n3. افادة من السفارة المختصة بقيوده ووضعه العائلي\n\n### الجهات\n- دائرة وقوعات الاجانب (المديرية العامة للاحوال الشخصية -- الحمراء/الصنائع)\n- المديرية العامة للامن العام (للمطابقة اذا كان المتوفى من جنسية قيد الدرس)\n- وزارة الخارجية والمغتربين (لتحويل نسخة الوثيقة المنفذة الى السلطات الاجنبية)\n\n### قنوات الطلب وآلية السير\n1. تقديم الوثيقة + المستندات الى دائرة وقوعات الاجانب\n2. تسجيل في سجل الوارد والتدقيق\n3. احالة للمطابقة الى الامن العام اذا اقتضى الحال\n4. تنفيذ الوثيقة + احالة نسخة عبر الخارجية او الامن العام\n\n### المدة والرسوم\n| البند | التفصيل |\n|-------|---------|\n| مدة الانجاز | يوم واحد |\n| طابع على كل مستند ثبوتي | 1000 ل.ل. |\n| غرامة وفاة قبل 29/12/1997 | 5000-10000 ل.ل. |\n| غرامة وفاة بعد 29/12/1997 تجاوزت 45 يوما | 100000 ل.ل. |\n| المرجع | المادة 33 وتعديلاتها -- القانون 665 تاريخ 30/12/1997 |\n\n**حدود المدد:** الغرامة 5000-10000 ل.ل. مقصورة على الوفيات قبل 29/12/1997. الغرامة 100000 ل.ل. تسري بعد هذا التاريخ عند تجاوز 45 يوما. لا يجوز خلط الرقمين.\n\n---\n\n## 2. تسجيل وفاة اجنبي خارج بيروت\n\n- القناة: تقديم المعاملة الى قلم النفوس او قسم النفوس في المحافظة المختصة مباشرة\n- المستندات: نفس ما في المسار 1\n- المدة والرسوم: غير مصرح بها صراحة في المنشور لمسار المحافظات\n\n---\n\n## 3. طلب نسخة من الخارج\n\n### القناة والجهة\nيتوجب على صاحب العلاقة المقيم في الخارج:\n- الاتصال بالسفارة اللبنانية في بلد الاقامة، او\n- الاتصال بالبعثة الديبلوماسية لبلده في لبنان\n\n### الاوراق المطلوبة (الحد الادنى)\n- صورة عن الوثيقة المطلوبة، او على الاقل تاريخ الوفاة بالتفصيل\n\n### حدود المعلومات\n- المنشور لا يذكر رسوما محددة لهذا المسار\n- لا توجد مدة انجاز مصرح بها\n\n---\n\n## 4. طلب نسخة عبر دائرة الاحصاء والميكروفيلم\n\n### المرفقات\n- طلب مصدق من المختار محول من مامور النفوس + رقم وتاريخ الوثيقة (الخيار الاسرع)\n- بديل عند تعذر الرقم والتاريخ: الهوية القديمة و/او هوية الوالدة القديمة و/او هوية احد الاخوة القديمة\n\n### الجهات وقنوات الطلب\n1. مامور النفوس المختص: يستلم الطلب ويحيله الى دائرة الاحصاء\n   - بالبريد الرسمي\n   - بيد صاحب العلاقة\n   - بيد وكيله القانوني\n2. دائرة الاحصاء والميكروفيلم: تسجل وتعطي رقما وتسلم النسخة\n\n### المدة والرسوم\n| الحالة | المدة | الرسم |\n|--------|-------|-------|\n| مع رقم وتاريخ | 15 دقيقة | 100000 ل.ل. طلب + 100000 ل.ل. وثيقة |\n| بدون رقم وتاريخ | غير محددة في المنشور | -- |\n| بريد رسمي | يعاد الى المرجع | -- |\n\n**حدود الرسوم:** مجموع الطابعين 200000 ل.ل. يخص مسار الاحصاء فقط ولا يخلط برسوم تسجيل الوقائع.\n\n---\n\n## 5. المدخلات غير المعروفة\n\n| المدخل | الاثر |\n|--------|-------|\n| nationality (جنسية المتوفى) | يحدد: استبدال جواز السفر، جهة المطابقة، قناة احالة الوثيقة |\n| event_place (مكان الوفاة) | يحدد: بيروت ام المحافظة |\n| event_date (تاريخ الوفاة) | يحدد: نوع الغرامة وحساب 45 يوما |\n| document_number (رقم الوثيقة) | يحدد: سرعة مسار الاحصاء (15 دقيقة ام مدة مفتوحة) |\n| execution_date (تاريخ التنفيذ) | يحدد: مدة الانتظار |\n| applicant_authority (صفة مقدم الطلب) | يحدد: القناة المتاحة |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aCL5FiNIXfativ8FDJcW5j",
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
        "inputTokens": 6546,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26049,
    "cacheReadInputTokens": 26049,
    "cacheWriteInputTokenCount": 6546,
    "cacheWriteInputTokens": 6546,
    "inputTokens": 1,
    "outputTokens": 5009,
    "serverToolUsage": {},
    "totalTokens": 37605
  },
  "metrics": {
    "latencyMs": 39893
  }
}
```

### Model text, verbatim

سأراجع المحتوى وأحاول من جديد مع تبسيط بعض الأجزاء:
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
        "text": "سأراجع المحتوى وأحاول من جديد مع تبسيط بعض الأجزاء:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "foreign-death-roadmap-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel_from_abroad\": \"السفارة اللبنانية في بلد الاقامة او البعثة الديبلوماسية لبلد المتوفى في لبنان\",\n    \"minimum_required_document\": \"صورة عن الوثيقة المطلوبة او على الاقل تاريخ الوفاة بالتفصيل\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null\n  },\n  \"fee_scope\": {\n    \"description\": \"رسوم دائرة الاحصاء والميكروفيلم: طابع 100000 ل.ل. على الطلب وطابع 100000 ل.ل. على الوثيقة؛ المجموع 200000 ل.ل. لطلب-نسخة واحدة. رسوم تسجيل وفاة الاجنبي في دائرة وقوعات الاجانب: طابع 1000 ل.ل. على كل مستند ثبوتي. غرامة تاخير: 5000-10000 ل.ل. اذا كانت الوفاة قبل 29/12/1997، او 100000 ل.ل. اذا تجاوزت الوفاة 45 يوما بعد هذا التاريخ. الرقمان القديمان مقيدان بما قبل 29/12/1997 ولا يخلطان بغرامة ما بعده.\",\n    \"pre_1997_fine_lbp_range\": [5000, 10000],\n    \"post_1997_fine_lbp\": 100000,\n    \"cutoff_date\": \"1997-12-29\",\n    \"governing_law\": \"القانون 665 تاريخ 30/12/1997 المادة 33 وتعديلاتها\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ذوو المتوفى او جهة ذات علاقة\",\n      \"action\": \"تحديد محل وقوع الوفاة: داخل نطاق محافظة بيروت ام خارجها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02A\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"[بيروت] تنظيم وثيقة الوفاة وتصديقها من مختار المحلة مع توقيع شاهدين والطبيب فاحص الجثة ان وجد\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02B\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"[خارج بيروت] تقديم المعاملة الى قلم النفوس او قسم النفوس في المحافظة المختصة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"تجميع المستندات: وثيقة وفاة مصدقة، صورة جواز السفر او مطابقة القيد للسوري وقيد الدرس، افادة من السفارة المختصة بقيوده ووضعه العائلي\",\n      \"requires\": [\"N02A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ذوو المتوفى\",\n      \"action\": \"تقديم الوثيقة مع المستندات الى دائرة وقوعات الاجانب\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"تسجيل الملف في سجل الوارد والتدقيق فيه\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"احالة للمطابقة: الى المديرية العامة للامن العام اذا كان المتوفى من جنسية قيد الدرس\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"دائرة وقوعات الاجانب\",\n      \"action\": \"تنفيذ الوثيقة واحالة نسخة منها الى السلطات الاجنبية عبر وزارة الخارجية والمغتربين او عبر المديرية العامة للامن العام لجنسية قيد الدرس. المدة: يوم واحد\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"صاحب العلاقة المقيم خارج لبنان\",\n      \"action\": \"[نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الاقامة او البعثة الديبلوماسية لبلد المتوفى في لبنان وتقديم صورة الوثيقة او تاريخ الوفاة بالتفصيل كحد ادنى\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"صاحب العلاقة او وكيله القانوني\",\n      \"action\": \"[نسخة عبر دائرة الاحصاء] تحضير طلب مصدق من المختار محول من مامور النفوس عليه رقم وتاريخ الوثيقة؛ او بديلا: الهوية القديمة و/او هوية الوالدة القديمة و/او هوية احد الاخوة القديمة\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"مامور النفوس المختص\",\n      \"action\": \"احالة الطلب الى دائرة الاحصاء والميكروفيلم: بالبريد الرسمي او بيد صاحب العلاقة او وكيله القانوني\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"دائرة الاحصاء والميكروفيلم\",\n      \"action\": \"تسجيل الطلب واعطاؤه رقما. مع رقم وتاريخ: النسخة خلال 15 دقيقة. بالبريد الرسمي: يعاد ارسالها الى المرجع الاصلي. بدون رقم وتاريخ: المدة غير محددة في المنشور. الرسوم: 100000 ل.ل. طابع على الطلب + 100000 ل.ل. طابع على الوثيقة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسارات وفاة اجنبي وتحصيل نسخة عن وثيقة منفذة\n\n## المصادر\n- LB-DGCS-FOREIGN: دائرة وقوعات الاجانب (المديرية العامة للاحوال الشخصية)\n- LB-DGCS-ARCHIVE: دائرة الاحصاء والميكروفيلم (المديرية العامة للاحوال الشخصية)\n- تاريخ الحفظ: 2026-11-07 (ليس تاريخ نفاذ؛ المراجعة البشرية معلقة)\n\n---\n\n## 1. تسجيل وفاة اجنبي داخل بيروت\n\n### المرفقات\n1. وثيقة وفاة منظمة مصدقة من مختار المحلة + توقيع شاهدين + الطبيب فاحص الجثة ان وجد\n2. صورة جواز سفر المتوفى -- يستعاض عنها بمطابقة القيد اذا كان سوري التبعية او من جنسية قيد الدرس\n3. افادة من السفارة المختصة بقيوده ووضعه العائلي\n\n### الجهات\n- دائرة وقوعات الاجانب (المديرية العامة للاحوال الشخصية -- الحمراء/الصنائع)\n- المديرية العامة للامن العام (للمطابقة اذا كان المتوفى من جنسية قيد الدرس)\n- وزارة الخارجية والمغتربين (لتحويل نسخة الوثيقة المنفذة الى السلطات الاجنبية)\n\n### قنوات الطلب وآلية السير\n1. تقديم الوثيقة + المستندات الى دائرة وقوعات الاجانب\n2. تسجيل في سجل الوارد والتدقيق\n3. احالة للمطابقة الى الامن العام اذا اقتضى الحال\n4. تنفيذ الوثيقة + احالة نسخة عبر الخارجية او الامن العام\n\n### المدة والرسوم\n| البند | التفصيل |\n|-------|---------|\n| مدة الانجاز | يوم واحد |\n| طابع على كل مستند ثبوتي | 1000 ل.ل. |\n| غرامة وفاة قبل 29/12/1997 | 5000-10000 ل.ل. |\n| غرامة وفاة بعد 29/12/1997 تجاوزت 45 يوما | 100000 ل.ل. |\n| المرجع | المادة 33 وتعديلاتها -- القانون 665 تاريخ 30/12/1997 |\n\n**حدود المدد:** الغرامة 5000-10000 ل.ل. مقصورة على الوفيات قبل 29/12/1997. الغرامة 100000 ل.ل. تسري بعد هذا التاريخ عند تجاوز 45 يوما. لا يجوز خلط الرقمين.\n\n---\n\n## 2. تسجيل وفاة اجنبي خارج بيروت\n\n- القناة: تقديم المعاملة الى قلم النفوس او قسم النفوس في المحافظة المختصة مباشرة\n- المستندات: نفس ما في المسار 1\n- المدة والرسوم: غير مصرح بها صراحة في المنشور لمسار المحافظات\n\n---\n\n## 3. طلب نسخة من الخارج\n\n### القناة والجهة\nيتوجب على صاحب العلاقة المقيم في الخارج:\n- الاتصال بالسفارة اللبنانية في بلد الاقامة، او\n- الاتصال بالبعثة الديبلوماسية لبلده في لبنان\n\n### الاوراق المطلوبة (الحد الادنى)\n- صورة عن الوثيقة المطلوبة، او على الاقل تاريخ الوفاة بالتفصيل\n\n### حدود المعلومات\n- المنشور لا يذكر رسوما محددة لهذا المسار\n- لا توجد مدة انجاز مصرح بها\n\n---\n\n## 4. طلب نسخة عبر دائرة الاحصاء والميكروفيلم\n\n### المرفقات\n- طلب مصدق من المختار محول من مامور النفوس + رقم وتاريخ الوثيقة (الخيار الاسرع)\n- بديل عند تعذر الرقم والتاريخ: الهوية القديمة و/او هوية الوالدة القديمة و/او هوية احد الاخوة القديمة\n\n### الجهات وقنوات الطلب\n1. مامور النفوس المختص: يستلم الطلب ويحيله الى دائرة الاحصاء\n   - بالبريد الرسمي\n   - بيد صاحب العلاقة\n   - بيد وكيله القانوني\n2. دائرة الاحصاء والميكروفيلم: تسجل وتعطي رقما وتسلم النسخة\n\n### المدة والرسوم\n| الحالة | المدة | الرسم |\n|--------|-------|-------|\n| مع رقم وتاريخ | 15 دقيقة | 100000 ل.ل. طلب + 100000 ل.ل. وثيقة |\n| بدون رقم وتاريخ | غير محددة في المنشور | -- |\n| بريد رسمي | يعاد الى المرجع | -- |\n\n**حدود الرسوم:** مجموع الطابعين 200000 ل.ل. يخص مسار الاحصاء فقط ولا يخلط برسوم تسجيل الوقائع.\n\n---\n\n## 5. المدخلات غير المعروفة\n\n| المدخل | الاثر |\n|--------|-------|\n| nationality (جنسية المتوفى) | يحدد: استبدال جواز السفر، جهة المطابقة، قناة احالة الوثيقة |\n| event_place (مكان الوفاة) | يحدد: بيروت ام المحافظة |\n| event_date (تاريخ الوفاة) | يحدد: نوع الغرامة وحساب 45 يوما |\n| document_number (رقم الوثيقة) | يحدد: سرعة مسار الاحصاء (15 دقيقة ام مدة مفتوحة) |\n| execution_date (تاريخ التنفيذ) | يحدد: مدة الانتظار |\n| applicant_authority (صفة مقدم الطلب) | يحدد: القناة المتاحة |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aCL5FiNIXfativ8FDJcW5j",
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
          "toolUseId": "tooluse_aCL5FiNIXfativ8FDJcW5j",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "ebd76ff0a8436c570fd59cd9d998dbde9ddcb81fd93bf1a9cf0253c828fe7803",
                    "bytes": 6176
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "b2c7088a37be421db3a0f3ecc18f40b2d5e1b1680cdcbfa70f10f00b06f9e9ad",
                    "bytes": 5548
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50744,
    "output_tokens": 1967,
    "total_tokens": 52711,
    "provider_total_tokens": 52711,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32595,
    "cache_write_input_tokens": 18148
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 25.107734918999995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكيد الحفظ ناجح. إليك الملخص الكامل:\n\n---\n\n## ✅ الملفان محفوظان في الحزمة\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `result.json` | `bundle/revision-1/result.json` | 6176 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 5548 بايت |\n\n---\n\n## خريطة المسارات — شرح حر\n\n### 📍 المسار الأول: تسجيل وفاة أجنبي داخل نطاق بيروت\n\n**المستندات المطلوبة** [LB-DGCS-FOREIGN#p1:L31-L33]:\n1. وثيقة وفاة منظَّمة، مصدَّقة من **مختار المحلة**، موقَّعة من **شاهدين** + **الطبيب فاحص الجثة** إن وُجد\n2. صورة **جواز سفر** المتوفى — وبدله **مطابقة القيد** إذا كان المتوفى **سوري التبعية أو من جنسية قيد الدرس** [LB-DGCS-FOREIGN#p1:L32-L32]\n3. **إفادة من السفارة المختصة** بقيوده ووضعه العائلي [LB-DGCS-FOREIGN#p1:L33-L33]\n\n**آلية السير** [LB-DGCS-FOREIGN#p1:L42-L45]:\n- تُقدَّم الوثيقة إلى **دائرة وقوعات الأجانب** → تُدقَّق وتُسجَّل → تُنفَّذ\n- إذا كان المتوفى من جنسية قيد الدرس: تُحال للمطابقة إلى **المديرية العامة للأمن العام**\n- نسخة من الوثيقة المنفَّذة تُحال إلى السلطات الأجنبية عبر **وزارة الخارجية والمغتربين** (أو عبر الأمن العام لجنسية قيد الدرس)\n- **المدة: يوم واحد**\n\n**الرسوم والغرامات** [LB-DGCS-FOREIGN#p1:L44-L45]:\n- طابع مالي **1000 ل.ل.** على كل مستند ثبوتي\n- غرامة تأخير **5000–10000 ل.ل.** للوفيات قبل **29/12/1997**\n- غرامة تأخير **100000 ل.ل.** للوفيات بعد هذا التاريخ إذا تجاوزت **45 يوماً** بلا تسجيل\n- مرجع: المادة 33 وتعديلاتها — القانون 665 تاريخ 30/12/1997\n\n---\n\n### 📍 المسار الثاني: تسجيل وفاة خارج بيروت\n\nتُقدَّم المعاملة مباشرةً إلى **قلم النفوس أو قسم النفوس في المحافظة** [LB-DGCS-FOREIGN#p1:L35-L35]. مدة وإنجاز المحافظات غير مذكورة صراحةً في المنشور.\n\n---\n\n### 📍 المسار الثالث: نسخة من الخارج\n\nيتوجب على المقيم خارج لبنان [LB-DGCS-FOREIGN#p1:L36-L38]:\n- الاتصال بـ **السفارة اللبنانية في بلد إقامته**، أو بـ **البعثة الديبلوماسية لبلده في لبنان**\n- الحد الأدنى من الأوراق: **صورة عن الوثيقة أو تاريخ الوفاة بالتفصيل**\n- لا رسوم ولا مدة مذكورة في المنشور لهذا المسار\n\n---\n\n### 📍 المسار الرابع: نسخة عبر دائرة الإحصاء والميكروفيلم\n\n**المرفقات** [LB-DGCS-ARCHIVE#p1:L31-L32]:\n- طلب مصدَّق من المختار، محوَّل من **مأمور النفوس**، مع **رقم وتاريخ الوثيقة المطلوبة**\n- إذا تعذَّر الرقم والتاريخ: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة\n\n**الجهات والقنوات** [LB-DGCS-ARCHIVE#p1:L36-L38]:\n- الطلب يُقدَّم لـ **مأمور النفوس** → يُحيله إلى **دائرة الإحصاء**: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني\n\n**المدة والرسوم** [LB-DGCS-ARCHIVE#p1:L37-L38]:\n- **مع رقم وتاريخ** → النسخة خلال **15 دقيقة فوراً**\n- **بدون رقم وتاريخ** → مدة **غير محددة** في المنشور\n- **عبر البريد الرسمي** → يُعاد إرسالها إلى مرجعها الأصلي\n- الرسم: **100,000 ل.ل. على الطلب + 100,000 ل.ل. على الوثيقة** = إجمالي **200,000 ل.ل.**\n\n---\n\n### ⚠️ حدود الأدلة والمدخلات غير المعروفة\n\n| المدخل | الأثر |\n|--------|-------|\n| **الجنسية** | تحدد: استبدال جواز السفر، جهة المطابقة، قناة إحالة الوثيقة |\n| **مكان الوفاة** | يحدد: بيروت أم المحافظة |\n| **تاريخ الوفاة** | يحدد: نوع الغرامة (قبل/بعد 1997 + حساب الـ45 يوماً) |\n| **رقم الوثيقة وتاريخها** | يحدد: سرعة مسار الإحصاء |\n| **صفة مقدّم الطلب** | تحدد: القناة المتاحة |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 18148,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32595,
    "cacheReadInputTokens": 32595,
    "cacheWriteInputTokenCount": 18148,
    "cacheWriteInputTokens": 18148,
    "inputTokens": 1,
    "outputTokens": 1967,
    "serverToolUsage": {},
    "totalTokens": 52711
  },
  "metrics": {
    "latencyMs": 24709
  }
}
```

### Model text, verbatim

تأكيد الحفظ ناجح. إليك الملخص الكامل:

---

## ✅ الملفان محفوظان في الحزمة

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `result.json` | `bundle/revision-1/result.json` | 6176 بايت |
| `review.md` | `bundle/revision-1/review.md` | 5548 بايت |

---

## خريطة المسارات — شرح حر

### 📍 المسار الأول: تسجيل وفاة أجنبي داخل نطاق بيروت

**المستندات المطلوبة** [LB-DGCS-FOREIGN#p1:L31-L33]:
1. وثيقة وفاة منظَّمة، مصدَّقة من **مختار المحلة**، موقَّعة من **شاهدين** + **الطبيب فاحص الجثة** إن وُجد
2. صورة **جواز سفر** المتوفى — وبدله **مطابقة القيد** إذا كان المتوفى **سوري التبعية أو من جنسية قيد الدرس** [LB-DGCS-FOREIGN#p1:L32-L32]
3. **إفادة من السفارة المختصة** بقيوده ووضعه العائلي [LB-DGCS-FOREIGN#p1:L33-L33]

**آلية السير** [LB-DGCS-FOREIGN#p1:L42-L45]:
- تُقدَّم الوثيقة إلى **دائرة وقوعات الأجانب** → تُدقَّق وتُسجَّل → تُنفَّذ
- إذا كان المتوفى من جنسية قيد الدرس: تُحال للمطابقة إلى **المديرية العامة للأمن العام**
- نسخة من الوثيقة المنفَّذة تُحال إلى السلطات الأجنبية عبر **وزارة الخارجية والمغتربين** (أو عبر الأمن العام لجنسية قيد الدرس)
- **المدة: يوم واحد**

**الرسوم والغرامات** [LB-DGCS-FOREIGN#p1:L44-L45]:
- طابع مالي **1000 ل.ل.** على كل مستند ثبوتي
- غرامة تأخير **5000–10000 ل.ل.** للوفيات قبل **29/12/1997**
- غرامة تأخير **100000 ل.ل.** للوفيات بعد هذا التاريخ إذا تجاوزت **45 يوماً** بلا تسجيل
- مرجع: المادة 33 وتعديلاتها — القانون 665 تاريخ 30/12/1997

---

### 📍 المسار الثاني: تسجيل وفاة خارج بيروت

تُقدَّم المعاملة مباشرةً إلى **قلم النفوس أو قسم النفوس في المحافظة** [LB-DGCS-FOREIGN#p1:L35-L35]. مدة وإنجاز المحافظات غير مذكورة صراحةً في المنشور.

---

### 📍 المسار الثالث: نسخة من الخارج

يتوجب على المقيم خارج لبنان [LB-DGCS-FOREIGN#p1:L36-L38]:
- الاتصال بـ **السفارة اللبنانية في بلد إقامته**، أو بـ **البعثة الديبلوماسية لبلده في لبنان**
- الحد الأدنى من الأوراق: **صورة عن الوثيقة أو تاريخ الوفاة بالتفصيل**
- لا رسوم ولا مدة مذكورة في المنشور لهذا المسار

---

### 📍 المسار الرابع: نسخة عبر دائرة الإحصاء والميكروفيلم

**المرفقات** [LB-DGCS-ARCHIVE#p1:L31-L32]:
- طلب مصدَّق من المختار، محوَّل من **مأمور النفوس**، مع **رقم وتاريخ الوثيقة المطلوبة**
- إذا تعذَّر الرقم والتاريخ: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الأخوة القديمة

**الجهات والقنوات** [LB-DGCS-ARCHIVE#p1:L36-L38]:
- الطلب يُقدَّم لـ **مأمور النفوس** → يُحيله إلى **دائرة الإحصاء**: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني

**المدة والرسوم** [LB-DGCS-ARCHIVE#p1:L37-L38]:
- **مع رقم وتاريخ** → النسخة خلال **15 دقيقة فوراً**
- **بدون رقم وتاريخ** → مدة **غير محددة** في المنشور
- **عبر البريد الرسمي** → يُعاد إرسالها إلى مرجعها الأصلي
- الرسم: **100,000 ل.ل. على الطلب + 100,000 ل.ل. على الوثيقة** = إجمالي **200,000 ل.ل.**

---

### ⚠️ حدود الأدلة والمدخلات غير المعروفة

| المدخل | الأثر |
|--------|-------|
| **الجنسية** | تحدد: استبدال جواز السفر، جهة المطابقة، قناة إحالة الوثيقة |
| **مكان الوفاة** | يحدد: بيروت أم المحافظة |
| **تاريخ الوفاة** | يحدد: نوع الغرامة (قبل/بعد 1997 + حساب الـ45 يوماً) |
| **رقم الوثيقة وتاريخها** | يحدد: سرعة مسار الإحصاء |
| **صفة مقدّم الطلب** | تحدد: القناة المتاحة |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 11,
    "user_turns": 0,
    "input_tokens": 206785,
    "output_tokens": 13882,
    "total_tokens": 220667,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 206785,
      "output_tokens": 13882,
      "total_tokens": 220667
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 168737,
      "cache_write_input_tokens": 38038,
      "output_tokens": 13882
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 168737,
      "cache_write_input_tokens": 38038,
      "output_tokens": 13882
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 6176 bytes; SHA-256 `ebd76ff0a8436c570fd59cd9d998dbde9ddcb81fd93bf1a9cf0253c828fe7803`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5548 bytes; SHA-256 `b2c7088a37be421db3a0f3ecc18f40b2d5e1b1680cdcbfa70f10f00b06f9e9ad`.
