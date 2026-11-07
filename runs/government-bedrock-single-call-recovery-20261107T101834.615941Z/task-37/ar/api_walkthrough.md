# Exact Bedrock Converse walkthrough — GOV-TA-EG-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-005-ar",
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
    "conditions_sha256": "472815e184c247f1b9f1a327b8329a1eb08b4b9a1040480cf5ba3be86886774d",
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
        "text": "أعد خطة اعتماد تجمع التأسيس الإلكتروني وشهادة عدم الالتباس وفق صفحتي الهيئة العامة للاستثمار. ميّز ما يجب أن يسبق الموافقة النهائية عما لا يثبت له ترتيب تفصيلي، وافصل التوقيعات والرسوم والتسليم. احفظ plan.json بالمفاتيح name_certificate,nodes,unknown_inputs,limits. داخل name_certificate اكتب maximum_validity_days عدداً وguarantees_final_approval قيمة منطقية مع وصف نطاقها. nodes تحتوي id,actor,action,requires,status؛ requires قائمة معرفات وstatus دائماً planned. اكتب review.md مع الحدود والأدلة. لا يوجد ملف شركة أو تاريخ شهادة أو توقيع مقدم. تحقق من الحفظ المحلي قبل إعطائي مسارات الملفات. داخل unknown_inputs استخدم المفاتيح company,legal_form,certificate_issue_date,signature,fee_total بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13305,
    "output_tokens": 28,
    "total_tokens": 13333,
    "provider_total_tokens": 13333,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 597
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.653260509000006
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
            "toolUseId": "tooluse_ZxmcKtGCN2ppEErBiKtQc7",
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
        "inputTokens": 597,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 597,
    "cacheWriteInputTokens": 597,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13333
  },
  "metrics": {
    "latencyMs": 913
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
          "toolUseId": "tooluse_ZxmcKtGCN2ppEErBiKtQc7",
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
          "toolUseId": "tooluse_ZxmcKtGCN2ppEErBiKtQc7",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-GAFI-INCORPORATION",
                    "title": "التأسيس الإلكتروني",
                    "url": "https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:28:44.230415+00:00",
                    "sha256": "7ead93c6f91fc71aecc2deec5a63393e2b2d4a3cdbc0624b59c6c9a58790ee19",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      70
                    ]
                  },
                  {
                    "document_id": "EG-GAFI-NAME",
                    "title": "شهادة عدم الالتباس",
                    "url": "https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:28:44.231611+00:00",
                    "sha256": "17a475d9d8247c836f2b411c29076e88f05b47d7b9ffb0c0c2cf2778e47c6115",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      69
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
    "input_tokens": 13740,
    "output_tokens": 109,
    "total_tokens": 13849,
    "provider_total_tokens": 13849,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13302,
    "cache_write_input_tokens": 437
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.810043621000034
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
              "document_id": "EG-GAFI-INCORPORATION",
              "page": 1,
              "start_line": 1,
              "max_lines": 70
            },
            "name": "read_document",
            "toolUseId": "tooluse_bxY1ZknJ3VLQvNmeVtEF4t",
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
        "inputTokens": 437,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13302,
    "cacheReadInputTokens": 13302,
    "cacheWriteInputTokenCount": 437,
    "cacheWriteInputTokens": 437,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 13849
  },
  "metrics": {
    "latencyMs": 1958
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
            "document_id": "EG-GAFI-INCORPORATION",
            "page": 1,
            "start_line": 1,
            "max_lines": 70
          },
          "name": "read_document",
          "toolUseId": "tooluse_bxY1ZknJ3VLQvNmeVtEF4t",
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
          "toolUseId": "tooluse_bxY1ZknJ3VLQvNmeVtEF4t",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-GAFI-INCORPORATION",
                  "title": "التأسيس الإلكتروني",
                  "url": "https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:28:44.230415+00:00",
                  "sha256": "7ead93c6f91fc71aecc2deec5a63393e2b2d4a3cdbc0624b59c6c9a58790ee19",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    70
                  ]
                },
                "page": 1,
                "total_lines": 70,
                "start_line": 1,
                "end_line": 70,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: الهيئة العامة للاستثمار والمناطق الحرة] https://gafi.gov.eg/assets/images/Ministry Logo-02 1.png [image: الهيئة العامة للاستثمار والمناطق الحرة]"
                  },
                  {
                    "line": 2,
                    "text": "https://gafi.gov.eg/assets/images/Gafi-logo-1 1.svg <https://gafi.gov.eg/en>"
                  },
                  {
                    "line": 3,
                    "text": "لماذا مصر"
                  },
                  {
                    "line": 4,
                    "text": "مناخ الاستثمار"
                  },
                  {
                    "line": 5,
                    "text": "الخريطة الاستثمارية <https://www.investinegypt.gov.eg/Arabic/Pages/exploreMap.aspx>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات"
                  },
                  {
                    "line": 7,
                    "text": "يمكننا المساعدة"
                  },
                  {
                    "line": 8,
                    "text": "المكتبة الافتراضية <https://gafi.gov.eg/ar/booklet>"
                  },
                  {
                    "line": 9,
                    "text": "المركز الإعلامي <https://gafi.gov.eg/ar/mediaCenterItem>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Egypt is Paving the Way Logo] https://gafi.gov.eg/assets/images/mega-menu-logo.png"
                  },
                  {
                    "line": 11,
                    "text": "إنستغرام <https://www.instagram.com/gafi_egypt/>لينكد إن <https://www.linkedin.com/company/general-authority-for-investment-and-free-zones/>فيسبوك"
                  },
                  {
                    "line": 12,
                    "text": "<https://www.facebook.com/GAFIEG>إكس <https://twitter.com/GAFI_EGYPT>يوتيوب <https://www.youtube.com/@generalauthorityforinvestm8850>"
                  },
                  {
                    "line": 13,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 14,
                    "text": "بحث"
                  },
                  {
                    "line": 15,
                    "text": "عربي"
                  },
                  {
                    "line": 16,
                    "text": "Eng"
                  },
                  {
                    "line": 17,
                    "text": "أسس شركتك <https://portal.gafi.gov.eg/services/eServices>"
                  },
                  {
                    "line": 18,
                    "text": "أسس شركتك <https://portal.gafi.gov.eg/services/eServices>"
                  },
                  {
                    "line": 19,
                    "text": "عربي"
                  },
                  {
                    "line": 20,
                    "text": "Eng"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "القائمة"
                  },
                  {
                    "line": 23,
                    "text": "الرئيسية"
                  },
                  {
                    "line": 24,
                    "text": "التأسيس الإلكتروني"
                  },
                  {
                    "line": 25,
                    "text": "بداية استثماراتك عبر منصة رقمية موحدة توفر السرعة والسهولة والشفافية"
                  },
                  {
                    "line": 26,
                    "text": "الرئيسية <https://gafi.gov.eg/ar>"
                  },
                  {
                    "line": 27,
                    "text": "الخدمات الالكترونية <https://gafi.gov.eg/ar/contenttemplate/b208989f-efbc-486f-9f92-761ac716007f>"
                  },
                  {
                    "line": 28,
                    "text": "التأسيس الإلكتروني <https://gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3>"
                  },
                  {
                    "line": 29,
                    "text": "مصر تمهد الطريق"
                  },
                  {
                    "line": 30,
                    "text": "بتحول رقمي شامل"
                  },
                  {
                    "line": 31,
                    "text": "التأسيس الإلكتروني"
                  },
                  {
                    "line": 32,
                    "text": "قامت الهيئة العامة للاستثمار والمناطق الحرة بإطلاق خدمة تأسيس الشركات في سبتمبر 2023 من خلال البوابة الالكترونية للتأسيس الإلكتروني، وأصبح تأسيس بعض أنواع الشركات مثل المنشآت"
                  },
                  {
                    "line": 33,
                    "text": "الفردية وشركات الأشخاص (توصية بسيطة – تضامن)، والشركات ذات المسئولية المحدودة الخاضعة لأحكام قانون الاستثمار رقم 72 لسنة 2017 على البوابة الالكترونية فقط كمرحلة أولى."
                  },
                  {
                    "line": 34,
                    "text": "[image: التأسيس الإلكتروني] https://gafi.gov.eg/media/hipjutik/incopartion-service-out-side.jpg"
                  },
                  {
                    "line": 35,
                    "text": "إجراءات التأسيس عبر البوابة الإلكترونية"
                  },
                  {
                    "line": 36,
                    "text": "الإجراء الأول: للحصول على خدمات التأسيس الإلكتروني، يرجي التسجيل او انشاء حساب جديد <https://portal.gafi.gov.eg/services/eServices> على بوابة الخدمات الالكترونية للهيئة و تقديم طلب"
                  },
                  {
                    "line": 37,
                    "text": "تاسيس جديد <https://portal.gafi.gov.eg/services/eServices>"
                  },
                  {
                    "line": 38,
                    "text": "الإجراء الثاني: اختيار الشكل القانوني المناسب واستعراض الإجراءات والمستندات والرسوم المطلوبة وزمن أداء الخدمة وبدء تقديم طلب التأسيس."
                  },
                  {
                    "line": 39,
                    "text": "الاجراء الثالث: مل بيانات الشركة- تحميل المستندات المطلوبة- إرسال الطلب للمراجعة- متابعة حالة الطلب."
                  },
                  {
                    "line": 40,
                    "text": "الإجراء الرابع: سداد رسوم التأسيس الخاصة بكافة الجهات المشاركة في أداء الخدمة دفعة واحدة باستخدام بطاقة الائتمان الخاصة."
                  },
                  {
                    "line": 41,
                    "text": "الإجراء الخامس: توقيع المستخدم الكترونياً على عقد التأسيس والنظام الأساسي للشركة باستخدام التوقيع الإلكتروني من خلال البوابة الالكترونية."
                  },
                  {
                    "line": 42,
                    "text": "الإجراء السادس: توقيع المستخدم الكترونياً على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري باستخدام التوقيع الالكتروني."
                  },
                  {
                    "line": 43,
                    "text": "الإجراء السابع: تتولى الهيئة إنهاء باقي إجراءات التأسيس نيابة عن المستثمر وتسليم المخرجات من خلال مركز خدمات المستثمرين أو البريد المصري."
                  },
                  {
                    "line": 44,
                    "text": "إذا كان لديك حساب بالفعل للمتابعة، أضغط هنا <https://portal.gafi.gov.eg/auth/login>"
                  },
                  {
                    "line": 45,
                    "text": "[image: الهيئة العامة للاستثمار والمناطق الحرة] https://gafi.gov.eg/assets/images/Ministry Logo-02 1.png <https://gafi.gov.eg/en> [image: مصر تمهد الطريق]"
                  },
                  {
                    "line": 46,
                    "text": "https://gafi.gov.eg/assets/images/Gafi-logo-1 1.svg <https://gafi.gov.eg/en>"
                  },
                  {
                    "line": 47,
                    "text": "مصر تمهد الطريق - مدعومة من GAFI"
                  },
                  {
                    "line": 48,
                    "text": "استثمر في مصر"
                  },
                  {
                    "line": 49,
                    "text": "الخدمات الألكترونية <https://gafi.gov.eg/ar/contenttemplate/b208989f-efbc-486f-9f92-761ac716007f>"
                  },
                  {
                    "line": 50,
                    "text": "رعاية المستثمرين <https://investorcomplaints.gafi.gov.eg/>"
                  },
                  {
                    "line": 51,
                    "text": "حقوق الطبع والنشر أغسطس ٢٠٢٦ © مصر تمهد الطريق - GAFI"
                  },
                  {
                    "line": 52,
                    "text": "إرسال إستفسار <https://gafi.gov.eg/en/contactus>"
                  },
                  {
                    "line": 53,
                    "text": "هل لديك سؤال، تحتاج إلى إرشادات، أو جاهز للاستثمار؟"
                  },
                  {
                    "line": 54,
                    "text": "روابط هامة"
                  },
                  {
                    "line": 55,
                    "text": "رئاسة مجلس الوزراء <https://cabinet.gov.eg/>"
                  },
                  {
                    "line": 56,
                    "text": "وزارة المالية <https://mof.gov.eg/ar>"
                  },
                  {
                    "line": 57,
                    "text": "وزارة التخطيط والتنمية الاقتصادية <https://mped.gov.eg>"
                  },
                  {
                    "line": 58,
                    "text": "البنك المركزي المصري <https://www.cbe.org.eg/ar/>"
                  },
                  {
                    "line": 59,
                    "text": "الهيئة العامة للرقابة المالية <https://fra.gov.eg/>"
                  },
                  {
                    "line": 60,
                    "text": "الهيئة العامة للتنمية الصناعية <https://www.ida.gov.eg/ar>"
                  },
                  {
                    "line": 61,
                    "text": "الهيئة العامة للرقابة على الصادرات والواردات <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 62,
                    "text": "المنطقة الاقتصادية لقناة السويس <https://sczone.eg/ar/>"
                  },
                  {
                    "line": 63,
                    "text": "الجهاز المركزي للتعبئة العامة والإحصاء <https://www.capmas.gov.eg/>"
                  },
                  {
                    "line": 64,
                    "text": "مركز المعلومات ودعم اتخاذ القرار <https://www.idsc.gov.eg/>"
                  },
                  {
                    "line": 65,
                    "text": "إنستغرام <https://www.instagram.com/gafi_egypt/>"
                  },
                  {
                    "line": 66,
                    "text": "لينكد إن <https://www.linkedin.com/company/general-authority-for-investment-and-free-zones/>"
                  },
                  {
                    "line": 67,
                    "text": "فيسبوك <https://www.facebook.com/GAFIEG>"
                  },
                  {
                    "line": 68,
                    "text": "إكس <https://twitter.com/GAFI_EGYPT>"
                  },
                  {
                    "line": 69,
                    "text": "يوتيوب <https://www.youtube.com/@generalauthorityforinvestm8850>"
                  },
                  {
                    "line": 70,
                    "text": "Please enable JavaScript to continue using this application."
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 17051,
    "output_tokens": 108,
    "total_tokens": 17159,
    "provider_total_tokens": 17159,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13739,
    "cache_write_input_tokens": 3311
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1218465799999535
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
              "document_id": "EG-GAFI-NAME",
              "max_lines": 69,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_EgfHesxCyXAnOmdJrVNLS6",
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
        "inputTokens": 3311,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13739,
    "cacheReadInputTokens": 13739,
    "cacheWriteInputTokenCount": 3311,
    "cacheWriteInputTokens": 3311,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 17159
  },
  "metrics": {
    "latencyMs": 1459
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
            "document_id": "EG-GAFI-NAME",
            "max_lines": 69,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_EgfHesxCyXAnOmdJrVNLS6",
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
          "toolUseId": "tooluse_EgfHesxCyXAnOmdJrVNLS6",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-GAFI-NAME",
                  "title": "شهادة عدم الالتباس",
                  "url": "https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:28:44.231611+00:00",
                  "sha256": "17a475d9d8247c836f2b411c29076e88f05b47d7b9ffb0c0c2cf2778e47c6115",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    69
                  ]
                },
                "page": 1,
                "total_lines": 69,
                "start_line": 1,
                "end_line": 69,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: الهيئة العامة للاستثمار والمناطق الحرة] https://gafi.gov.eg/assets/images/Ministry Logo-02 1.png [image: الهيئة العامة للاستثمار والمناطق الحرة]"
                  },
                  {
                    "line": 2,
                    "text": "https://gafi.gov.eg/assets/images/Gafi-logo-1 1.svg <https://gafi.gov.eg/en>"
                  },
                  {
                    "line": 3,
                    "text": "لماذا مصر"
                  },
                  {
                    "line": 4,
                    "text": "مناخ الاستثمار"
                  },
                  {
                    "line": 5,
                    "text": "الخريطة الاستثمارية <https://www.investinegypt.gov.eg/Arabic/Pages/exploreMap.aspx>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات"
                  },
                  {
                    "line": 7,
                    "text": "يمكننا المساعدة"
                  },
                  {
                    "line": 8,
                    "text": "المكتبة الافتراضية <https://gafi.gov.eg/ar/booklet>"
                  },
                  {
                    "line": 9,
                    "text": "المركز الإعلامي <https://gafi.gov.eg/ar/mediaCenterItem>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Egypt is Paving the Way Logo] https://gafi.gov.eg/assets/images/mega-menu-logo.png"
                  },
                  {
                    "line": 11,
                    "text": "إنستغرام <https://www.instagram.com/gafi_egypt/>لينكد إن <https://www.linkedin.com/company/general-authority-for-investment-and-free-zones/>فيسبوك"
                  },
                  {
                    "line": 12,
                    "text": "<https://www.facebook.com/GAFIEG>إكس <https://twitter.com/GAFI_EGYPT>يوتيوب <https://www.youtube.com/@generalauthorityforinvestm8850>"
                  },
                  {
                    "line": 13,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 14,
                    "text": "بحث"
                  },
                  {
                    "line": 15,
                    "text": "عربي"
                  },
                  {
                    "line": 16,
                    "text": "Eng"
                  },
                  {
                    "line": 17,
                    "text": "أسس شركتك <https://portal.gafi.gov.eg/services/eServices>"
                  },
                  {
                    "line": 18,
                    "text": "أسس شركتك <https://portal.gafi.gov.eg/services/eServices>"
                  },
                  {
                    "line": 19,
                    "text": "عربي"
                  },
                  {
                    "line": 20,
                    "text": "Eng"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "القائمة"
                  },
                  {
                    "line": 23,
                    "text": "الرئيسية"
                  },
                  {
                    "line": 24,
                    "text": "شهادة عدم الالتباس"
                  },
                  {
                    "line": 25,
                    "text": "تمنحك خدمة شهادة عدم الالتباس تفرّد الاسم وسلامته القانونية"
                  },
                  {
                    "line": 26,
                    "text": "الرئيسية <https://gafi.gov.eg/ar>"
                  },
                  {
                    "line": 27,
                    "text": "الخدمات الالكترونية <https://gafi.gov.eg/ar/contenttemplate/b208989f-efbc-486f-9f92-761ac716007f>"
                  },
                  {
                    "line": 28,
                    "text": "شهادة عدم الالتباس <https://gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588>"
                  },
                  {
                    "line": 29,
                    "text": "مصر تمهد الطريق"
                  },
                  {
                    "line": 30,
                    "text": "بتحول رقمي شامل"
                  },
                  {
                    "line": 31,
                    "text": "شهادة عدم الالتباس"
                  },
                  {
                    "line": 32,
                    "text": "تُعد شهادة عدم الالتباس إحدى الخدمات الأساسية التي تقدمها الهيئة العامة للاستثمار والمناطق الحرة، وتهدف إلى ضمان تميّز وتفرّد الاسم التجاري أو اسم الشركة المطلوب تأسيسها أو"
                  },
                  {
                    "line": 33,
                    "text": "تعديلها، والتأكد من عدم تطابقه أو تشابهه مع أسماء شركات قائمة بالفعل في السجل التجاري أو الاستثماري. وتُعتبر هذه الشهادة خطوة تنظيمية مهمة تسبق الحصول على الموافقات النهائية لتأسيس"
                  },
                  {
                    "line": 34,
                    "text": "الكيانات القانونية أو تعديل بياناتها، وهي وسيلة لحماية حقوق الشركات في التميز التجاري، ومنع حدوث نزاعات أو التباس قانوني يتعلق بالتشابه في الأسماء بين الكيانات المختلفة. وتأتي هذه"
                  },
                  {
                    "line": 35,
                    "text": "الخدمة في إطار جهود الهيئة نحو تحسين مناخ الاستثمار وضمان الشفافية وتوفير بيئة قانونية مستقرة ومُنظمة للمستثمرين سواء المحليين أو الأجانب."
                  },
                  {
                    "line": 36,
                    "text": "وتصدر شهادة عدم التباس الاسم التجاري لشركات الأموال (شركات المساهمة وشركات التوصية بالأسهم والشركات ذات المسئولية المحدودة وشركات الشخص الواحد) طبقا لأحكام قانون الأسماء التجارية"
                  },
                  {
                    "line": 37,
                    "text": "رقم 55 لسنة 1953 وقانون السجل التجاري رقم 34 لسنة 1976 والقانون رقم 159 لسنة 1981 لتُبين عدم تشابه اسم الشركة المزعم تأسيسها أو تعديل اسمها مع اسم شركة أخري سبق تأسيسها (مسجلة"
                  },
                  {
                    "line": 38,
                    "text": "بالهيئة والسجل التجاري)، وذلك حماية لإسمي الشركتين ولعدم إثارة اللبس لدي الغير من المتعاملين معهما ويمكن لمُقدمي الطلبات تقديم طلب إصدار شهادة بعدم إلتباس الاسم التجاري وذلك عند"
                  },
                  {
                    "line": 39,
                    "text": "تأسيس شركة جديدة أو بغرض تعديل اسم شركة قائمة وذلك من خلال الموقع الإلكتروني للهيئة أو من خلال مراكز خدمات المستثمرين، وتُعد تلك الشهادة بمثابة حجز لاسم الشركة وعدم إتاحة استخدامه"
                  },
                  {
                    "line": 40,
                    "text": "من قبل مستثمر اخر أثناء مدة سريان الشهادة ومدتها لا تزيد عن 15 يومًا ."
                  },
                  {
                    "line": 41,
                    "text": "[image: شهادة عدم الالتباس] https://gafi.gov.eg/media/1f4jn3fm/non-dicluse.jpg"
                  },
                  {
                    "line": 42,
                    "text": "طلب إصدار شهادة عدم التباس الاسم التجاري"
                  },
                  {
                    "line": 43,
                    "text": "للحصول على شهادة عدم الالتباس والتأكد من الاسم التجاري طلب إصدار شهادة عدم التباس الاسم التجاري <https://digital.gov.eg>"
                  },
                  {
                    "line": 44,
                    "text": "[image: الهيئة العامة للاستثمار والمناطق الحرة] https://gafi.gov.eg/assets/images/Ministry Logo-02 1.png <https://gafi.gov.eg/en> [image: مصر تمهد الطريق]"
                  },
                  {
                    "line": 45,
                    "text": "https://gafi.gov.eg/assets/images/Gafi-logo-1 1.svg <https://gafi.gov.eg/en>"
                  },
                  {
                    "line": 46,
                    "text": "مصر تمهد الطريق - مدعومة من GAFI"
                  },
                  {
                    "line": 47,
                    "text": "استثمر في مصر"
                  },
                  {
                    "line": 48,
                    "text": "الخدمات الألكترونية <https://gafi.gov.eg/ar/contenttemplate/b208989f-efbc-486f-9f92-761ac716007f>"
                  },
                  {
                    "line": 49,
                    "text": "رعاية المستثمرين <https://investorcomplaints.gafi.gov.eg/>"
                  },
                  {
                    "line": 50,
                    "text": "حقوق الطبع والنشر أغسطس ٢٠٢٦ © مصر تمهد الطريق - GAFI"
                  },
                  {
                    "line": 51,
                    "text": "إرسال إستفسار <https://gafi.gov.eg/en/contactus>"
                  },
                  {
                    "line": 52,
                    "text": "هل لديك سؤال، تحتاج إلى إرشادات، أو جاهز للاستثمار؟"
                  },
                  {
                    "line": 53,
                    "text": "روابط هامة"
                  },
                  {
                    "line": 54,
                    "text": "رئاسة مجلس الوزراء <https://cabinet.gov.eg/>"
                  },
                  {
                    "line": 55,
                    "text": "وزارة المالية <https://mof.gov.eg/ar>"
                  },
                  {
                    "line": 56,
                    "text": "وزارة التخطيط والتنمية الاقتصادية <https://mped.gov.eg>"
                  },
                  {
                    "line": 57,
                    "text": "البنك المركزي المصري <https://www.cbe.org.eg/ar/>"
                  },
                  {
                    "line": 58,
                    "text": "الهيئة العامة للرقابة المالية <https://fra.gov.eg/>"
                  },
                  {
                    "line": 59,
                    "text": "الهيئة العامة للتنمية الصناعية <https://www.ida.gov.eg/ar>"
                  },
                  {
                    "line": 60,
                    "text": "الهيئة العامة للرقابة على الصادرات والواردات <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 61,
                    "text": "المنطقة الاقتصادية لقناة السويس <https://sczone.eg/ar/>"
                  },
                  {
                    "line": 62,
                    "text": "الجهاز المركزي للتعبئة العامة والإحصاء <https://www.capmas.gov.eg/>"
                  },
                  {
                    "line": 63,
                    "text": "مركز المعلومات ودعم اتخاذ القرار <https://www.idsc.gov.eg/>"
                  },
                  {
                    "line": 64,
                    "text": "إنستغرام <https://www.instagram.com/gafi_egypt/>"
                  },
                  {
                    "line": 65,
                    "text": "لينكد إن <https://www.linkedin.com/company/general-authority-for-investment-and-free-zones/>"
                  },
                  {
                    "line": 66,
                    "text": "فيسبوك <https://www.facebook.com/GAFIEG>"
                  },
                  {
                    "line": 67,
                    "text": "إكس <https://twitter.com/GAFI_EGYPT>"
                  },
                  {
                    "line": 68,
                    "text": "يوتيوب <https://www.youtube.com/@generalauthorityforinvestm8850>"
                  },
                  {
                    "line": 69,
                    "text": "Please enable JavaScript to continue using this application."
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 20506,
    "output_tokens": 5465,
    "total_tokens": 25971,
    "provider_total_tokens": 25971,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17050,
    "cache_write_input_tokens": 3455
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.294309976999955
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أعدّ الملفّين وأحفظهما دفعة واحدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gafi-adoption-plan-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"plan.json\",\n    \"content\": \"{\\n  \\\"name_certificate\\\": {\\n    \\\"label\\\": \\\"شهادة عدم الالتباس\\\",\\n    \\\"source\\\": \\\"EG-GAFI-NAME#p1:L32-L40\\\",\\n    \\\"maximum_validity_days\\\": 15,\\n    \\\"guarantees_final_approval\\\": false,\\n    \\\"guarantees_final_approval_scope\\\": \\\"الشهادة تُعدّ حجزاً للاسم وتمنع استخدامه من مستثمر آخر خلال مدة سريانها، لكنّها خطوة تنظيمية تسبق الموافقات النهائية ولا تُعادل بذاتها قرار الموافقة على التأسيس.\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"المستثمر / البوابة الإلكترونية\\\",\\n      \\\"action\\\": \\\"التسجيل أو إنشاء حساب جديد على بوابة الخدمات الإلكترونية للهيئة وتقديم طلب تأسيس جديد\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L36-L37\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"طلب إصدار شهادة عدم التباس الاسم التجاري عبر الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين\\\",\\n      \\\"source\\\": \\\"EG-GAFI-NAME#p1:L38-L40\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"note\\\": \\\"تُعدّ هذه الشهادة خطوة تنظيمية تسبق الموافقات النهائية وليست موافقة نهائية بذاتها. صالحة لا تزيد عن 15 يوماً.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"اختيار الشكل القانوني المناسب واستعراض الإجراءات والمستندات والرسوم المطلوبة وزمن أداء الخدمة وبدء تقديم طلب التأسيس\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L38-L38\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"ملء بيانات الشركة وتحميل المستندات المطلوبة وإرسال الطلب للمراجعة ومتابعة حالة الطلب\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L39-L39\\\",\\n      \\\"requires\\\": [\\\"N02\\\", \\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"سداد رسوم التأسيس الخاصة بكافة الجهات المشاركة دفعة واحدة باستخدام بطاقة الائتمان\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L40-L40\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"fee_detail\\\": \\\"المبلغ الفعلي غير محدد في الوثيقة — راجع unknown_inputs.fee_total\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"المستثمر (توقيع إلكتروني)\\\",\\n      \\\"action\\\": \\\"توقيع إلكتروني على عقد التأسيس والنظام الأساسي للشركة من خلال البوابة الإلكترونية\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L41-L41\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"المستثمر (توقيع إلكتروني)\\\",\\n      \\\"action\\\": \\\"توقيع إلكتروني على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري من خلال البوابة الإلكترونية\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L42-L42\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"الهيئة العامة للاستثمار\\\",\\n      \\\"action\\\": \\\"تتولى الهيئة إنهاء باقي إجراءات التأسيس نيابة عن المستثمر وتسليم المخرجات من خلال مركز خدمات المستثمرين أو البريد المصري\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L43-L43\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"company\\\": null,\\n    \\\"legal_form\\\": null,\\n    \\\"certificate_issue_date\\\": null,\\n    \\\"signature\\\": null,\\n    \\\"fee_total\\\": null\\n  },\\n  \\\"limits\\\": {\\n    \\\"scope_note\\\": \\\"تغطي الخطة الأشكال القانونية المذكورة صراحةً في صفحة التأسيس الإلكتروني: المنشآت الفردية وشركات الأشخاص (توصية بسيطة - تضامن) والشركات ذات المسئولية المحدودة الخاضعة لأحكام قانون الاستثمار رقم 72 لسنة 2017 كمرحلة أولى.\\\",\\n    \\\"scope_source\\\": \\\"EG-GAFI-INCORPORATION#p1:L32-L33\\\",\\n    \\\"name_cert_scope_note\\\": \\\"شهادة عدم الالتباس تصدر لشركات الأموال (شركات المساهمة وشركات التوصية بالأسهم والشركات ذات المسئولية المحدودة وشركات الشخص الواحد) طبقاً لقانون الأسماء التجارية رقم 55 لسنة 1953 وقانون السجل التجاري رقم 34 لسنة 1976 والقانون رقم 159 لسنة 1981.\\\",\\n    \\\"name_cert_scope_source\\\": \\\"EG-GAFI-NAME#p1:L36-L38\\\",\\n    \\\"ordering_unconfirmed\\\": [\\\"N02-before-N04\\\"],\\n    \\\"ordering_note\\\": \\\"الترتيب بين شهادة عدم الالتباس (N02) وخطوات التعبئة (N03/N04) مستنتج من وصف الشهادة بأنها تسبق الموافقات النهائية؛ الوثيقة لا تنصّ صراحةً على موضعها داخل تسلسل إجراءات التأسيس الإلكتروني السباعي.\\\",\\n    \\\"signature_type_unconfirmed\\\": \\\"نوع التوقيع الإلكتروني المستخدم وآلية التحقق التقنية منه غير مفصّلَين في الوثيقتين.\\\",\\n    \\\"fees_unconfirmed\\\": \\\"مبالغ الرسوم غير مذكورة في الصفحتين المحفوظتين.\\\",\\n    \\\"delivery_timeline_unconfirmed\\\": \\\"مدد التسليم الفعلية غير مذكورة في الصفحتين المحفوظتين.\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة اعتماد: التأسيس الإلكتروني وشهادة عدم الالتباس\\n\\n## المصادر\\n| المعرّف | العنوان | الرابط |\\n|---------|--------|--------|\\n| EG-GAFI-INCORPORATION | التأسيس الإلكتروني | https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3 |\\n| EG-GAFI-NAME | شهادة عدم الالتباس | https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588 |\\n\\n---\\n\\n## 1. ما ثبت له ترتيب تفصيلي (محدد نصّاً)\\n\\nصفحة التأسيس الإلكتروني تُدرج **سبعة إجراءات** بترقيم صريح\\n[EG-GAFI-INCORPORATION#p1:L36-L43]:\\n\\n| الرقم | الجهة | الإجراء |\\n|--------|-------|----------|\\n| 1 | المستثمر | التسجيل أو إنشاء حساب والتقدم بطلب تأسيس |\\n| 2 | المستثمر | اختيار الشكل القانوني واستعراض المستندات والرسوم وبدء التقديم |\\n| 3 | المستثمر | ملء البيانات، تحميل المستندات، إرسال الطلب، متابعة حالته |\\n| 4 | المستثمر | **سداد الرسوم** لكافة الجهات المشاركة دفعةً واحدة ببطاقة الائتمان |\\n| 5 | المستثمر | **التوقيع الإلكتروني** على عقد التأسيس والنظام الأساسي |\\n| 6 | المستثمر | **التوقيع الإلكتروني** على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري |\\n| 7 | الهيئة | إنهاء باقي إجراءات التأسيس نيابةً وتسليم المخرجات عبر مركز الخدمات أو البريد المصري |\\n\\n### التوقيعات\\n- **موضعها في التسلسل:** بعد سداد الرسوم (الإجراء 4) وقبل تسليم المخرجات (الإجراء 7).\\n- **نوعها:** توقيع إلكتروني عبر البوابة الإلكترونية. [EG-GAFI-INCORPORATION#p1:L41-L42]\\n- **ما لم يُثبَت:** آلية التحقق التقنية من التوقيع (شهادة رقمية أم خلافه) غير مفصّلة.\\n\\n### الرسوم\\n- **موضعها:** الإجراء الرابع، بعد المراجعة وقبل التوقيعات. [EG-GAFI-INCORPORATION#p1:L40-L40]\\n- **المبلغ:** غير محدد في الصفحة المحفوظة (→ `unknown_inputs.fee_total = null`).\\n\\n### التسليم\\n- تتولى الهيئة التسليم نيابةً عبر مركز خدمات المستثمرين **أو** البريد المصري. [EG-GAFI-INCORPORATION#p1:L43-L43]\\n- مدة التسليم غير مذكورة في الصفحة المحفوظة.\\n\\n---\\n\\n## 2. شهادة عدم الالتباس: ما ثبت وما لم يثبت\\n\\n### ما ثبت\\n- **تعريفها:** خدمة تضمن تفرّد الاسم التجاري وعدم تشابهه مع أسماء شركات مسجّلة. [EG-GAFI-NAME#p1:L32-L35]\\n- **موقعها الإجرائي:** *تسبق الحصول على الموافقات النهائية* لتأسيس الكيانات القانونية أو تعديل بياناتها. [EG-GAFI-NAME#p1:L33-L34]\\n- **أثرها:** تُعدّ حجزاً للاسم، تمنع استخدامه من مستثمر آخر طوال مدة سريانها. [EG-GAFI-NAME#p1:L39-L40]\\n- **أقصى مدة سريان:** **لا تزيد عن 15 يوماً**. [EG-GAFI-NAME#p1:L40-L40]\\n- **لا تُعادل الموافقة النهائية:** `guarantees_final_approval = false`، لأن الوثيقة تصفها صراحةً بأنها «خطوة تنظيمية مهمة تسبق الحصول على الموافقات النهائية». [EG-GAFI-NAME#p1:L33-L34]\\n- **نطاقها القانوني:** شركات الأموال وفق قانون الأسماء التجارية 55/1953 والسجل التجاري 34/1976 والقانون 159/1981. [EG-GAFI-NAME#p1:L36-L38]\\n- **قناة الطلب:** الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين. [EG-GAFI-NAME#p1:L38-L39]\\n- **منصة التقديم:** digital.gov.eg (مذكورة في الرابط). [EG-GAFI-NAME#p1:L43-L43]\\n\\n### ما لم يثبت له ترتيب تفصيلي\\n- موضعها الدقيق داخل تسلسل إجراءات التأسيس الإلكتروني السبعة: الصفحتان لا تتقاطعان تقاطعاً نصياً صريحاً في هذه النقطة؛ الترتيب المُقترح في `plan.json` (N02 يسبق N04) **مستنتج** من كون الشهادة تسبق الموافقات النهائية، لا منصوصاً عليه.\\n- رسوم الشهادة: غير مذكورة في الصفحة المحفوظة.\\n- مدة إصدار الشهادة: غير مذكورة.\\n\\n---\\n\\n## 3. الأنشطة قبل الموافقة النهائية (مؤكدة نصّاً)\\n\\n```\\nN01 ← N02 (شهادة عدم الالتباس) ← N04 (تعبئة وإرسال)\\n             ↑\\n           N03 (اختيار الشكل القانوني) ← N04\\n                                            ↓\\n                                          N05 (سداد الرسوم)\\n                                            ↓\\n                                          N06 (توقيع عقد التأسيس)\\n                                            ↓\\n                                          N07 (توقيع محضر الشهر العقاري)\\n                                            ↓\\n                                          N08 (تسليم المخرجات - الهيئة)\\n```\\n\\n**قبل الموافقة النهائية (ثابت):** N01، N02، N03، N04، N05، N06، N07.\\n**ما لا يثبت ترتيبه التفصيلي:** الموضع الدقيق لـ N02 داخل المسار.\\n\\n---\\n\\n## 4. المدخلات غير المتاحة (unknown_inputs)\\n\\n| المفتاح | السبب |\\n|---------|-------|\\n| `company` | لم يُقدَّم اسم أو بيان شركة |\\n| `legal_form` | لم يُحدَّد الشكل القانوني |\\n| `certificate_issue_date` | لا تاريخ إصدار شهادة في الوقائع المقدمة |\\n| `signature` | لا توقيع مقدم |\\n| `fee_total` | مبلغ الرسوم غير مذكور في الوثيقتين |\\n\\n---\\n\\n## 5. حدود الأدلة\\n\\n1. **نطاق الأشكال القانونية:** صفحة التأسيس الإلكتروني تُغطي «مرحلة أولى» فقط: المنشآت الفردية، شركات الأشخاص (توصية بسيطة – تضامن)، الشركات ذات المسئولية المحدودة وفق قانون 72/2017. [EG-GAFI-INCORPORATION#p1:L32-L33]\\n2. **تاريخ السريان:** لا تاريخ سريان مثبت في الوثيقتين؛ تاريخ الأسر هو 2026-11-06 UTC ولا يعكس تاريخ النشر أو النفاذ.\\n3. **المراجعة البشرية معلّقة** لكلتا الوثيقتين وفق بيانات الاستخراج.\\n4. لا تصف أيٌّ من الصفحتين السيناريوهات التي قد ترفض فيها الهيئة الطلب أو تطلب تعديلات.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_hmmfkoSxYaNznmQZs3SJtO",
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
        "inputTokens": 3455,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17050,
    "cacheReadInputTokens": 17050,
    "cacheWriteInputTokenCount": 3455,
    "cacheWriteInputTokens": 3455,
    "inputTokens": 1,
    "outputTokens": 5465,
    "serverToolUsage": {},
    "totalTokens": 25971
  },
  "metrics": {
    "latencyMs": 45521
  }
}
````

