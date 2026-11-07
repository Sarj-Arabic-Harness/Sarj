# Exact Bedrock Converse walkthrough — GOV-TA-LB-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-008-ar",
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
    "conditions_sha256": "10b1df34012c4cb33d94cc60aa9be9936f9cb0bb552f9aefdc5bd198a76d524c",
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
        "text": "أعد خطة عمل مرجعية لتنفيذ قرار قضائي بقيد مولود في لبنان وفق صفحة قيود الأحوال الشخصية، وقارنه بقرار تصحيح القيود. استخرج الوثائق وأدوار المراجع ومساري الموافقة والاعتراض والبديل المسموح لإثبات الزواج. لا يوجد قرار قضائي أو مولود بعينه. احفظ result.json بمفاتيح birth,correction,nodes,unknown_inputs. birth يحتوي published_duration_weeks,fee_lbp عدديْن وmarriage_copy_alternative_available قيمة منطقية، وdocuments قائمة. correction يحتوي fee_lbp عدداً وpublished_duration قيمة null إن لم يذكرها المصدر. nodes رسم اعتماد؛ كل عقدة id,actor,action,requires,status حيث requires قائمة معرفات وstatus دائماً planned. unknown_inputs يحتوي judgment,birth_record,parents_record,approval_decision بقيم null. احفظ review.md مع المقارنة وحدود شرط تجاوز السنة، ولا تجعل مساري الموافقة والاعتراض خطوتين واجبتين بالتتابع. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13334,
    "output_tokens": 28,
    "total_tokens": 13362,
    "provider_total_tokens": 13362,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 626
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8225750520000474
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
            "toolUseId": "tooluse_m9qNBtkfeKlsWG5gTax53C",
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
        "inputTokens": 626,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 626,
    "cacheWriteInputTokens": 626,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13362
  },
  "metrics": {
    "latencyMs": 1078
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
          "toolUseId": "tooluse_m9qNBtkfeKlsWG5gTax53C",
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
          "toolUseId": "tooluse_m9qNBtkfeKlsWG5gTax53C",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-CIVIL",
                    "title": "قيود الأحوال الشخصية",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                    "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      397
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
    "input_tokens": 13552,
    "output_tokens": 109,
    "total_tokens": 13661,
    "provider_total_tokens": 13661,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13331,
    "cache_write_input_tokens": 220
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8744668630001797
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
              "document_id": "LB-DGCS-CIVIL",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_2lsqo4uVvnI6SiH6aXsP59",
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
        "inputTokens": 220,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13331,
    "cacheReadInputTokens": 13331,
    "cacheWriteInputTokenCount": 220,
    "cacheWriteInputTokens": 220,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 13661
  },
  "metrics": {
    "latencyMs": 1207
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "LB-DGCS-CIVIL",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_2lsqo4uVvnI6SiH6aXsP59",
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
          "toolUseId": "tooluse_2lsqo4uVvnI6SiH6aXsP59",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "دوائر اقلام النفوس"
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
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 28,
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 29,
                    "text": "تسجيل طلاق"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "- وثيقة طلاق مُطابقة للقيود ومنظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 32,
                    "text": "- الحكم الشرعي او الروحي (النهائي - صالح للتنفيذ)"
                  },
                  {
                    "line": 33,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 34,
                    "text": "- بيان قيد عائلي للمطلقين وبيان قيد عائلي لوالدي المطلقة."
                  },
                  {
                    "line": 35,
                    "text": "- قرار تنفيذي في حال كان الطلاق غيابياً."
                  },
                  {
                    "line": 36,
                    "text": "- اي مستند آخر مثبت للقيود."
                  },
                  {
                    "line": 37,
                    "text": "<table>"
                  },
                  {
                    "line": 38,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 39,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>من يوم الى ثلاثة ايام</td><td>- ايصال او طابع مالي بقيمة 400 الف ل.ل في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - اضافة ايصال"
                  },
                  {
                    "line": 40,
                    "text": "مالي بقيمة مليون ل.ل بعد انقضاء الشهر من تاريخ العقد. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 41,
                    "text": "</table>"
                  },
                  {
                    "line": 42,
                    "text": "تسجيل زواج"
                  },
                  {
                    "line": 43,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 44,
                    "text": "-وثيقة زواج مطابقة للقيود منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 45,
                    "text": "- عقد الزواج الشرعي ."
                  },
                  {
                    "line": 46,
                    "text": "- اذا كانت الزوجة اجنبية يجب ضم :"
                  },
                  {
                    "line": 47,
                    "text": "1- اقامة صالحة للزوجة"
                  },
                  {
                    "line": 48,
                    "text": "2- مصور عن جواز سفرصالح للزوجة"
                  },
                  {
                    "line": 49,
                    "text": "3- مستند يثبت الوضع العائلي للزوجة ويختلف ذلك بحسب جنسية الزوجة ."
                  },
                  {
                    "line": 50,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 51,
                    "text": "لتسجيل الزواج المدني في لبنان يتوجب أولاً التوجه إلى السفارة أو القنصلية اللبنانية في البلد حيث تم الزواج. تحال المعاملة إلى وزارة الخارجية في لبنان ثم إلى وزارة الداخلية اللبنانية"
                  },
                  {
                    "line": 52,
                    "text": "ثم إلى دائرة النفوس المعنية لتسجيل الزواج."
                  },
                  {
                    "line": 53,
                    "text": "إن زواج اللبناني من أجنبية يستلزم موافقة الأمن العام ( المستندات المطلوبة: كتاب المحكمة او شهادة الزواج الصادرة عن المرجع الروحي – مصور عن جواز سفر الزوجة – مستند يثبت الوضع"
                  },
                  {
                    "line": 54,
                    "text": "العائلي للزوجة – إقامة شرعية للفتاة في حال وجودها على الأراضي اللبنانية – نسخ مصورة عن كافة المستندات – افادة عن اسم الوالدين والمذهب عند الاقتضاء - الحضور إلزامي أو وكالة عن"
                  },
                  {
                    "line": 55,
                    "text": "الغائب"
                  },
                  {
                    "line": 56,
                    "text": "ان المرأة اللبنانية التي تقترن بأجنبي تبقى لبنانية."
                  },
                  {
                    "line": 57,
                    "text": "<table>"
                  },
                  {
                    "line": 58,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 59,
                    "text": "<tr><td>تحال المعاملة من مختار المنطقة التي حصل فيها الزواج إلى مأمور نفوس المنطقة عينها ثم إلى مأمور نفوس منطقة قيد الزوجة للمطابقة ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ. في"
                  },
                  {
                    "line": 60,
                    "text": "حال كان الزوج والزوجة من قلم النفوس نفسه تحال المعاملة إلى مأمور نفوس المنطقة التي حصل فيها الزواج ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ.</td><td>من يوم الى ثلاثة"
                  },
                  {
                    "line": 61,
                    "text": "ايام</td><td>- إيصال أو طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ العقد. + طابع"
                  },
                  {
                    "line": 62,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "</table>"
                  },
                  {
                    "line": 64,
                    "text": "ولادة"
                  },
                  {
                    "line": 65,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 66,
                    "text": "- وثيقة ولادة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 67,
                    "text": "- في حال تعدى تاريخ ولادة المولود السنة يتوجب على ذويه مراجعة القضاء المدني لقيد المولود ."
                  },
                  {
                    "line": 68,
                    "text": "<table>"
                  },
                  {
                    "line": 69,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 70,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ الولادة. -"
                  },
                  {
                    "line": 71,
                    "text": "إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ الولادة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 72,
                    "text": "</table>"
                  },
                  {
                    "line": 73,
                    "text": "وفاة"
                  },
                  {
                    "line": 74,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 75,
                    "text": "- وثيقة وفاة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 76,
                    "text": "- بطاقة هوية المتوفي."
                  },
                  {
                    "line": 77,
                    "text": "- في حال تعدت مدة الوفاة السنة يتوجب على ذوي المتوفي مراجعة القضاء المدني لقيده ."
                  },
                  {
                    "line": 78,
                    "text": "<table>"
                  },
                  {
                    "line": 79,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 80,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة 45 يوماً من تاريخ الوفاة."
                  },
                  {
                    "line": 81,
                    "text": "- إضافة ايصال مالي بقيمة مليونين ل.ل. بعد انقضاء 45 يوماً من تاريخ الوفاة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 82,
                    "text": "</table>"
                  },
                  {
                    "line": 83,
                    "text": "بيان قيد عائلي"
                  },
                  {
                    "line": 84,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 85,
                    "text": "في دائرة النفوس: -طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء)."
                  },
                  {
                    "line": 86,
                    "text": "مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول."
                  },
                  {
                    "line": 87,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 88,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 89,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 90,
                    "text": "عن طريق السفارة اللبنانية في البلد (يلزم توقيع السفير على الطلب)."
                  },
                  {
                    "line": 91,
                    "text": "<table>"
                  },
                  {
                    "line": 92,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 93,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست.</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 الف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف"
                  },
                  {
                    "line": 94,
                    "text": "ل.ل. على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 95,
                    "text": "</table>"
                  },
                  {
                    "line": 96,
                    "text": "بيان قيد إفرادي"
                  },
                  {
                    "line": 97,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 98,
                    "text": "في دائرة النفوس:"
                  },
                  {
                    "line": 99,
                    "text": "يتوجب تقديم طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء) إضافة الى صورتين مصدقتين حسب الأصول."
                  },
                  {
                    "line": 100,
                    "text": "في مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول بالإضافة الى صورتين شمسيتين مصدقتين من المختار ومدون عليهما الاسم الثلاثي لصاحب"
                  },
                  {
                    "line": 101,
                    "text": "العلاقة ورقم ومحل قيده ومذهبه."
                  },
                  {
                    "line": 102,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 103,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 104,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 105,
                    "text": "عن طريق السفارة اللبنانية في البلد ( يلزم توقيع السفير على الطلب وعلى الصورتين الشمسيتين )."
                  },
                  {
                    "line": 106,
                    "text": "<table>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 ألف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف ل.ل."
                  },
                  {
                    "line": 109,
                    "text": "على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "</table>"
                  },
                  {
                    "line": 111,
                    "text": "توفيق قيد"
                  },
                  {
                    "line": 112,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 113,
                    "text": "- طلب مقدم من صاحب العلاقة شخصياً."
                  },
                  {
                    "line": 114,
                    "text": "- بيان قيد عائلي اداري"
                  },
                  {
                    "line": 115,
                    "text": "- صورة طبق الاصل عن وثيقة (الولادة) التي يتم الاستناد اليها لتوفيق القيد"
                  },
                  {
                    "line": 116,
                    "text": "<table>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>يوم واحد او يومين بعد ورود موافقة رئيس الدائرة</td><td>طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "</table>"
                  },
                  {
                    "line": 120,
                    "text": "احكام"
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
    "input_tokens": 19063,
    "output_tokens": 109,
    "total_tokens": 19172,
    "provider_total_tokens": 19172,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13551,
    "cache_write_input_tokens": 5511
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3622104229998513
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_5oCzyZlHQonrUEBPrMToe0",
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
        "inputTokens": 5511,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13551,
    "cacheReadInputTokens": 13551,
    "cacheWriteInputTokenCount": 5511,
    "cacheWriteInputTokens": 5511,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 19172
  },
  "metrics": {
    "latencyMs": 1631
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_5oCzyZlHQonrUEBPrMToe0",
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
          "toolUseId": "tooluse_5oCzyZlHQonrUEBPrMToe0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 122,
                    "text": "- صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 123,
                    "text": "- بيان قيد عائلي"
                  },
                  {
                    "line": 124,
                    "text": "- كامل ملف الدعوى"
                  },
                  {
                    "line": 125,
                    "text": "<table>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 128,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 129,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 130,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين أو ثلاثة أيام على الأكثر بعد بعد موافقة المدير العام"
                  },
                  {
                    "line": 131,
                    "text": "او رئيس الدائرة .</td><td>الطوابع تستوفى في المحكمة</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "</table>"
                  },
                  {
                    "line": 133,
                    "text": "طلب إبدال دين أو مذهب"
                  },
                  {
                    "line": 134,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 135,
                    "text": "ابدال دين أو مذهب:"
                  },
                  {
                    "line": 136,
                    "text": "- طلب ابدال مذهب منظم وفقاً للأصول."
                  },
                  {
                    "line": 137,
                    "text": "- شهادة قبول من المرجع الديني"
                  },
                  {
                    "line": 138,
                    "text": "- بيان قيد لصاحب العلاقة"
                  },
                  {
                    "line": 139,
                    "text": "- مصور عن بطاقات هوية الشاهدين."
                  },
                  {
                    "line": 140,
                    "text": "<table>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>تقدم المعاملة إلى قلم الوارد الذي ينظم له محضراً بتغيير مذهبه مع توقيع شاهدين تحال بعدها المعاملة إلى الموظف المختص الذي يقوم بتنفيذ المعاملة في السجل</td><td>من يوم الى"
                  },
                  {
                    "line": 143,
                    "text": "يومين.</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على الطلب. - إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن المستندات التي تمهر بختم صورة طبق الأصل يرفق بالطلب. + طابع"
                  },
                  {
                    "line": 144,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "</table>"
                  },
                  {
                    "line": 146,
                    "text": "طلب نسخة عن وثائق منفذة (ولادة، زواج، طلاق، وفاة، تبديل مكان)"
                  },
                  {
                    "line": 147,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 148,
                    "text": "طلب من صاحب العلاقة مصدق من مختار منطقة القيد يحدد فيه محل رقم القيد ويقدم الى قلم النفوس."
                  },
                  {
                    "line": 149,
                    "text": "<table>"
                  },
                  {
                    "line": 150,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 151,
                    "text": "<tr><td>يقدم هذا الاستدعاء إلى القلم ينجز في اليوم التالي.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل(عدد 2) على الاستدعاء. طابع مالي بقيمة 1000 ل.ل ( عدد 2) على النسخة.</td></tr>"
                  },
                  {
                    "line": 152,
                    "text": "</table>"
                  },
                  {
                    "line": 153,
                    "text": "تنفيذ الأحكام بعد صدورها"
                  },
                  {
                    "line": 154,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 155,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي مع إحالة من قلم المحكمة إلى الوحدة المختصة."
                  },
                  {
                    "line": 156,
                    "text": "صورة طبق الأصل عن المستندات المرفقة به."
                  },
                  {
                    "line": 157,
                    "text": "<table>"
                  },
                  {
                    "line": 158,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 159,
                    "text": "<tr><td>الحكم القضائي في سجل الوارد ل المعاملة إلى الموظف المختص لبيان القيود وتحال فيما بعد إلى مصلحة النفوس أو رئيس الدائرة لأخذ الموافقة على التنفيذ بعد اقتران هذا الحكم بموافقة"
                  },
                  {
                    "line": 160,
                    "text": "المرجع الصالح..</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 161,
                    "text": "</table>"
                  },
                  {
                    "line": 162,
                    "text": "توحيد قيد الزوجين"
                  },
                  {
                    "line": 163,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 164,
                    "text": "طلب من صاحبة العلاقة يحمل مصادقة المختار على التوقيع تطلب فيه الزوجة اللبنانية توحيد قيدها مع زوجها المتجنس بالجنسية اللبنانية"
                  },
                  {
                    "line": 165,
                    "text": "ولادة الراش2. نسخة عن وثيقة الزواج العائدة لهما والمنفذة باعتبار الزوج أجنبي والزوجة لبنانية."
                  },
                  {
                    "line": 166,
                    "text": "بيان قيد للزوجة (إفرادي أو عائلي) يتضمن الإشارة بأنها متأهلة من زوجها الأجنبي (فلان)."
                  },
                  {
                    "line": 167,
                    "text": "بيان قيد للزوج (إفرادي أو عائلي) يتضمن الإشارة بأنه متأهل من زوجته اللبنانية (فلانة)."
                  },
                  {
                    "line": 168,
                    "text": "<table>"
                  },
                  {
                    "line": 169,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 170,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. ل إلى الموظف المختص والذي بدوره يبين القيود ويحيلها إلى رئيس الدائرة لأخذ الموافقة.</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 171,
                    "text": "</table>"
                  },
                  {
                    "line": 172,
                    "text": "المصادقة على وثائق أحوال شخصية (وفاة ; زواج-طلاق ; إخراج قيد عائلي ; إخراج قيد فردي)"
                  },
                  {
                    "line": 173,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 174,
                    "text": "يمكن لأصحاب العلاقة المصادقة على مستنداتهم امّا شخصياً أو عبر كل مكاتب شركة \" ليبان بوست \" وذلك ضمن مهلة 4 أيام عمل. آلية سير الملف"
                  },
                  {
                    "line": 175,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 176,
                    "text": "<table>"
                  },
                  {
                    "line": 177,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 178,
                    "text": "<tr><td>تصدر المعاملة عن مأمور النفوس. صادق عليها في المديرية العامة للأحوال الشخصية.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 179,
                    "text": "<tr><td>ثم يصادق عليها في وزارة الخارجية والمغتربين، قسم المصادقات.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 180,
                    "text": "</table>"
                  },
                  {
                    "line": 181,
                    "text": "تبديل مكان"
                  },
                  {
                    "line": 182,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 183,
                    "text": "- وثيقة تبديل مكان وطلب تبديل مكان منظمين وموقعين وفقاً للأصول"
                  },
                  {
                    "line": 184,
                    "text": "- افادة من مختار محلة القيد الجديد ."
                  },
                  {
                    "line": 185,
                    "text": "- بيان قيد عائلي للمستدعي"
                  },
                  {
                    "line": 186,
                    "text": "(ان المعاملة تقدم الى قلم وزارة الداخلية والبلديات للحصول على موافقة معالي وزير الداخلية)"
                  },
                  {
                    "line": 187,
                    "text": "<table>"
                  },
                  {
                    "line": 188,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 189,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم الإدارية المشتركة في وزارة الداخلية وتحال إلى مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى المصلحة وتحال إلى المحافظ من أجل تكليف قوى"
                  },
                  {
                    "line": 190,
                    "text": "الأمن الداخلي إجراء تحقيق حول صحة إقامة أصحاب الشأن لثلاث سنوات متواصلة ومستمرة في المحلة التي يراد تبديل المكان إليها. عند ورود المعاملة من المحافظ بعد التحقيق تحال إلى (قلم نفوس"
                  },
                  {
                    "line": 191,
                    "text": "مكان القيد الذي يراد الانتقال منه) لبيان القيود. بعد تبيان القيود لدى قلم النفوس الأصلي وإعادتها إلى المصلحة يصار إلى إعطائها الموافقة على التنفيذ إذا توفرت الشروط القانونية، وتحال"
                  },
                  {
                    "line": 192,
                    "text": "إلى قلم النفوس الجديد الذي يتبع له مكان القيد الجديد. ارسال مذكرة لشطب القيود من السجل السابق. يبلغ مكتب السجل العدلي مذكرة لأخذ العلم.</td><td>خلال اسبوع بعد موافقة المدير"
                  },
                  {
                    "line": 193,
                    "text": "العام</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على طلب تبديل المكان. - إيصال أو طابع مالي بقيمة 100،000 ل.ل. على وثيقة تبديل المكان. + طابع مختار على كل من وثيقة وطلب تبديل"
                  },
                  {
                    "line": 194,
                    "text": "المكان</td></tr>"
                  },
                  {
                    "line": 195,
                    "text": "</table>"
                  },
                  {
                    "line": 196,
                    "text": "إعادة قيد مطلقة إلى قيد والديها (اذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع للمحافظة ذاتها)"
                  },
                  {
                    "line": 197,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 198,
                    "text": "اعادة قيد مطلقة:"
                  },
                  {
                    "line": 199,
                    "text": "استدعاء من صاحبة العلاقة ومصادقة المختار على صحة التوقيع."
                  },
                  {
                    "line": 200,
                    "text": "<table>"
                  },
                  {
                    "line": 201,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 202,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. تحال إلى الموظف المختص الذي يبين القيود ويضم المستندات المطلوبة من بيان قيد عائلي ونسختين عن وثيقتي الزواج والطلاق. بعد موافقة رئيس الدائرة"
                  },
                  {
                    "line": 203,
                    "text": "تنفذ المعاملة.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل ( عدد 2 )على الاستدعاء.</td></tr>"
                  },
                  {
                    "line": 204,
                    "text": "</table>"
                  },
                  {
                    "line": 205,
                    "text": "إعادة قيد مطلقة (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى)"
                  },
                  {
                    "line": 206,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 207,
                    "text": "إعادة قيد مطلقة في الحالة التي يكون فيها مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى."
                  },
                  {
                    "line": 208,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 209,
                    "text": "طلب مقدم من المطلقة مصدق من المختار"
                  },
                  {
                    "line": 210,
                    "text": "بيان قيد عائلي للمطلقين"
                  },
                  {
                    "line": 211,
                    "text": "بيان قيد عائلي لوالدي المطلقة"
                  },
                  {
                    "line": 212,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين"
                  },
                  {
                    "line": 213,
                    "text": "صورة طبق الأصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 214,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 215,
                    "text": "يقدم الطلب على نموذج خاص لدى مختار منطقة قيد المطلقين او لدى مختار منطقة قيد والدي المطلقة."
                  },
                  {
                    "line": 216,
                    "text": "<table>"
                  },
                  {
                    "line": 217,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 218,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 219,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 220,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td></td><td>طوابع مالي بقيمة 2000 ل.ل على"
                  },
                  {
                    "line": 221,
                    "text": "الطلب.</td></tr>"
                  },
                  {
                    "line": 222,
                    "text": "</table>"
                  },
                  {
                    "line": 223,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)"
                  },
                  {
                    "line": 224,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 225,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)."
                  },
                  {
                    "line": 226,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 227,
                    "text": "- طلب مقدم من قبل صاحبة العلاقة شخصياً."
                  },
                  {
                    "line": 228,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 229,
                    "text": "- طبق الاصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 230,
                    "text": "- بيان قيد عائلي للزوجين أو المطلقين"
                  },
                  {
                    "line": 231,
                    "text": "- بيان قيد عائلي لوالدي المطلقة أو الأرملة"
                  },
                  {
                    "line": 232,
                    "text": "<table>"
                  },
                  {
                    "line": 233,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 234,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 235,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 236,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td>يوم واحد بعد ورود الملف بعد (أو المدير"
                  },
                  {
                    "line": 237,
                    "text": "العام)الموافقة من قبل رئيس الدائرة .</td><td>إيصال أو طابع مالي بقيمة 100،000 ل.ل. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 238,
                    "text": "</table>"
                  },
                  {
                    "line": 239,
                    "text": "قيد مولود غير شرعي"
                  },
                  {
                    "line": 240,
                    "text": "المستندات المرفقة و أماكن إنجازها"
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
    "input_tokens": 25426,
    "output_tokens": 109,
    "total_tokens": 25535,
    "provider_total_tokens": 25535,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19062,
    "cache_write_input_tokens": 6363
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5147001840000485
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_pjq8p8yhU3Dw6MdwydBNDY",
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
        "inputTokens": 6363,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19062,
    "cacheReadInputTokens": 19062,
    "cacheWriteInputTokenCount": 6363,
    "cacheWriteInputTokens": 6363,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 25535
  },
  "metrics": {
    "latencyMs": 1536
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_pjq8p8yhU3Dw6MdwydBNDY",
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
          "toolUseId": "tooluse_pjq8p8yhU3Dw6MdwydBNDY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "وثيقة ولادة منظمة من قبل الشخص الذي اعترف بنسب المولود إليه، موقعة من شاهدين ومصدقة من المختار الذي يتبع له محل ولادة المولود."
                  },
                  {
                    "line": 242,
                    "text": "إقرار أو اعتراف من قبل الشخص الذي يعترف بنسب المولود إليه، (إذا كان الاعتراف من قبل رجل وامرأة معاً فإن الإقرار أو الاعتراف يصرّحان به في مستند واحد)."
                  },
                  {
                    "line": 243,
                    "text": "يان قيد إفرادي أو عائلي للشخص الذي يعترف بنسب المولود إليه بحسب مقتضى الحال."
                  },
                  {
                    "line": 244,
                    "text": "<table>"
                  },
                  {
                    "line": 245,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 246,
                    "text": "<tr><td>تقدم الوثيقة ومرفقاتها إلى قلم النفوس الذي يتبع له قيد الشخص الذي اعترف بنسب المولود إليه. يقوم قلم النفوس بتسجيل الوثيقة في سجل الوارد ويرفعها إلى رئيس الدائرة مشفوعة"
                  },
                  {
                    "line": 247,
                    "text": "بالمستندات اللازمة. تحال الوثيقة من رئيس الدائرة إلى رئيس مصلحة النفوس مقترنة بمطالعة رئيس الدائرة. يرفع رئيس المصلحة المعاملة الى المدير العام مع اقتراحه المناسب ولرئيس المصلحة أن"
                  },
                  {
                    "line": 248,
                    "text": "يكلف من يلزم (المحافظ ، الأمن العام) إجراء التحقيق حول صحة المعاملة عند الاقتضاء. يتخذ المدير العام القرار المناسب بشأنها ومن ثم تعاد المعاملة بطريقة التسلسل الإداري إلى قلم النفوس"
                  },
                  {
                    "line": 249,
                    "text": "للتنفيذ.</td><td></td><td>طابع بقيمة 1000 ل.ل على كل توقيع أو مصادقة على متن محضر الاعتراف.</td></tr>"
                  },
                  {
                    "line": 250,
                    "text": "</table>"
                  },
                  {
                    "line": 251,
                    "text": "قيد مولود حديث الولادة في سجلات النفوس اللبنانية"
                  },
                  {
                    "line": 252,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 253,
                    "text": "المولود حديث الولادة هو المولود المجهول الأب والأم."
                  },
                  {
                    "line": 254,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 255,
                    "text": "وثيقة ولادة منظمة من رئيس المؤسسة الاجتماعية التي سُلم إليها الطفل، مصدقة من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 256,
                    "text": "محضر منظم من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 257,
                    "text": "محضر تحقيق القوى الأمنية."
                  },
                  {
                    "line": 258,
                    "text": "<table>"
                  },
                  {
                    "line": 259,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 260,
                    "text": "<tr><td>تقدم الوثيقة مع مرفقاتها إلى قلم النفوس الذي يتبع له المختار أو الذي يتبع له المكان الذي عثر فيه على الطفل فتسجل في سجل الوارد ويحيلها إلى رئيس الدائرة. تسجل في سجل الوارد"
                  },
                  {
                    "line": 261,
                    "text": "لدى الدائرة ويرفعها رئيس الدائرة مع مطالعته إلى رئيس المصلحة. تسجل في سجل الوارد لدى المصلحة ويرفعها رئيس المصلحة إلى المدير العام مع الاقتراح المناسب بشأنها. يوافق المدير العام"
                  },
                  {
                    "line": 262,
                    "text": "على التنفيذ وتعاد تسلسلاً إلى قلم النفوس الذي تقوم المؤسسة في نطاقه أو يعيدها تسلسلاً مع تعذر التنفيذ إذا كانت مخالفة للقانون والنظام.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 263,
                    "text": "</table>"
                  },
                  {
                    "line": 264,
                    "text": "تنفيذ قرار قضائي بتصحيح قيود (في السجلات)"
                  },
                  {
                    "line": 265,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 266,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 267,
                    "text": "بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح. وعند اللزوم بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة الذين يتناولهم قرار"
                  },
                  {
                    "line": 268,
                    "text": "التصحيح."
                  },
                  {
                    "line": 269,
                    "text": "صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره.."
                  },
                  {
                    "line": 270,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 271,
                    "text": "يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمر السنة ولم يتم تسجيله في قلم النفوس المعني."
                  },
                  {
                    "line": 272,
                    "text": "<table>"
                  },
                  {
                    "line": 273,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 274,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرته ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها المستندات المطلوبة. تحال المعاملة إلى رئيس دائرة النفوس في"
                  },
                  {
                    "line": 275,
                    "text": "المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويرفعها إلى رئيس مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى مصلحة النفوس ويعد رئيس المصلحة"
                  },
                  {
                    "line": 276,
                    "text": "الاقتراح المناسب بشأنها ويرفع الملف إلى المدير العام في حال الموافقة يعيدها تسلسلاً إلى مرجعها للتنفيذ. أما في حال الاعتراض فيودعها دائرة شؤون الجنسية والقضايا من اجل إعداد كتاب"
                  },
                  {
                    "line": 277,
                    "text": "الاعتراض.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 278,
                    "text": "</table>"
                  },
                  {
                    "line": 279,
                    "text": "تنفيذ قرار قضائي بقيد مولود"
                  },
                  {
                    "line": 280,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 281,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي."
                  },
                  {
                    "line": 282,
                    "text": "صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها."
                  },
                  {
                    "line": 283,
                    "text": "بيان قيد عائلي لوالدي المطلوب قيده."
                  },
                  {
                    "line": 284,
                    "text": "صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده ويمكن الاستغناء عن صورة الزواج هذه بتدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس."
                  },
                  {
                    "line": 285,
                    "text": "<table>"
                  },
                  {
                    "line": 286,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 287,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 288,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 289,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 290,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>أسبوع واحد</td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 291,
                    "text": "</table>"
                  },
                  {
                    "line": 292,
                    "text": "تنفيذ وثيقة طلاق بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 293,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 294,
                    "text": "وثيقة طلاق منظمة من قبل أحد المطلقين موقعة من شاهدين ومصدقة من رئاسة المحكمة الدينية التي اتخذت قرار الطلاق ومن مختار محلة المحكمة التي قررت الطلاق."
                  },
                  {
                    "line": 295,
                    "text": "صورة طبق الأصل عن القرار الديني القاضي بالطلاق ممهورة بخاتم صالح للتنفيذ مستوفية الطوابع القانونية."
                  },
                  {
                    "line": 296,
                    "text": "صورة طبق الأصل عن القرار التنفيذي الصادر عن رئيس دائرة التنفيذ المدنية المختصة إذا اقتضى الامر."
                  },
                  {
                    "line": 297,
                    "text": "بيان قيد عائلي للمطلقين مع إفادة تشير إلى رقم وتاريخ إبدال الدين أو المذهب."
                  },
                  {
                    "line": 298,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين."
                  },
                  {
                    "line": 299,
                    "text": "<table>"
                  },
                  {
                    "line": 300,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 301,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس دائرة النفوس في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في"
                  },
                  {
                    "line": 302,
                    "text": "المعاملة ويعيدها الى قلم النفوس اما بالموافقة أو عدم الموافقة مع تبرير الأسباب.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 303,
                    "text": "</table>"
                  },
                  {
                    "line": 304,
                    "text": "تنفيذ وثيقة زواج بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 305,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 306,
                    "text": "وثيقة زواج منظمة من قبل أحد الزوجين موقعة من شاهدين ومصدقة من الرئيس الديني الذي عقد الزواج لديه ومن مختار المحلة التي عقد فيها الزواج."
                  },
                  {
                    "line": 307,
                    "text": "بيان قيد عائلي أو إفرادي للزوجين بحسب مقتضى الحال مع صورة طبق الأصل عن كل واقعة منفذة على خانة أي من الزوجين سابقاً (زواج أو طلاق) مع إفادة برقم وتاريخ تنفيذ معاملة تبديل الدين أو"
                  },
                  {
                    "line": 308,
                    "text": "المذهب على خانة أي من الزوجين."
                  },
                  {
                    "line": 309,
                    "text": "صورة عن جواز السفر إذا كان أحد الزوجين أجنبياً."
                  },
                  {
                    "line": 310,
                    "text": "موافقة الأمن العام إذا كانت الزوجة أجنبية والزوج لبنانياً عند الاقتضاء."
                  },
                  {
                    "line": 311,
                    "text": "<table>"
                  },
                  {
                    "line": 312,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 313,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس الدائرة في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في المعاملة"
                  },
                  {
                    "line": 314,
                    "text": "ويعيدها الى مرجعها اما بالموافقة أو عدم الموافقة على ضوء توفر أو عدم توفر الشروط القانونية.</td><td>أسبوع واحد</td><td>طوابع مالي بقيمة 4000 ل.ل. على الوثيقة</td></tr>"
                  },
                  {
                    "line": 315,
                    "text": "</table>"
                  },
                  {
                    "line": 316,
                    "text": "طلب اكتساب جنسية بالزواج"
                  },
                  {
                    "line": 317,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 318,
                    "text": "- طلب مقدم وموقع من الزوجة"
                  },
                  {
                    "line": 319,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 320,
                    "text": "- بيان قيد عائلي للزوج"
                  },
                  {
                    "line": 321,
                    "text": "- طبق الاصل عن جواز سفر صالح للزوجة او بيان قيد افرادي سوري حديث او بيان قيد فلسطيني حديث ."
                  },
                  {
                    "line": 322,
                    "text": "- اقامة صالحة او تأشيرة دخول او بطاقة دخول صالحة."
                  },
                  {
                    "line": 323,
                    "text": "- وثيقة ولادة للزوجة مترجمة ومصدقة."
                  },
                  {
                    "line": 324,
                    "text": "<table>"
                  },
                  {
                    "line": 325,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 326,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد الزوج. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. ينظم قرار بنقل قيد الزوجة من سجل الأجانب إلى سجل المقيمين على خانة"
                  },
                  {
                    "line": 327,
                    "text": "زوجها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين او"
                  },
                  {
                    "line": 328,
                    "text": "ثلاثة أيام على الأكثر بعد موافقة المدير العام. .</td><td>- يعفى الطلب المقدم من المستدعية من أي رسم. يستوفى إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن كل مستند يمهر بختم صورة طبق"
                  },
                  {
                    "line": 329,
                    "text": "الأصل يرفق بالطلب.</td></tr>"
                  },
                  {
                    "line": 330,
                    "text": "</table>"
                  },
                  {
                    "line": 331,
                    "text": "إعادة الجنسية اللبنانية للمرأة اللبنانية التي خسرت جنسيتها اللبنانية لزواجها قبل 11/1/1960 من أجنبي"
                  },
                  {
                    "line": 332,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 333,
                    "text": "طلب مقدم من صاحبة العلاقة، مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 334,
                    "text": "صورة عن جواز السفر على أن يذكر فيه الوضع العائلي واسم الزوج الأجنبي ."
                  },
                  {
                    "line": 335,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية السورية لزواجها من رجل سوري:"
                  },
                  {
                    "line": 336,
                    "text": "بيان قيد سوري ( يذكر فيه الوضع العائلي مع ذكر اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر مصدق) مع صورة عن الهوية ."
                  },
                  {
                    "line": 337,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية الفلسطينية لزواجها من رجل فلسطيني:"
                  },
                  {
                    "line": 338,
                    "text": "بيان قيد (صادر عن إدارة شؤون اللاجئين الفلسطينيين يذكر فيه اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر) مع صورة عن الهوية يذكر فيها الوضع العائلي"
                  },
                  {
                    "line": 339,
                    "text": "إقامة صالحة أو تأشيرة دخول صالحة لتاريخ تقديم الطلب لدى قلم النفوس."
                  },
                  {
                    "line": 340,
                    "text": "<table>"
                  },
                  {
                    "line": 341,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 342,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد صاحبة العلاقة، أساساً. / يحول إلى دائرة النفوس. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. يحول إلى دائرة المغتربين"
                  },
                  {
                    "line": 343,
                    "text": "لمراجعة سجل الترخيص . يحول إلى الأمن العام لإجراء تحقيق. ينظم إحالة ومشروع قرار بإعادة قيد صاحبة العلاقة إلى سجل والديها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف"
                  },
                  {
                    "line": 344,
                    "text": "إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td></td><td>طوابع مالية بقيمة 2000 ل.ل على الاستدعاء وبقيمة 1000 ل.ل على كل من المستندات المذكورة أعلاه.</td></tr>"
                  },
                  {
                    "line": 345,
                    "text": "</table>"
                  },
                  {
                    "line": 346,
                    "text": "الاعتراض مع وقف التنفيذ على القرارات الرجائية"
                  },
                  {
                    "line": 347,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 348,
                    "text": "القرار الصادر عن المحكمة مع المستندات المرفقة."
                  },
                  {
                    "line": 349,
                    "text": "إحالة مصلحة النفوس بطلب الاعتراض./li>"
                  },
                  {
                    "line": 350,
                    "text": "<table>"
                  },
                  {
                    "line": 351,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 352,
                    "text": "<tr><td>يحال الملف إلى دائرة شؤون الجنسية والقضايا لتنظيم كتاب الاعتراض مع وقف تنفيذ القرار المعترض عليه. يحال إلى المدير العام لتوقيعه. يودع الملف جانب هيئة القضايا في وزارة"
                  },
                  {
                    "line": 353,
                    "text": "العدل. يحفظ نسخة عنه للمتابعة.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 354,
                    "text": "</table>"
                  },
                  {
                    "line": 355,
                    "text": "إلغاء مراسيم الترخيص"
                  },
                  {
                    "line": 356,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 357,
                    "text": "طلب مقدم من صاحب العلاقة لدى قلم النفوس التابع له قيده يصرح فيه بأنه عاد نهائيا إلى لبنان ويريد استعادة جنسيته وإلغاء مرسوم الترخيص مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 358,
                    "text": "صورة عن جواز السفر الاجنبي."
                  },
                  {
                    "line": 359,
                    "text": "تأشيرة دخول صالحة أو بطاقة إقامة صالحة."
                  },
                  {
                    "line": 360,
                    "text": "صورة عن مرسوم الترخيص"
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32669,
    "output_tokens": 109,
    "total_tokens": 32778,
    "provider_total_tokens": 32778,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25425,
    "cache_write_input_tokens": 7243
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5956988299999466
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 40,
              "page": 1,
              "start_line": 361
            },
            "name": "read_document",
            "toolUseId": "tooluse_5Fkn3S5YtwBw0nCpzK4BEh",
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
        "inputTokens": 7243,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25425,
    "cacheReadInputTokens": 25425,
    "cacheWriteInputTokenCount": 7243,
    "cacheWriteInputTokens": 7243,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 32778
  },
  "metrics": {
    "latencyMs": 1607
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
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 40,
            "page": 1,
            "start_line": 361
          },
          "name": "read_document",
          "toolUseId": "tooluse_5Fkn3S5YtwBw0nCpzK4BEh",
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
          "toolUseId": "tooluse_5Fkn3S5YtwBw0nCpzK4BEh",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 361,
                "end_line": 397,
                "next_line": null,
                "lines": [
                  {
                    "line": 361,
                    "text": "<table>"
                  },
                  {
                    "line": 362,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 363,
                    "text": "<tr><td>يحول الطلب إلى دائرة شؤون الجنسية والقضايا. يحول كامل الملف إلى المدير العام. موافقة وزير الداخلية والبلديات على إعداد مشروع إلغاء مرسوم الترخيص. يحول مشروع المرسوم إلى"
                  },
                  {
                    "line": 364,
                    "text": "جانب رئاسة مجلس الوزراء. يحول نسخة عن المرسوم إلى قلم النفوس للتنفيذ.</td><td>90 يوماً تقريباً</td><td>طابع مالي بقيمة 5000 ل.ل.</td></tr>"
                  },
                  {
                    "line": 365,
                    "text": "</table>"
                  },
                  {
                    "line": 366,
                    "text": "نماذج واستمارات"
                  },
                  {
                    "line": 367,
                    "text": "دوائر أقلام النفوس"
                  },
                  {
                    "line": 368,
                    "text": "الطوابع الواجب استيفائها على المعاملات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/259File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 369,
                    "text": "طلب إبدال مذهب تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/113File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 370,
                    "text": "طلب توحيد قيد زوجين تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/114File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 371,
                    "text": "طلب توفيق قيد تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/115File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 372,
                    "text": "نموذج استدعاء - طلب إعادة قيد مطلقة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/116File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 373,
                    "text": "نموذج طلب الجنسية اللبنانية بمفعول الزواج تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/117File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 374,
                    "text": "نموذج استدعاء - طلب إعادة قيد ارملة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/183File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 375,
                    "text": "جدول بعدد ونوع المعاملات في اقلام النفوس تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/240File4.docx?v=202611071048>"
                  },
                  {
                    "line": 376,
                    "text": "نماذج خاصة بالمخاتير"
                  },
                  {
                    "line": 377,
                    "text": "افادة مختار تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/118File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 378,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 1 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/119File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 379,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 2 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/120File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 380,
                    "text": "نموذج طلب تنفيذ مرسوم تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/121File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 381,
                    "text": "نموذج طلب نقل قيود - جانب معالي وزير الداخلية والبلديات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/122File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 382,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 383,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 384,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 385,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 386,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 387,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 388,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 389,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 390,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 391,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 392,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 393,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 394,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 395,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 396,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 397,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 34810,
    "output_tokens": 80,
    "total_tokens": 34890,
    "provider_total_tokens": 34890,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32668,
    "cache_write_input_tokens": 2141
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.69503683000039
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن بناءً على ما قرأتُه مباشرةً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_us0Pds1jBS8FXmh2EThNPo",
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
        "inputTokens": 2141,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32668,
    "cacheReadInputTokens": 32668,
    "cacheWriteInputTokenCount": 2141,
    "cacheWriteInputTokens": 2141,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 34890
  },
  "metrics": {
    "latencyMs": 1677
  }
}
```

### Model text, verbatim

لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن بناءً على ما قرأتُه مباشرةً.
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
        "text": "لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن بناءً على ما قرأتُه مباشرةً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_us0Pds1jBS8FXmh2EThNPo",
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
          "toolUseId": "tooluse_us0Pds1jBS8FXmh2EThNPo",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34927,
    "output_tokens": 3915,
    "total_tokens": 38842,
    "provider_total_tokens": 38842,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34809,
    "cache_write_input_tokens": 117
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.25369974100022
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
              "request_id": "birth-correction-plan-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده [بديل: تدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس]\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"إحالة صورة القرار القضائي الصالحة للتنفيذ إلى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده ووثيقة الولادة وسند الزواج أو بديله\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وإعداد المطالعة اللازمة وإحالتها إلى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي وإعادة المعاملة بالتسلسل للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على تنفيذ القرار القضائي وإحالة المعاملة إلى دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ القرار القضائي وقيد المولود في السجلات\\\",\\n      \\\"requires\\\": [\\\"N05A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"إعداد كتاب الاعتراض ورفعه للمدير العام ثم إيداعه جانب هيئة القضايا في وزارة العدل\\\",\\n      \\\"requires\\\": [\\\"N05B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح قيود\\n\\n> **المصدر:** صفحة قيود الأحوال الشخصية — المديرية العامة للأحوال الشخصية  \\n> <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>  \\n> (محفوظة بتاريخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### قيد مولود (تنفيذ قرار قضائي)\\n| # | الوثيقة | ملاحظة |\\n|---|---------|--------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي | واجبة |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها | واجبة |\\n| 3 | بيان قيد عائلي لوالدَي المطلوب قيده | واجب |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدَين | **بديل متاح** (انظر §3) |\\n\\n### تصحيح قيود (تنفيذ قرار قضائي)\\n| # | الوثيقة | ملاحظة |\\n|---|---------|--------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي | واجبة |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود محل التصحيح | واجب |\\n| 3 | بيان قيد عائلي/إفادة للقيود المرتبطة بأصول العائلة | عند اللزوم |\\n| 4 | صورة المستندات الثبوتية التي اعتمدها القاضي | واجبة |\\n\\n---\\n\\n## 2. أدوار المراجع ومسار الموافقة\\n\\nالمسار متطابق في الإجراءات الإدارية للحالتين:\\n\\n```\\nقلم المحكمة\\n    → قلم النفوس (تسجيل وارد + ضم المستندات)\\n        → رئيس دائرة النفوس في المحافظة (مطالعة + إحالة)\\n            → رئيس مصلحة النفوس (اقتراح + رفع)\\n                → المدير العام (قرار نهائي)\\n                    ┌── موافقة → يُعاد تسلسلاً للتنفيذ في قلم النفوس\\n                    └── اعتراض → يُحال لدائرة شؤون الجنسية والقضايا\\n```\\n\\n> **تنبيه:** مسارا الموافقة والاعتراض ليسا خطوتين واجبتين بالتتابع؛  \\n> هما **فرعان بديلان** ينشآن معاً عند صدور قرار المدير العام،  \\n> فيُتخذ أحدهما فقط بحسب طبيعة القرار.\\n\\n---\\n\\n## 3. البديل المسموح به لإثبات الزواج (قيد المولود فقط)\\n\\nنصّ المصدر صراحةً على أنه **يمكن الاستغناء** عن صورة وثيقة الزواج في مسار قيد المولود، وذلك بأحد طريقين:\\n\\n1. **تدوين تاريخ عقد الزواج** في بيان القيد العائلي لوالدَي المطلوب قيده.\\n2. **تدوين تاريخ عقد الزواج** على متن مطالعة قلم النفوس.\\n\\nهذا البديل **غير مذكور** في مسار تصحيح القيود؛ ومن ثَمّ لا يمكن تعميمه عليه.\\n\\n---\\n\\n## 4. المدد والرسوم\\n\\n| البند | قيد مولود | تصحيح قيود |\\n|-------|-----------|------------|\\n| المدة المنشورة | **أسبوع واحد** بعد موافقة المدير العام أو رئيس الدائرة | **غير مذكورة** في المصدر (قيمة null) |\\n| الرسم | **لا يتوجب أي رسم** | **لا يتوجب أي رسم** |\\n| الطوابع | تُستوفى في المحكمة | تُستوفى في المحكمة |\\n\\n---\\n\\n## 5. شرط تجاوز السنة وإلزامية القضاء\\n\\nأوردت الصفحة تحت ملاحظات «تنفيذ قرار قضائي بتصحيح قيود»:\\n\\n> *«يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمره السنة  \\n> ولم يتم تسجيله في قلم النفوس المعني.»*\\n\\nهذا يعني:\\n- **دون السنة:** تكفي وثيقة الولادة المنظمة وفق الأصول (المسار الاعتيادي).\\n- **فوق السنة:** لا بد من قرار قضائي مسبق — أي أن إجراءات هذه الخطة لا تبدأ أصلاً إلا بعد استصداره.\\n\\n---\\n\\n## 6. الفروقات الجوهرية بين المسارَين\\n\\n| المعيار | قيد مولود | تصحيح قيود |\\n|---------|-----------|------------|\\n| وثيقة الولادة | مطلوبة | غير مطلوبة |\\n| مستندات أصول العائلة | غير مطلوبة | قد تُطلب عند اللزوم |\\n| بديل وثيقة الزواج | **متاح صراحةً** | غير مذكور |\\n| مدة إنجاز منشورة | أسبوع | غير محددة |\\n| المستندات الثبوتية للقاضي | غير مطلوبة | مطلوبة |\\n\\n---\\n\\n## 7. المدخلات المجهولة\\n\\nالحقول التالية لا تُحدَّد إلا بوجود قرار ومولود بعينهما وتبقى null في الخطة المرجعية:\\n\\n- `judgment` — نص القرار القضائي ورقمه وتاريخه.\\n- `birth_record` — بيانات وثيقة الولادة الخاصة بالمولود.\\n- `parents_record` — بيانات بيان القيد العائلي للوالدَين.\\n- `approval_decision` — قرار المدير العام (موافقة أو اعتراض).\\n\\n---\\n\\n*أُعدَّ هذا التقرير استناداً إلى الوثيقة المحفوظة [LB-DGCS-CIVIL] حصراً.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tPfps2mddgrgg4NSnlAnPp",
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
        "inputTokens": 117,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34809,
    "cacheReadInputTokens": 34809,
    "cacheWriteInputTokenCount": 117,
    "cacheWriteInputTokens": 117,
    "inputTokens": 1,
    "outputTokens": 3915,
    "serverToolUsage": {},
    "totalTokens": 38842
  },
  "metrics": {
    "latencyMs": 34398
  }
}
````

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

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

13 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "birth-correction-plan-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده [بديل: تدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس]\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"إحالة صورة القرار القضائي الصالحة للتنفيذ إلى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده ووثيقة الولادة وسند الزواج أو بديله\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وإعداد المطالعة اللازمة وإحالتها إلى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي وإعادة المعاملة بالتسلسل للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على تنفيذ القرار القضائي وإحالة المعاملة إلى دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ القرار القضائي وقيد المولود في السجلات\\\",\\n      \\\"requires\\\": [\\\"N05A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"إعداد كتاب الاعتراض ورفعه للمدير العام ثم إيداعه جانب هيئة القضايا في وزارة العدل\\\",\\n      \\\"requires\\\": [\\\"N05B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح قيود\\n\\n> **المصدر:** صفحة قيود الأحوال الشخصية — المديرية العامة للأحوال الشخصية  \\n> <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>  \\n> (محفوظة بتاريخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### قيد مولود (تنفيذ قرار قضائي)\\n| # | الوثيقة | ملاحظة |\\n|---|---------|--------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي | واجبة |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها | واجبة |\\n| 3 | بيان قيد عائلي لوالدَي المطلوب قيده | واجب |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدَين | **بديل متاح** (انظر §3) |\\n\\n### تصحيح قيود (تنفيذ قرار قضائي)\\n| # | الوثيقة | ملاحظة |\\n|---|---------|--------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي | واجبة |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود محل التصحيح | واجب |\\n| 3 | بيان قيد عائلي/إفادة للقيود المرتبطة بأصول العائلة | عند اللزوم |\\n| 4 | صورة المستندات الثبوتية التي اعتمدها القاضي | واجبة |\\n\\n---\\n\\n## 2. أدوار المراجع ومسار الموافقة\\n\\nالمسار متطابق في الإجراءات الإدارية للحالتين:\\n\\n```\\nقلم المحكمة\\n    → قلم النفوس (تسجيل وارد + ضم المستندات)\\n        → رئيس دائرة النفوس في المحافظة (مطالعة + إحالة)\\n            → رئيس مصلحة النفوس (اقتراح + رفع)\\n                → المدير العام (قرار نهائي)\\n                    ┌── موافقة → يُعاد تسلسلاً للتنفيذ في قلم النفوس\\n                    └── اعتراض → يُحال لدائرة شؤون الجنسية والقضايا\\n```\\n\\n> **تنبيه:** مسارا الموافقة والاعتراض ليسا خطوتين واجبتين بالتتابع؛  \\n> هما **فرعان بديلان** ينشآن معاً عند صدور قرار المدير العام،  \\n> فيُتخذ أحدهما فقط بحسب طبيعة القرار.\\n\\n---\\n\\n## 3. البديل المسموح به لإثبات الزواج (قيد المولود فقط)\\n\\nنصّ المصدر صراحةً على أنه **يمكن الاستغناء** عن صورة وثيقة الزواج في مسار قيد المولود، وذلك بأحد طريقين:\\n\\n1. **تدوين تاريخ عقد الزواج** في بيان القيد العائلي لوالدَي المطلوب قيده.\\n2. **تدوين تاريخ عقد الزواج** على متن مطالعة قلم النفوس.\\n\\nهذا البديل **غير مذكور** في مسار تصحيح القيود؛ ومن ثَمّ لا يمكن تعميمه عليه.\\n\\n---\\n\\n## 4. المدد والرسوم\\n\\n| البند | قيد مولود | تصحيح قيود |\\n|-------|-----------|------------|\\n| المدة المنشورة | **أسبوع واحد** بعد موافقة المدير العام أو رئيس الدائرة | **غير مذكورة** في المصدر (قيمة null) |\\n| الرسم | **لا يتوجب أي رسم** | **لا يتوجب أي رسم** |\\n| الطوابع | تُستوفى في المحكمة | تُستوفى في المحكمة |\\n\\n---\\n\\n## 5. شرط تجاوز السنة وإلزامية القضاء\\n\\nأوردت الصفحة تحت ملاحظات «تنفيذ قرار قضائي بتصحيح قيود»:\\n\\n> *«يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمره السنة  \\n> ولم يتم تسجيله في قلم النفوس المعني.»*\\n\\nهذا يعني:\\n- **دون السنة:** تكفي وثيقة الولادة المنظمة وفق الأصول (المسار الاعتيادي).\\n- **فوق السنة:** لا بد من قرار قضائي مسبق — أي أن إجراءات هذه الخطة لا تبدأ أصلاً إلا بعد استصداره.\\n\\n---\\n\\n## 6. الفروقات الجوهرية بين المسارَين\\n\\n| المعيار | قيد مولود | تصحيح قيود |\\n|---------|-----------|------------|\\n| وثيقة الولادة | مطلوبة | غير مطلوبة |\\n| مستندات أصول العائلة | غير مطلوبة | قد تُطلب عند اللزوم |\\n| بديل وثيقة الزواج | **متاح صراحةً** | غير مذكور |\\n| مدة إنجاز منشورة | أسبوع | غير محددة |\\n| المستندات الثبوتية للقاضي | غير مطلوبة | مطلوبة |\\n\\n---\\n\\n## 7. المدخلات المجهولة\\n\\nالحقول التالية لا تُحدَّد إلا بوجود قرار ومولود بعينهما وتبقى null في الخطة المرجعية:\\n\\n- `judgment` — نص القرار القضائي ورقمه وتاريخه.\\n- `birth_record` — بيانات وثيقة الولادة الخاصة بالمولود.\\n- `parents_record` — بيانات بيان القيد العائلي للوالدَين.\\n- `approval_decision` — قرار المدير العام (موافقة أو اعتراض).\\n\\n---\\n\\n*أُعدَّ هذا التقرير استناداً إلى الوثيقة المحفوظة [LB-DGCS-CIVIL] حصراً.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tPfps2mddgrgg4NSnlAnPp",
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
          "toolUseId": "tooluse_tPfps2mddgrgg4NSnlAnPp",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38936,
    "output_tokens": 3596,
    "total_tokens": 42532,
    "provider_total_tokens": 42532,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34926,
    "cache_write_input_tokens": 4009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 23.407001176999984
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
              "expected_revision": 0,
              "request_id": "birth-correction-plan-v1",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"birth\": {\n    \"published_duration_weeks\": 1,\n    \"fee_lbp\": 0,\n    \"marriage_copy_alternative_available\": true,\n    \"documents\": [\n      \"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\",\n      \"صورة طبق الاصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\",\n      \"بيان قيد عائلي لوالدي المطلوب قيده\",\n      \"صورة طبق الاصل عن وثيقة زواج والدي المطلوب قيده [بديل: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس]\"\n    ]\n  },\n  \"correction\": {\n    \"fee_lbp\": 0,\n    \"published_duration\": null,\n    \"documents\": [\n      \"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\",\n      \"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\",\n      \"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة\",\n      \"صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"قلم المحكمة\",\n      \"action\": \"احالة صورة القرار القضائي الصالحة للتنفيذ الى قلم النفوس المعني\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"قلم النفوس\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي ووثيقة الولادة وسند الزواج او بديله\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"رئيس دائرة النفوس في المحافظة\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"رئيس مصلحة النفوس\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او بالاعتراض\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05A\",\n      \"actor\": \"المدير العام\",\n      \"action\": \"الموافقة على تنفيذ القرار القضائي واعادة المعاملة بالتسلسل للتنفيذ\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05B\",\n      \"actor\": \"المدير العام\",\n      \"action\": \"الاعتراض على تنفيذ القرار القضائي واحالة المعاملة الى دائرة شؤون الجنسية والقضايا\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06A\",\n      \"actor\": \"قلم النفوس\",\n      \"action\": \"تنفيذ القرار القضائي وقيد المولود في السجلات\",\n      \"requires\": [\"N05A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06B\",\n      \"actor\": \"دائرة شؤون الجنسية والقضايا\",\n      \"action\": \"اعداد كتاب الاعتراض ورفعه للمدير العام ثم ايداعه جانب هيئة القضايا في وزارة العدل\",\n      \"requires\": [\"N05B\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"judgment\": null,\n    \"birth_record\": null,\n    \"parents_record\": null,\n    \"approval_decision\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح قيود\n\nالمصدر: صفحة قيود الاحوال الشخصية - المديرية العامة للاحوال الشخصية  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4  \n(محفوظة بتاريخ 2026-11-07)\n\n---\n\n## 1. الوثائق المطلوبة\n\n### قيد مولود (تنفيذ قرار قضائي)\n\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\n2. صورة طبق الاصل عن وثيقة الولادة التي قضى القرار بتنفيذها\n3. بيان قيد عائلي لوالدي المطلوب قيده\n4. صورة طبق الاصل عن وثيقة زواج الوالدين (بديل متاح - انظر القسم 3)\n\n### تصحيح قيود (تنفيذ قرار قضائي)\n\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\n2. بيان قيد عائلي يتضمن كافة القيود محل التصحيح\n3. عند اللزوم: بيان قيد عائلي او افادة للقيود المرتبطة باصول العائلة\n4. صورة المستندات الثبوتية التي اعتمدها القاضي\n\n---\n\n## 2. ادوار المراجع ومسار الموافقة\n\nالمسار الاداري متطابق في الحالتين:\n\nقلم المحكمة\n  - قلم النفوس: تسجيل الوارد وضم المستندات\n    - رئيس دائرة النفوس في المحافظة: مطالعة واحالة\n      - رئيس مصلحة النفوس: اقتراح ورفع\n        - المدير العام: قرار نهائي\n          - فرع الموافقة (N05A): اعادة المعاملة تسلسلا للتنفيذ في قلم النفوس (N06A)\n          - فرع الاعتراض (N05B): احالة لدائرة شؤون الجنسية والقضايا (N06B)\n\nتنبيه: مسارا الموافقة والاعتراض ليسا خطوتين واجبتين بالتتابع؛\nهما فرعان بديلان ينشآن معا عند صدور قرار المدير العام،\nويتخذ احدهما فقط بحسب طبيعة القرار.\n\n---\n\n## 3. البديل المسموح به لاثبات الزواج (قيد المولود فقط)\n\nnصّ المصدر صراحة على انه يمكن الاستغناء عن صورة وثيقة الزواج\nفي مسار قيد المولود بأحد طريقين:\n\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدي المطلوب قيده.\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس.\n\nهذا البديل غير مذكور في مسار تصحيح القيود.\n\n---\n\n## 4. المدد والرسوم\n\n| البند | قيد مولود | تصحيح قيود |\n|-------|-----------|------------|\n| المدة المنشورة | اسبوع واحد بعد موافقة المدير العام | غير مذكورة (null) |\n| الرسم | لا يتوجب اي رسم | لا يتوجب اي رسم |\n| الطوابع | تستوفى في المحكمة | تستوفى في المحكمة |\n\n---\n\n## 5. شرط تجاوز السنة والزامية القضاء\n\nاوردت الصفحة تحت ملاحظات تنفيذ قرار قضائي بتصحيح قيود:\n\n\"يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمره السنة\nولم يتم تسجيله في قلم النفوس المعني.\"\n\n- دون السنة: تكفي وثيقة الولادة المنظمة وفق الاصول عبر المسار الاعتيادي.\n- فوق السنة: لا بد من قرار قضائي مسبق قبل الدخول في هذه الاجراءات.\n\n---\n\n## 6. الفروقات الجوهرية بين المسارين\n\n| المعيار | قيد مولود | تصحيح قيود |\n|---------|-----------|------------|\n| وثيقة الولادة | مطلوبة | غير مطلوبة |\n| مستندات اصول العائلة | غير مطلوبة | قد تطلب عند اللزوم |\n| بديل وثيقة الزواج | متاح صراحة | غير مذكور |\n| مدة انجاز منشورة | اسبوع | غير محددة (null) |\n| المستندات الثبوتية للقاضي | غير مطلوبة | مطلوبة |\n\n---\n\n## 7. المدخلات المجهولة\n\nالحقول التالية تبقى null في الخطة المرجعية:\n\n- judgment: نص القرار القضائي ورقمه وتاريخه\n- birth_record: بيانات وثيقة الولادة الخاصة بالمولود\n- parents_record: بيانات بيان القيد العائلي للوالدين\n- approval_decision: قرار المدير العام (موافقة او اعتراض)\n\n---\n\nاعد هذا التقرير استنادا الى الوثيقة المحفوظة [LB-DGCS-CIVIL] حصرا.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4wCn7XPEOtXhozAmZqf7lk",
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
        "inputTokens": 4009,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34926,
    "cacheReadInputTokens": 34926,
    "cacheWriteInputTokenCount": 4009,
    "cacheWriteInputTokens": 4009,
    "inputTokens": 1,
    "outputTokens": 3596,
    "serverToolUsage": {},
    "totalTokens": 42532
  },
  "metrics": {
    "latencyMs": 22644
  }
}
```

## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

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

15 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "birth-correction-plan-v1",
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"birth\": {\n    \"published_duration_weeks\": 1,\n    \"fee_lbp\": 0,\n    \"marriage_copy_alternative_available\": true,\n    \"documents\": [\n      \"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\",\n      \"صورة طبق الاصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\",\n      \"بيان قيد عائلي لوالدي المطلوب قيده\",\n      \"صورة طبق الاصل عن وثيقة زواج والدي المطلوب قيده [بديل: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس]\"\n    ]\n  },\n  \"correction\": {\n    \"fee_lbp\": 0,\n    \"published_duration\": null,\n    \"documents\": [\n      \"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\",\n      \"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\",\n      \"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة\",\n      \"صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"قلم المحكمة\",\n      \"action\": \"احالة صورة القرار القضائي الصالحة للتنفيذ الى قلم النفوس المعني\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"قلم النفوس\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي ووثيقة الولادة وسند الزواج او بديله\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"رئيس دائرة النفوس في المحافظة\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"رئيس مصلحة النفوس\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او بالاعتراض\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05A\",\n      \"actor\": \"المدير العام\",\n      \"action\": \"الموافقة على تنفيذ القرار القضائي واعادة المعاملة بالتسلسل للتنفيذ\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05B\",\n      \"actor\": \"المدير العام\",\n      \"action\": \"الاعتراض على تنفيذ القرار القضائي واحالة المعاملة الى دائرة شؤون الجنسية والقضايا\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06A\",\n      \"actor\": \"قلم النفوس\",\n      \"action\": \"تنفيذ القرار القضائي وقيد المولود في السجلات\",\n      \"requires\": [\"N05A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06B\",\n      \"actor\": \"دائرة شؤون الجنسية والقضايا\",\n      \"action\": \"اعداد كتاب الاعتراض ورفعه للمدير العام ثم ايداعه جانب هيئة القضايا في وزارة العدل\",\n      \"requires\": [\"N05B\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"judgment\": null,\n    \"birth_record\": null,\n    \"parents_record\": null,\n    \"approval_decision\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح قيود\n\nالمصدر: صفحة قيود الاحوال الشخصية - المديرية العامة للاحوال الشخصية  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4  \n(محفوظة بتاريخ 2026-11-07)\n\n---\n\n## 1. الوثائق المطلوبة\n\n### قيد مولود (تنفيذ قرار قضائي)\n\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\n2. صورة طبق الاصل عن وثيقة الولادة التي قضى القرار بتنفيذها\n3. بيان قيد عائلي لوالدي المطلوب قيده\n4. صورة طبق الاصل عن وثيقة زواج الوالدين (بديل متاح - انظر القسم 3)\n\n### تصحيح قيود (تنفيذ قرار قضائي)\n\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\n2. بيان قيد عائلي يتضمن كافة القيود محل التصحيح\n3. عند اللزوم: بيان قيد عائلي او افادة للقيود المرتبطة باصول العائلة\n4. صورة المستندات الثبوتية التي اعتمدها القاضي\n\n---\n\n## 2. ادوار المراجع ومسار الموافقة\n\nالمسار الاداري متطابق في الحالتين:\n\nقلم المحكمة\n  - قلم النفوس: تسجيل الوارد وضم المستندات\n    - رئيس دائرة النفوس في المحافظة: مطالعة واحالة\n      - رئيس مصلحة النفوس: اقتراح ورفع\n        - المدير العام: قرار نهائي\n          - فرع الموافقة (N05A): اعادة المعاملة تسلسلا للتنفيذ في قلم النفوس (N06A)\n          - فرع الاعتراض (N05B): احالة لدائرة شؤون الجنسية والقضايا (N06B)\n\nتنبيه: مسارا الموافقة والاعتراض ليسا خطوتين واجبتين بالتتابع؛\nهما فرعان بديلان ينشآن معا عند صدور قرار المدير العام،\nويتخذ احدهما فقط بحسب طبيعة القرار.\n\n---\n\n## 3. البديل المسموح به لاثبات الزواج (قيد المولود فقط)\n\nnصّ المصدر صراحة على انه يمكن الاستغناء عن صورة وثيقة الزواج\nفي مسار قيد المولود بأحد طريقين:\n\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدي المطلوب قيده.\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس.\n\nهذا البديل غير مذكور في مسار تصحيح القيود.\n\n---\n\n## 4. المدد والرسوم\n\n| البند | قيد مولود | تصحيح قيود |\n|-------|-----------|------------|\n| المدة المنشورة | اسبوع واحد بعد موافقة المدير العام | غير مذكورة (null) |\n| الرسم | لا يتوجب اي رسم | لا يتوجب اي رسم |\n| الطوابع | تستوفى في المحكمة | تستوفى في المحكمة |\n\n---\n\n## 5. شرط تجاوز السنة والزامية القضاء\n\nاوردت الصفحة تحت ملاحظات تنفيذ قرار قضائي بتصحيح قيود:\n\n\"يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمره السنة\nولم يتم تسجيله في قلم النفوس المعني.\"\n\n- دون السنة: تكفي وثيقة الولادة المنظمة وفق الاصول عبر المسار الاعتيادي.\n- فوق السنة: لا بد من قرار قضائي مسبق قبل الدخول في هذه الاجراءات.\n\n---\n\n## 6. الفروقات الجوهرية بين المسارين\n\n| المعيار | قيد مولود | تصحيح قيود |\n|---------|-----------|------------|\n| وثيقة الولادة | مطلوبة | غير مطلوبة |\n| مستندات اصول العائلة | غير مطلوبة | قد تطلب عند اللزوم |\n| بديل وثيقة الزواج | متاح صراحة | غير مذكور |\n| مدة انجاز منشورة | اسبوع | غير محددة (null) |\n| المستندات الثبوتية للقاضي | غير مطلوبة | مطلوبة |\n\n---\n\n## 7. المدخلات المجهولة\n\nالحقول التالية تبقى null في الخطة المرجعية:\n\n- judgment: نص القرار القضائي ورقمه وتاريخه\n- birth_record: بيانات وثيقة الولادة الخاصة بالمولود\n- parents_record: بيانات بيان القيد العائلي للوالدين\n- approval_decision: قرار المدير العام (موافقة او اعتراض)\n\n---\n\nاعد هذا التقرير استنادا الى الوثيقة المحفوظة [LB-DGCS-CIVIL] حصرا.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4wCn7XPEOtXhozAmZqf7lk",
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
          "toolUseId": "tooluse_4wCn7XPEOtXhozAmZqf7lk",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "353daabb664d29e72e7d5af6c667bac40ab9667124c4ad855f34023821142ba3",
                    "bytes": 3773
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "5439795c0f49d2a75d68258301e6e1004eeb330561f75f1976668258b15522b6",
                    "bytes": 4956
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
    "input_tokens": 52937,
    "output_tokens": 1640,
    "total_tokens": 54577,
    "provider_total_tokens": 54577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38935,
    "cache_write_input_tokens": 14001
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 20.017111398999987
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ. إليك الملخص الكامل.\n\n---\n\n## نتيجة الحفظ ✅\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `result.json` | `bundle/revision-1/result.json` | 3 773 bytes |\n| `review.md` | `bundle/revision-1/review.md` | 4 956 bytes |\n\n---\n\n## ما استُقي من الوثيقة [LB-DGCS-CIVIL]\n\n---\n\n### أولاً — تنفيذ قرار قضائي بقيد مولود\n\n**المستندات المطلوبة** [LB-DGCS-CIVIL#p1:L279-L284]:\n1. صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\n2. صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها\n3. بيان قيد عائلي لوالدَي المطلوب قيده\n4. صورة طبق الأصل عن وثيقة زواج الوالدَين\n\n**البديل المسموح به لإثبات الزواج** [LB-DGCS-CIVIL#p1:L284]:\n> *«ويمكن الاستغناء عن صورة الزواج هذه بتدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس.»*\n\nلذلك `marriage_copy_alternative_available = true`.\n\n**المدة والرسوم** [LB-DGCS-CIVIL#p1:L287-L290]:  \nالمدة المنشورة: **أسبوع واحد** (`published_duration_weeks = 1`) — الرسم: **لا يتوجب أي رسم** (`fee_lbp = 0`).\n\n---\n\n### ثانياً — تنفيذ قرار قضائي بتصحيح قيود\n\n**المستندات المطلوبة** [LB-DGCS-CIVIL#p1:L264-L269]:\n1. صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\n2. بيان قيد عائلي يتضمن كافة القيود محل التصحيح\n3. عند اللزوم: بيان قيد عائلي أو إفادة للقيود المرتبطة بأصول أفراد العائلة\n4. صورة المستندات الثبوتية التي اعتمدها القاضي\n\n**المدة والرسوم** [LB-DGCS-CIVIL#p1:L273-L277]:  \nالمدة: **غير مذكورة** (`published_duration = null`) — الرسم: **لا يتوجب أي رسم** (`fee_lbp = 0`).\n\n---\n\n### ثالثاً — مسار الموافقة والاعتراض (مشترك بين الحالتَين)\n\nالمسار الإداري المستخرج من [LB-DGCS-CIVIL#p1:L287-L290] و[LB-DGCS-CIVIL#p1:L274-L277]:\n\n```\nقلم المحكمة [N01]\n    ↓\nقلم النفوس: تسجيل وارد + ضم المستندات [N02]\n    ↓\nرئيس دائرة النفوس في المحافظة: مطالعة + إحالة [N03]\n    ↓\nرئيس مصلحة النفوس: اقتراح + رفع للمدير العام [N04]\n    ↓\nالمدير العام: قرار نهائي [N04 → فرعان]\n    ├── موافقة [N05A] ← يُعاد تسلسلاً للتنفيذ في قلم النفوس [N06A]\n    └── اعتراض [N05B] ← تُحال لدائرة شؤون الجنسية والقضايا [N06B]\n```\n\n> **N05A و N05B فرعان بديلان** لا خطوتان واجبتان بالتتابع — يُتخذ أحدهما فقط.\n\n---\n\n### رابعاً — شرط تجاوز السنة\n\nورد تحت ملاحظات بند تصحيح القيود [LB-DGCS-CIVIL#p1:L271]:\n> *«يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدّى عمره السنة ولم يتم تسجيله في قلم النفوس المعني.»*\n\nأي أن هذه الخطة لا تُفعَّل أصلاً إلا إذا تجاوز عمر المولود سنة دون قيد سابق.\n\n---\n\n### خامساً — المدخلات المجهولة (`unknown_inputs`)\n\nجميع قيمها `null` لأن الخطة مرجعية ولا يوجد مولود أو قرار بعينه:\n\n| الحقل | السبب |\n|-------|-------|\n| `judgment` | رقم القرار وتاريخه غير معلومَين |\n| `birth_record` | وثيقة الولادة الفعلية غير متوفرة |\n| `parents_record` | بيان قيد الوالدَين غير متوفر |\n| `approval_decision` | قرار المدير العام (موافقة/اعتراض) يُعلم لاحقاً |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14001,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38935,
    "cacheReadInputTokens": 38935,
    "cacheWriteInputTokenCount": 14001,
    "cacheWriteInputTokens": 14001,
    "inputTokens": 1,
    "outputTokens": 1640,
    "serverToolUsage": {},
    "totalTokens": 54577
  },
  "metrics": {
    "latencyMs": 19049
  }
}
````

