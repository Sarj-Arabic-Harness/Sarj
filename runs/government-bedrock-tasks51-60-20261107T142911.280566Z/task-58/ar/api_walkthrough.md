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
    "output_tokens": 70,
    "total_tokens": 13521,
    "provider_total_tokens": 13521,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 743
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7625839850006741
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الوثائق المتاحة أولاً للحصول على المعلومات الدقيقة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_tWFEZ2NHRQSd4SexcKe9MZ",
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
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 13521
  },
  "metrics": {
    "latencyMs": 1163
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الوثائق المتاحة أولاً للحصول على المعلومات الدقيقة.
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
        "text": "سأبدأ بقراءة الوثائق المتاحة أولاً للحصول على المعلومات الدقيقة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_tWFEZ2NHRQSd4SexcKe9MZ",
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
          "toolUseId": "tooluse_tWFEZ2NHRQSd4SexcKe9MZ",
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
    "input_tokens": 13897,
    "output_tokens": 109,
    "total_tokens": 14006,
    "provider_total_tokens": 14006,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13448,
    "cache_write_input_tokens": 448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8911219090005034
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
            "toolUseId": "tooluse_B2ssz1mKY5FE9jFDjFLxoM",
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
        "inputTokens": 448,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13448,
    "cacheReadInputTokens": 13448,
    "cacheWriteInputTokenCount": 448,
    "cacheWriteInputTokens": 448,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 14006
  },
  "metrics": {
    "latencyMs": 1194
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
          "toolUseId": "tooluse_B2ssz1mKY5FE9jFDjFLxoM",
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
          "toolUseId": "tooluse_B2ssz1mKY5FE9jFDjFLxoM",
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
    "input_tokens": 20748,
    "output_tokens": 109,
    "total_tokens": 20857,
    "provider_total_tokens": 20857,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13896,
    "cache_write_input_tokens": 6851
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2532577449983364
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
            "toolUseId": "tooluse_GaHGeyL2KUBQ8Pigrkp8eD",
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
    "cacheReadInputTokenCount": 13896,
    "cacheReadInputTokens": 13896,
    "cacheWriteInputTokenCount": 6851,
    "cacheWriteInputTokens": 6851,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 20857
  },
  "metrics": {
    "latencyMs": 1525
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
          "toolUseId": "tooluse_GaHGeyL2KUBQ8Pigrkp8eD",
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
          "toolUseId": "tooluse_GaHGeyL2KUBQ8Pigrkp8eD",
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
    "input_tokens": 23407,
    "output_tokens": 109,
    "total_tokens": 23516,
    "provider_total_tokens": 23516,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20747,
    "cache_write_input_tokens": 2659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.147530726999321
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
            "toolUseId": "tooluse_O2cmckNQT7sh37AYsdGcBD",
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
    "cacheReadInputTokenCount": 20747,
    "cacheReadInputTokens": 20747,
    "cacheWriteInputTokenCount": 2659,
    "cacheWriteInputTokens": 2659,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 23516
  },
  "metrics": {
    "latencyMs": 1410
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
          "toolUseId": "tooluse_O2cmckNQT7sh37AYsdGcBD",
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
          "toolUseId": "tooluse_O2cmckNQT7sh37AYsdGcBD",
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
    "input_tokens": 25956,
    "output_tokens": 70,
    "total_tokens": 26026,
    "provider_total_tokens": 26026,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23406,
    "cache_write_input_tokens": 2549
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4624963189999107
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخرجت جميع المعلومات. سأبني الآن الملفين المطلوبين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_jcI2AXnZQZ9QJXXI8CpeIp",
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
    "cacheReadInputTokenCount": 23406,
    "cacheReadInputTokens": 23406,
    "cacheWriteInputTokenCount": 2549,
    "cacheWriteInputTokens": 2549,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 26026
  },
  "metrics": {
    "latencyMs": 1565
  }
}
```

### Model text, verbatim

استخرجت جميع المعلومات. سأبني الآن الملفين المطلوبين وأحفظهما معاً.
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
        "text": "استخرجت جميع المعلومات. سأبني الآن الملفين المطلوبين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_jcI2AXnZQZ9QJXXI8CpeIp",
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
          "toolUseId": "tooluse_jcI2AXnZQZ9QJXXI8CpeIp",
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
    "input_tokens": 26063,
    "output_tokens": 6041,
    "total_tokens": 32104,
    "provider_total_tokens": 32104,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25955,
    "cache_write_input_tokens": 107
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.004077591998794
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
              "texts": [
                {
                  "name": "result.json",
                  "content": {
                    "registration": {
                      "beirut_published_days": 1,
                      "delay_threshold_days": 45,
                      "syrian_or_understudy_passport_substitution": true
                    },
                    "abroad_copy": {
                      "channel": "السفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية للمتوفى في لبنان",
                      "required_document": "صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل"
                    },
                    "archive_copy": {
                      "application_stamp_lbp": 100000,
                      "document_stamp_lbp": 100000,
                      "one_request_one_copy_stamp_total_lbp": 200000,
                      "with_number_and_date_minutes": 15,
                      "without_number_and_date_minutes": null
                    },
                    "fee_scope": {
                      "registration_fees_page": "صفحة دائرة وقوعات الأجانب (LB-DGCS-FOREIGN): طابع مالي 1000 ل.ل على كل مستند ثبوتي؛ غرامة تأخير 5000–10000 ل.ل إذا كانت الوفاة قبل 29/12/1997، وغرامة 100000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997).",
                      "archive_copy_fees_page": "صفحة دائرة الإحصاء والميكروفيلم (LB-DGCS-ARCHIVE): طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة = 200000 ل.ل للطلب الواحد/النسخة الواحدة.",
                      "old_id_substitution_note": "عند تعذّر ضم رقم وتاريخ الوثيقة في طلب الأرشيف، يُستعاض بالهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة؛ لا تُخلط بديلاً عن رقم الوثيقة الأصلي إذا كان متاحاً.",
                      "no_mixing_rule": "لا يمكن الجمع بين مسار الأرشيف ومسار وقوعات الأجانب في معاملة واحدة؛ كل مسار له مرجعه ورسومه المستقلة."
                    },
                    "nodes": [
                      {
                        "id": "N01",
                        "actor": "ذوو المتوفى أو صاحب العلاقة",
                        "action": "تحديد نطاق الحادثة الجغرافي: هل حصلت الوفاة ضمن نطاق محافظة بيروت؟",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N02A",
                        "actor": "ذوو المتوفى أو صاحب العلاقة",
                        "action": "[مسار بيروت] إعداد المستندات: وثيقة وفاة موثقة من مختار المحلة + توقيع شاهدين + توقيع الطبيب (عند وجوده)، جواز سفر المتوفى أو مطابقة القيد (للسوري أو قيد الدرس)، إفادة من السفارة المختصة بقيوده ووضعه العائلي.",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N02B",
                        "actor": "ذوو المتوفى أو صاحب العلاقة",
                        "action": "[مسار خارج بيروت] تقديم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي — مع المستندات ذاتها المذكورة في N02A.",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N03",
                        "actor": "دائرة وقوعات الأجانب (وزارة الداخلية — بيروت)",
                        "action": "استلام الملف والتدقيق والتسجيل في سجل الوارد.",
                        "requires": [
                          "N02A"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N04",
                        "actor": "دائرة وقوعات الأجانب",
                        "action": "تحويل الملف للمطابقة: إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس.",
                        "requires": [
                          "N03"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N05",
                        "actor": "دائرة وقوعات الأجانب",
                        "action": "تنفيذ وثيقة الوفاة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى الأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد.",
                        "requires": [
                          "N04"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N06",
                        "actor": "صاحب العلاقة (من خارج لبنان)",
                        "action": "[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان، مع تقديم صورة عن الوثيقة أو تاريخ الوفاة بالتفصيل.",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N07",
                        "actor": "صاحب العلاقة",
                        "action": "[مسار نسخة عبر الأرشيف] تحضير طلب مصدق من المختار يتضمن رقم وتاريخ الوثيقة (أو الهوية القديمة بديلاً عند تعذّره).",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N08",
                        "actor": "مأمور النفوس المختص",
                        "action": "تحويل الطلب إلى دائرة الإحصاء والميكروفيلم: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.",
                        "requires": [
                          "N07"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N09",
                        "actor": "دائرة الإحصاء والميكروفيلم",
                        "action": "استلام الطلب وتسجيله وإعطاؤه رقماً.",
                        "requires": [
                          "N08"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10A",
                        "actor": "دائرة الإحصاء والميكروفيلم",
                        "action": "[رقم وتاريخ متوفران] تسليم النسخة فوراً لصاحب العلاقة أو وكيله القانوني. مدة الإنجاز: 15 دقيقة.",
                        "requires": [
                          "N09"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10B",
                        "actor": "دائرة الإحصاء والميكروفيلم",
                        "action": "[ورد بالبريد الرسمي] إعادة إرسال النسخة المطلوبة إلى المرجع الأساسي الذي وردت منه. المدة غير محددة في المنشور.",
                        "requires": [
                          "N09"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N11",
                        "actor": "صاحب العلاقة أو المرجع",
                        "action": "سداد الرسوم: طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة (إجمالي 200000 ل.ل للطلب الواحد/النسخة الواحدة).",
                        "requires": [
                          "N09"
                        ],
                        "status": "planned"
                      }
                    ],
                    "unknown_inputs": {
                      "nationality": null,
                      "event_place": null,
                      "event_date": null,
                      "document_number": null,
                      "execution_date": null,
                      "applicant_authority": null
                    }
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسارات وفاة الأجنبي وتحصيل نسخة من وثيقة منفذة في لبنان\n\n> **مصدر البيانات:** المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات  \n> **الوثائق المرجعية:**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم  \n\n---\n\n## 1. تسجيل وفاة الأجنبي (registration)\n\n### 1-أ. داخل نطاق محافظة بيروت\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — وزارة الداخلية والبلديات، الحمراء–الصنائع.\n\n**المرفقات المطلوبة:**\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظمة ومصدقة من مختار المحلة | موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده |\n| 2 | صورة عن جواز سفر المتوفى | يُستعاض بمطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس |\n| 3 | إفادة من السفارة المختصة | تتضمن قيوده ووضعه العائلي |\n\n**آلية سير الملف:**\n1. تقديم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب.\n2. التدقيق والتسجيل في سجل الوارد.\n3. التحويل للمطابقة إلى المديرية العامة للأمن العام (إن كان المتوفى من جنسية قيد الدرس).\n4. تنفيذ وثيقة الوفاة.\n5. إحالة نسخة من الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين **أو** إلى الأمن العام (للجنسية قيد الدرس).\n\n**مدة الإنجاز:** يوم واحد.\n\n**الرسوم:**\n- طابع مالي بقيمة **1,000 ل.ل** على كل مستند ثبوتي يُقدم للإدارة.\n- **غرامة تأخير:** إذا كانت الوفاة حاصلة **قبل 29/12/1997**: 5,000–10,000 ل.ل.\n- إذا كانت الوفاة **بعد 29/12/1997** وتجاوز تاريخها **45 يوماً**: 100,000 ل.ل.\n- المرجع: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية، قانون رقم 665 تاريخ 30/12/1997.\n\n---\n\n### 1-ب. خارج نطاق محافظة بيروت\n\n**الجهة المختصة:** قلم النفوس أو قسم النفوس في المحافظة التي حصلت فيها الواقعة.\n\n- تقدَّم المعاملة مع المستندات ذاتها المذكورة في 1-أ مباشرةً إلى الجهة المحلية المختصة.\n- لا تُقدَّم إلى دائرة وقوعات الأجانب في بيروت.\n\n---\n\n## 2. تحصيل نسخة من الخارج (abroad_copy)\n\n**القناة الوحيدة المنصوص عليها:**  \nيتوجب على صاحب العلاقة الاتصال بـ:\n- **السفارة اللبنانية** في بلد الإقامة، **أو**\n- **البعثة الدبلوماسية لبلد المتوفى** في لبنان.\n\n**المستند المطلوب:** صورة عن الوثيقة المطلوبة، أو على الأقل **تاريخ الوفاة بالتفصيل**.\n\n> ⚠️ لا يوجد في المنشور مدة أو رسوم محددة لهذا المسار.\n\n---\n\n## 3. تحصيل نسخة عبر دائرة الإحصاء والميكروفيلم (archive_copy)\n\n**الجهة المختصة:** دائرة الإحصاء والميكروفيلم — المديرية العامة للأحوال الشخصية.\n\n**المرفقات المطلوبة:**\n\n| # | المستند |\n|---|--------|\n| 1 | طلب من صاحب العلاقة مصدق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة** |\n| بديل | إذا تعذّر ضم رقم وتاريخ الوثيقة: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة |\n\n**آلية سير الملف:**\n1. يقدَّم الطلب إلى **مأمور النفوس المختص** الذي يحيله إلى دائرة الإحصاء:\n   - بالبريد الرسمي، **أو**\n   - بيد صاحب العلاقة أو وكيله القانوني.\n2. تسجيل المعاملة في دائرة الإحصاء وإعطاؤها رقماً.\n3. **إذا وُجد رقم وتاريخ تنفيذ الوثيقة:** تُسلَّم النسخة فوراً للمستدعي أو وكيله القانوني (**15 دقيقة**).\n4. **إذا وردت بالبريد الرسمي:** تُعاد إلى مرجعها الأساسي (المدة غير محددة في المنشور).\n\n**الرسوم:**\n- طابع مالي **100,000 ل.ل** على الطلب.\n- طابع مالي **100,000 ل.ل** على الوثيقة.\n- **الإجمالي للطلب الواحد/النسخة الواحدة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود تطبيق الأرقام والرسوم القديمة (fee_scope)\n\n| النقطة | التفاصيل |\n|--------|----------|\n| **اختلاف رسوم الصفحتين** | صفحة وقوعات الأجانب: 1,000 ل.ل/مستند + غرامات؛ صفحة الأرشيف: 200,000 ل.ل مجموع طلب+وثيقة |\n| **الغرامة التاريخية** | معيار 29/12/1997 هو تاريخ صدور قانون 665؛ الوقائع السابقة لها غرامة مخففة (5,000–10,000) |\n| **حد الغرامة بعد القانون** | تجاوز 45 يوماً من تاريخ الوفاة يُفضي إلى غرامة 100,000 ل.ل |\n| **عدم خلط المسارات** | الأرشيف مرجعه مأمور النفوس؛ وقوعات الأجانب مرجعها دائرة بيروت؛ لا يجوز دفع رسوم أحدهما في مسار الآخر |\n| **الأرقام القديمة (هويات)** | تُستخدم فقط عند تعذّر الحصول على رقم الوثيقة وتاريخها، وهي وسيلة بحثية لا رسوم إضافية منصوص عليها لها |\n\n---\n\n## 5. مدخلات غير محددة (unknown_inputs)\n\nالمعلومات التالية لم تُعطَ في الطلب وتؤثر على تحديد المسار:\n\n| الحقل | القيمة | أثر على المسار |\n|-------|--------|----------------|\n| `nationality` | غير محدد | يحدد مسار المطابقة (قيد الدرس ← أمن عام / سوري ← مطابقة قيد) |\n| `event_place` | غير محدد | يحدد الجهة: بيروت أم محافظة أخرى |\n| `event_date` | غير محدد | يحدد الغرامة المطبقة (قبل/بعد 29/12/1997 ومقدار التأخر) |\n| `document_number` | غير محدد | يحدد سرعة الأرشيف (15 دقيقة أو بريد رسمي) |\n| `execution_date` | غير محدد | مطلوب لحساب مدة التأخر |\n| `applicant_authority` | غير محدد | يحدد قناة الإحالة (بيد صاحب العلاقة أم وكيله أم بريد رسمي) |\n\n---\n\n## 6. جهات الاتصال\n\n- **المديرية العامة للأحوال الشخصية** — الحمراء، الصنائع  \n- هاتف: 01 741 883 — 01 340 230 — 01 741 890  \n- فاكس: 01 741 891  \n\n---\n\n## 7. تنبيهات المراجعة\n\n- تواريخ النفاذ الفعلية للأرقام الواردة في المنشور المحفوظ **غير موثقة** (لا `effective_from` ولا `effective_until`)؛ يجب التحقق من الأرقام بصورة رسمية قبل أي استخدام.\n- مراجعة بشرية مستقلة للاستخراج لا تزال **معلقة** على كلا الوثيقتين.\n- تاريخ الحفظ (2026-11-07) هو تاريخ الالتقاط وليس تاريخ سريان المنشور.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_teowEfvFvDAp0qwSyG4Vhn",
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
        "inputTokens": 107,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25955,
    "cacheReadInputTokens": 25955,
    "cacheWriteInputTokenCount": 107,
    "cacheWriteInputTokens": 107,
    "inputTokens": 1,
    "outputTokens": 6041,
    "serverToolUsage": {},
    "totalTokens": 32104
  },
  "metrics": {
    "latencyMs": 53017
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
            "texts": [
              {
                "name": "result.json",
                "content": {
                  "registration": {
                    "beirut_published_days": 1,
                    "delay_threshold_days": 45,
                    "syrian_or_understudy_passport_substitution": true
                  },
                  "abroad_copy": {
                    "channel": "السفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية للمتوفى في لبنان",
                    "required_document": "صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل"
                  },
                  "archive_copy": {
                    "application_stamp_lbp": 100000,
                    "document_stamp_lbp": 100000,
                    "one_request_one_copy_stamp_total_lbp": 200000,
                    "with_number_and_date_minutes": 15,
                    "without_number_and_date_minutes": null
                  },
                  "fee_scope": {
                    "registration_fees_page": "صفحة دائرة وقوعات الأجانب (LB-DGCS-FOREIGN): طابع مالي 1000 ل.ل على كل مستند ثبوتي؛ غرامة تأخير 5000–10000 ل.ل إذا كانت الوفاة قبل 29/12/1997، وغرامة 100000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997).",
                    "archive_copy_fees_page": "صفحة دائرة الإحصاء والميكروفيلم (LB-DGCS-ARCHIVE): طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة = 200000 ل.ل للطلب الواحد/النسخة الواحدة.",
                    "old_id_substitution_note": "عند تعذّر ضم رقم وتاريخ الوثيقة في طلب الأرشيف، يُستعاض بالهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة؛ لا تُخلط بديلاً عن رقم الوثيقة الأصلي إذا كان متاحاً.",
                    "no_mixing_rule": "لا يمكن الجمع بين مسار الأرشيف ومسار وقوعات الأجانب في معاملة واحدة؛ كل مسار له مرجعه ورسومه المستقلة."
                  },
                  "nodes": [
                    {
                      "id": "N01",
                      "actor": "ذوو المتوفى أو صاحب العلاقة",
                      "action": "تحديد نطاق الحادثة الجغرافي: هل حصلت الوفاة ضمن نطاق محافظة بيروت؟",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N02A",
                      "actor": "ذوو المتوفى أو صاحب العلاقة",
                      "action": "[مسار بيروت] إعداد المستندات: وثيقة وفاة موثقة من مختار المحلة + توقيع شاهدين + توقيع الطبيب (عند وجوده)، جواز سفر المتوفى أو مطابقة القيد (للسوري أو قيد الدرس)، إفادة من السفارة المختصة بقيوده ووضعه العائلي.",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N02B",
                      "actor": "ذوو المتوفى أو صاحب العلاقة",
                      "action": "[مسار خارج بيروت] تقديم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي — مع المستندات ذاتها المذكورة في N02A.",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N03",
                      "actor": "دائرة وقوعات الأجانب (وزارة الداخلية — بيروت)",
                      "action": "استلام الملف والتدقيق والتسجيل في سجل الوارد.",
                      "requires": [
                        "N02A"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N04",
                      "actor": "دائرة وقوعات الأجانب",
                      "action": "تحويل الملف للمطابقة: إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس.",
                      "requires": [
                        "N03"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N05",
                      "actor": "دائرة وقوعات الأجانب",
                      "action": "تنفيذ وثيقة الوفاة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى الأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد.",
                      "requires": [
                        "N04"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N06",
                      "actor": "صاحب العلاقة (من خارج لبنان)",
                      "action": "[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان، مع تقديم صورة عن الوثيقة أو تاريخ الوفاة بالتفصيل.",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N07",
                      "actor": "صاحب العلاقة",
                      "action": "[مسار نسخة عبر الأرشيف] تحضير طلب مصدق من المختار يتضمن رقم وتاريخ الوثيقة (أو الهوية القديمة بديلاً عند تعذّره).",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N08",
                      "actor": "مأمور النفوس المختص",
                      "action": "تحويل الطلب إلى دائرة الإحصاء والميكروفيلم: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.",
                      "requires": [
                        "N07"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N09",
                      "actor": "دائرة الإحصاء والميكروفيلم",
                      "action": "استلام الطلب وتسجيله وإعطاؤه رقماً.",
                      "requires": [
                        "N08"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10A",
                      "actor": "دائرة الإحصاء والميكروفيلم",
                      "action": "[رقم وتاريخ متوفران] تسليم النسخة فوراً لصاحب العلاقة أو وكيله القانوني. مدة الإنجاز: 15 دقيقة.",
                      "requires": [
                        "N09"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10B",
                      "actor": "دائرة الإحصاء والميكروفيلم",
                      "action": "[ورد بالبريد الرسمي] إعادة إرسال النسخة المطلوبة إلى المرجع الأساسي الذي وردت منه. المدة غير محددة في المنشور.",
                      "requires": [
                        "N09"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N11",
                      "actor": "صاحب العلاقة أو المرجع",
                      "action": "سداد الرسوم: طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة (إجمالي 200000 ل.ل للطلب الواحد/النسخة الواحدة).",
                      "requires": [
                        "N09"
                      ],
                      "status": "planned"
                    }
                  ],
                  "unknown_inputs": {
                    "nationality": null,
                    "event_place": null,
                    "event_date": null,
                    "document_number": null,
                    "execution_date": null,
                    "applicant_authority": null
                  }
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسارات وفاة الأجنبي وتحصيل نسخة من وثيقة منفذة في لبنان\n\n> **مصدر البيانات:** المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات  \n> **الوثائق المرجعية:**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم  \n\n---\n\n## 1. تسجيل وفاة الأجنبي (registration)\n\n### 1-أ. داخل نطاق محافظة بيروت\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — وزارة الداخلية والبلديات، الحمراء–الصنائع.\n\n**المرفقات المطلوبة:**\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظمة ومصدقة من مختار المحلة | موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده |\n| 2 | صورة عن جواز سفر المتوفى | يُستعاض بمطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس |\n| 3 | إفادة من السفارة المختصة | تتضمن قيوده ووضعه العائلي |\n\n**آلية سير الملف:**\n1. تقديم الوثيقة مع المستندات إلى دائرة وقوعات الأجانب.\n2. التدقيق والتسجيل في سجل الوارد.\n3. التحويل للمطابقة إلى المديرية العامة للأمن العام (إن كان المتوفى من جنسية قيد الدرس).\n4. تنفيذ وثيقة الوفاة.\n5. إحالة نسخة من الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين **أو** إلى الأمن العام (للجنسية قيد الدرس).\n\n**مدة الإنجاز:** يوم واحد.\n\n**الرسوم:**\n- طابع مالي بقيمة **1,000 ل.ل** على كل مستند ثبوتي يُقدم للإدارة.\n- **غرامة تأخير:** إذا كانت الوفاة حاصلة **قبل 29/12/1997**: 5,000–10,000 ل.ل.\n- إذا كانت الوفاة **بعد 29/12/1997** وتجاوز تاريخها **45 يوماً**: 100,000 ل.ل.\n- المرجع: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية، قانون رقم 665 تاريخ 30/12/1997.\n\n---\n\n### 1-ب. خارج نطاق محافظة بيروت\n\n**الجهة المختصة:** قلم النفوس أو قسم النفوس في المحافظة التي حصلت فيها الواقعة.\n\n- تقدَّم المعاملة مع المستندات ذاتها المذكورة في 1-أ مباشرةً إلى الجهة المحلية المختصة.\n- لا تُقدَّم إلى دائرة وقوعات الأجانب في بيروت.\n\n---\n\n## 2. تحصيل نسخة من الخارج (abroad_copy)\n\n**القناة الوحيدة المنصوص عليها:**  \nيتوجب على صاحب العلاقة الاتصال بـ:\n- **السفارة اللبنانية** في بلد الإقامة، **أو**\n- **البعثة الدبلوماسية لبلد المتوفى** في لبنان.\n\n**المستند المطلوب:** صورة عن الوثيقة المطلوبة، أو على الأقل **تاريخ الوفاة بالتفصيل**.\n\n> ⚠️ لا يوجد في المنشور مدة أو رسوم محددة لهذا المسار.\n\n---\n\n## 3. تحصيل نسخة عبر دائرة الإحصاء والميكروفيلم (archive_copy)\n\n**الجهة المختصة:** دائرة الإحصاء والميكروفيلم — المديرية العامة للأحوال الشخصية.\n\n**المرفقات المطلوبة:**\n\n| # | المستند |\n|---|--------|\n| 1 | طلب من صاحب العلاقة مصدق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة** |\n| بديل | إذا تعذّر ضم رقم وتاريخ الوثيقة: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة |\n\n**آلية سير الملف:**\n1. يقدَّم الطلب إلى **مأمور النفوس المختص** الذي يحيله إلى دائرة الإحصاء:\n   - بالبريد الرسمي، **أو**\n   - بيد صاحب العلاقة أو وكيله القانوني.\n2. تسجيل المعاملة في دائرة الإحصاء وإعطاؤها رقماً.\n3. **إذا وُجد رقم وتاريخ تنفيذ الوثيقة:** تُسلَّم النسخة فوراً للمستدعي أو وكيله القانوني (**15 دقيقة**).\n4. **إذا وردت بالبريد الرسمي:** تُعاد إلى مرجعها الأساسي (المدة غير محددة في المنشور).\n\n**الرسوم:**\n- طابع مالي **100,000 ل.ل** على الطلب.\n- طابع مالي **100,000 ل.ل** على الوثيقة.\n- **الإجمالي للطلب الواحد/النسخة الواحدة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود تطبيق الأرقام والرسوم القديمة (fee_scope)\n\n| النقطة | التفاصيل |\n|--------|----------|\n| **اختلاف رسوم الصفحتين** | صفحة وقوعات الأجانب: 1,000 ل.ل/مستند + غرامات؛ صفحة الأرشيف: 200,000 ل.ل مجموع طلب+وثيقة |\n| **الغرامة التاريخية** | معيار 29/12/1997 هو تاريخ صدور قانون 665؛ الوقائع السابقة لها غرامة مخففة (5,000–10,000) |\n| **حد الغرامة بعد القانون** | تجاوز 45 يوماً من تاريخ الوفاة يُفضي إلى غرامة 100,000 ل.ل |\n| **عدم خلط المسارات** | الأرشيف مرجعه مأمور النفوس؛ وقوعات الأجانب مرجعها دائرة بيروت؛ لا يجوز دفع رسوم أحدهما في مسار الآخر |\n| **الأرقام القديمة (هويات)** | تُستخدم فقط عند تعذّر الحصول على رقم الوثيقة وتاريخها، وهي وسيلة بحثية لا رسوم إضافية منصوص عليها لها |\n\n---\n\n## 5. مدخلات غير محددة (unknown_inputs)\n\nالمعلومات التالية لم تُعطَ في الطلب وتؤثر على تحديد المسار:\n\n| الحقل | القيمة | أثر على المسار |\n|-------|--------|----------------|\n| `nationality` | غير محدد | يحدد مسار المطابقة (قيد الدرس ← أمن عام / سوري ← مطابقة قيد) |\n| `event_place` | غير محدد | يحدد الجهة: بيروت أم محافظة أخرى |\n| `event_date` | غير محدد | يحدد الغرامة المطبقة (قبل/بعد 29/12/1997 ومقدار التأخر) |\n| `document_number` | غير محدد | يحدد سرعة الأرشيف (15 دقيقة أو بريد رسمي) |\n| `execution_date` | غير محدد | مطلوب لحساب مدة التأخر |\n| `applicant_authority` | غير محدد | يحدد قناة الإحالة (بيد صاحب العلاقة أم وكيله أم بريد رسمي) |\n\n---\n\n## 6. جهات الاتصال\n\n- **المديرية العامة للأحوال الشخصية** — الحمراء، الصنائع  \n- هاتف: 01 741 883 — 01 340 230 — 01 741 890  \n- فاكس: 01 741 891  \n\n---\n\n## 7. تنبيهات المراجعة\n\n- تواريخ النفاذ الفعلية للأرقام الواردة في المنشور المحفوظ **غير موثقة** (لا `effective_from` ولا `effective_until`)؛ يجب التحقق من الأرقام بصورة رسمية قبل أي استخدام.\n- مراجعة بشرية مستقلة للاستخراج لا تزال **معلقة** على كلا الوثيقتين.\n- تاريخ الحفظ (2026-11-07) هو تاريخ الالتقاط وليس تاريخ سريان المنشور.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_teowEfvFvDAp0qwSyG4Vhn",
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
          "toolUseId": "tooluse_teowEfvFvDAp0qwSyG4Vhn",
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
    "input_tokens": 48975,
    "output_tokens": 6563,
    "total_tokens": 55538,
    "provider_total_tokens": 55538,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26062,
    "cache_write_input_tokens": 22912
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 60.53229741500036
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن محتوى JSON يحتاج إلى أن يكون نصاً (string) وليس كائناً. سأعيد البناء."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "foreign-death-roadmap-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel\": \"الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان\",\n    \"required_document\": \"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\",\n    \"fee_note\": \"لا توجد رسوم أو مدة منصوص عليها في المنشور لهذا المسار\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null\n  },\n  \"fee_scope\": {\n    \"registration_fees_page\": \"صفحة دائرة وقوعات الأجانب (LB-DGCS-FOREIGN): طابع مالي 1000 ل.ل على كل مستند ثبوتي يقدم للإدارة؛ غرامة تأخير 5000-10000 ل.ل إذا كانت الوفاة قبل 29/12/1997، وغرامة 100000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997).\",\n    \"archive_copy_fees_page\": \"صفحة دائرة الإحصاء والميكروفيلم (LB-DGCS-ARCHIVE): طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة = 200000 ل.ل للطلب الواحد/النسخة الواحدة.\",\n    \"no_mixing_rule\": \"لا يجوز الجمع بين مسار الأرشيف ومسار وقوعات الأجانب في معاملة واحدة؛ كل مسار له مرجعه ورسومه المستقلة.\",\n    \"old_id_substitution_note\": \"عند تعذّر ضم رقم وتاريخ الوثيقة في طلب الأرشيف يستعاض بالهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة؛ لا تُخلط بديلاً عن رقم الوثيقة الأصلي إذا كان متاحاً.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"تحديد النطاق الجغرافي للحادثة: هل حصلت الوفاة ضمن نطاق محافظة بيروت؟\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02A\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"[مسار بيروت] إعداد المستندات: وثيقة وفاة منظمة ومصدقة من مختار المحلة + توقيع شاهدين + توقيع الطبيب فاحص الجثة عند وجوده + صورة جواز سفر المتوفى (أو مطابقة القيد للسوري/قيد الدرس) + إفادة من السفارة المختصة بقيوده ووضعه العائلي.\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02B\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"[مسار خارج بيروت] تقديم المعاملة مع المستندات ذاتها إلى قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي.\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"دائرة وقوعات الأجانب (وزارة الداخلية — بيروت)\",\n      \"action\": \"استلام الملف والتدقيق والتسجيل في سجل الوارد.\",\n      \"requires\": [\"N02A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"تحويل الملف للمطابقة إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس.\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"تنفيذ وثيقة الوفاة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى الأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد.\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"صاحب العلاقة (من خارج لبنان)\",\n      \"action\": \"[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان، مع تقديم صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل.\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار نسخة عبر الأرشيف] تحضير طلب مصدق من المختار يتضمن رقم وتاريخ الوثيقة (أو الهوية القديمة بديلاً عند تعذّره).\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مأمور النفوس المختص\",\n      \"action\": \"تحويل الطلب إلى دائرة الإحصاء والميكروفيلم: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"استلام الطلب وتسجيله وإعطاؤه رقماً.\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10A\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"[رقم وتاريخ متوفران] تسليم النسخة فوراً لصاحب العلاقة أو وكيله القانوني. مدة الإنجاز: 15 دقيقة.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10B\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"[وردت بالبريد الرسمي] إعادة إرسال النسخة المطلوبة إلى المرجع الأساسي الذي وردت منه. المدة غير محددة في المنشور.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"صاحب العلاقة أو المرجع\",\n      \"action\": \"سداد الرسوم: طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة (إجمالي 200000 ل.ل للطلب الواحد/النسخة الواحدة).\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسارات وفاة الأجنبي وتحصيل نسخة من وثيقة منفذة في لبنان\n\n> **مصدر البيانات:** المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات  \n> **الوثائق المرجعية:**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم  \n\n---\n\n## 1. تسجيل وفاة الأجنبي (registration)\n\n### 1-أ. داخل نطاق محافظة بيروت\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — وزارة الداخلية والبلديات، الحمراء–الصنائع.\n\n**المرفقات المطلوبة:**\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظمة ومصدقة من مختار المحلة | موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده |\n| 2 | صورة عن جواز سفر المتوفى | يستعاض بمطابقة القيد إذا كان المتوفى سورياً أو من جنسية قيد الدرس |\n| 3 | إفادة من السفارة المختصة | تتضمن قيوده ووضعه العائلي |\n\n**آلية سير الملف:**\n1. تقديم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب.\n2. التدقيق والتسجيل في سجل الوارد.\n3. التحويل للمطابقة إلى المديرية العامة للأمن العام (إن كان المتوفى من جنسية قيد الدرس).\n4. تنفيذ وثيقة الوفاة.\n5. إحالة نسخة من الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين **أو** إلى الأمن العام (للجنسية قيد الدرس).\n\n**مدة الإنجاز:** يوم واحد.\n\n**الرسوم:**\n- طابع مالي **1,000 ل.ل** على كل مستند ثبوتي يُقدم للإدارة.\n- **غرامة تأخير** إذا كانت الوفاة حاصلة قبل 29/12/1997: 5,000–10,000 ل.ل.\n- إذا كانت الوفاة بعد 29/12/1997 وتجاوز تاريخها **45 يوماً**: غرامة 100,000 ل.ل.\n- المرجع القانوني: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية، قانون رقم 665 تاريخ 30/12/1997.\n\n---\n\n### 1-ب. خارج نطاق محافظة بيروت\n\n**الجهة المختصة:** قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي الذي حصلت فيه الوفاة.\n\n- تُقدَّم المعاملة مع المستندات ذاتها المذكورة في 1-أ مباشرةً إلى الجهة المحلية المختصة.\n- **لا تُقدَّم** إلى دائرة وقوعات الأجانب في بيروت.\n\n---\n\n## 2. تحصيل نسخة من الخارج (abroad_copy)\n\n**القناة الوحيدة المنصوص عليها:**  \nيتوجب على صاحب العلاقة الاتصال بـ:\n- **السفارة اللبنانية** في بلد الإقامة، **أو**\n- **البعثة الدبلوماسية لبلد المتوفى** في لبنان.\n\n**المستند المطلوب:** صورة عن الوثيقة المطلوبة، أو على الأقل **تاريخ الوفاة بالتفصيل**.\n\n> ⚠️ لا توجد مدة إنجاز أو رسوم محددة في المنشور المحفوظ لهذا المسار.\n\n---\n\n## 3. تحصيل نسخة عبر دائرة الإحصاء والميكروفيلم (archive_copy)\n\n**الجهة المختصة:** دائرة الإحصاء والميكروفيلم — المديرية العامة للأحوال الشخصية.\n\n**المرفقات المطلوبة:**\n\n| # | المستند |\n|---|--------|\n| 1 | طلب من صاحب العلاقة مصدق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة** |\n| بديل | إذا تعذّر ضم رقم وتاريخ الوثيقة: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة |\n\n**آلية سير الملف:**\n1. يُقدَّم الطلب إلى **مأمور النفوس المختص** الذي يحيله إلى دائرة الإحصاء:\n   - بالبريد الرسمي، **أو**\n   - بيد صاحب العلاقة أو وكيله القانوني.\n2. تسجيل المعاملة في دائرة الإحصاء وإعطاؤها رقماً.\n3. **إذا وُجد رقم وتاريخ تنفيذ الوثيقة:** تُسلَّم النسخة فوراً لصاحب العلاقة أو وكيله القانوني — **مدة الإنجاز: 15 دقيقة**.\n4. **إذا وردت بالبريد الرسمي:** تُعاد إلى مرجعها الأساسي — المدة غير محددة في المنشور.\n\n**الرسوم:**\n- طابع مالي **100,000 ل.ل** على الطلب.\n- طابع مالي **100,000 ل.ل** على الوثيقة.\n- **الإجمالي للطلب الواحد/النسخة الواحدة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود تطبيق الأرقام والرسوم (fee_scope)\n\n| النقطة | التفاصيل |\n|--------|----------|\n| **اختلاف رسوم الصفحتين** | صفحة وقوعات الأجانب: 1,000 ل.ل/مستند + غرامات؛ صفحة الأرشيف: 200,000 ل.ل مجموع طلب+وثيقة |\n| **الغرامة التاريخية** | معيار 29/12/1997 هو تاريخ صدور قانون 665؛ الوقائع السابقة لها غرامة مخففة (5,000–10,000) |\n| **حد الغرامة بعد القانون** | تجاوز 45 يوماً من تاريخ الوفاة يُفضي إلى غرامة 100,000 ل.ل |\n| **عدم خلط المسارات** | الأرشيف مرجعه مأمور النفوس؛ وقوعات الأجانب مرجعها دائرة بيروت؛ لا يجوز دفع رسوم أحدهما في مسار الآخر |\n| **الأرقام القديمة (هويات)** | تُستخدم فقط عند تعذّر الحصول على رقم الوثيقة وتاريخها، وهي وسيلة بحثية لا رسوم إضافية منصوص عليها لها |\n\n---\n\n## 5. مدخلات غير محددة (unknown_inputs)\n\nالمعلومات التالية لم تُعطَ في الطلب وتؤثر على تحديد المسار:\n\n| الحقل | القيمة | أثر على المسار |\n|-------|--------|----------------|\n| `nationality` | غير محدد | يحدد مسار المطابقة (قيد الدرس ← أمن عام / سوري ← مطابقة قيد) |\n| `event_place` | غير محدد | يحدد الجهة: بيروت أم محافظة أخرى |\n| `event_date` | غير محدد | يحدد الغرامة المطبقة (قبل/بعد 29/12/1997 ومقدار التأخر) |\n| `document_number` | غير محدد | يحدد سرعة الأرشيف (15 دقيقة أو بريد رسمي) |\n| `execution_date` | غير محدد | مطلوب لحساب مدة التأخر |\n| `applicant_authority` | غير محدد | يحدد قناة الإحالة (بيد صاحب العلاقة أم وكيله أم بريد رسمي) |\n\n---\n\n## 6. جهات الاتصال\n\n- **المديرية العامة للأحوال الشخصية** — الحمراء، الصنائع  \n- هاتف: 01 741 883 — 01 340 230 — 01 741 890  \n- فاكس: 01 741 891  \n\n---\n\n## 7. تنبيهات المراجعة وحدود المدد\n\n- تواريخ النفاذ الفعلية للأرقام الواردة في المنشور المحفوظ **غير موثقة** (`effective_from` و`effective_until` كلاهما `null`)؛ يجب التحقق من الأرقام بصورة رسمية قبل أي استخدام.\n- مراجعة بشرية مستقلة للاستخراج لا تزال **معلقة** على كلتا الوثيقتين.\n- تاريخ الحفظ (2026-11-07) هو تاريخ الالتقاط وليس تاريخ سريان المنشور.\n- مدة إنجاز مسار خارج بيروت وكذلك مسار البريد الرسمي في الأرشيف **غير محددة** في المنشور.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_f5clWVyPMc5FduH4JMDJDG",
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
        "inputTokens": 22912,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26062,
    "cacheReadInputTokens": 26062,
    "cacheWriteInputTokenCount": 22912,
    "cacheWriteInputTokens": 22912,
    "inputTokens": 1,
    "outputTokens": 6563,
    "serverToolUsage": {},
    "totalTokens": 55538
  },
  "metrics": {
    "latencyMs": 59617
  }
}
```