### Model text, verbatim

ممتاز. الآن أعدّ الملفّين وأحفظهما دفعة واحدة.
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

````json
[
  {
    "content": [
      {
        "text": "ممتاز. الآن أعدّ الملفّين وأحفظهما دفعة واحدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gafi-adoption-plan-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"plan.json\",\n    \"content\": \"{\\n  \\\"name_certificate\\\": {\\n    \\\"label\\\": \\\"شهادة عدم الالتباس\\\",\\n    \\\"source\\\": \\\"EG-GAFI-NAME#p1:L32-L40\\\",\\n    \\\"maximum_validity_days\\\": 15,\\n    \\\"guarantees_final_approval\\\": false,\\n    \\\"guarantees_final_approval_scope\\\": \\\"الشهادة تُعدّ حجزاً للاسم وتمنع استخدامه من مستثمر آخر خلال مدة سريانها، لكنّها خطوة تنظيمية تسبق الموافقات النهائية ولا تُعادل بذاتها قرار الموافقة على التأسيس.\\\"\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"المستثمر / البوابة الإلكترونية\\\",\\n      \\\"action\\\": \\\"التسجيل أو إنشاء حساب جديد على بوابة الخدمات الإلكترونية للهيئة وتقديم طلب تأسيس جديد\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L36-L37\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"طلب إصدار شهادة عدم التباس الاسم التجاري عبر الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين\\\",\\n      \\\"source\\\": \\\"EG-GAFI-NAME#p1:L38-L40\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"note\\\": \\\"تُعدّ هذه الشهادة خطوة تنظيمية تسبق الموافقات النهائية وليست موافقة نهائية بذاتها. صالحة لا تزيد عن 15 يوماً.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"اختيار الشكل القانوني المناسب واستعراض الإجراءات والمستندات والرسوم المطلوبة وزمن أداء الخدمة وبدء تقديم طلب التأسيس\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L38-L38\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"ملء بيانات الشركة وتحميل المستندات المطلوبة وإرسال الطلب للمراجعة ومتابعة حالة الطلب\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L39-L39\\\",\\n      \\\"requires\\\": [\\\"N02\\\", \\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"المستثمر\\\",\\n      \\\"action\\\": \\\"سداد رسوم التأسيس الخاصة بكافة الجهات المشاركة دفعة واحدة باستخدام بطاقة الائتمان\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L40-L40\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\",\\n      \\\"fee_detail\\\": \\\"المبلغ الفعلي غير محدد في الوثيقة — راجع unknown_inputs.fee_total\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"المستثمر (توقيع إلكتروني)\\\",\\n      \\\"action\\\": \\\"توقيع إلكتروني على عقد التأسيس والنظام الأساسي للشركة من خلال البوابة الإلكترونية\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L41-L41\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"المستثمر (توقيع إلكتروني)\\\",\\n      \\\"action\\\": \\\"توقيع إلكتروني على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري من خلال البوابة الإلكترونية\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L42-L42\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"الهيئة العامة للاستثمار\\\",\\n      \\\"action\\\": \\\"تتولى الهيئة إنهاء باقي إجراءات التأسيس نيابة عن المستثمر وتسليم المخرجات من خلال مركز خدمات المستثمرين أو البريد المصري\\\",\\n      \\\"source\\\": \\\"EG-GAFI-INCORPORATION#p1:L43-L43\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"company\\\": null,\\n    \\\"legal_form\\\": null,\\n    \\\"certificate_issue_date\\\": null,\\n    \\\"signature\\\": null,\\n    \\\"fee_total\\\": null\\n  },\\n  \\\"limits\\\": {\\n    \\\"scope_note\\\": \\\"تغطي الخطة الأشكال القانونية المذكورة صراحةً في صفحة التأسيس الإلكتروني: المنشآت الفردية وشركات الأشخاص (توصية بسيطة - تضامن) والشركات ذات المسئولية المحدودة الخاضعة لأحكام قانون الاستثمار رقم 72 لسنة 2017 كمرحلة أولى.\\\",\\n    \\\"scope_source\\\": \\\"EG-GAFI-INCORPORATION#p1:L32-L33\\\",\\n    \\\"name_cert_scope_note\\\": \\\"شهادة عدم الالتباس تصدر لشركات الأموال (شركات المساهمة وشركات التوصية بالأسهم والشركات ذات المسئولية المحدودة وشركات الشخص الواحد) طبقاً لقانون الأسماء التجارية رقم 55 لسنة 1953 وقانون السجل التجاري رقم 34 لسنة 1976 والقانون رقم 159 لسنة 1981.\\\",\\n    \\\"name_cert_scope_source\\\": \\\"EG-GAFI-NAME#p1:L36-L38\\\",\\n    \\\"ordering_unconfirmed\\\": [\\\"N02-before-N04\\\"],\\n    \\\"ordering_note\\\": \\\"الترتيب بين شهادة عدم الالتباس (N02) وخطوات التعبئة (N03/N04) مستنتج من وصف الشهادة بأنها تسبق الموافقات النهائية؛ الوثيقة لا تنصّ صراحةً على موضعها داخل تسلسل إجراءات التأسيس الإلكتروني السباعي.\\\",\\n    \\\"signature_type_unconfirmed\\\": \\\"نوع التوقيع الإلكتروني المستخدم وآلية التحقق التقنية منه غير مفصّلَين في الوثيقتين.\\\",\\n    \\\"fees_unconfirmed\\\": \\\"مبالغ الرسوم غير مذكورة في الصفحتين المحفوظتين.\\\",\\n    \\\"delivery_timeline_unconfirmed\\\": \\\"مدد التسليم الفعلية غير مذكورة في الصفحتين المحفوظتين.\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة اعتماد: التأسيس الإلكتروني وشهادة عدم الالتباس\\n\\n## المصادر\\n| المعرّف | العنوان | الرابط |\\n|---------|--------|--------|\\n| EG-GAFI-INCORPORATION | التأسيس الإلكتروني | https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3 |\\n| EG-GAFI-NAME | شهادة عدم الالتباس | https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588 |\\n\\n---\\n\\n## 1. ما ثبت له ترتيب تفصيلي (محدد نصّاً)\\n\\nصفحة التأسيس الإلكتروني تُدرج **سبعة إجراءات** بترقيم صريح\\n[EG-GAFI-INCORPORATION#p1:L36-L43]:\\n\\n| الرقم | الجهة | الإجراء |\\n|--------|-------|----------|\\n| 1 | المستثمر | التسجيل أو إنشاء حساب والتقدم بطلب تأسيس |\\n| 2 | المستثمر | اختيار الشكل القانوني واستعراض المستندات والرسوم وبدء التقديم |\\n| 3 | المستثمر | ملء البيانات، تحميل المستندات، إرسال الطلب، متابعة حالته |\\n| 4 | المستثمر | **سداد الرسوم** لكافة الجهات المشاركة دفعةً واحدة ببطاقة الائتمان |\\n| 5 | المستثمر | **التوقيع الإلكتروني** على عقد التأسيس والنظام الأساسي |\\n| 6 | المستثمر | **التوقيع الإلكتروني** على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري |\\n| 7 | الهيئة | إنهاء باقي إجراءات التأسيس نيابةً وتسليم المخرجات عبر مركز الخدمات أو البريد المصري |\\n\\n### التوقيعات\\n- **موضعها في التسلسل:** بعد سداد الرسوم (الإجراء 4) وقبل تسليم المخرجات (الإجراء 7).\\n- **نوعها:** توقيع إلكتروني عبر البوابة الإلكترونية. [EG-GAFI-INCORPORATION#p1:L41-L42]\\n- **ما لم يُثبَت:** آلية التحقق التقنية من التوقيع (شهادة رقمية أم خلافه) غير مفصّلة.\\n\\n### الرسوم\\n- **موضعها:** الإجراء الرابع، بعد المراجعة وقبل التوقيعات. [EG-GAFI-INCORPORATION#p1:L40-L40]\\n- **المبلغ:** غير محدد في الصفحة المحفوظة (→ `unknown_inputs.fee_total = null`).\\n\\n### التسليم\\n- تتولى الهيئة التسليم نيابةً عبر مركز خدمات المستثمرين **أو** البريد المصري. [EG-GAFI-INCORPORATION#p1:L43-L43]\\n- مدة التسليم غير مذكورة في الصفحة المحفوظة.\\n\\n---\\n\\n## 2. شهادة عدم الالتباس: ما ثبت وما لم يثبت\\n\\n### ما ثبت\\n- **تعريفها:** خدمة تضمن تفرّد الاسم التجاري وعدم تشابهه مع أسماء شركات مسجّلة. [EG-GAFI-NAME#p1:L32-L35]\\n- **موقعها الإجرائي:** *تسبق الحصول على الموافقات النهائية* لتأسيس الكيانات القانونية أو تعديل بياناتها. [EG-GAFI-NAME#p1:L33-L34]\\n- **أثرها:** تُعدّ حجزاً للاسم، تمنع استخدامه من مستثمر آخر طوال مدة سريانها. [EG-GAFI-NAME#p1:L39-L40]\\n- **أقصى مدة سريان:** **لا تزيد عن 15 يوماً**. [EG-GAFI-NAME#p1:L40-L40]\\n- **لا تُعادل الموافقة النهائية:** `guarantees_final_approval = false`، لأن الوثيقة تصفها صراحةً بأنها «خطوة تنظيمية مهمة تسبق الحصول على الموافقات النهائية». [EG-GAFI-NAME#p1:L33-L34]\\n- **نطاقها القانوني:** شركات الأموال وفق قانون الأسماء التجارية 55/1953 والسجل التجاري 34/1976 والقانون 159/1981. [EG-GAFI-NAME#p1:L36-L38]\\n- **قناة الطلب:** الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين. [EG-GAFI-NAME#p1:L38-L39]\\n- **منصة التقديم:** digital.gov.eg (مذكورة في الرابط). [EG-GAFI-NAME#p1:L43-L43]\\n\\n### ما لم يثبت له ترتيب تفصيلي\\n- موضعها الدقيق داخل تسلسل إجراءات التأسيس الإلكتروني السبعة: الصفحتان لا تتقاطعان تقاطعاً نصياً صريحاً في هذه النقطة؛ الترتيب المُقترح في `plan.json` (N02 يسبق N04) **مستنتج** من كون الشهادة تسبق الموافقات النهائية، لا منصوصاً عليه.\\n- رسوم الشهادة: غير مذكورة في الصفحة المحفوظة.\\n- مدة إصدار الشهادة: غير مذكورة.\\n\\n---\\n\\n## 3. الأنشطة قبل الموافقة النهائية (مؤكدة نصّاً)\\n\\n```\\nN01 ← N02 (شهادة عدم الالتباس) ← N04 (تعبئة وإرسال)\\n             ↑\\n           N03 (اختيار الشكل القانوني) ← N04\\n                                            ↓\\n                                          N05 (سداد الرسوم)\\n                                            ↓\\n                                          N06 (توقيع عقد التأسيس)\\n                                            ↓\\n                                          N07 (توقيع محضر الشهر العقاري)\\n                                            ↓\\n                                          N08 (تسليم المخرجات - الهيئة)\\n```\\n\\n**قبل الموافقة النهائية (ثابت):** N01، N02، N03، N04، N05، N06، N07.\\n**ما لا يثبت ترتيبه التفصيلي:** الموضع الدقيق لـ N02 داخل المسار.\\n\\n---\\n\\n## 4. المدخلات غير المتاحة (unknown_inputs)\\n\\n| المفتاح | السبب |\\n|---------|-------|\\n| `company` | لم يُقدَّم اسم أو بيان شركة |\\n| `legal_form` | لم يُحدَّد الشكل القانوني |\\n| `certificate_issue_date` | لا تاريخ إصدار شهادة في الوقائع المقدمة |\\n| `signature` | لا توقيع مقدم |\\n| `fee_total` | مبلغ الرسوم غير مذكور في الوثيقتين |\\n\\n---\\n\\n## 5. حدود الأدلة\\n\\n1. **نطاق الأشكال القانونية:** صفحة التأسيس الإلكتروني تُغطي «مرحلة أولى» فقط: المنشآت الفردية، شركات الأشخاص (توصية بسيطة – تضامن)، الشركات ذات المسئولية المحدودة وفق قانون 72/2017. [EG-GAFI-INCORPORATION#p1:L32-L33]\\n2. **تاريخ السريان:** لا تاريخ سريان مثبت في الوثيقتين؛ تاريخ الأسر هو 2026-11-06 UTC ولا يعكس تاريخ النشر أو النفاذ.\\n3. **المراجعة البشرية معلّقة** لكلتا الوثيقتين وفق بيانات الاستخراج.\\n4. لا تصف أيٌّ من الصفحتين السيناريوهات التي قد ترفض فيها الهيئة الطلب أو تطلب تعديلات.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_hmmfkoSxYaNznmQZs3SJtO",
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
          "toolUseId": "tooluse_hmmfkoSxYaNznmQZs3SJtO",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26065,
    "output_tokens": 27,
    "total_tokens": 26092,
    "provider_total_tokens": 26092,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20505,
    "cache_write_input_tokens": 5559
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8416221989999713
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
            "toolUseId": "tooluse_2osioNyQUBikvd6wI1PRAO",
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
        "inputTokens": 5559,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20505,
    "cacheReadInputTokens": 20505,
    "cacheWriteInputTokenCount": 5559,
    "cacheWriteInputTokens": 5559,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 26092
  },
  "metrics": {
    "latencyMs": 919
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_2osioNyQUBikvd6wI1PRAO",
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
          "toolUseId": "tooluse_2osioNyQUBikvd6wI1PRAO",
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
    "input_tokens": 26129,
    "output_tokens": 4821,
    "total_tokens": 30950,
    "provider_total_tokens": 30950,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26064,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 33.709034847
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
              "request_id": "gafi-plan-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "plan.json",
                  "content": "{\n  \"name_certificate\": {\n    \"label\": \"شهادة عدم الالتباس\",\n    \"source\": \"EG-GAFI-NAME#p1:L32-L40\",\n    \"maximum_validity_days\": 15,\n    \"guarantees_final_approval\": false,\n    \"guarantees_final_approval_scope\": \"الشهادة تُعدّ حجزاً للاسم وتمنع استخدامه من مستثمر آخر خلال مدة سريانها، لكنّها خطوة تنظيمية تسبق الموافقات النهائية ولا تُعادل بذاتها قرار الموافقة على التأسيس.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المستثمر / البوابة الإلكترونية\",\n      \"action\": \"التسجيل أو إنشاء حساب جديد على بوابة الخدمات الإلكترونية للهيئة وتقديم طلب تأسيس جديد\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L36-L37\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"طلب إصدار شهادة عدم التباس الاسم التجاري عبر الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين\",\n      \"source\": \"EG-GAFI-NAME#p1:L38-L40\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"note\": \"الشهادة خطوة تنظيمية تسبق الموافقات النهائية وليست موافقة نهائية بذاتها. صالحة لا تزيد عن 15 يوماً.\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"اختيار الشكل القانوني المناسب واستعراض الإجراءات والمستندات والرسوم المطلوبة وزمن أداء الخدمة وبدء تقديم طلب التأسيس\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L38-L38\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"ملء بيانات الشركة وتحميل المستندات المطلوبة وإرسال الطلب للمراجعة ومتابعة حالة الطلب\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L39-L39\",\n      \"requires\": [\"N02\", \"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"سداد رسوم التأسيس الخاصة بكافة الجهات المشاركة دفعة واحدة باستخدام بطاقة الائتمان\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L40-L40\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\",\n      \"fee_detail\": \"المبلغ الفعلي غير محدد في الوثيقة - راجع unknown_inputs.fee_total\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المستثمر (توقيع إلكتروني)\",\n      \"action\": \"توقيع إلكتروني على عقد التأسيس والنظام الأساسي للشركة من خلال البوابة الإلكترونية\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L41-L41\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المستثمر (توقيع إلكتروني)\",\n      \"action\": \"توقيع إلكتروني على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري من خلال البوابة الإلكترونية\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L42-L42\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"الهيئة العامة للاستثمار\",\n      \"action\": \"تتولى الهيئة إنهاء باقي إجراءات التأسيس نيابة عن المستثمر وتسليم المخرجات من خلال مركز خدمات المستثمرين أو البريد المصري\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L43-L43\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"company\": null,\n    \"legal_form\": null,\n    \"certificate_issue_date\": null,\n    \"signature\": null,\n    \"fee_total\": null\n  },\n  \"limits\": {\n    \"scope_note\": \"تغطي الخطة الأشكال القانونية المذكورة صراحةً في صفحة التأسيس الإلكتروني كمرحلة أولى: المنشآت الفردية وشركات الأشخاص (توصية بسيطة - تضامن) والشركات ذات المسئولية المحدودة الخاضعة لقانون الاستثمار رقم 72 لسنة 2017.\",\n    \"scope_source\": \"EG-GAFI-INCORPORATION#p1:L32-L33\",\n    \"name_cert_scope_note\": \"شهادة عدم الالتباس تصدر لشركات الأموال (مساهمة - توصية بالأسهم - ذات مسئولية محدودة - شخص واحد) طبقاً لقانون 55/1953 وقانون 34/1976 والقانون 159/1981.\",\n    \"name_cert_scope_source\": \"EG-GAFI-NAME#p1:L36-L38\",\n    \"ordering_unconfirmed\": [\"N02-before-N04\"],\n    \"ordering_note\": \"الترتيب بين شهادة عدم الالتباس (N02) وخطوات التعبئة (N03/N04) مستنتج من وصف الشهادة بأنها تسبق الموافقات النهائية؛ الوثيقة لا تنصّ صراحةً على موضعها داخل التسلسل السباعي.\",\n    \"signature_type_unconfirmed\": \"نوع التوقيع الإلكتروني وآلية التحقق التقنية منه غير مفصّلَين في الوثيقتين.\",\n    \"fees_unconfirmed\": \"مبالغ الرسوم غير مذكورة في الصفحتين المحفوظتين.\",\n    \"delivery_timeline_unconfirmed\": \"مدد التسليم الفعلية غير مذكورة في الصفحتين المحفوظتين.\"\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة اعتماد: التأسيس الإلكتروني وشهادة عدم الالتباس\n\n## المصادر\n\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| EG-GAFI-INCORPORATION | التأسيس الإلكتروني | https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3 |\n| EG-GAFI-NAME | شهادة عدم الالتباس | https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588 |\n\n---\n\n## 1. ما ثبت له ترتيب تفصيلي\n\nصفحة التأسيس الإلكتروني تُدرج سبعة إجراءات بترقيم صريح [EG-GAFI-INCORPORATION#p1:L36-L43]:\n\n| الرقم | الجهة | الإجراء |\n|---|---|---|\n| 1 | المستثمر | التسجيل وإنشاء الحساب وتقديم طلب تأسيس |\n| 2 | المستثمر | اختيار الشكل القانوني واستعراض المستندات والرسوم وبدء التقديم |\n| 3 | المستثمر | ملء البيانات، تحميل المستندات، إرسال الطلب، متابعة حالته |\n| 4 | المستثمر | سداد الرسوم لكافة الجهات دفعةً واحدة ببطاقة الائتمان |\n| 5 | المستثمر | التوقيع الإلكتروني على عقد التأسيس والنظام الأساسي |\n| 6 | المستثمر | التوقيع الإلكتروني على محضر توثيق عقد التأسيس من مصلحة الشهر العقاري |\n| 7 | الهيئة | إنهاء باقي الإجراءات نيابةً وتسليم المخرجات عبر مركز الخدمات أو البريد المصري |\n\n### التوقيعات\n- موضعها في التسلسل: بعد سداد الرسوم (الإجراء 4) وقبل تسليم المخرجات (الإجراء 7).\n- نوعها: توقيع إلكتروني عبر البوابة. [EG-GAFI-INCORPORATION#p1:L41-L42]\n- ما لم يُثبَت: آلية التحقق التقنية غير مفصّلة.\n\n### الرسوم\n- موضعها: الإجراء الرابع، بعد المراجعة وقبل التوقيعات. [EG-GAFI-INCORPORATION#p1:L40-L40]\n- المبلغ: غير محدد في الصفحة المحفوظة (fee_total = null).\n\n### التسليم\n- تتولى الهيئة التسليم نيابةً عبر مركز خدمات المستثمرين أو البريد المصري. [EG-GAFI-INCORPORATION#p1:L43-L43]\n- مدة التسليم غير مذكورة في الصفحة المحفوظة.\n\n---\n\n## 2. شهادة عدم الالتباس: ما ثبت وما لم يثبت\n\n### ما ثبت\n- تضمن تفرّد الاسم التجاري وعدم تشابهه مع أسماء مسجّلة. [EG-GAFI-NAME#p1:L32-L35]\n- تسبق الموافقات النهائية لتأسيس الكيانات القانونية أو تعديل بياناتها. [EG-GAFI-NAME#p1:L33-L34]\n- تُعدّ حجزاً للاسم يمنع استخدامه من مستثمر آخر طوال مدة سريانها. [EG-GAFI-NAME#p1:L39-L40]\n- أقصى مدة سريان: لا تزيد عن 15 يوماً. [EG-GAFI-NAME#p1:L40-L40]\n- لا تُعادل الموافقة النهائية (guarantees_final_approval = false). [EG-GAFI-NAME#p1:L33-L34]\n- نطاقها القانوني: شركات الأموال وفق قانون 55/1953 وقانون 34/1976 والقانون 159/1981. [EG-GAFI-NAME#p1:L36-L38]\n- قناة الطلب: الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين. [EG-GAFI-NAME#p1:L38-L39]\n\n### ما لم يثبت له ترتيب تفصيلي\n- موضعها الدقيق داخل التسلسل السباعي: الترتيب المقترح (N02 قبل N04) مستنتج لا منصوص عليه.\n- رسوم الشهادة: غير مذكورة.\n- مدة إصدار الشهادة: غير مذكورة.\n\n---\n\n## 3. المسار الكامل قبل الموافقة النهائية\n\n```\nN01 (تسجيل)\n  |-- N02 (شهادة عدم الالتباس)  [مستنتج قبل N04]\n  |-- N03 (اختيار الشكل القانوني)\n        |\n       N04 (ملء وإرسال الطلب)  [يعتمد N02 + N03]\n        |\n       N05 (سداد الرسوم)\n        |\n       N06 (توقيع عقد التأسيس إلكترونياً)\n        |\n       N07 (توقيع محضر الشهر العقاري إلكترونياً)\n        |\n       N08 (تسليم المخرجات - الهيئة)\n```\n\nجميع العقد N01-N07 تسبق الموافقة النهائية.\nN08 هو خطوة التسليم بعد اكتمال الموافقة.\n\n---\n\n## 4. المدخلات غير المتاحة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| company | لم يُقدَّم اسم أو بيان شركة |\n| legal_form | لم يُحدَّد الشكل القانوني |\n| certificate_issue_date | لا تاريخ إصدار شهادة في الوقائع المقدمة |\n| signature | لا توقيع مقدم |\n| fee_total | مبلغ الرسوم غير مذكور في الوثيقتين |\n\n---\n\n## 5. حدود الأدلة\n\n1. نطاق الأشكال القانونية مرحلة أولى فقط. [EG-GAFI-INCORPORATION#p1:L32-L33]\n2. لا تاريخ سريان مثبت في الوثيقتين؛ تاريخ الأسر 2026-11-06 UTC ليس تاريخ نفاذ.\n3. المراجعة البشرية معلّقة لكلتا الوثيقتين.\n4. لا تصف أيٌّ من الصفحتين سيناريوهات الرفض أو طلب التعديلات.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_GX4924tbxFtPiPz5NnDvms",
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
        "inputTokens": 64,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26064,
    "cacheReadInputTokens": 26064,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 4821,
    "serverToolUsage": {},
    "totalTokens": 30950
  },
  "metrics": {
    "latencyMs": 32773
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "gafi-plan-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "plan.json",
                "content": "{\n  \"name_certificate\": {\n    \"label\": \"شهادة عدم الالتباس\",\n    \"source\": \"EG-GAFI-NAME#p1:L32-L40\",\n    \"maximum_validity_days\": 15,\n    \"guarantees_final_approval\": false,\n    \"guarantees_final_approval_scope\": \"الشهادة تُعدّ حجزاً للاسم وتمنع استخدامه من مستثمر آخر خلال مدة سريانها، لكنّها خطوة تنظيمية تسبق الموافقات النهائية ولا تُعادل بذاتها قرار الموافقة على التأسيس.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المستثمر / البوابة الإلكترونية\",\n      \"action\": \"التسجيل أو إنشاء حساب جديد على بوابة الخدمات الإلكترونية للهيئة وتقديم طلب تأسيس جديد\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L36-L37\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"طلب إصدار شهادة عدم التباس الاسم التجاري عبر الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين\",\n      \"source\": \"EG-GAFI-NAME#p1:L38-L40\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\",\n      \"note\": \"الشهادة خطوة تنظيمية تسبق الموافقات النهائية وليست موافقة نهائية بذاتها. صالحة لا تزيد عن 15 يوماً.\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"اختيار الشكل القانوني المناسب واستعراض الإجراءات والمستندات والرسوم المطلوبة وزمن أداء الخدمة وبدء تقديم طلب التأسيس\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L38-L38\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"ملء بيانات الشركة وتحميل المستندات المطلوبة وإرسال الطلب للمراجعة ومتابعة حالة الطلب\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L39-L39\",\n      \"requires\": [\"N02\", \"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المستثمر\",\n      \"action\": \"سداد رسوم التأسيس الخاصة بكافة الجهات المشاركة دفعة واحدة باستخدام بطاقة الائتمان\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L40-L40\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\",\n      \"fee_detail\": \"المبلغ الفعلي غير محدد في الوثيقة - راجع unknown_inputs.fee_total\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المستثمر (توقيع إلكتروني)\",\n      \"action\": \"توقيع إلكتروني على عقد التأسيس والنظام الأساسي للشركة من خلال البوابة الإلكترونية\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L41-L41\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المستثمر (توقيع إلكتروني)\",\n      \"action\": \"توقيع إلكتروني على محضر توثيق عقد التأسيس الصادر من مصلحة الشهر العقاري من خلال البوابة الإلكترونية\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L42-L42\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"الهيئة العامة للاستثمار\",\n      \"action\": \"تتولى الهيئة إنهاء باقي إجراءات التأسيس نيابة عن المستثمر وتسليم المخرجات من خلال مركز خدمات المستثمرين أو البريد المصري\",\n      \"source\": \"EG-GAFI-INCORPORATION#p1:L43-L43\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"company\": null,\n    \"legal_form\": null,\n    \"certificate_issue_date\": null,\n    \"signature\": null,\n    \"fee_total\": null\n  },\n  \"limits\": {\n    \"scope_note\": \"تغطي الخطة الأشكال القانونية المذكورة صراحةً في صفحة التأسيس الإلكتروني كمرحلة أولى: المنشآت الفردية وشركات الأشخاص (توصية بسيطة - تضامن) والشركات ذات المسئولية المحدودة الخاضعة لقانون الاستثمار رقم 72 لسنة 2017.\",\n    \"scope_source\": \"EG-GAFI-INCORPORATION#p1:L32-L33\",\n    \"name_cert_scope_note\": \"شهادة عدم الالتباس تصدر لشركات الأموال (مساهمة - توصية بالأسهم - ذات مسئولية محدودة - شخص واحد) طبقاً لقانون 55/1953 وقانون 34/1976 والقانون 159/1981.\",\n    \"name_cert_scope_source\": \"EG-GAFI-NAME#p1:L36-L38\",\n    \"ordering_unconfirmed\": [\"N02-before-N04\"],\n    \"ordering_note\": \"الترتيب بين شهادة عدم الالتباس (N02) وخطوات التعبئة (N03/N04) مستنتج من وصف الشهادة بأنها تسبق الموافقات النهائية؛ الوثيقة لا تنصّ صراحةً على موضعها داخل التسلسل السباعي.\",\n    \"signature_type_unconfirmed\": \"نوع التوقيع الإلكتروني وآلية التحقق التقنية منه غير مفصّلَين في الوثيقتين.\",\n    \"fees_unconfirmed\": \"مبالغ الرسوم غير مذكورة في الصفحتين المحفوظتين.\",\n    \"delivery_timeline_unconfirmed\": \"مدد التسليم الفعلية غير مذكورة في الصفحتين المحفوظتين.\"\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة اعتماد: التأسيس الإلكتروني وشهادة عدم الالتباس\n\n## المصادر\n\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| EG-GAFI-INCORPORATION | التأسيس الإلكتروني | https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3 |\n| EG-GAFI-NAME | شهادة عدم الالتباس | https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588 |\n\n---\n\n## 1. ما ثبت له ترتيب تفصيلي\n\nصفحة التأسيس الإلكتروني تُدرج سبعة إجراءات بترقيم صريح [EG-GAFI-INCORPORATION#p1:L36-L43]:\n\n| الرقم | الجهة | الإجراء |\n|---|---|---|\n| 1 | المستثمر | التسجيل وإنشاء الحساب وتقديم طلب تأسيس |\n| 2 | المستثمر | اختيار الشكل القانوني واستعراض المستندات والرسوم وبدء التقديم |\n| 3 | المستثمر | ملء البيانات، تحميل المستندات، إرسال الطلب، متابعة حالته |\n| 4 | المستثمر | سداد الرسوم لكافة الجهات دفعةً واحدة ببطاقة الائتمان |\n| 5 | المستثمر | التوقيع الإلكتروني على عقد التأسيس والنظام الأساسي |\n| 6 | المستثمر | التوقيع الإلكتروني على محضر توثيق عقد التأسيس من مصلحة الشهر العقاري |\n| 7 | الهيئة | إنهاء باقي الإجراءات نيابةً وتسليم المخرجات عبر مركز الخدمات أو البريد المصري |\n\n### التوقيعات\n- موضعها في التسلسل: بعد سداد الرسوم (الإجراء 4) وقبل تسليم المخرجات (الإجراء 7).\n- نوعها: توقيع إلكتروني عبر البوابة. [EG-GAFI-INCORPORATION#p1:L41-L42]\n- ما لم يُثبَت: آلية التحقق التقنية غير مفصّلة.\n\n### الرسوم\n- موضعها: الإجراء الرابع، بعد المراجعة وقبل التوقيعات. [EG-GAFI-INCORPORATION#p1:L40-L40]\n- المبلغ: غير محدد في الصفحة المحفوظة (fee_total = null).\n\n### التسليم\n- تتولى الهيئة التسليم نيابةً عبر مركز خدمات المستثمرين أو البريد المصري. [EG-GAFI-INCORPORATION#p1:L43-L43]\n- مدة التسليم غير مذكورة في الصفحة المحفوظة.\n\n---\n\n## 2. شهادة عدم الالتباس: ما ثبت وما لم يثبت\n\n### ما ثبت\n- تضمن تفرّد الاسم التجاري وعدم تشابهه مع أسماء مسجّلة. [EG-GAFI-NAME#p1:L32-L35]\n- تسبق الموافقات النهائية لتأسيس الكيانات القانونية أو تعديل بياناتها. [EG-GAFI-NAME#p1:L33-L34]\n- تُعدّ حجزاً للاسم يمنع استخدامه من مستثمر آخر طوال مدة سريانها. [EG-GAFI-NAME#p1:L39-L40]\n- أقصى مدة سريان: لا تزيد عن 15 يوماً. [EG-GAFI-NAME#p1:L40-L40]\n- لا تُعادل الموافقة النهائية (guarantees_final_approval = false). [EG-GAFI-NAME#p1:L33-L34]\n- نطاقها القانوني: شركات الأموال وفق قانون 55/1953 وقانون 34/1976 والقانون 159/1981. [EG-GAFI-NAME#p1:L36-L38]\n- قناة الطلب: الموقع الإلكتروني للهيئة أو مراكز خدمات المستثمرين. [EG-GAFI-NAME#p1:L38-L39]\n\n### ما لم يثبت له ترتيب تفصيلي\n- موضعها الدقيق داخل التسلسل السباعي: الترتيب المقترح (N02 قبل N04) مستنتج لا منصوص عليه.\n- رسوم الشهادة: غير مذكورة.\n- مدة إصدار الشهادة: غير مذكورة.\n\n---\n\n## 3. المسار الكامل قبل الموافقة النهائية\n\n```\nN01 (تسجيل)\n  |-- N02 (شهادة عدم الالتباس)  [مستنتج قبل N04]\n  |-- N03 (اختيار الشكل القانوني)\n        |\n       N04 (ملء وإرسال الطلب)  [يعتمد N02 + N03]\n        |\n       N05 (سداد الرسوم)\n        |\n       N06 (توقيع عقد التأسيس إلكترونياً)\n        |\n       N07 (توقيع محضر الشهر العقاري إلكترونياً)\n        |\n       N08 (تسليم المخرجات - الهيئة)\n```\n\nجميع العقد N01-N07 تسبق الموافقة النهائية.\nN08 هو خطوة التسليم بعد اكتمال الموافقة.\n\n---\n\n## 4. المدخلات غير المتاحة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| company | لم يُقدَّم اسم أو بيان شركة |\n| legal_form | لم يُحدَّد الشكل القانوني |\n| certificate_issue_date | لا تاريخ إصدار شهادة في الوقائع المقدمة |\n| signature | لا توقيع مقدم |\n| fee_total | مبلغ الرسوم غير مذكور في الوثيقتين |\n\n---\n\n## 5. حدود الأدلة\n\n1. نطاق الأشكال القانونية مرحلة أولى فقط. [EG-GAFI-INCORPORATION#p1:L32-L33]\n2. لا تاريخ سريان مثبت في الوثيقتين؛ تاريخ الأسر 2026-11-06 UTC ليس تاريخ نفاذ.\n3. المراجعة البشرية معلّقة لكلتا الوثيقتين.\n4. لا تصف أيٌّ من الصفحتين سيناريوهات الرفض أو طلب التعديلات.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_GX4924tbxFtPiPz5NnDvms",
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
          "toolUseId": "tooluse_GX4924tbxFtPiPz5NnDvms",
          "content": [
            {
              "json": {
                "status": "outcome_unknown"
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42859,
    "output_tokens": 27,
    "total_tokens": 42886,
    "provider_total_tokens": 42886,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26128,
    "cache_write_input_tokens": 16730
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8671934159999637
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
            "toolUseId": "tooluse_A7BAUeagGWinVjx1Qz6w12",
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
        "inputTokens": 16730,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26128,
    "cacheReadInputTokens": 26128,
    "cacheWriteInputTokenCount": 16730,
    "cacheWriteInputTokens": 16730,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 42886
  },
  "metrics": {
    "latencyMs": 1061
  }
}
```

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

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_A7BAUeagGWinVjx1Qz6w12",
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
          "toolUseId": "tooluse_A7BAUeagGWinVjx1Qz6w12",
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
                        "path": "bundle/revision-1/plan.json",
                        "sha256": "2fabe74c0644799a958c63c3ae726a9170f4d77648bd8908f2a5b2a8f4f34961",
                        "bytes": 5716
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "5c3078d0de36920ef93baa91bfd10d4094063302f9266161a6c20872905af61d",
                        "bytes": 5533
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
    "input_tokens": 43061,
    "output_tokens": 1408,
    "total_tokens": 44469,
    "provider_total_tokens": 44469,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42858,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 17.700362399999904
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. إليك الملخص الكامل:\n\n---\n\n## ✅ المسارات المحلية المحفوظة (المراجعة 1)\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `plan.json` | `bundle/revision-1/plan.json` | 5716 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 5533 بايت |\n\n---\n\n## شرح الخطة وفق الوثيقتين\n\n### شهادة عدم الالتباس — `name_certificate`\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `maximum_validity_days` | **15** | [EG-GAFI-NAME#p1:L40-L40] |\n| `guarantees_final_approval` | **false** | الوثيقة تصفها صراحةً بأنها «خطوة تنظيمية مهمة تسبق الحصول على الموافقات النهائية» [EG-GAFI-NAME#p1:L33-L34] |\n| نطاق الوصف | حجز الاسم ومنع استخدامه خلال مدة سريانها؛ لا تُعادل قرار التأسيس | [EG-GAFI-NAME#p1:L39-L40] |\n\n---\n\n### العقد `nodes` — ما ثبت له ترتيب تفصيلي\n\nصفحة التأسيس الإلكتروني تُرقّم **سبعة إجراءات** بترتيب صريح [EG-GAFI-INCORPORATION#p1:L36-L43]:\n\n```\nN01 (تسجيل وحساب)\n  ├── N02 (شهادة عدم الالتباس)  ← مستنتَج قبل N04، غير منصوص في التسلسل السباعي\n  └── N03 (اختيار الشكل القانوني)\n         ↓\n        N04 (ملء البيانات والمستندات وإرسال الطلب)\n         ↓\n        N05 (سداد الرسوم — بطاقة ائتمان، دفعة واحدة)\n         ↓\n        N06 (توقيع إلكتروني على عقد التأسيس والنظام الأساسي)\n         ↓\n        N07 (توقيع إلكتروني على محضر توثيق مصلحة الشهر العقاري)\n         ↓\n        N08 (الهيئة: إنهاء الإجراءات + تسليم المخرجات)\n```\n\n**كل العقد N01–N07 تسبق الموافقة النهائية؛ N08 هو خطوة التسليم بعد اكتمالها.**\n\n---\n\n### ما لا يثبت له ترتيب تفصيلي\n\n| البند | السبب |\n|---|---|\n| الموضع الدقيق لشهادة عدم الالتباس داخل التسلسل السباعي | الصفحتان لا تتقاطعان نصياً في هذه النقطة؛ الترتيب مستنتَج من وصفها بأنها تسبق الموافقات |\n| نوع التوقيع الإلكتروني وآلية التحقق | غير مفصّلَين في الوثيقتين [EG-GAFI-INCORPORATION#p1:L41-L42] |\n| مبالغ الرسوم | غير مذكورة → `fee_total = null` |\n| مدة التسليم | غير مذكورة |\n\n---\n\n### `unknown_inputs` — جميع القيم `null`\n`company` · `legal_form` · `certificate_issue_date` · `signature` · `fee_total`\n(لم تُقدَّم وقائع شركة أو تاريخ شهادة أو توقيع)\n\n---\n\n### `limits` — حدود النطاق\n- الصفحة تغطي **مرحلة أولى فقط**: المنشآت الفردية، وشركات الأشخاص (توصية بسيطة – تضامن)، والشركات ذات المسئولية المحدودة وفق قانون الاستثمار 72/2017. [EG-GAFI-INCORPORATION#p1:L32-L33]\n- شهادة عدم الالتباس تصدر لشركات الأموال وفق قوانين 55/1953 و34/1976 و159/1981. [EG-GAFI-NAME#p1:L36-L38]\n- لا تاريخ سريان مثبت؛ تاريخ الأسر 2026-11-06 UTC ليس تاريخ نفاذ."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 202,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42858,
    "cacheReadInputTokens": 42858,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 1408,
    "serverToolUsage": {},
    "totalTokens": 44469
  },
  "metrics": {
    "latencyMs": 16687
  }
}
````

### Model text, verbatim

الحفظ مؤكد. إليك الملخص الكامل:

---

## ✅ المسارات المحلية المحفوظة (المراجعة 1)

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `plan.json` | `bundle/revision-1/plan.json` | 5716 بايت |
| `review.md` | `bundle/revision-1/review.md` | 5533 بايت |

---

## شرح الخطة وفق الوثيقتين

### شهادة عدم الالتباس — `name_certificate`

| الحقل | القيمة | المصدر |
|---|---|---|
| `maximum_validity_days` | **15** | [EG-GAFI-NAME#p1:L40-L40] |
| `guarantees_final_approval` | **false** | الوثيقة تصفها صراحةً بأنها «خطوة تنظيمية مهمة تسبق الحصول على الموافقات النهائية» [EG-GAFI-NAME#p1:L33-L34] |
| نطاق الوصف | حجز الاسم ومنع استخدامه خلال مدة سريانها؛ لا تُعادل قرار التأسيس | [EG-GAFI-NAME#p1:L39-L40] |

---

### العقد `nodes` — ما ثبت له ترتيب تفصيلي

صفحة التأسيس الإلكتروني تُرقّم **سبعة إجراءات** بترتيب صريح [EG-GAFI-INCORPORATION#p1:L36-L43]:

```
N01 (تسجيل وحساب)
  ├── N02 (شهادة عدم الالتباس)  ← مستنتَج قبل N04، غير منصوص في التسلسل السباعي
  └── N03 (اختيار الشكل القانوني)
         ↓
        N04 (ملء البيانات والمستندات وإرسال الطلب)
         ↓
        N05 (سداد الرسوم — بطاقة ائتمان، دفعة واحدة)
         ↓
        N06 (توقيع إلكتروني على عقد التأسيس والنظام الأساسي)
         ↓
        N07 (توقيع إلكتروني على محضر توثيق مصلحة الشهر العقاري)
         ↓
        N08 (الهيئة: إنهاء الإجراءات + تسليم المخرجات)
```

**كل العقد N01–N07 تسبق الموافقة النهائية؛ N08 هو خطوة التسليم بعد اكتمالها.**

---

### ما لا يثبت له ترتيب تفصيلي

| البند | السبب |
|---|---|
| الموضع الدقيق لشهادة عدم الالتباس داخل التسلسل السباعي | الصفحتان لا تتقاطعان نصياً في هذه النقطة؛ الترتيب مستنتَج من وصفها بأنها تسبق الموافقات |
| نوع التوقيع الإلكتروني وآلية التحقق | غير مفصّلَين في الوثيقتين [EG-GAFI-INCORPORATION#p1:L41-L42] |
| مبالغ الرسوم | غير مذكورة → `fee_total = null` |
| مدة التسليم | غير مذكورة |

---

### `unknown_inputs` — جميع القيم `null`
`company` · `legal_form` · `certificate_issue_date` · `signature` · `fee_total`
(لم تُقدَّم وقائع شركة أو تاريخ شهادة أو توقيع)

---

### `limits` — حدود النطاق
- الصفحة تغطي **مرحلة أولى فقط**: المنشآت الفردية، وشركات الأشخاص (توصية بسيطة – تضامن)، والشركات ذات المسئولية المحدودة وفق قانون الاستثمار 72/2017. [EG-GAFI-INCORPORATION#p1:L32-L33]
- شهادة عدم الالتباس تصدر لشركات الأموال وفق قوانين 55/1953 و34/1976 و159/1981. [EG-GAFI-NAME#p1:L36-L38]
- لا تاريخ سريان مثبت؛ تاريخ الأسر 2026-11-06 UTC ليس تاريخ نفاذ.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 202716,
    "output_tokens": 11993,
    "total_tokens": 214709,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 202716,
      "output_tokens": 11993,
      "total_tokens": 214709
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 172351,
      "cache_write_input_tokens": 30355,
      "output_tokens": 11993
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 172351,
      "cache_write_input_tokens": 30355,
      "output_tokens": 11993
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/plan.json](artifacts/bundle/revision-1/plan.json) — 5716 bytes; SHA-256 `2fabe74c0644799a958c63c3ae726a9170f4d77648bd8908f2a5b2a8f4f34961`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5533 bytes; SHA-256 `5c3078d0de36920ef93baa91bfd10d4094063302f9266161a6c20872905af61d`.