### Model text, verbatim

تم الحفظ. إليك الملخص الكامل.

---

## نتيجة الحفظ ✅

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `result.json` | `bundle/revision-1/result.json` | 3 773 bytes |
| `review.md` | `bundle/revision-1/review.md` | 4 956 bytes |

---

## ما استُقي من الوثيقة [LB-DGCS-CIVIL]

---

### أولاً — تنفيذ قرار قضائي بقيد مولود

**المستندات المطلوبة** [LB-DGCS-CIVIL#p1:L279-L284]:
1. صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي
2. صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها
3. بيان قيد عائلي لوالدَي المطلوب قيده
4. صورة طبق الأصل عن وثيقة زواج الوالدَين

**البديل المسموح به لإثبات الزواج** [LB-DGCS-CIVIL#p1:L284]:
> *«ويمكن الاستغناء عن صورة الزواج هذه بتدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس.»*

لذلك `marriage_copy_alternative_available = true`.

**المدة والرسوم** [LB-DGCS-CIVIL#p1:L287-L290]:  
المدة المنشورة: **أسبوع واحد** (`published_duration_weeks = 1`) — الرسم: **لا يتوجب أي رسم** (`fee_lbp = 0`).

---

### ثانياً — تنفيذ قرار قضائي بتصحيح قيود

**المستندات المطلوبة** [LB-DGCS-CIVIL#p1:L264-L269]:
1. صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي
2. بيان قيد عائلي يتضمن كافة القيود محل التصحيح
3. عند اللزوم: بيان قيد عائلي أو إفادة للقيود المرتبطة بأصول أفراد العائلة
4. صورة المستندات الثبوتية التي اعتمدها القاضي

**المدة والرسوم** [LB-DGCS-CIVIL#p1:L273-L277]:  
المدة: **غير مذكورة** (`published_duration = null`) — الرسم: **لا يتوجب أي رسم** (`fee_lbp = 0`).

---

### ثالثاً — مسار الموافقة والاعتراض (مشترك بين الحالتَين)

المسار الإداري المستخرج من [LB-DGCS-CIVIL#p1:L287-L290] و[LB-DGCS-CIVIL#p1:L274-L277]:

```
قلم المحكمة [N01]
    ↓
قلم النفوس: تسجيل وارد + ضم المستندات [N02]
    ↓
رئيس دائرة النفوس في المحافظة: مطالعة + إحالة [N03]
    ↓
رئيس مصلحة النفوس: اقتراح + رفع للمدير العام [N04]
    ↓
المدير العام: قرار نهائي [N04 → فرعان]
    ├── موافقة [N05A] ← يُعاد تسلسلاً للتنفيذ في قلم النفوس [N06A]
    └── اعتراض [N05B] ← تُحال لدائرة شؤون الجنسية والقضايا [N06B]
```

> **N05A و N05B فرعان بديلان** لا خطوتان واجبتان بالتتابع — يُتخذ أحدهما فقط.

---

### رابعاً — شرط تجاوز السنة

ورد تحت ملاحظات بند تصحيح القيود [LB-DGCS-CIVIL#p1:L271]:
> *«يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدّى عمره السنة ولم يتم تسجيله في قلم النفوس المعني.»*

أي أن هذه الخطة لا تُفعَّل أصلاً إلا إذا تجاوز عمر المولود سنة دون قيد سابق.

---

### خامساً — المدخلات المجهولة (`unknown_inputs`)

جميع قيمها `null` لأن الخطة مرجعية ولا يوجد مولود أو قرار بعينه:

| الحقل | السبب |
|-------|-------|
| `judgment` | رقم القرار وتاريخه غير معلومَين |
| `birth_record` | وثيقة الولادة الفعلية غير متوفرة |
| `parents_record` | بيان قيد الوالدَين غير متوفر |
| `approval_decision` | قرار المدير العام (موافقة/اعتراض) يُعلم لاحقاً |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 10,
    "user_turns": 0,
    "input_tokens": 265654,
    "output_tokens": 9695,
    "total_tokens": 275349,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 265654,
      "output_tokens": 9695,
      "total_tokens": 275349
    },
    "bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 225412,
      "cache_write_input_tokens": 40231,
      "output_tokens": 9695
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 225412,
      "cache_write_input_tokens": 40231,
      "output_tokens": 9695
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3773 bytes; SHA-256 `353daabb664d29e72e7d5af6c667bac40ab9667124c4ad855f34023821142ba3`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4956 bytes; SHA-256 `5439795c0f49d2a75d68258301e6e1004eeb330561f75f1976668258b15522b6`.