### Model text, verbatim

يبدو أن محتوى JSON يحتاج إلى أن يكون نصاً (string) وليس كائناً. سأعيد البناء.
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
        "text": "يبدو أن محتوى JSON يحتاج إلى أن يكون نصاً (string) وليس كائناً. سأعيد البناء."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "foreign-death-roadmap-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel\": \"الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان\",\n    \"required_document\": \"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\",\n    \"fee_note\": \"لا توجد رسوم أو مدة منصوص عليها في المنشور لهذا المسار\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null\n  },\n  \"fee_scope\": {\n    \"registration_fees_page\": \"صفحة دائرة وقوعات الأجانب (LB-DGCS-FOREIGN): طابع مالي 1000 ل.ل على كل مستند ثبوتي يقدم للإدارة؛ غرامة تأخير 5000-10000 ل.ل إذا كانت الوفاة قبل 29/12/1997، وغرامة 100000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997).\",\n    \"archive_copy_fees_page\": \"صفحة دائرة الإحصاء والميكروفيلم (LB-DGCS-ARCHIVE): طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة = 200000 ل.ل للطلب الواحد/النسخة الواحدة.\",\n    \"no_mixing_rule\": \"لا يجوز الجمع بين مسار الأرشيف ومسار وقوعات الأجانب في معاملة واحدة؛ كل مسار له مرجعه ورسومه المستقلة.\",\n    \"old_id_substitution_note\": \"عند تعذّر ضم رقم وتاريخ الوثيقة في طلب الأرشيف يستعاض بالهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة؛ لا تُخلط بديلاً عن رقم الوثيقة الأصلي إذا كان متاحاً.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"تحديد النطاق الجغرافي للحادثة: هل حصلت الوفاة ضمن نطاق محافظة بيروت؟\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02A\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"[مسار بيروت] إعداد المستندات: وثيقة وفاة منظمة ومصدقة من مختار المحلة + توقيع شاهدين + توقيع الطبيب فاحص الجثة عند وجوده + صورة جواز سفر المتوفى (أو مطابقة القيد للسوري/قيد الدرس) + إفادة من السفارة المختصة بقيوده ووضعه العائلي.\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02B\",\n      \"actor\": \"ذوو المتوفى أو صاحب العلاقة\",\n      \"action\": \"[مسار خارج بيروت] تقديم المعاملة مع المستندات ذاتها إلى قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي.\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"دائرة وقوعات الأجانب (وزارة الداخلية — بيروت)\",\n      \"action\": \"استلام الملف والتدقيق والتسجيل في سجل الوارد.\",\n      \"requires\": [\"N02A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"تحويل الملف للمطابقة إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس.\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"تنفيذ وثيقة الوفاة وإحالة نسخة منها إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى الأمن العام إذا كان المتوفى من جنسية قيد الدرس). مدة الإنجاز: يوم واحد.\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"صاحب العلاقة (من خارج لبنان)\",\n      \"action\": \"[مسار نسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان، مع تقديم صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل.\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار نسخة عبر الأرشيف] تحضير طلب مصدق من المختار يتضمن رقم وتاريخ الوثيقة (أو الهوية القديمة بديلاً عند تعذّره).\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مأمور النفوس المختص\",\n      \"action\": \"تحويل الطلب إلى دائرة الإحصاء والميكروفيلم: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"استلام الطلب وتسجيله وإعطاؤه رقماً.\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10A\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"[رقم وتاريخ متوفران] تسليم النسخة فوراً لصاحب العلاقة أو وكيله القانوني. مدة الإنجاز: 15 دقيقة.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10B\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"[وردت بالبريد الرسمي] إعادة إرسال النسخة المطلوبة إلى المرجع الأساسي الذي وردت منه. المدة غير محددة في المنشور.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"صاحب العلاقة أو المرجع\",\n      \"action\": \"سداد الرسوم: طابع 100000 ل.ل على الطلب + طابع 100000 ل.ل على الوثيقة (إجمالي 200000 ل.ل للطلب الواحد/النسخة الواحدة).\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسارات وفاة الأجنبي وتحصيل نسخة من وثيقة منفذة في لبنان\n\n> **مصدر البيانات:** المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات  \n> **الوثائق المرجعية:**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم  \n\n---\n\n## 1. تسجيل وفاة الأجنبي (registration)\n\n### 1-أ. داخل نطاق محافظة بيروت\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — وزارة الداخلية والبلديات، الحمراء–الصنائع.\n\n**المرفقات المطلوبة:**\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظمة ومصدقة من مختار المحلة | موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده |\n| 2 | صورة عن جواز سفر المتوفى | يستعاض بمطابقة القيد إذا كان المتوفى سورياً أو من جنسية قيد الدرس |\n| 3 | إفادة من السفارة المختصة | تتضمن قيوده ووضعه العائلي |\n\n**آلية سير الملف:**\n1. تقديم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب.\n2. التدقيق والتسجيل في سجل الوارد.\n3. التحويل للمطابقة إلى المديرية العامة للأمن العام (إن كان المتوفى من جنسية قيد الدرس).\n4. تنفيذ وثيقة الوفاة.\n5. إحالة نسخة من الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين **أو** إلى الأمن العام (للجنسية قيد الدرس).\n\n**مدة الإنجاز:** يوم واحد.\n\n**الرسوم:**\n- طابع مالي **1,000 ل.ل** على كل مستند ثبوتي يُقدم للإدارة.\n- **غرامة تأخير** إذا كانت الوفاة حاصلة قبل 29/12/1997: 5,000–10,000 ل.ل.\n- إذا كانت الوفاة بعد 29/12/1997 وتجاوز تاريخها **45 يوماً**: غرامة 100,000 ل.ل.\n- المرجع القانوني: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية، قانون رقم 665 تاريخ 30/12/1997.\n\n---\n\n### 1-ب. خارج نطاق محافظة بيروت\n\n**الجهة المختصة:** قلم النفوس أو قسم النفوس في المحافظة الواقعة في نطاقها الجغرافي الذي حصلت فيه الوفاة.\n\n- تُقدَّم المعاملة مع المستندات ذاتها المذكورة في 1-أ مباشرةً إلى الجهة المحلية المختصة.\n- **لا تُقدَّم** إلى دائرة وقوعات الأجانب في بيروت.\n\n---\n\n## 2. تحصيل نسخة من الخارج (abroad_copy)\n\n**القناة الوحيدة المنصوص عليها:**  \nيتوجب على صاحب العلاقة الاتصال بـ:\n- **السفارة اللبنانية** في بلد الإقامة، **أو**\n- **البعثة الدبلوماسية لبلد المتوفى** في لبنان.\n\n**المستند المطلوب:** صورة عن الوثيقة المطلوبة، أو على الأقل **تاريخ الوفاة بالتفصيل**.\n\n> ⚠️ لا توجد مدة إنجاز أو رسوم محددة في المنشور المحفوظ لهذا المسار.\n\n---\n\n## 3. تحصيل نسخة عبر دائرة الإحصاء والميكروفيلم (archive_copy)\n\n**الجهة المختصة:** دائرة الإحصاء والميكروفيلم — المديرية العامة للأحوال الشخصية.\n\n**المرفقات المطلوبة:**\n\n| # | المستند |\n|---|--------|\n| 1 | طلب من صاحب العلاقة مصدق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة** |\n| بديل | إذا تعذّر ضم رقم وتاريخ الوثيقة: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة |\n\n**آلية سير الملف:**\n1. يُقدَّم الطلب إلى **مأمور النفوس المختص** الذي يحيله إلى دائرة الإحصاء:\n   - بالبريد الرسمي، **أو**\n   - بيد صاحب العلاقة أو وكيله القانوني.\n2. تسجيل المعاملة في دائرة الإحصاء وإعطاؤها رقماً.\n3. **إذا وُجد رقم وتاريخ تنفيذ الوثيقة:** تُسلَّم النسخة فوراً لصاحب العلاقة أو وكيله القانوني — **مدة الإنجاز: 15 دقيقة**.\n4. **إذا وردت بالبريد الرسمي:** تُعاد إلى مرجعها الأساسي — المدة غير محددة في المنشور.\n\n**الرسوم:**\n- طابع مالي **100,000 ل.ل** على الطلب.\n- طابع مالي **100,000 ل.ل** على الوثيقة.\n- **الإجمالي للطلب الواحد/النسخة الواحدة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود تطبيق الأرقام والرسوم (fee_scope)\n\n| النقطة | التفاصيل |\n|--------|----------|\n| **اختلاف رسوم الصفحتين** | صفحة وقوعات الأجانب: 1,000 ل.ل/مستند + غرامات؛ صفحة الأرشيف: 200,000 ل.ل مجموع طلب+وثيقة |\n| **الغرامة التاريخية** | معيار 29/12/1997 هو تاريخ صدور قانون 665؛ الوقائع السابقة لها غرامة مخففة (5,000–10,000) |\n| **حد الغرامة بعد القانون** | تجاوز 45 يوماً من تاريخ الوفاة يُفضي إلى غرامة 100,000 ل.ل |\n| **عدم خلط المسارات** | الأرشيف مرجعه مأمور النفوس؛ وقوعات الأجانب مرجعها دائرة بيروت؛ لا يجوز دفع رسوم أحدهما في مسار الآخر |\n| **الأرقام القديمة (هويات)** | تُستخدم فقط عند تعذّر الحصول على رقم الوثيقة وتاريخها، وهي وسيلة بحثية لا رسوم إضافية منصوص عليها لها |\n\n---\n\n## 5. مدخلات غير محددة (unknown_inputs)\n\nالمعلومات التالية لم تُعطَ في الطلب وتؤثر على تحديد المسار:\n\n| الحقل | القيمة | أثر على المسار |\n|-------|--------|----------------|\n| `nationality` | غير محدد | يحدد مسار المطابقة (قيد الدرس ← أمن عام / سوري ← مطابقة قيد) |\n| `event_place` | غير محدد | يحدد الجهة: بيروت أم محافظة أخرى |\n| `event_date` | غير محدد | يحدد الغرامة المطبقة (قبل/بعد 29/12/1997 ومقدار التأخر) |\n| `document_number` | غير محدد | يحدد سرعة الأرشيف (15 دقيقة أو بريد رسمي) |\n| `execution_date` | غير محدد | مطلوب لحساب مدة التأخر |\n| `applicant_authority` | غير محدد | يحدد قناة الإحالة (بيد صاحب العلاقة أم وكيله أم بريد رسمي) |\n\n---\n\n## 6. جهات الاتصال\n\n- **المديرية العامة للأحوال الشخصية** — الحمراء، الصنائع  \n- هاتف: 01 741 883 — 01 340 230 — 01 741 890  \n- فاكس: 01 741 891  \n\n---\n\n## 7. تنبيهات المراجعة وحدود المدد\n\n- تواريخ النفاذ الفعلية للأرقام الواردة في المنشور المحفوظ **غير موثقة** (`effective_from` و`effective_until` كلاهما `null`)؛ يجب التحقق من الأرقام بصورة رسمية قبل أي استخدام.\n- مراجعة بشرية مستقلة للاستخراج لا تزال **معلقة** على كلتا الوثيقتين.\n- تاريخ الحفظ (2026-11-07) هو تاريخ الالتقاط وليس تاريخ سريان المنشور.\n- مدة إنجاز مسار خارج بيروت وكذلك مسار البريد الرسمي في الأرشيف **غير محددة** في المنشور.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_f5clWVyPMc5FduH4JMDJDG",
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
          "toolUseId": "tooluse_f5clWVyPMc5FduH4JMDJDG",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "9357da21e4698db55360db0543c4609b4026755cb06e4c63bab8176d8f688d5f",
                    "bytes": 7218
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "5dcbca5a01ae3002327ebc8dd1c056ea679ce67861acbd1c990d2856f265992b",
                    "bytes": 8360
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
    "input_tokens": 73494,
    "output_tokens": 2142,
    "total_tokens": 75636,
    "provider_total_tokens": 75636,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48974,
    "cache_write_input_tokens": 24519
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 26.873238793001292
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ تمّ بنجاح. إليك الخلاصة الكاملة مع الأدلة والمسارات المحلية.\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار المحلي |\n|-------|--------------|\n| `result.json` | `bundle/revision-1/result.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## شرح خريطة المسارات\n\n### أولاً — تسجيل وفاة الأجنبي (`registration`)\n\n#### ١-أ. داخل نطاق محافظة بيروت\nتُقدَّم المعاملة مباشرةً إلى **دائرة وقوعات الأجانب** في وزارة الداخلية [LB-DGCS-FOREIGN#p1:L29-L29].\n\n**المرفقات المطلوبة** [LB-DGCS-FOREIGN#p1:L31-L33]:\n1. وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة، موقَّعة من شاهدَين ومن الطبيب فاحص الجثة عند وجوده.\n2. صورة عن جواز سفر المتوفى — **وتُستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس** (`syrian_or_understudy_passport_substitution: true`) [LB-DGCS-FOREIGN#p1:L32-L32].\n3. إفادة من السفارة المختصة بقيوده ووضعه العائلي.\n\n**آلية سير الملف** [LB-DGCS-FOREIGN#p1:L42-L45]:\n- تُدقَّق وتُسجَّل ثم تُنفَّذ.\n- تُحال للمطابقة إلى الأمن العام إن كان المتوفى من جنسية قيد الدرس.\n- تُحال نسخة من الوثيقة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين.\n- **مدة الإنجاز:** يوم واحد (`beirut_published_days: 1`) [LB-DGCS-FOREIGN#p1:L44-L44].\n\n**الرسوم** [LB-DGCS-FOREIGN#p1:L44-L45]:\n- طابع مالي 1,000 ل.ل على كل مستند ثبوتي.\n- غرامة 5,000–10,000 ل.ل إذا كانت الوفاة **قبل 29/12/1997**.\n- غرامة 100,000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (`delay_threshold_days: 45`) — المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997.\n\n#### ١-ب. خارج نطاق محافظة بيروت\n> «إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت، تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» [LB-DGCS-FOREIGN#p1:L35-L35].\n\n---\n\n### ثانياً — طلب نسخة من الخارج (`abroad_copy`)\n> «للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان» [LB-DGCS-FOREIGN#p1:L36-L36].\n\nالمستند المطلوب: صورة عن الوثيقة أو على الأقل تاريخ الوفاة بالتفصيل [LB-DGCS-FOREIGN#p1:L38-L38].\n⚠️ **لا رسوم ولا مدة محددة في المنشور لهذا المسار.**\n\n---\n\n### ثالثاً — طلب نسخة عبر دائرة الإحصاء والميكروفيلم (`archive_copy`)\n\n**المرفق المطلوب** [LB-DGCS-ARCHIVE#p1:L30-L32]:\nطلب مصدَّق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة**. عند تعذُّر ذلك: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة.\n\n**آلية سير الملف** [LB-DGCS-ARCHIVE#p1:L36-L38]:\n- يُقدَّم الطلب لمأمور النفوس المختص الذي يحيله: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.\n- تُسجَّل المعاملة في دائرة الإحصاء وتُعطى رقماً.\n- **إذا وُجد رقم وتاريخ تنفيذ الوثيقة** → تُسلَّم النسخة فوراً: **15 دقيقة** (`with_number_and_date_minutes: 15`).\n- **إذا وردت بالبريد الرسمي** → تُعاد إلى مرجعها الأساسي (المدة غير محددة، `without_number_and_date_minutes: null`).\n\n**الرسوم** [LB-DGCS-ARCHIVE#p1:L38-L38]:\n- طابع مالي **100,000 ل.ل** على الطلب.\n- طابع مالي **100,000 ل.ل** على الوثيقة.\n- **المجموع: 200,000 ل.ل** لطلب واحد/نسخة واحدة (`one_request_one_copy_stamp_total_lbp: 200000`).\n\n---\n\n### رابعاً — حدود الرسوم (`fee_scope`)\nالصفحتان تنتميان لمساريْن مستقليْن تماماً؛ لا تُدفع رسوم أحدهما ضمن مسار الآخر. الهويات القديمة وسيلة بحث لا بديل عن رقم الوثيقة الأصلي.\n\n---\n\n### خامساً — المدخلات غير المحددة (`unknown_inputs`)\nجميعها `null`: الجنسية، مكان الحدث، تاريخ الحدث، رقم الوثيقة، تاريخ التنفيذ، سلطة مقدِّم الطلب — وكل واحدة تؤثر على فرع مختلف من الخريطة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 24519,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48974,
    "cacheReadInputTokens": 48974,
    "cacheWriteInputTokenCount": 24519,
    "cacheWriteInputTokens": 24519,
    "inputTokens": 1,
    "outputTokens": 2142,
    "serverToolUsage": {},
    "totalTokens": 75636
  },
  "metrics": {
    "latencyMs": 25898
  }
}
```

### Model text, verbatim

الحفظ تمّ بنجاح. إليك الخلاصة الكاملة مع الأدلة والمسارات المحلية.

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي |
|-------|--------------|
| `result.json` | `bundle/revision-1/result.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## شرح خريطة المسارات

### أولاً — تسجيل وفاة الأجنبي (`registration`)

#### ١-أ. داخل نطاق محافظة بيروت
تُقدَّم المعاملة مباشرةً إلى **دائرة وقوعات الأجانب** في وزارة الداخلية [LB-DGCS-FOREIGN#p1:L29-L29].

**المرفقات المطلوبة** [LB-DGCS-FOREIGN#p1:L31-L33]:
1. وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة، موقَّعة من شاهدَين ومن الطبيب فاحص الجثة عند وجوده.
2. صورة عن جواز سفر المتوفى — **وتُستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس** (`syrian_or_understudy_passport_substitution: true`) [LB-DGCS-FOREIGN#p1:L32-L32].
3. إفادة من السفارة المختصة بقيوده ووضعه العائلي.

**آلية سير الملف** [LB-DGCS-FOREIGN#p1:L42-L45]:
- تُدقَّق وتُسجَّل ثم تُنفَّذ.
- تُحال للمطابقة إلى الأمن العام إن كان المتوفى من جنسية قيد الدرس.
- تُحال نسخة من الوثيقة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين.
- **مدة الإنجاز:** يوم واحد (`beirut_published_days: 1`) [LB-DGCS-FOREIGN#p1:L44-L44].

**الرسوم** [LB-DGCS-FOREIGN#p1:L44-L45]:
- طابع مالي 1,000 ل.ل على كل مستند ثبوتي.
- غرامة 5,000–10,000 ل.ل إذا كانت الوفاة **قبل 29/12/1997**.
- غرامة 100,000 ل.ل إذا تجاوز تاريخ الوفاة 45 يوماً بعد ذلك التاريخ (`delay_threshold_days: 45`) — المادة 33 وتعديلاتها من قانون 665 تاريخ 30/12/1997.

#### ١-ب. خارج نطاق محافظة بيروت
> «إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت، تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» [LB-DGCS-FOREIGN#p1:L35-L35].

---

### ثانياً — طلب نسخة من الخارج (`abroad_copy`)
> «للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان» [LB-DGCS-FOREIGN#p1:L36-L36].

المستند المطلوب: صورة عن الوثيقة أو على الأقل تاريخ الوفاة بالتفصيل [LB-DGCS-FOREIGN#p1:L38-L38].
⚠️ **لا رسوم ولا مدة محددة في المنشور لهذا المسار.**

---

### ثالثاً — طلب نسخة عبر دائرة الإحصاء والميكروفيلم (`archive_copy`)

**المرفق المطلوب** [LB-DGCS-ARCHIVE#p1:L30-L32]:
طلب مصدَّق من المختار، محوَّل من مأمور النفوس، **وعليه رقم وتاريخ الوثيقة المطلوبة**. عند تعذُّر ذلك: الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة.

**آلية سير الملف** [LB-DGCS-ARCHIVE#p1:L36-L38]:
- يُقدَّم الطلب لمأمور النفوس المختص الذي يحيله: بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني.
- تُسجَّل المعاملة في دائرة الإحصاء وتُعطى رقماً.
- **إذا وُجد رقم وتاريخ تنفيذ الوثيقة** → تُسلَّم النسخة فوراً: **15 دقيقة** (`with_number_and_date_minutes: 15`).
- **إذا وردت بالبريد الرسمي** → تُعاد إلى مرجعها الأساسي (المدة غير محددة، `without_number_and_date_minutes: null`).

**الرسوم** [LB-DGCS-ARCHIVE#p1:L38-L38]:
- طابع مالي **100,000 ل.ل** على الطلب.
- طابع مالي **100,000 ل.ل** على الوثيقة.
- **المجموع: 200,000 ل.ل** لطلب واحد/نسخة واحدة (`one_request_one_copy_stamp_total_lbp: 200000`).

---

### رابعاً — حدود الرسوم (`fee_scope`)
الصفحتان تنتميان لمساريْن مستقليْن تماماً؛ لا تُدفع رسوم أحدهما ضمن مسار الآخر. الهويات القديمة وسيلة بحث لا بديل عن رقم الوثيقة الأصلي.

---

### خامساً — المدخلات غير المحددة (`unknown_inputs`)
جميعها `null`: الجنسية، مكان الحدث، تاريخ الحدث، رقم الوثيقة، تاريخ التنفيذ، سلطة مقدِّم الطلب — وكل واحدة تؤثر على فرع مختلف من الخريطة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 11,
    "user_turns": 0,
    "input_tokens": 245991,
    "output_tokens": 15213,
    "total_tokens": 261204,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 245991,
      "output_tokens": 15213,
      "total_tokens": 261204
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 185193,
      "cache_write_input_tokens": 60788,
      "output_tokens": 15213
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 185193,
      "cache_write_input_tokens": 60788,
      "output_tokens": 15213
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 7218 bytes; SHA-256 `9357da21e4698db55360db0543c4609b4026755cb06e4c63bab8176d8f688d5f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8360 bytes; SHA-256 `5dcbca5a01ae3002327ebc8dd1c056ea679ce67861acbd1c990d2856f265992b`.
