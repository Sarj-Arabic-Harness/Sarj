# Exact Bedrock Converse walkthrough — GOV-TA-AE-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-012-ar",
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
    "conditions_sha256": "e31102e408935e7cf052d2533dbf26a1ab590b477864e8e0b63dca20657d907d",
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
        "text": "أعد دليلاً لاختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة بالإمارات. قارن تعديل بيانات الفاتورة والإشعار الدائن، وإثبات التصدير البديل، وتمديد التصدير، مع تعديل الفترة الضريبية والإعفاء من الغرامات وطلب الاسترداد. اشرح الأهلية والتمثيل والمستندات والتمييز بين استلام الطلب والموافقة وشروط استمرار القرار. احفظ guide.md، وresult.json بمفاتيح original_export_window_days,draft_reminder_workdays,draft_close_workdays,additional_info_workdays,export_extension_response_workdays,other_response_workdays (أعداد)، period_change_uses_exception,penalty_waiver_in_scope,refund_in_scope (منطقيات)، export_evidence_change_date (YYYY-MM-DD)، personal_approval (null بلا قرار). فسّر بداية كل مدة ونوع أيامها وأثر طلب معلومات جديدة، ولا تضف تاريخ استحقاق فعلي بلا تاريخ بدء. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13326,
    "output_tokens": 53,
    "total_tokens": 13379,
    "provider_total_tokens": 13379,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5440418170001067
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_agz8G9OCPhGNa6L5uSHNoY",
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
        "inputTokens": 601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 601,
    "cacheWriteInputTokens": 601,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13379
  },
  "metrics": {
    "latencyMs": 1097
  }
}
```

### Model text, verbatim

سأبدأ بفحص الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_agz8G9OCPhGNa6L5uSHNoY",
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
          "toolUseId": "tooluse_agz8G9OCPhGNa6L5uSHNoY",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-VAT-EXCEPTIONS",
                    "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                    "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                    "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 18,
                    "page_line_counts": [
                      4,
                      21,
                      24,
                      16,
                      29,
                      18,
                      27,
                      31,
                      33,
                      20,
                      30,
                      27,
                      23,
                      23,
                      26,
                      30,
                      23,
                      14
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
    "input_tokens": 13656,
    "output_tokens": 70,
    "total_tokens": 13726,
    "provider_total_tokens": 13726,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13323,
    "cache_write_input_tokens": 332
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4290979410006912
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_yMfjqTmcBGtQo5Fp6fb4LR",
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
        "inputTokens": 332,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13323,
    "cacheReadInputTokens": 13323,
    "cacheWriteInputTokenCount": 332,
    "cacheWriteInputTokens": 332,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 13726
  },
  "metrics": {
    "latencyMs": 1103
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_yMfjqTmcBGtQo5Fp6fb4LR",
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
          "toolUseId": "tooluse_yMfjqTmcBGtQo5Fp6fb4LR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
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
                    "text": "االستثناءات اإلدارية لضريبة القيمة المضافة"
                  },
                  {
                    "line": 2,
                    "text": "دليل ضريبة القيمة المضافة | VATGEX1"
                  },
                  {
                    "line": 3,
                    "text": "ديسمبر 2025"
                  },
                  {
                    "line": 4,
                    "text": "1                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14278,
    "output_tokens": 70,
    "total_tokens": 14348,
    "provider_total_tokens": 14348,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13655,
    "cache_write_input_tokens": 622
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5239209080000364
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_BiBtUKgcua3ar4aD7y4AQH",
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
        "inputTokens": 622,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13655,
    "cacheReadInputTokens": 13655,
    "cacheWriteInputTokenCount": 622,
    "cacheWriteInputTokens": 622,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 14348
  },
  "metrics": {
    "latencyMs": 1114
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_BiBtUKgcua3ar4aD7y4AQH",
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
          "toolUseId": "tooluse_BiBtUKgcua3ar4aD7y4AQH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 2,
                "total_lines": 21,
                "start_line": 1,
                "end_line": 21,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة المحتويات"
                  },
                  {
                    "line": 2,
                    "text": ".1قائمة المصطلحات 3 ........................................................................................................................."
                  },
                  {
                    "line": 3,
                    "text": ".2مقدّمة 5 ......................................................................................................................................."
                  },
                  {
                    "line": 4,
                    "text": "2.1نطاق هذا الدليل 5 ......................................................................................................................"
                  },
                  {
                    "line": 5,
                    "text": "2.2اإلطار التشريعي 5 ....................................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "2.3حالة الدليل 6 .........................................................................................................................."
                  },
                  {
                    "line": 7,
                    "text": ".3معايير التأهل 7 .............................................................................................................................."
                  },
                  {
                    "line": 8,
                    "text": "3.1مقدمة 7 ................................................................................................................................."
                  },
                  {
                    "line": 9,
                    "text": "3.2األشخاص المؤهلون لتقديم طلب االستثناء اإلداري 7 ............................................................................."
                  },
                  {
                    "line": 10,
                    "text": "3.3الحاالت المؤهلة 8 ......................................................................................................................"
                  },
                  {
                    "line": 11,
                    "text": ".4عملية طلب االستثناء اإلداري 11 .........................................................................................................."
                  },
                  {
                    "line": 12,
                    "text": "4.1تقديم طلب االستثناء اإلداري 11 ...................................................................................................."
                  },
                  {
                    "line": 13,
                    "text": "4.2المستندات الداعمة المطلوبة11 ......................................................................................................"
                  },
                  {
                    "line": 14,
                    "text": "4.3مراجعة طلب االستثناء اإلداري 12 ................................................................................................."
                  },
                  {
                    "line": 15,
                    "text": "4.4قرار الهيئة 13 ........................................................................................................................."
                  },
                  {
                    "line": 16,
                    "text": "4.5فترة سريان االستثناء اإلداري 13 ..................................................................................................."
                  },
                  {
                    "line": 17,
                    "text": ".5أخطاء شائعة 15 ............................................................................................................................."
                  },
                  {
                    "line": 18,
                    "text": ".6التحديثات والتعديالت 16 ...................................................................................................................."
                  },
                  {
                    "line": 19,
                    "text": "الملحق 17 ......................................................................................................................................."
                  },
                  {
                    "line": 20,
                    "text": "قائمة التحقق من الطلب18 ................................................................................................................."
                  },
                  {
                    "line": 21,
                    "text": "2                                                                     دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15383,
    "output_tokens": 70,
    "total_tokens": 15453,
    "provider_total_tokens": 15453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14277,
    "cache_write_input_tokens": 1105
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3249862880002183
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_PumcGK6zjJnv0RKc8OMEsx",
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
        "inputTokens": 1105,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14277,
    "cacheReadInputTokens": 14277,
    "cacheWriteInputTokenCount": 1105,
    "cacheWriteInputTokens": 1105,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 15453
  },
  "metrics": {
    "latencyMs": 956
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_PumcGK6zjJnv0RKc8OMEsx",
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
          "toolUseId": "tooluse_PumcGK6zjJnv0RKc8OMEsx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 3,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".1قائمة المصطلحات"
                  },
                  {
                    "line": 2,
                    "text": "اإلشعار الدائن الضريبي :مستند خطي أو إلكتروني يسجل فيه أي تعديل لتخفيض أو إلغاء توريد خاضع للضريبة وتفاصيله"
                  },
                  {
                    "line": 3,
                    "text": "ويشمل ذلك اإلشعار الدائن اإللكتروني ،بحسب الحال."
                  },
                  {
                    "line": 4,
                    "text": "اإلشعار الدائن اإللكتروني :إشعار دائن يتم إصداره وإرساله واستالمه بصيغة إلكترونية منظمة تم ّكن من المعالجة اآللية"
                  },
                  {
                    "line": 5,
                    "text": "واإللكترونية ،وفقا لنظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 6,
                    "text": "التصدير :مغادرة السلع أراضي الدولة ،أو تقديم الخدمات لشخص مقر تأسيسه أو منشأته الثابتة خارج الدولة."
                  },
                  {
                    "line": 7,
                    "text": "التوريد الخاضع للضريبة :توريد سلع أو خدمات لقاء مقابل أثناء ممارسة األعمال من قبل أي شخص داخل الدولة ،وال"
                  },
                  {
                    "line": 8,
                    "text": "يشمل التوريد المعفى من الضريبة."
                  },
                  {
                    "line": 9,
                    "text": "الخاضع للضريبة :كل شخص مسجل أو ملزم بالتسجيل لغايات الضريبة بموجب قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 10,
                    "text": "الخدمات المعنية :الخدمات التي تم استيرادها والتي يعتبر مكان توريدها في الدولة ،وال تكون معفاة من الضريبة فيما لو"
                  },
                  {
                    "line": 11,
                    "text": "تم توريدها في الدولة."
                  },
                  {
                    "line": 12,
                    "text": "الدليل التجاري :مستند صادر عن شركات ووكالء النقل البحري أو الجوي أو البري يثبت نقل ومغادرة السلع من الدولة"
                  },
                  {
                    "line": 13,
                    "text": "إلى خارج الدولة ،ويشمل إحدى الوثائق اآلتية:"
                  },
                  {
                    "line": 14,
                    "text": "بوليصة الشحن الجوي أو بيان الحمولة (المانيفست) الجوي.         •"
                  },
                  {
                    "line": 15,
                    "text": "بوليصة الشحن البحري أو بيان الحمولة (المانيفست) البحري.         •"
                  },
                  {
                    "line": 16,
                    "text": "رصيد /سند الشحن البري أو بيان الحمولة (المانيفست) البري.        •"
                  },
                  {
                    "line": 17,
                    "text": "الدليل الرسمي :شهادة التصدير الصادرة عن الدوائر الجمركية في الدولة أو شهادة إبراء صادرة عن تلك الدوائر أو الجهات"
                  },
                  {
                    "line": 18,
                    "text": "المختصة في الدولة بما يتعلق بالسلع المغادرة للدولة بعد التحقق من مغادرة السلع للدولة ،أو مستند أو شهادة إبراء مصدقة"
                  },
                  {
                    "line": 19,
                    "text": "من السلطات المختصة في بلد المقصد بما يفيد دخول السلع إليها."
                  },
                  {
                    "line": 20,
                    "text": "الشخص :الشخص الطبيعي أو االعتباري."
                  },
                  {
                    "line": 21,
                    "text": "الضريبة :ضريبة القيمة المضافة."
                  },
                  {
                    "line": 22,
                    "text": "الفاتورة اإللكترونية :فاتورة يتم إصدارها وإرسالها واستالمها بصيغة إلكترونية منظمة تم ّكن من المعالجة اآللية"
                  },
                  {
                    "line": 23,
                    "text": "واإللكترونية ،وفقا لنظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 24,
                    "text": "3                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 17149,
    "output_tokens": 70,
    "total_tokens": 17219,
    "provider_total_tokens": 17219,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15382,
    "cache_write_input_tokens": 1766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3142583409999133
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_7nCGqdzoJT8E2EnLL7tOvU",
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
        "inputTokens": 1766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15382,
    "cacheReadInputTokens": 15382,
    "cacheWriteInputTokenCount": 1766,
    "cacheWriteInputTokens": 1766,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 17219
  },
  "metrics": {
    "latencyMs": 946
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_7nCGqdzoJT8E2EnLL7tOvU",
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
          "toolUseId": "tooluse_7nCGqdzoJT8E2EnLL7tOvU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 4,
                "total_lines": 16,
                "start_line": 1,
                "end_line": 16,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الفاتورة الضريبية :مستند خطي أو إلكتروني يسجل فيه أي توريد خاضع للضريبة وتفاصيله ويشمل ذلك الفاتورة"
                  },
                  {
                    "line": 2,
                    "text": "اإللكترونية ،بحسب الحال."
                  },
                  {
                    "line": 3,
                    "text": "المجموعة الضريبية :شخصان أو أكثر مسجالن لغايات الضريبة في الهيئة كشخص واحد خاضع للضريبة وفقا ألحكام"
                  },
                  {
                    "line": 4,
                    "text": "قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 5,
                    "text": "المس ّجل :الخاضع للضريبة الذي تم إصدار رقم تسجيل ضريبي له."
                  },
                  {
                    "line": 6,
                    "text": "الممثل القانوني :الولي أو الوصي أو القيم بالنسبة لفاقدي األهلية وناقصيها أو أمين التفليسة المعين من قبل المحكمة بالنسبة"
                  },
                  {
                    "line": 7,
                    "text": "للشركة التي تكون في حالة إفالس ،أو أي شخص تم تعيينه قانونا لتمثيل شخص آخر."
                  },
                  {
                    "line": 8,
                    "text": "الوكيل الضريبي :أي شخص مسجل لدى الهيئة يوكل عن شخص آخر لغايات تمثيله لدى الهيئة ومساعدته في القيام"
                  },
                  {
                    "line": 9,
                    "text": "بالتزاماته وممارسة حقوقه الضريبية المرتبطة."
                  },
                  {
                    "line": 10,
                    "text": "شهادة الشحن :شهادة صادرة عن شركات ووكالء النقل البحري أو الجوي أو البري تعادل الدليل التجاري في حال عدم"
                  },
                  {
                    "line": 11,
                    "text": "توفره."
                  },
                  {
                    "line": 12,
                    "text": "ُمقدّم الطلب :شخص يتقدّم بطلب للحصول على استثناء إداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "نظام الفوترة اإللكترونية :نظام إلكتروني مخصص إلصدار وإرسال وتبادل ومشاركة بيانات الفاتورة واإلشعار الدائن وفقا"
                  },
                  {
                    "line": 14,
                    "text": "للتشريعات المنظمة لإلجراءات الضريبية."
                  },
                  {
                    "line": 15,
                    "text": "يوم عمل :أي يوم من أيام األسبوع ،باستثناء أيام عطلة نهاية األسبوع والعطالت الرسمية للحكومة االتحادية."
                  },
                  {
                    "line": 16,
                    "text": "4                                                   دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18521,
    "output_tokens": 70,
    "total_tokens": 18591,
    "provider_total_tokens": 18591,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17148,
    "cache_write_input_tokens": 1372
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.405132692000734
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_EoDFILRJtFbTQHZFyetWjW",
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
        "inputTokens": 1372,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17148,
    "cacheReadInputTokens": 17148,
    "cacheWriteInputTokenCount": 1372,
    "cacheWriteInputTokens": 1372,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 18591
  },
  "metrics": {
    "latencyMs": 1001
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_EoDFILRJtFbTQHZFyetWjW",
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
          "toolUseId": "tooluse_EoDFILRJtFbTQHZFyetWjW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 5,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2مقدّمة"
                  },
                  {
                    "line": 2,
                    "text": "االستثناء اإلداري لضريبة القيمة المضافة هو آلية تمنح المسجّلين استثناءات بموجب قانون ضريبة القيمة المضافة والالئحة"
                  },
                  {
                    "line": 3,
                    "text": "التنفيذية."
                  },
                  {
                    "line": 4,
                    "text": "ويتمثل الغرض من هذا الدليل في تقديم مزيد من المعلومات حول المعايير ذات الصلة ليكون الشخص مؤهال لتقديم طلب"
                  },
                  {
                    "line": 5,
                    "text": "للحصول على استثناء إداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 6,
                    "text": ".2.1نطاق هذا الدليل"
                  },
                  {
                    "line": 7,
                    "text": "يقتصر نطاق هذا الدليل على االستثناءات اإلدارية اآلتية لضريبة القيمة المضافة الواردة في الالئحة التنفيذية:"
                  },
                  {
                    "line": 8,
                    "text": "إصدار الفاتورة الضريبية والتفاصيل الواردة بها1.                •"
                  },
                  {
                    "line": 9,
                    "text": "إصدار اإلشعار الدائن الضريبي والتفاصيل الواردة به2.                 •"
                  },
                  {
                    "line": 10,
                    "text": "األدلة البديلة إلثبات تصدير السلع3.              •"
                  },
                  {
                    "line": 11,
                    "text": "وتمديد المهلة المحددة لتصدير السلع4.               •"
                  },
                  {
                    "line": 12,
                    "text": "يرجى العلم أنه نظرا ألن المسجلين يمكنهم تعديل دورة وطول الفترة الضريبة الخاصة بهم عبر بوابة إمارات تاكس ،فإن"
                  },
                  {
                    "line": 13,
                    "text": "االستثناءات اإلدارية لم تعد متاحة لمثل هذه الحاالت."
                  },
                  {
                    "line": 14,
                    "text": "ال يشمل نطاق االستثناءات اإلدارية المتطلبات األخرى المتعلقة بفرض ضريبة القيمة المضافة 5،أو استرداد ضريبة القيمة"
                  },
                  {
                    "line": 15,
                    "text": "المضافة 6،أو االستثناء من التسجيل لضريبة القيمة المضافة 7،أو اإلعفاء من الغرامات اإلدارية 8،أو أي مسائل فنية أخرى"
                  },
                  {
                    "line": 16,
                    "text": "تتعلق بضريبة القيمة المضافة."
                  },
                  {
                    "line": 17,
                    "text": ".2.2اإلطار التشريعي"
                  },
                  {
                    "line": 18,
                    "text": "في هذا الدليل ،يشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 19,
                    "text": "المرسوم بقانون اتحادي رقم ( )8لسنة  2017في شأن ضريبة القيمة المضافة وتعديالته ،يشار إليه بعبارة (\"قانون                       •"
                  },
                  {
                    "line": 20,
                    "text": "ضريبة القيمة المضافة\")."
                  },
                  {
                    "line": 21,
                    "text": "1البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 22,
                    "text": "2البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "3البند ( )6من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 24,
                    "text": "4البند ( )7من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 25,
                    "text": "5المادة ( )2من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 26,
                    "text": "6المادة ( )74من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 27,
                    "text": "7المادة ( )15من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "8المادة ( )50من قانون اإلجراءات الضريبية."
                  },
                  {
                    "line": 29,
                    "text": "5                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20273,
    "output_tokens": 70,
    "total_tokens": 20343,
    "provider_total_tokens": 20343,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18520,
    "cache_write_input_tokens": 1752
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4982073070004844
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_BjdP8llbPJeVm4VxIOo3sN",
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
        "inputTokens": 1752,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18520,
    "cacheReadInputTokens": 18520,
    "cacheWriteInputTokenCount": 1752,
    "cacheWriteInputTokens": 1752,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 20343
  },
  "metrics": {
    "latencyMs": 1067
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_BjdP8llbPJeVm4VxIOo3sN",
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
          "toolUseId": "tooluse_BjdP8llbPJeVm4VxIOo3sN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 6,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المرسوم بقانون اتحادي رقم ( )28لسنة  2022في شأن اإلجراءات الضريبية وتعديالته ،يشار إليه بعبارة (\"قانون             •"
                  },
                  {
                    "line": 2,
                    "text": "اإلجراءات الضريبية\")."
                  },
                  {
                    "line": 3,
                    "text": "قرار مجلس الوزراء رقم ( )52لسنة  2017في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )8لسنة 2017              •"
                  },
                  {
                    "line": 4,
                    "text": "في شأن ضريبة القيمة المضافة وتعديالته ،يشار إليه بعبارة (\"الالئحة التنفيذية\")."
                  },
                  {
                    "line": 5,
                    "text": "قرار مجلس الوزراء رقم ( )74لسنة  2023في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )28لسنة 2022             •"
                  },
                  {
                    "line": 6,
                    "text": "في شأن اإلجراءات الضريبية ،يشار إليه بعبارة (\"الالئحة التنفيذية لإلجراءات الضريبية\")."
                  },
                  {
                    "line": 7,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )2لسنة  2025في شأن سياسة إصدار الهيئة للتوضيحات والتوجيهات ،يشار               •"
                  },
                  {
                    "line": 8,
                    "text": "إليه بعبارة (\"قرار الهيئة رقم (.)\")2"
                  },
                  {
                    "line": 9,
                    "text": ".2.3حالة الدليل"
                  },
                  {
                    "line": 10,
                    "text": "صا ملزما قانونا ،إنما يهدف للمساعدة في فهم وتطبيق تشريعات ضريبة القيمة المضافة فيما"
                  },
                  {
                    "line": 11,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 12,
                    "text": "يتعلق باالستثناءات اإلدارية."
                  },
                  {
                    "line": 13,
                    "text": "وال ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية .وال يقصد من هذا الدليل أن يكون"
                  },
                  {
                    "line": 14,
                    "text": "شامال ،أو أن يقدم إجابة محدّدة لكل حالة .وقد ت ّم إعداد هذا الدليل بناء على التشريعات بحالتها التي كانت عليها وقت نشر"
                  },
                  {
                    "line": 15,
                    "text": "صة بكل شخص على حدة."
                  },
                  {
                    "line": 16,
                    "text": "الدليل .ويجب النظر في الظروف المحدّدة الخا ّ"
                  },
                  {
                    "line": 17,
                    "text": "يخضع هذا الدليل للتغيير من دون إشعار مسبق."
                  },
                  {
                    "line": 18,
                    "text": "6                                                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 21700,
    "output_tokens": 70,
    "total_tokens": 21770,
    "provider_total_tokens": 21770,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20272,
    "cache_write_input_tokens": 1427
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4518038789992715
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_t7t9M6uWqBto4uC7YTnbb7",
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
        "inputTokens": 1427,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20272,
    "cacheReadInputTokens": 20272,
    "cacheWriteInputTokenCount": 1427,
    "cacheWriteInputTokens": 1427,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 21770
  },
  "metrics": {
    "latencyMs": 1050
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_t7t9M6uWqBto4uC7YTnbb7",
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
          "toolUseId": "tooluse_t7t9M6uWqBto4uC7YTnbb7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 7,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".3معايير التأهل"
                  },
                  {
                    "line": 2,
                    "text": ".3.1مقدمة"
                  },
                  {
                    "line": 3,
                    "text": "تمنح االستثناءات اإلدارية لضريبة القيمة المضافة فقط فيما يتعلق بالحاالت المح ّددة المنصوص عليها في تشريعات ضريبة"
                  },
                  {
                    "line": 4,
                    "text": "القيمة المضافة .وتتعلق هذه الحاالت بكل من:"
                  },
                  {
                    "line": 5,
                    "text": "الفواتير الضريبية9،           •"
                  },
                  {
                    "line": 6,
                    "text": "واإلشعارات الدائنة الضريبية10،                •"
                  },
                  {
                    "line": 7,
                    "text": "واألدلة البديلة إلثبات تصدير السلع11،              •"
                  },
                  {
                    "line": 8,
                    "text": "وفترة تصدير السلع12.              •"
                  },
                  {
                    "line": 9,
                    "text": "مالحظة :ال تشمل هذه العملية االستثناءات من التسجيل لضريبة القيمة المضافة ،والتي تندرج ضمن اإلجراءات العادية"
                  },
                  {
                    "line": 10,
                    "text": "للتسجيل لضريبة القيمة المضافة .لمزيد من المعلومات حول هذه العملية ،يرجى الرجوع إلى دليل إمارات تاكس ذي"
                  },
                  {
                    "line": 11,
                    "text": "الصلة."
                  },
                  {
                    "line": 12,
                    "text": "ستقوم الهيئة برفض الطلبات المقدمة للحصول على أي استثناء إداري يكون خارج نطاق االختصاصات الممنوحة إلى"
                  },
                  {
                    "line": 13,
                    "text": "الهيئة المحددة بموجب التشريعات الضريبية13."
                  },
                  {
                    "line": 14,
                    "text": ".3.2األشخاص المؤهلون لتقديم طلب االستثناء اإلداري"
                  },
                  {
                    "line": 15,
                    "text": "فقط المسجلون هم المؤهلون لتقديم طلب االستثناء اإلداري ،أي الخاضعون للضريبة الذين تم إصدار أرقام تسجيل ضريبي"
                  },
                  {
                    "line": 16,
                    "text": "لهم ألغراض ضريبة القيمة المضافة."
                  },
                  {
                    "line": 17,
                    "text": "ويمكن تقديم الطلب من قبل أي من األشخاص اآلتيين:"
                  },
                  {
                    "line": 18,
                    "text": "المخول بالتوقيع عن المسجل ،أو المسجل نفسه في حالة الشخص الطبيعي،"
                  },
                  {
                    "line": 19,
                    "text": "ّ                         •"
                  },
                  {
                    "line": 20,
                    "text": "الوكيل الضريبي المعيّن من قبل المسجل ،أو                 •"
                  },
                  {
                    "line": 21,
                    "text": "الممثل القانوني المعيّن من قبل المحكمة.              •"
                  },
                  {
                    "line": 22,
                    "text": "9البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "10البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 24,
                    "text": "11البند ( )6من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 25,
                    "text": "12البند ( )7من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 26,
                    "text": "13قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 27,
                    "text": "7                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23250,
    "output_tokens": 70,
    "total_tokens": 23320,
    "provider_total_tokens": 23320,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21699,
    "cache_write_input_tokens": 1550
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5004726799998025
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_93UuvrDBiifBKXB43fCtkJ",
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
        "inputTokens": 1550,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21699,
    "cacheReadInputTokens": 21699,
    "cacheWriteInputTokenCount": 1550,
    "cacheWriteInputTokens": 1550,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 23320
  },
  "metrics": {
    "latencyMs": 1044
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_93UuvrDBiifBKXB43fCtkJ",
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
          "toolUseId": "tooluse_93UuvrDBiifBKXB43fCtkJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 8,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "يرجى العلم بأنه يجوز فقط للوكيل الضريبي المقيد كوكيل ضريبي للضرائب غير المباشرة تقديم طلبات تتعلق باالستثناءات"
                  },
                  {
                    "line": 2,
                    "text": "اإلدارية نيابة عن أشخاص آخرين .وبالتالي ،ال يسمح لوكيل ضريبي مقيد للضريبة المباشرة (ضريبة الشركات) بتمثيل"
                  },
                  {
                    "line": 3,
                    "text": "عمالء ألغراض الضرائب غير المباشرة ،إال إذا كان الوكيل الضريبي مقيدا لكل من الضرائب المباشرة وغير المباشرة،"
                  },
                  {
                    "line": 4,
                    "text": "ويستوفي جميع المتطلبات والشروط الالزمة لقيده على هذا النحو ،بما في ذلك إكمال ساعات التطوير المهني المستمر"
                  },
                  {
                    "line": 5,
                    "text": "المن ّ"
                  },
                  {
                    "line": 6,
                    "text": "ظم المطلوبة المتعلقة بأنواع الضرائب ذات الصلة14."
                  },
                  {
                    "line": 7,
                    "text": "المخول بالتوقيع عن العضو الممثِّل للمجموعة الضريبية أو الوكيل"
                  },
                  {
                    "line": 8,
                    "text": "ّ     في حالة المجموعة الضريبية ،يجب تقديم الطلب من قِبل"
                  },
                  {
                    "line": 9,
                    "text": "الضريبي المعيَّن للمجموعة الضريبية .لن تق َبل الطلبات المقدَّمة من أي شخص آخر (على سبيل المثال ،مستشار ضريبي"
                  },
                  {
                    "line": 10,
                    "text": "ليس وكيال ضريبيا ،أو شخص طبيعي يقدم طلب نيابة عن شخص اعتباري)."
                  },
                  {
                    "line": 11,
                    "text": ".3.3الحاالت المؤهلة"
                  },
                  {
                    "line": 12,
                    "text": "يجوز للمسجلين تقديم طلبات االستثناءات اإلدارية لضريبة القيمة المضافة فيما يتعلق بالفئات المحددة الواردة في الالئحة"
                  },
                  {
                    "line": 13,
                    "text": "التنفيذية .يعرض الجدول أدناه الحاالت والسيناريوهات والمرجع من القانون والشروط التي يجب على مقدّم الطلب استيفاؤها"
                  },
                  {
                    "line": 14,
                    "text": "حتى يتسنى للهيئة النظر في الطلب:"
                  },
                  {
                    "line": 15,
                    "text": "الشروط                                الحالة /السيناريو                                      الفئة"
                  },
                  {
                    "line": 16,
                    "text": "إذا توفرت سجالت كافية إلثبات             يطلب المسجل عدم إدراج أي من •                   أ)                         الفواتير الضريبية"
                  },
                  {
                    "line": 17,
                    "text": "من    فئة     (أو     التوريد   بيانات        التفاصيل المحددة في البندين ()1"
                  },
                  {
                    "line": 18,
                    "text": "التوريدات) ،و         و( )2من المادة ( )59من الالئحة                  البند ( )7من المادة ( )59من الالئحة"
                  },
                  {
                    "line": 19,
                    "text": "قدّم المسجّل تبريرا معقوال يوضح          الفواتير •       إصدار      عند     التنفيذية                                          التنفيذية"
                  },
                  {
                    "line": 20,
                    "text": "لماذا من غير العملي إصدار فاتورة                                      الضريبية؛ أو"
                  },
                  {
                    "line": 21,
                    "text": "ضريبية في الحاالت المحددة ،أو                 ب) يطلب المسجل عدم إلزامه بإصدار"
                  },
                  {
                    "line": 22,
                    "text": "إدراج أي من التفاصيل المطلوبة في              و /أو تسليم فواتير ضريبية في"
                  },
                  {
                    "line": 23,
                    "text": "الفاتورة الضريبية.        حاالت محددة .وينطبق األمر كذلك"
                  },
                  {
                    "line": 24,
                    "text": "على الفواتير الضريبية التي يقوم"
                  },
                  {
                    "line": 25,
                    "text": "المسجّل بإصدارها لنفسه عند تلقي"
                  },
                  {
                    "line": 26,
                    "text": "الخدمات المعنية."
                  },
                  {
                    "line": 27,
                    "text": "إذا توفرت سجالت حالية أو في              يطلب المسجل عدم إدراج جميع •                    أ)              اإلشعارات الدائنة الضريبية"
                  },
                  {
                    "line": 28,
                    "text": "المستقبل كافية إلثبات بيانات التوريد          التفاصيل المحددة في البند ( )1من"
                  },
                  {
                    "line": 29,
                    "text": "(أو فئة من التوريدات) ،و          المادة ( )60من الالئحة التنفيذية عند"
                  },
                  {
                    "line": 30,
                    "text": "14قرار الهيئة االتحادية للضرائب رقم ( )15لسنة  2023في شأن متطلبات التطوير المهني المستمر على الوكالء الضريبيين من األشخاص الطبيعيين."
                  },
                  {
                    "line": 31,
                    "text": "8                                                           دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25349,
    "output_tokens": 70,
    "total_tokens": 25419,
    "provider_total_tokens": 25419,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23249,
    "cache_write_input_tokens": 2099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5608082490007291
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_l5RSGdbSyQn5hvqarpHOg2",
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
        "inputTokens": 2099,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23249,
    "cacheReadInputTokens": 23249,
    "cacheWriteInputTokenCount": 2099,
    "cacheWriteInputTokens": 2099,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 25419
  },
  "metrics": {
    "latencyMs": 1093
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_l5RSGdbSyQn5hvqarpHOg2",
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
          "toolUseId": "tooluse_l5RSGdbSyQn5hvqarpHOg2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 9,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قدّم المسجّل تبريرا معقوال يوضح         إصدار اإلشعارات الدائنة الضريبية؛ •            البند ( )2من المادة ( )60من الالئحة"
                  },
                  {
                    "line": 2,
                    "text": "لماذا من غير العملي إصدار إشعار                                             أو                                            التنفيذية"
                  },
                  {
                    "line": 3,
                    "text": "ضريبي دائن في الحاالت المحددة،              ب) يطلب المسجل عدم إلزامه بإصدار"
                  },
                  {
                    "line": 4,
                    "text": "أو إدراج أي من التفاصيل المطلوبة            و /أو تسليم إشعارات دائنة ضريبية"
                  },
                  {
                    "line": 5,
                    "text": "في اإلشعار الضريبي الدائن.                            في حاالت محددة."
                  },
                  {
                    "line": 6,
                    "text": "يطلب المس ّجل من الهيئة السماح له                          أدلة إثبات تصدير السلع"
                  },
                  {
                    "line": 7,
                    "text": "يتعين على المسجل تقديم ما يأتي:"
                  },
                  {
                    "line": 8,
                    "text": "باستخدام أدلة بديلة إلثبات تصدير السلع."
                  },
                  {
                    "line": 9,
                    "text": "أسباب عدم إمكانية الحصول على            •"
                  },
                  {
                    "line": 10,
                    "text": "المستندات الداعمة المطلوبة ،و                                                     البند ( )6من المادة ( )30من الالئحة"
                  },
                  {
                    "line": 11,
                    "text": "يجوز للهيئة تحديد أدلة بديلة بحسب طبيعة"
                  },
                  {
                    "line": 12,
                    "text": "المقترح      المستندات   من     عينة    •                                                                                 التنفيذية"
                  },
                  {
                    "line": 13,
                    "text": "التصدير أو طبيعة السلع التي يتم"
                  },
                  {
                    "line": 14,
                    "text": "استخدامها كأدلة بديلة."
                  },
                  {
                    "line": 15,
                    "text": "تصديرها."
                  },
                  {
                    "line": 16,
                    "text": "يتعين على المسجل تقديم ما يأتي:                                                       المهلة المحددة لتصدير السلع"
                  },
                  {
                    "line": 17,
                    "text": "أدلة تثبت وجود ظروف خارجة عن            •"
                  },
                  {
                    "line": 18,
                    "text": "إرادة المورد ومستلم السلع حالت                                                         البند ( )7من المادة ( )30من الالئحة"
                  },
                  {
                    "line": 19,
                    "text": "دون تصدير السلع أو ممكن أن تمنع             يطلب المس ّجل تمديد فترة الـ ( )90يوما                                        التنفيذية"
                  },
                  {
                    "line": 20,
                    "text": "تصديرها خالل ( )90يوما من                   التي يتعين خاللها تصدير السلع إلى خارج"
                  },
                  {
                    "line": 21,
                    "text": "تاريخ التوريد ،أو                                        الدولة."
                  },
                  {
                    "line": 22,
                    "text": "دليل يثبت عدم إمكانية تصدير السلع       •"
                  },
                  {
                    "line": 23,
                    "text": "أو صنف منها بسبب طبيعة التوريد"
                  },
                  {
                    "line": 24,
                    "text": "خالل ( )90يوما من تاريخ التوريد."
                  },
                  {
                    "line": 25,
                    "text": "السلع المعنية والخدمات المعنية"
                  },
                  {
                    "line": 26,
                    "text": "ال يتعين على الخاضعين للضريبة إصدار فواتير ضريبية ألنفسهم فيما يتعلق باستالم الخدمات المعنية 15،وذلك في حال"
                  },
                  {
                    "line": 27,
                    "text": "استيفاء الشروط المنصوص عليها في التوضيح العام (\" )\"VATP044بشأن ضريبة القيمة المضافة الخاص بالخدمات"
                  },
                  {
                    "line": 28,
                    "text": "المعنية  -احتساب ضريبة المخرجات وإصدار الفواتير الضريبية واسترداد ضريبة المدخالت."
                  },
                  {
                    "line": 29,
                    "text": "األدلة الثبوتية الالزمة إلثبات تصدير السلع"
                  },
                  {
                    "line": 30,
                    "text": "يرجى العلم بأنه قد تم تعديل شروط األدلة الثبوتية الالزمة إلثبات تصدير السلع اعتبارا من  15نوفمبر  .2024قبل هذا"
                  },
                  {
                    "line": 31,
                    "text": "التاريخ ،كان يتعين على المسجلين الحصول على ك ّل من دليل رسمي (مثل شهادة الخروج) ودليل تجاري واالحتفاظ بهما"
                  },
                  {
                    "line": 32,
                    "text": "15البند ( )1من المادة ( )48من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 33,
                    "text": "9                                                       دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27287,
    "output_tokens": 70,
    "total_tokens": 27357,
    "provider_total_tokens": 27357,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25348,
    "cache_write_input_tokens": 1938
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5317954649999592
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_aKFhgaHWfB3q5avs9gH1V5",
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
        "inputTokens": 1938,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25348,
    "cacheReadInputTokens": 25348,
    "cacheWriteInputTokenCount": 1938,
    "cacheWriteInputTokens": 1938,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 27357
  },
  "metrics": {
    "latencyMs": 1051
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_aKFhgaHWfB3q5avs9gH1V5",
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
          "toolUseId": "tooluse_aKFhgaHWfB3q5avs9gH1V5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 10,
                "total_lines": 20,
                "start_line": 1,
                "end_line": 20,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لدعم الخضوع لنسبة الصفر بموجب المادة ( )30من الالئحة التنفيذية .تجدر اإلشارة إلى أن التعديل ال يسري بأثر رجعي،"
                  },
                  {
                    "line": 2,
                    "text": "أي أنه بالنسبة لعمليات التصدير التي تمت قبل  15نوفمبر  ،2024يتعين على المسجلين االحتفاظ بك ّل من الدليل الرسمي"
                  },
                  {
                    "line": 3,
                    "text": "والدليل التجاري إلثبات تصدير السلع."
                  },
                  {
                    "line": 4,
                    "text": "ي مجموعة من المستندات اآلتية واالحتفاظ بها إلثبات"
                  },
                  {
                    "line": 5,
                    "text": "اعتبارا من  15نوفمبر  ،2024يتعين على المسجل الحصول على أ ّ"
                  },
                  {
                    "line": 6,
                    "text": "تصدير السلع ذات الصلة:"
                  },
                  {
                    "line": 7,
                    "text": "بيان جمركي ،ودليل تجاري 16يثبت تصدير السلع،                        •"
                  },
                  {
                    "line": 8,
                    "text": "شهادة شحن 17ودليل رسمي 18يثبتان تصدير السلع ،أو                         •"
                  },
                  {
                    "line": 9,
                    "text": "بيان جمركي يثبت الوضع المعلق للرسوم الجمركية ،في حال كانت السلع موجودة تحت الوضع المعلق للرسوم                                  •"
                  },
                  {
                    "line": 10,
                    "text": "الجمركية."
                  },
                  {
                    "line": 11,
                    "text": "ي من مجموعات المستندات الموضحة أعاله ،فبإمكان الشخص المؤهل أن"
                  },
                  {
                    "line": 12,
                    "text": "في حال لم يتمكن المسجل من الحصول على أ ّ"
                  },
                  {
                    "line": 13,
                    "text": "يتقدّم بطلب للحصول على استثناء إداري من خالل بوابة إمارات تاكس."
                  },
                  {
                    "line": 14,
                    "text": "16كما هو م ّ"
                  },
                  {
                    "line": 15,
                    "text": "عرف في الفقرة (ب) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 16,
                    "text": "17كما هي م ّ"
                  },
                  {
                    "line": 17,
                    "text": "عرفة في الفقرة (ج) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 18,
                    "text": "18كما هو م ّ"
                  },
                  {
                    "line": 19,
                    "text": "عرف في الفقرة (أ) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 20,
                    "text": "10                                              دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28627,
    "output_tokens": 70,
    "total_tokens": 28697,
    "provider_total_tokens": 28697,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27286,
    "cache_write_input_tokens": 1340
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5414048060001733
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_gxIwL65dlbcZSW8UKAkMuP",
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
        "inputTokens": 1340,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27286,
    "cacheReadInputTokens": 27286,
    "cacheWriteInputTokenCount": 1340,
    "cacheWriteInputTokens": 1340,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 28697
  },
  "metrics": {
    "latencyMs": 1106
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_gxIwL65dlbcZSW8UKAkMuP",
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
          "toolUseId": "tooluse_gxIwL65dlbcZSW8UKAkMuP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 11,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4عملية طلب االستثناء اإلداري"
                  },
                  {
                    "line": 2,
                    "text": "تبدأ عملية االستثناء اإلداري بقيام مق ّدم الطلب بتقديم الطلب (بما في ذلك المستندات الداعمة ذات الصلة) عبر بوابة إمارات"
                  },
                  {
                    "line": 3,
                    "text": "صل أدناه."
                  },
                  {
                    "line": 4,
                    "text": "تاكس ،وتنتهي عندما ترفض الهيئة الطلب أو تقوم بإصدار قرار بشأنه .ويتم تناول هذه العمليات بشكل مف ّ"
                  },
                  {
                    "line": 5,
                    "text": ".4.1تقديم طلب االستثناء اإلداري"
                  },
                  {
                    "line": 6,
                    "text": "ينبغي اتباع الخطوات اآلتية في بوابة إمارات تاكس لتقديم طلب استثناء إداري لضريبة القيمة المضافة19:"
                  },
                  {
                    "line": 7,
                    "text": "الدخول إلى لوحة التحكم في بوابة إمارات تاكس.            •"
                  },
                  {
                    "line": 8,
                    "text": "اضغط على \"عرض\" للدخول لحساب الخاضع للضريبة.                     •"
                  },
                  {
                    "line": 9,
                    "text": "اضغط على \"ضريبة القيمة المضافة\" من القائمة الموجودة في الجهة اليمنى من لوحة التحكم ومن ثم اختر \"خدمات                    •"
                  },
                  {
                    "line": 10,
                    "text": "أخرى\"."
                  },
                  {
                    "line": 11,
                    "text": "اضغط على \"عرض\" تحت \"استثناءات إدارية لضريبة القيمة المضافة\".                   •"
                  },
                  {
                    "line": 12,
                    "text": "اضغط على \"طلب جديد\" ،ومن ثم اضغط على \"استمرار\".                   •"
                  },
                  {
                    "line": 13,
                    "text": "أكمل عملية تقديم الطلب.          •"
                  },
                  {
                    "line": 14,
                    "text": "في حال بدء مقدّم الطلب في تعبئة طلب للحصول على استثناء إداري على بوابة إمارات تاكس ،ولكن لم يتم تقديم الطلب"
                  },
                  {
                    "line": 15,
                    "text": "إلى الهيئة ،ستقوم الهيئة بإرسال رسالة بريد إلكتروني مؤتمتة لتذكير مقدّم الطلب باستكمال مسودة الطلب خالل ( )20يوم"
                  },
                  {
                    "line": 16,
                    "text": "عمل ،وإنهاء الطلب خالل ( )40يوم عمل من تاريخ بدء الطلب .وفي حال لم يتم تقديم الطلب خالل ( )40يوم عمل من"
                  },
                  {
                    "line": 17,
                    "text": "تاريخ بدء الطلب ،ستقوم الهيئة بإغالق الطلب."
                  },
                  {
                    "line": 18,
                    "text": ".4.2المستندات الداعمة المطلوبة"
                  },
                  {
                    "line": 19,
                    "text": "يتعين على المسجلين تحميل أدلة داعمة كافية كجزء من طلب االستثناء اإلداري لضريبة القيمة المضافة ،بما في ذلك:"
                  },
                  {
                    "line": 20,
                    "text": "المخول بالتوقيع .ويجب أن يتضمن هذا الخطاب"
                  },
                  {
                    "line": 21,
                    "text": "ّ     خطاب رسمي مطبوع على األوراق الرسمية للمسجل موقع من قبل                         •"
                  },
                  {
                    "line": 22,
                    "text": "ما يأتي:"
                  },
                  {
                    "line": 23,
                    "text": "صة بالمسجّل ،بما في ذلك ما إذا كانت تت ّم ممارسة األعمال داخل البر الرئيسي للدولة"
                  },
                  {
                    "line": 24,
                    "text": "oخلفية عمليات األعمال الخا ّ"
                  },
                  {
                    "line": 25,
                    "text": "أو داخل منطقة محددة."
                  },
                  {
                    "line": 26,
                    "text": "oتفاصيل الفئة المحددة من االستثناءات اإلدارية لضريبة القيمة المضافة التي يتقدم المسجل بطلب للحصول استثناء"
                  },
                  {
                    "line": 27,
                    "text": "بشأنها( .راجع القسم .)3.3"
                  },
                  {
                    "line": 28,
                    "text": "19بطاقة خدمة طلب االستثناء اإلداري –"
                  },
                  {
                    "line": 29,
                    "text": "https://tax.gov.ae/ar/services/administrative.exception.request.as px"
                  },
                  {
                    "line": 30,
                    "text": "11                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30521,
    "output_tokens": 70,
    "total_tokens": 30591,
    "provider_total_tokens": 30591,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28626,
    "cache_write_input_tokens": 1894
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9503207419993487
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_CutR2Fi85oimDMicN6BXhK",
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
        "inputTokens": 1894,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28626,
    "cacheReadInputTokens": 28626,
    "cacheWriteInputTokenCount": 1894,
    "cacheWriteInputTokens": 1894,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 30591
  },
  "metrics": {
    "latencyMs": 1492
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_CutR2Fi85oimDMicN6BXhK",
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
          "toolUseId": "tooluse_CutR2Fi85oimDMicN6BXhK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 12,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "oشرح ألسباب عدم قدرة المس ّجل على الوفاء بااللتزام القانوني و/أو اإلداري وفقا لقانون ضريبة القيمة المضافة"
                  },
                  {
                    "line": 2,
                    "text": "والالئحة التنفيذية .يرجى العلم ّ"
                  },
                  {
                    "line": 3,
                    "text": "أن شرح األسباب يجب أن يشمل الظروف التي تجعل من غير العملي أو من غير"
                  },
                  {
                    "line": 4,
                    "text": "الممكن الوفاء بهذه االلتزامات."
                  },
                  {
                    "line": 5,
                    "text": "oإقرار بأن المعلومات المقدّمة صحيحة ودقيقة."
                  },
                  {
                    "line": 6,
                    "text": "oالتاريخ الذي يطلب مق ّدم الطلب أن يسري اعتبارا منه االستثناء اإلداري في حال تم منحه."
                  },
                  {
                    "line": 7,
                    "text": "مستند ثبوتي يوضح أسباب عدم قدرة مقدّم الطلب على الوفاء بااللتزامات القانونية و/أو اإلدارية.         •"
                  },
                  {
                    "line": 8,
                    "text": "المستندات البديلة التي يقصد استخدامها كمستند داعم بدال من المستندات المطلوبة.        •"
                  },
                  {
                    "line": 9,
                    "text": "أنواع الملفات المقبولة هي  ،PDFو ،JPG ، XLSX،XLS ،DOCو ،PNGو ،JPEGوالح ّد األقصى لحجم الملف"
                  },
                  {
                    "line": 10,
                    "text": "هو  15ميجابايت."
                  },
                  {
                    "line": 11,
                    "text": ".4.3مراجعة طلب االستثناء اإلداري"
                  },
                  {
                    "line": 12,
                    "text": "بمجرد تلقي الهيئة لطلب االستثناء اإلداري ،ستقوم بالنظر في الطلب واتخاذ أحد اإلجراءات اآلتية20:"
                  },
                  {
                    "line": 13,
                    "text": "قبول الطلب"
                  },
                  {
                    "line": 14,
                    "text": "ستقبل الهيئة الطلب وتقوم بمعالجته بإعداد قرار إما بالموافقة على االستثناء اإلداري لضريبة القيمة المضافة أو رفضه .إذا"
                  },
                  {
                    "line": 15,
                    "text": "تمت الموافقة على االستثناء اإلداري ،سيحدد القرار الشروط (بحسب الحال) وتاريخ سريان الموافقة ،على أن يسري القرار"
                  },
                  {
                    "line": 16,
                    "text": "من تاريخ صدوره ما لم ينص على خالف ذلك."
                  },
                  {
                    "line": 17,
                    "text": "وإذا تم رفض طلب االستثناء اإلداري لضريبة القيمة المضافة ،سيتم إخطار مق ّدم الطلب بأسباب رفض االستثناء اإلداري،"
                  },
                  {
                    "line": 18,
                    "text": "على سبيل المثال ،إذا كانت المستندات البديلة المقترحة ال تتضمن معلومات كافية إلثبات تصدير السلع من الدولة."
                  },
                  {
                    "line": 19,
                    "text": "طلب معلومات إضافية"
                  },
                  {
                    "line": 20,
                    "text": "إذا طلبت الهيئة تقديم معلومات إضافية ،فيتعين على مقدّم الطلب تقديم هذه المعلومات خالل ( )40يوم عمل .وبشكل عام،"
                  },
                  {
                    "line": 21,
                    "text": "يتم إرسال الطلبات للحصول على معلومات إضافية من خالل بوابة إمارات تاكس .وإذا لم تستلم الهيئة جميع المعلومات"
                  },
                  {
                    "line": 22,
                    "text": "المطلوبة خالل هذه المدة ،سيتم إغالق الطلب."
                  },
                  {
                    "line": 23,
                    "text": "الرد على طلبات المعلومات اإلضافية خالل ( )40يوم عمل وإال سيتم إغالق"
                  },
                  {
                    "line": 24,
                    "text": "مالحظة :يتعين على مقدمي الطلبات ّ"
                  },
                  {
                    "line": 25,
                    "text": "الطلب."
                  },
                  {
                    "line": 26,
                    "text": "20قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 27,
                    "text": "12                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32357,
    "output_tokens": 70,
    "total_tokens": 32427,
    "provider_total_tokens": 32427,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30520,
    "cache_write_input_tokens": 1836
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4692531479995523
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_Zfp27XQMxX5gUdNnacY3ix",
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
        "inputTokens": 1836,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30520,
    "cacheReadInputTokens": 30520,
    "cacheWriteInputTokenCount": 1836,
    "cacheWriteInputTokens": 1836,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 32427
  },
  "metrics": {
    "latencyMs": 1045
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_Zfp27XQMxX5gUdNnacY3ix",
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
          "toolUseId": "tooluse_Zfp27XQMxX5gUdNnacY3ix",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 13,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "رفض الطلب"
                  },
                  {
                    "line": 2,
                    "text": "سترفض الهيئة الطلب إذا كان يتعلق بأي حالة أخرى خالف الحاالت المذكورة في القسم  3.3من هذا الدليل .على سبيل"
                  },
                  {
                    "line": 3,
                    "text": "المثال ،إذا كان طلب لإلعفاء من غرامات إدارية أو طلب لالستثناء من التسجيل لضريبة القيمة المضافة."
                  },
                  {
                    "line": 4,
                    "text": ".4.4قرار الهيئة"
                  },
                  {
                    "line": 5,
                    "text": "بالرد على الطلب في غضون المدد الزمنية المحددة أدناه:"
                  },
                  {
                    "line": 6,
                    "text": "بعد تقديم الطلب ،تقوم الهيئة عادة ّ"
                  },
                  {
                    "line": 7,
                    "text": "( )25يوم عمل بالنسبة لالستثناءات اإلدارية المتعلقة بتمديد فترة تصدير السلع ،وذلك نظرا للطبيعة العاجلة لهذه              •"
                  },
                  {
                    "line": 8,
                    "text": "الطلبات وللتأثير المحتمل على التجارة الدولية ،أو"
                  },
                  {
                    "line": 9,
                    "text": "( )45يوم عمل بالنسبة لجميع فئات االستثناءات اإلدارية األخرى21.             •"
                  },
                  {
                    "line": 10,
                    "text": "مالحظة :إذا كان طلبك غير مكتمل ،أو كان يتعين عليك تقديم المزيد من المعلومات ،فإن الهيئة ستطلب منك المستندات"
                  },
                  {
                    "line": 11,
                    "text": "المطلوبة /اإلضافية .بعد تقديم الطلب كامال مرة أخرى ،قد تستغرق الهيئة فترة ( )25أو ( )45يوم عمل أخرى للر ّد"
                  },
                  {
                    "line": 12,
                    "text": "على الطلب الذي ت ّم تحديثه بالمعلومات اإلضافية."
                  },
                  {
                    "line": 13,
                    "text": "إذا كان من المرجح أن يستغرق إصدار قرار االستثناء اإلداري أكثر من  45/25يوم عمل )بحسب الحال( ،ستبلغ الهيئة"
                  },
                  {
                    "line": 14,
                    "text": "مق ّدم الطلب بتمديد الفترة التي سيتم خاللها إبالغه بالقرار."
                  },
                  {
                    "line": 15,
                    "text": "يستند قرار الهيئة بالموافقة على االستثناء اإلداري أو رفضه على الحقائق والمستندات المقدّمة من قبل مق ّدم الطلب في وقت"
                  },
                  {
                    "line": 16,
                    "text": "تقديم طلب االستثناء اإلداري لضريبة القيمة المضافة ،وكذلك على المعلومات المقدمة كرد على طلبات الحصول على"
                  },
                  {
                    "line": 17,
                    "text": "معلومات إضافية."
                  },
                  {
                    "line": 18,
                    "text": "يكون الرد النهائي على طلب االستثناء اإلداري لضريبة القيمة المضافة في صيغة قرار يظهر على لوحة التحكم في حساب"
                  },
                  {
                    "line": 19,
                    "text": "مق ّدم الطلب على بوابة إمارات تاكس ،و/أو يرسل عن طريق البريد اإللكتروني إلى عنوان البريد اإللكتروني لمق ّدم الطلب"
                  },
                  {
                    "line": 20,
                    "text": "المسجل لدى الهيئة .وتقع على عاتق مق ّدم الطلب مسؤولية التأكد من أن كافة معلومات االتصال (بما فيها عنوان البريد"
                  },
                  {
                    "line": 21,
                    "text": "اإللكتروني) مدرجة بشكل صحيح في ملفه الضريبي على بوابة إمارات تاكس."
                  },
                  {
                    "line": 22,
                    "text": "21قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 23,
                    "text": "13                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34123,
    "output_tokens": 70,
    "total_tokens": 34193,
    "provider_total_tokens": 34193,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32356,
    "cache_write_input_tokens": 1766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4982124010002735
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_1wX02dHDmjSqVw2eoak7sN",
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
        "inputTokens": 1766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32356,
    "cacheReadInputTokens": 32356,
    "cacheWriteInputTokenCount": 1766,
    "cacheWriteInputTokens": 1766,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 34193
  },
  "metrics": {
    "latencyMs": 1062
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_1wX02dHDmjSqVw2eoak7sN",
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
          "toolUseId": "tooluse_1wX02dHDmjSqVw2eoak7sN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 14,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4.5فترة سريان االستثناء اإلداري"
                  },
                  {
                    "line": 2,
                    "text": "بشكل عام ،تسري قرارات االستثناءات اإلدارية من تاريخ صدور القرار ولمدة ثالث سنوات من ذلك التاريخ 22.ويجوز"
                  },
                  {
                    "line": 3,
                    "text": "لمقدّم الطلب أن يطلب أن يكون تاريخ سريان االستثناء اإلداري من تاريخ أسبق يصل إلى خمس سنوات قبل تاريخ تقديم"
                  },
                  {
                    "line": 4,
                    "text": "الطلب."
                  },
                  {
                    "line": 5,
                    "text": "بناء على طبيعة التصدير وطبيعة السلع ،يجوز للهيئة تحديد فترة أقصر لسريان قرار االستثناء اإلداري .وفي حال تم إلغاء"
                  },
                  {
                    "line": 6,
                    "text": "أو تعديل أحكام التشريعات موضوع القرار ،فسوف يتوقف سريان القرار في تاريخ نفاذ اإللغاء أو التعديل الذي ت ّم إجراؤه"
                  },
                  {
                    "line": 7,
                    "text": "على أحكام التشريعات الضريبية ذات الصلة."
                  },
                  {
                    "line": 8,
                    "text": "ال يهدف قرار االستثناء اإلداري إلى تقديم توضيح صريح أو ضمني بشأن المعاملة الضريبية الصحيحة ،ولكنه يتناول"
                  },
                  {
                    "line": 9,
                    "text": "فقط المسألة المحددة التي تم إصدار قرار االستثناء اإلداري بشأنها."
                  },
                  {
                    "line": 10,
                    "text": "يجوز للمسجل طلب تجديد االستثناء اإلداري من خالل تقديم طلب استثناء إداري جديد يحتوي على جميع المستندات"
                  },
                  {
                    "line": 11,
                    "text": "الالزمة ،مع اإلشارة إلى قرار االستثناء اإلداري الذي يرغب مقدّم الطلب في تجديده .يتعين تقديم هذا الطلب قبل انتهاء"
                  },
                  {
                    "line": 12,
                    "text": "سريان قرار االستثناء اإلداري الصادر سابقا لالستمرار في استخدام االستثناء اإلداري."
                  },
                  {
                    "line": 13,
                    "text": "مالحظة :بشكل عام ،تكون قرارات االستثناءات اإلدارية لضريبة القيمة المضافة صالحة لمدة ثالث سنوات من تاريخ"
                  },
                  {
                    "line": 14,
                    "text": "القرار المذكور في االستثناء اإلداري الصادر."
                  },
                  {
                    "line": 15,
                    "text": "أثر تطبيق نظام الفوترة اإللكترونية على قرارات االستثناءات اإلدارية القائمة المتعلقة بالفواتير الضريبية واإلشعارات"
                  },
                  {
                    "line": 16,
                    "text": "الدائنة الضريبية"
                  },
                  {
                    "line": 17,
                    "text": "يرجى العلم أن جميع قرارات االستثناءات اإلدارية المتعلقة بمحتوى الفواتير الضريبية أو االلتزام بإصدار الفواتير"
                  },
                  {
                    "line": 18,
                    "text": "الضريبية 23و/أو اإلشعارات الدائنة الضريبية 24ستنتهي صالحيتها عند تطبيق نظام الفوترة اإللكترونية ،وعندئذ سيتوجب"
                  },
                  {
                    "line": 19,
                    "text": "على الخاضع للضريبة إصدار فواتير ضريبية إلكترونية من خالل نظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 20,
                    "text": "22قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 21,
                    "text": "23البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 22,
                    "text": "24البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "14                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35905,
    "output_tokens": 70,
    "total_tokens": 35975,
    "provider_total_tokens": 35975,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34122,
    "cache_write_input_tokens": 1782
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5685284259998298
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_DNIGlMXvO1Ij9HCVqh3DFE",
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
        "inputTokens": 1782,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34122,
    "cacheReadInputTokens": 34122,
    "cacheWriteInputTokenCount": 1782,
    "cacheWriteInputTokens": 1782,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 35975
  },
  "metrics": {
    "latencyMs": 1093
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_DNIGlMXvO1Ij9HCVqh3DFE",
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
          "toolUseId": "tooluse_DNIGlMXvO1Ij9HCVqh3DFE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 15,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".5أخطاء شائعة"
                  },
                  {
                    "line": 2,
                    "text": "حددت الهيئة األخطاء الشائعة اآلتية في طلبات االستثناءات اإلدارية لضريبة القيمة المضافة التي تم استالمها .عند تقديم"
                  },
                  {
                    "line": 3,
                    "text": "طلب استثناء إداري لضريبة القيمة المضافة ،يمكن للمسجلين الرجوع إلى قائمة التحقق أدناه لتجنب تقديم طلبات غير"
                  },
                  {
                    "line": 4,
                    "text": "مكتملة أو غير صحيحة والتأكد من تقديم المستندات الداعمة المطلوبة:"
                  },
                  {
                    "line": 5,
                    "text": "تقديم طلب ضمن فئة غير صحيحة ،على سبيل المثال ،طلب الحصول على استثناء الستخدام مستندات بديلة إلثبات                •"
                  },
                  {
                    "line": 6,
                    "text": "تصدير السلع من خالل فئة الفواتير الضريبية/اإلشعارات الدائنة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "تقديم طلب إعفاء من متطلب إداري و/أو قانوني في حاالت غير تلك المؤهلة المشار إليها في القسم .3.3          •"
                  },
                  {
                    "line": 8,
                    "text": "طلب استرداد ضريبة القيمة المضافة كجزء من طلب االستثناء اإلداري لضريبة القيمة المضافة .يرجى العلم بأنه تت ّم       •"
                  },
                  {
                    "line": 9,
                    "text": "معالجة االسترداد كجزء من طلب استرداد ضريبة القيمة المضافة .وبالتالي ،سيت ّم رفض طلب االستثناء اإلداري الذي"
                  },
                  {
                    "line": 10,
                    "text": "يتضمن طلب استرداد."
                  },
                  {
                    "line": 11,
                    "text": "عدم قيام مق ّدم الطلب بتقديم خطاب توضيحي يحتوي على معلومات كافية وأدلة داعمة عند التقدّم بطلب االستثناء           •"
                  },
                  {
                    "line": 12,
                    "text": "اإلداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "تقديم طلب يتعلق بإصدار فواتير ضريبية لتصدير سلع أو خدمات بموجب البند ( )3من المادة ( )59من الالئحة                •"
                  },
                  {
                    "line": 14,
                    "text": "التنفيذية."
                  },
                  {
                    "line": 15,
                    "text": "تقديم طلب يتعلق باستثناءات من التسجيل لضريبة القيمة المضافة .يجب على األشخاص الراغبين في تقديم طلب                •"
                  },
                  {
                    "line": 16,
                    "text": "استثناء من التسجيل لضريبة القيمة المضافة تقديم طلبهم ضمن عملية التسجيل أو تعديل التسجيل لضريبة القيمة"
                  },
                  {
                    "line": 17,
                    "text": "المضافة."
                  },
                  {
                    "line": 18,
                    "text": "قيام شخص طبيعي بتقديم طلب استثناء إداري لضريبة القيمة المضافة يتعلق بشخص اعتباري.             •"
                  },
                  {
                    "line": 19,
                    "text": "قيام عضو آخر غير العضو الممثل للمجموعة الضريبية بتقديم طلب استثناء إداري.           •"
                  },
                  {
                    "line": 20,
                    "text": "قيام مستشار ضريبي أو وكيل ضريبي مقيّد فقط ألغراض الضريبة المباشرة (ضريبة الشركات) ،بتقديم طلب استثناء             •"
                  },
                  {
                    "line": 21,
                    "text": "إداري نيابة عن شخص آخر."
                  },
                  {
                    "line": 22,
                    "text": "تقديم طلب من قبل (أو نيابة عن) شخص غير مسجل لضريبة القيمة المضافة في الدولة.            •"
                  },
                  {
                    "line": 23,
                    "text": "تقديم طلب لإلعفاء من متطلب إصدار فواتير ضريبية في حالة الخدمات المعنية ،وكانت تلك الحاالت مشمولة بالفعل           •"
                  },
                  {
                    "line": 24,
                    "text": "في التوضيح العام بشأن ضريبة القيمة المضافة الخاص بالخدمات المعنية  -احتساب ضريبة المخرجات وإصدار"
                  },
                  {
                    "line": 25,
                    "text": "الفواتير الضريبية واسترداد ضريبة المدخالت (\".)\"VATP044"
                  },
                  {
                    "line": 26,
                    "text": "15                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37854,
    "output_tokens": 70,
    "total_tokens": 37924,
    "provider_total_tokens": 37924,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35904,
    "cache_write_input_tokens": 1949
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5041781099998843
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_jNsw0VcH7b9Qd49UD8tRIT",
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
        "inputTokens": 1949,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35904,
    "cacheReadInputTokens": 35904,
    "cacheWriteInputTokenCount": 1949,
    "cacheWriteInputTokens": 1949,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 37924
  },
  "metrics": {
    "latencyMs": 1068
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_jNsw0VcH7b9Qd49UD8tRIT",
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
          "toolUseId": "tooluse_jNsw0VcH7b9Qd49UD8tRIT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 16,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".6التحديثات والتعديالت"
                  },
                  {
                    "line": 2,
                    "text": "التعديالت                                                        تاريخ التعديل"
                  },
                  {
                    "line": 3,
                    "text": "نشر الدليل على الموقع اإللكتروني للهيئة.                              مايو 2019"
                  },
                  {
                    "line": 4,
                    "text": "تحديث الدليل الذي سبق إصداره.                               يوليو 2019"
                  },
                  {
                    "line": 5,
                    "text": "إضافة فئة جديدة من االستثناءات اإلدارية لضريبة القيمة المضافة               •"
                  },
                  {
                    "line": 6,
                    "text": "مارس 2020"
                  },
                  {
                    "line": 7,
                    "text": "تتعلق بـ \"أدلة إثبات تصدير السلع\"."
                  },
                  {
                    "line": 8,
                    "text": "مراجعة الدليل بالكامل لتبسيط وتعديل المحتوى في ضوء                          •"
                  },
                  {
                    "line": 9,
                    "text": "التحديثات األخيرة."
                  },
                  {
                    "line": 10,
                    "text": "حذف اإلشارة إلى بوابة الخدمات اإللكترونية.               •                    يونيو 2023"
                  },
                  {
                    "line": 11,
                    "text": "تحديث وصف الخانات في طلب االستثناء اإلداري وفقا لبوابة                      •"
                  },
                  {
                    "line": 12,
                    "text": "\"إمارات تاكس\"."
                  },
                  {
                    "line": 13,
                    "text": "إضافة قائمة مصطلحات تضم المصطلحات شائعة االستخدام.                       •"
                  },
                  {
                    "line": 14,
                    "text": "حذف الفئات اآلتية من الفئات المحددة لطلبات االستثناءات اإلدارية             •"
                  },
                  {
                    "line": 15,
                    "text": "لضريبة القيمة المضافة ،حيث أنه يمكن تقديم طلب بشأنها من"
                  },
                  {
                    "line": 16,
                    "text": "خالل طلب منفصل من خالل بوابة \"إمارات تاكس\":"
                  },
                  {
                    "line": 17,
                    "text": "oتغيير في دورة الفترة الضريبية ،25و"
                  },
                  {
                    "line": 18,
                    "text": "تغيير في طول الفترة الضريبية26.             o"
                  },
                  {
                    "line": 19,
                    "text": "تحديث تفاصيل المستندات الداعمة الالزمة لتقديم الطلب،                        •"
                  },
                  {
                    "line": 20,
                    "text": "ديسمبر 2025"
                  },
                  {
                    "line": 21,
                    "text": "والمستندات الثبوتية التي يجب االحتفاظ بها عند القيام بتصدير"
                  },
                  {
                    "line": 22,
                    "text": "مباشر وتصدير غير مباشر بما يتماشى مع الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "إضافة األخطاء الشائعة التي يرتكبها المسجلون عند التقدم بطلب                 •"
                  },
                  {
                    "line": 24,
                    "text": "للحصول على استثناء إداري."
                  },
                  {
                    "line": 25,
                    "text": "توضيح المسائل اإلجرائية وفقا لقرار الهيئة رقم (.)2               •"
                  },
                  {
                    "line": 26,
                    "text": "إضافة ملحق يحتوي على شكل توضيحي لعملية االستثناء                            •"
                  },
                  {
                    "line": 27,
                    "text": "اإلداري ،باإلضافة إلى قائمة التحقق لتقديم طلب االستثناء اإلداري."
                  },
                  {
                    "line": 28,
                    "text": "25راجع دليل مستخدم إمارات تاكس – التغيير في دورة الفترة الضريبية المتاح على الموقع اإللكتروني للهيئة."
                  },
                  {
                    "line": 29,
                    "text": "26راجع دليل مستخدم إمارات تاكس – التغيير في طول الفترة الضريبية المتاح على الموقع اإللكتروني للهيئة."
                  },
                  {
                    "line": 30,
                    "text": "16                                                   دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39516,
    "output_tokens": 70,
    "total_tokens": 39586,
    "provider_total_tokens": 39586,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37853,
    "cache_write_input_tokens": 1662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4866203359997598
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_em9wUOnDK7k4ze4vwWX0Hp",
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
        "inputTokens": 1662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37853,
    "cacheReadInputTokens": 37853,
    "cacheWriteInputTokenCount": 1662,
    "cacheWriteInputTokens": 1662,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 39586
  },
  "metrics": {
    "latencyMs": 1053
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_em9wUOnDK7k4ze4vwWX0Hp",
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
          "toolUseId": "tooluse_em9wUOnDK7k4ze4vwWX0Hp",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 17,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق"
                  },
                  {
                    "line": 2,
                    "text": "طلبات االستثناء اإلداري لضريبة القيمة المضافة"
                  },
                  {
                    "line": 3,
                    "text": "المسجل"
                  },
                  {
                    "line": 4,
                    "text": "استالم إخطار برفض"
                  },
                  {
                    "line": 5,
                    "text": "استالم قرار االستثناء اإلداري                                                                  تقديم المعلومات المطلوبة                                           تقديم طلب استثناء"
                  },
                  {
                    "line": 6,
                    "text": "إداري"
                  },
                  {
                    "line": 7,
                    "text": "الطلب"
                  },
                  {
                    "line": 8,
                    "text": "ال                               نعم"
                  },
                  {
                    "line": 9,
                    "text": "ال         هل تم استالم الرد خالل  40يوم                                                                 ال"
                  },
                  {
                    "line": 10,
                    "text": "إغالق الطلب                                                   إرسال طلب معلومات إضافية          رفض الطلب وإخطار م ق ّدِم         هل تم تقديم الطلب من قبل"
                  },
                  {
                    "line": 11,
                    "text": "عمل"
                  },
                  {
                    "line": 12,
                    "text": "الطلب                      شخص مؤهل"
                  },
                  {
                    "line": 13,
                    "text": "نعم"
                  },
                  {
                    "line": 14,
                    "text": "ال"
                  },
                  {
                    "line": 15,
                    "text": "الهيئة"
                  },
                  {
                    "line": 16,
                    "text": "ال"
                  },
                  {
                    "line": 17,
                    "text": "نعم"
                  },
                  {
                    "line": 18,
                    "text": "إصدار قرار بمنح أو رفض                                                                        هل تم تقديم معلومات كافية                                         هل تم تقديم الطلب"
                  },
                  {
                    "line": 19,
                    "text": "بشأن حالة"
                  },
                  {
                    "line": 20,
                    "text": "االستثناء اإلداري                                                                                  التخاذ قرار                                                          مؤهلة"
                  },
                  {
                    "line": 21,
                    "text": "نعم"
                  },
                  {
                    "line": 22,
                    "text": "نعم"
                  },
                  {
                    "line": 23,
                    "text": "17                                                           دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40568,
    "output_tokens": 70,
    "total_tokens": 40638,
    "provider_total_tokens": 40638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39515,
    "cache_write_input_tokens": 1052
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4340297310000096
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_vJjfvqoDeU10gvgabMjVPM",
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
        "inputTokens": 1052,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39515,
    "cacheReadInputTokens": 39515,
    "cacheWriteInputTokenCount": 1052,
    "cacheWriteInputTokens": 1052,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 40638
  },
  "metrics": {
    "latencyMs": 1009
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_vJjfvqoDeU10gvgabMjVPM",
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
          "toolUseId": "tooluse_vJjfvqoDeU10gvgabMjVPM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 18,
                "total_lines": 14,
                "start_line": 1,
                "end_line": 14,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة التحقق من الطلب"
                  },
                  {
                    "line": 2,
                    "text": "قبل تقديم طلب استثناء إداري لضريبة القيمة المضافة ،يرجى استخدام قائمة التحقق اآلتية:"
                  },
                  {
                    "line": 3,
                    "text": "مقدّم الطلب مسجّل في ضريبة القيمة المضافة.       "
                  },
                  {
                    "line": 4,
                    "text": "يتم تقديم الطلب من قِبل شخص مؤ ّهل( .راجع القسم )3.2        "
                  },
                  {
                    "line": 5,
                    "text": "الطلب متعلّق بحالة مؤ ّهلة( .راجع القسم )3.3    "
                  },
                  {
                    "line": 6,
                    "text": "تم تحميل خطاب رسمي يتضمن جميع التفاصيل المشار إليها في القسم  ،4.2مطبوع على األوراق الرسمية للمسجّل وموقّع من             "
                  },
                  {
                    "line": 7,
                    "text": "خول بالتوقيع."
                  },
                  {
                    "line": 8,
                    "text": "قِبل الم ّ"
                  },
                  {
                    "line": 9,
                    "text": "تم تحميل أدلة ثبوتية تثبت عدم قدرة المسجّل على الوفاء بالتزامات قانونية و/أو إدارية محدّدة.   "
                  },
                  {
                    "line": 10,
                    "text": "تم تحميل مستندات بديلة يقصد استخدامها كأدلة داعمة بدال من المستندات المطلوبة.       "
                  },
                  {
                    "line": 11,
                    "text": "تم التأكد من أن أنواع المستندات هي  ،PDFو ،DOCو ،XLSو ،XLSXو ،JPGو ،PNGو.JPEG                             "
                  },
                  {
                    "line": 12,
                    "text": "تم التأكد من أن حجم الملف اإلجمالي أقل من  15ميجابايت.        "
                  },
                  {
                    "line": 13,
                    "text": "في حالة الرد على طلب معلومات إضافية ،يتم تقديم الرد خالل ( )40يوم عمل.           "
                  },
                  {
                    "line": 14,
                    "text": "18                                                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41739,
    "output_tokens": 8616,
    "total_tokens": 50355,
    "provider_total_tokens": 50355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40567,
    "cache_write_input_tokens": 1171
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 85.36911084499934
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كامل مادة الوثيقة. سأشرع في إعداد الملفين."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-exception-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة بالإمارات\n\n> **المصدر:** الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1 — الهيئة الاتحادية للضرائب، ديسمبر 2025  \n> **الرابط:** https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf\n\n---\n\n## 1. ماهية الاستثناء الإداري\n\nالاستثناء الإداري لضريبة القيمة المضافة آليةٌ تمنح المسجّلين استثناءات بموجب قانون ضريبة القيمة المضافة واللائحة التنفيذية. الغرض منه تقديم مزيد من المعلومات حول المعايير ذات الصلة ليكون الشخص مؤهلاً لتقديم الطلب.\n\n---\n\n## 2. النطاق: ما يدخل وما لا يدخل في الاستثناء الإداري\n\n### 2.1 الحالات المشمولة (أربع فئات حصراً)\n\n| # | الفئة | المرجع التشريعي |\n|---|-------|----------------|\n| 1 | **بيانات الفاتورة الضريبية** — تعديل التفاصيل المطلوبة أو الإعفاء من إصدارها كلياً | البند (7) من المادة (59) من اللائحة التنفيذية |\n| 2 | **بيانات الإشعار الدائن الضريبي** — تعديل التفاصيل المطلوبة أو الإعفاء من إصداره كلياً | البند (2) من المادة (60) من اللائحة التنفيذية |\n| 3 | **الأدلة البديلة لإثبات تصدير السلع** — قبول مستندات بديلة عند تعذّر الحصول على المستندات المقررة | البند (6) من المادة (30) من اللائحة التنفيذية |\n| 4 | **تمديد مهلة تصدير السلع** — تمديد مهلة الـ 90 يوماً من تاريخ التوريد | البند (7) من المادة (30) من اللائحة التنفيذية |\n\n### 2.2 الحالات خارج النطاق (يُرفض الطلب فوراً)\n\n- **تعديل الفترة الضريبية** (دورتها أو طولها): أُزيلت من نطاق الاستثناء الإداري منذ يونيو 2023، ويمكن إجراؤها مباشرةً عبر بوابة إمارات تاكس دون الحاجة إلى طلب استثناء إداري.\n- **الإعفاء من الغرامات الإدارية**: لا يشمل نطاق الاستثناءات الإدارية الإعفاءَ من الغرامات (المستند: المادة 50 من قانون الإجراءات الضريبية، وليس اللائحة التنفيذية لضريبة القيمة المضافة).\n- **طلب استرداد ضريبة القيمة المضافة**: الاسترداد مسار مستقل يُعالَج عبر طلب استرداد منفصل؛ يُرفض أي طلب استثناء إداري يتضمن طلب استرداد.\n- الاستثناء من التسجيل لضريبة القيمة المضافة.\n- المتطلبات الفنية العامة الأخرى لفرض ضريبة القيمة المضافة.\n\n> **جدول التمييز السريع**\n>\n> | الحاجة | المسار الصحيح |\n> |--------|---------------|\n> | حذف بيان من الفاتورة أو إلغاء التزام إصدارها | استثناء إداري — فئة الفواتير |\n> | حذف بيان من الإشعار الدائن أو إلغاء التزام إصداره | استثناء إداري — فئة الإشعارات الدائنة |\n> | إثبات التصدير بمستند غير معياري | استثناء إداري — فئة الأدلة البديلة |\n> | تصدير سيتأخر عن 90 يوماً | استثناء إداري — فئة تمديد مهلة التصدير |\n> | تغيير دورة الفترة الضريبية أو طولها | بوابة إمارات تاكس مباشرةً |\n> | إعفاء من غرامة إدارية | قانون الإجراءات الضريبية (م. 50) — مسار مستقل |\n> | استرداد ضريبة القيمة المضافة | طلب استرداد منفصل |\n\n---\n\n## 3. الأهلية: من يحق له التقديم؟\n\n### 3.1 شرط التسجيل\n\nفقط **المسجَّلون** لضريبة القيمة المضافة في الدولة (أي الخاضعون للضريبة الذين صدرت لهم أرقام تسجيل ضريبي) هم المؤهلون لتقديم الطلب. لا يُقبل طلب من شخص غير مسجّل.\n\n### 3.2 التمثيل: من يُقدّم الطلب؟\n\nيجوز تقديم الطلب من قِبل أيٍّ مما يلي:\n\n1. **المسجَّل نفسه** (في حالة الشخص الطبيعي) أو **المخوَّل بالتوقيع** عن المسجَّل.\n2. **الوكيل الضريبي** المعيَّن من قِبل المسجَّل — **شرط** أن يكون مُقيَّداً للضرائب غير المباشرة (ضريبة القيمة المضافة)؛ لا يكفي القيد لضريبة الشركات (المباشرة) وحده إلا إذا كان مُقيَّداً لكليهما مع استيفاء ساعات التطوير المهني المستمر.\n3. **الممثل القانوني** المعيَّن من قِبل المحكمة (ولي أمر، وصي، قيّم، أمين تفليسة).\n\n### 3.3 حالة المجموعة الضريبية\n\nيجب أن يتولى تقديم الطلب المخوَّلُ بالتوقيع عن **العضو الممثِّل** للمجموعة، أو الوكيل الضريبي المعيَّن لها. لا تُقبل طلبات الأعضاء الآخرين، ولا طلبات المستشارين الضريبيين غير المقيَّدين وكلاءَ ضريبيين.\n\n---\n\n## 4. المستندات الداعمة المطلوبة\n\nيجب تحميل جميع ما يلي عبر بوابة إمارات تاكس:\n\n### 4.1 الخطاب الرسمي (إلزامي في جميع الحالات)\n\nخطاب رسمي مطبوع على الورق الرسمي للمسجَّل، موقَّع من المخوَّل بالتوقيع، يتضمن:\n- خلفية عمليات الأعمال (بما في ذلك: هل تعمل داخل البر الرئيسي أم داخل منطقة محددة).\n- تفاصيل الفئة المحددة للاستثناء المطلوب.\n- شرح أسباب عدم القدرة على الوفاء بالالتزام القانوني/الإداري، وإثبات أن ذلك غير عملي أو مستحيل.\n- إقرار بصحة ودقة المعلومات المقدَّمة.\n- التاريخ الذي يطلب مقدِّم الطلب أن يسري منه الاستثناء (في حال الموافقة).\n\n### 4.2 مستندات داعمة إضافية حسب الفئة\n\n| الفئة | ما يُقدَّم إضافةً |\n|-------|------------------|\n| **الفواتير والإشعارات الدائنة** | مستند ثبوتي يُثبت وجود سجلات كافية لإثبات بيانات التوريد |\n| **الأدلة البديلة للتصدير** | أسباب عدم إمكانية الحصول على المستندات المعيارية + عيّنة من المستندات البديلة المقترحة |\n| **تمديد مهلة التصدير** | أدلة ظروف خارجة عن إرادة المورد والمستلم حالت دون التصدير خلال 90 يوماً، أو دليل على استحالة التصدير بسبب طبيعة التوريد |\n\n### 4.3 الأنواع والحجم المقبولان\n- أنواع الملفات: PDF، DOC، XLS، XLSX، JPG، PNG، JPEG.\n- الحد الأقصى لحجم الملف: **15 ميغابايت**.\n\n---\n\n## 5. مسار الأدلة الثبوتية لتصدير السلع — تغيير جوهري منذ 15 نوفمبر 2024\n\n### قبل 15 نوفمبر 2024\nكان يشترط الجمع بين **دليل رسمي** (شهادة الخروج الجمركية) **و**دليل تجاري معاً للادعاء بتطبيق نسبة الصفر.\n\n### اعتباراً من 15 نوفمبر 2024 (التعديل لا يسري بأثر رجعي)\nيكفي الحصول على **إحدى** المجموعات التالية:\n- (أ) بيان جمركي + دليل تجاري، أو\n- (ب) شهادة شحن + دليل رسمي، أو\n- (ج) بيان جمركي يُثبت الوضع المعلَّق للرسوم الجمركية (للسلع تحت هذا الوضع).\n\n**متى يُلجأ للاستثناء الإداري؟** — حين يتعذَّر الحصول على أيٍّ من مجموعات المستندات الثلاثة أعلاه.\n\n> ⚠️ **للتصديرات السابقة لـ 15 نوفمبر 2024:** لا يزال يُشترط الاحتفاظ بكلا الدليلين (الرسمي والتجاري معاً).\n\n---\n\n## 6. خطوات التقديم عبر بوابة إمارات تاكس\n\n1. الدخول إلى لوحة التحكم في بوابة إمارات تاكس.\n2. الضغط على «عرض» للدخول إلى حساب الخاضع للضريبة.\n3. الضغط على «ضريبة القيمة المضافة» ثم اختيار «خدمات أخرى».\n4. الضغط على «عرض» تحت «استثناءات إدارية لضريبة القيمة المضافة».\n5. الضغط على «طلب جديد» ثم «استمرار».\n6. إكمال عملية تقديم الطلب ورفع المستندات.\n\n---\n\n## 7. مواعيد الاستجابة — التمييز بين الاستلام والموافقة\n\n### 7.1 مهل مسودة الطلب (قبل إرساله للهيئة)\n\n| الحدث | المهلة | نوع الأيام | تبدأ من |\n|-------|--------|-----------|--------|\n| تذكير إلكتروني باستكمال المسودة | **20 يوم عمل** من بدء الطلب | أيام عمل | تاريخ بدء الطلب على البوابة |\n| إغلاق المسودة تلقائياً | **40 يوم عمل** من بدء الطلب | أيام عمل | تاريخ بدء الطلب على البوابة |\n\n> **نوع الأيام:** «يوم عمل» = أي يوم من أيام الأسبوع باستثناء عطلة نهاية الأسبوع والعطلات الرسمية للحكومة الاتحادية.\n\n### 7.2 مهل رد الهيئة على الطلب المقدَّم (قرار)\n\nهذه مهل «عادةً ما» تستجيب فيها الهيئة؛ **الاستلام يثبت بتقديم الطلب، أما الموافقة فتصدر بقرار رسمي مستقل.**\n\n| الفئة | المهلة المعتادة | نوع الأيام | تبدأ من |\n|-------|----------------|-----------|--------|\n| تمديد مهلة التصدير (فقط) | **25 يوم عمل** | أيام عمل | بعد تقديم الطلب (أو بعد إعادة تقديمه كاملاً عقب طلب معلومات إضافية) |\n| جميع الفئات الأخرى | **45 يوم عمل** | أيام عمل | بعد تقديم الطلب (أو بعد إعادة تقديمه كاملاً عقب طلب معلومات إضافية) |\n\n> **أثر طلب المعلومات الإضافية:** إذا طلبت الهيئة معلومات إضافية، يتعين على مقدِّم الطلب الرد خلال **40 يوم عمل** من تاريخ الطلب؛ يسري هذا الأجل من **تاريخ طلب المعلومات** وليس من تاريخ التقديم الأصلي. بعد تقديم المعلومات كاملةً، **تبدأ مهلة الـ 25 أو 45 يوم عمل من جديد** من تاريخ اكتمال الطلب المحدَّث. إذا لم يستجب مقدِّم الطلب خلال 40 يوم عمل، يُغلق الطلب.\n\n> ⚠️ **استثناء التأخر:** إذا كان إصدار القرار سيستغرق أكثر من 25/45 يوم عمل، ستُبلّغ الهيئة مقدِّم الطلب بتمديد الفترة.\n\n### 7.3 صدور القرار وإبلاغه\n- يظهر القرار على لوحة التحكم في حساب مقدِّم الطلب على بوابة إمارات تاكس.\n- يُرسَل أيضاً بالبريد الإلكتروني إلى العنوان المسجَّل لدى الهيئة.\n- مسؤولية التأكد من صحة معلومات الاتصال تقع على مقدِّم الطلب.\n\n---\n\n## 8. شروط استمرار القرار وانتهاء سريانه\n\n### 8.1 مدة السريان الافتراضية\nتسري قرارات الاستثناءات الإدارية بوجه عام من **تاريخ صدور القرار** ولمدة **3 سنوات** من ذلك التاريخ.\n\n### 8.2 إمكانية الأثر الرجعي\nيجوز لمقدِّم الطلب طلب أن يسري الاستثناء من تاريخ سابق يصل إلى **5 سنوات قبل تاريخ تقديم الطلب**.\n\n### 8.3 حالات انتهاء القرار قبل مدته\n1. **تعديل أو إلغاء التشريع** الذي يستند إليه القرار: يتوقف سريان القرار في تاريخ نفاذ الإلغاء أو التعديل.\n2. **تطبيق نظام الفوترة الإلكترونية**: تنتهي صلاحية جميع قرارات الاستثناءات المتعلقة بمحتوى الفواتير الضريبية أو الإشعارات الدائنة عند تطبيق هذا النظام على الخاضع للضريبة — يصبح إصدار الفواتير الإلكترونية إلزامياً حينئذٍ.\n3. يجوز للهيئة تحديد **فترة أقصر** بناءً على طبيعة التصدير وطبيعة السلع.\n\n### 8.4 ما لا يُقدّمه القرار\nقرار الاستثناء الإداري لا يُشكّل توضيحاً صريحاً أو ضمنياً بشأن المعاملة الضريبية الصحيحة؛ فهو يعالج المسألة المحددة التي صدر بشأنها فقط.\n\n### 8.5 التجديد\nيجوز للمسجَّل طلب تجديد الاستثناء بتقديم **طلب جديد** كامل مع الإشارة إلى القرار السابق، ويجب تقديمه **قبل انتهاء** مدة سريان القرار الأصلي.\n\n---\n\n## 9. مقارنة الفئات الأربع\n\n| | **الفواتير** | **الإشعارات الدائنة** | **الأدلة البديلة للتصدير** | **تمديد مهلة التصدير** |\n|---|---|---|---|---|\n| **السيناريو** | حذف بيان مطلوب أو إلغاء التزام الإصدار | حذف بيان مطلوب أو إلغاء التزام الإصدار | الحصول على مستندات بديلة | تجاوز 90 يوماً من تاريخ التوريد |\n| **الشرط الجوهري** | سجلات كافية + تبرير معقول لعدم العملية | سجلات كافية + تبرير معقول لعدم العملية | إثبات تعذّر الحصول على المستندات المعيارية + عيّنة مقترحة | ظروف خارجة عن الإرادة أو طبيعة توريد تحول دون التصدير |\n| **المرجع** | م. 59/7 لائحة تنفيذية | م. 60/2 لائحة تنفيذية | م. 30/6 لائحة تنفيذية | م. 30/7 لائحة تنفيذية |\n| **مهلة الرد** | 45 يوم عمل | 45 يوم عمل | 45 يوم عمل | **25 يوم عمل** (عاجل) |\n| **تأثير الفوترة الإلكترونية** | ينتهي سريان القرار عند تطبيق النظام | ينتهي سريان القرار عند تطبيق النظام | لا أثر مباشر | لا أثر مباشر |\n\n---\n\n## 10. أخطاء شائعة يجب تجنبها\n\n- تقديم طلب استثناء ضمن فئة خاطئة (مثلاً: وضع طلب الأدلة البديلة للتصدير تحت فئة الفواتير).\n- طلب إعفاء من غرامة إدارية عبر مسار الاستثناء الإداري (خارج النطاق).\n- طلب استرداد ضريبة القيمة المضافة كجزء من الطلب (يُرفض فوراً).\n- عدم تقديم خطاب توضيحي كافٍ.\n- تقديم طلب يتعلق بإصدار فواتير لتصدير سلع/خدمات بموجب م. 59/3 (غير مؤهل).\n- تقديم الطلب من شخص طبيعي نيابةً عن شخص اعتباري.\n- تقديم الطلب من وكيل ضريبي مُقيَّد للضريبة المباشرة فقط.\n- تقديم طلب من عضو غير العضو الممثِّل في المجموعة الضريبية.\n- تقديم طلب لحالات الخدمات المعنية المشمولة بالفعل في التوضيح العام VATP044.\n\n---\n\n## 11. قائمة التحقق قبل التقديم\n\n- [ ] مقدِّم الطلب مسجَّل في ضريبة القيمة المضافة.\n- [ ] يُقدَّم الطلب من قِبل شخص مؤهَّل (انظر القسم 3).\n- [ ] الطلب متعلق بحالة مؤهَّلة (إحدى الفئات الأربع).\n- [ ] تم تحميل خطاب رسمي يتضمن جميع التفاصيل المطلوبة.\n- [ ] تم تحميل أدلة ثبوتية تُثبت عدم القدرة على الوفاء بالالتزام.\n- [ ] تم تحميل المستندات البديلة المقترحة.\n- [ ] أنواع الملفات مقبولة (PDF، DOC، XLS، XLSX، JPG، PNG، JPEG).\n- [ ] الحجم الإجمالي أقل من 15 ميغابايت.\n- [ ] في حالة طلب معلومات إضافية: سيُقدَّم الرد خلال 40 يوم عمل.\n\n---\n\n## ملاحظة حول حالة الدليل\n\nهذا الدليل ليس نصاً ملزماً قانونياً، وقد يتغير دون إشعار مسبق. يجب النظر في الظروف الخاصة بكل حالة على حدة.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_source\": \"الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر 2025\",\n  \"_document_id\": \"AE-VAT-EXCEPTIONS\",\n  \"_url\": \"https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf\",\n  \"_notes\": {\n    \"original_export_window_days\": \"مدة الـ 90 يوماً هي مهلة تصدير السلع المقررة ابتداءً من تاريخ التوريد (البند 7 من المادة 30 من اللائحة التنفيذية). الأيام تقويمية (calendar days) لأن النص يقول فقط '90 يوما' دون قيد 'عمل'.\",\n    \"draft_reminder_workdays\": \"الهيئة ترسل تذكيراً إلكترونياً بعد 20 يوم عمل من تاريخ بدء الطلب على البوابة (أيام عمل = باستثناء عطلة نهاية الأسبوع والعطلات الرسمية).\",\n    \"draft_close_workdays\": \"المسودة تُغلق بعد 40 يوم عمل من تاريخ بدء الطلب على البوابة إذا لم يُكتمل التقديم.\",\n    \"additional_info_workdays\": \"يتعين تقديم المعلومات الإضافية خلال 40 يوم عمل من تاريخ طلب الهيئة للمعلومات (وليس من تاريخ التقديم الأصلي). عدم الاستجابة يُغلق الطلب.\",\n    \"export_extension_response_workdays\": \"مهلة رد الهيئة على طلبات تمديد فترة تصدير السلع تحديداً هي 25 يوم عمل من تاريخ تقديم الطلب كاملاً. وتُعاد بعد تقديم معلومات إضافية.\",\n    \"other_response_workdays\": \"مهلة رد الهيئة على جميع فئات الاستثناءات الأخرى (الفواتير، الإشعارات الدائنة، الأدلة البديلة) هي 45 يوم عمل من تقديم الطلب كاملاً.\",\n    \"period_change_uses_exception\": \"تغيير الفترة الضريبية (دورتها أو طولها) حُذف من نطاق الاستثناء الإداري في يونيو 2023؛ يتم مباشرةً عبر بوابة إمارات تاكس.\",\n    \"penalty_waiver_in_scope\": \"الإعفاء من الغرامات الإدارية خارج نطاق الاستثناء الإداري لضريبة القيمة المضافة صراحةً (المرجع: م. 50 من قانون الإجراءات الضريبية).\",\n    \"refund_in_scope\": \"طلبات الاسترداد خارج نطاق الاستثناء الإداري؛ طلب استثناء يتضمن طلب استرداد يُرفض.\",\n    \"export_evidence_change_date\": \"اعتباراً من هذا التاريخ تغيّرت شروط إثبات تصدير السلع: يكفي مجموعة واحدة من المستندات بدلاً من اشتراط الدليل الرسمي والتجاري معاً. التعديل لا يسري بأثر رجعي.\",\n    \"personal_approval\": \"القرار يصدر من الهيئة ويتضمن شروط سريانه؛ لا توجد في الدليل آلية 'موافقة شخصية' منفصلة أو موقَّعة من فرد بعينه. القيمة null لأن الوثيقة لا تُحدد جهة أو شخصاً بعينه للموافقة.\"\n  },\n  \"original_export_window_days\": 90,\n  \"draft_reminder_workdays\": 20,\n  \"draft_close_workdays\": 40,\n  \"additional_info_workdays\": 40,\n  \"export_extension_response_workdays\": 25,\n  \"other_response_workdays\": 45,\n  \"period_change_uses_exception\": false,\n  \"penalty_waiver_in_scope\": false,\n  \"refund_in_scope\": false,\n  \"export_evidence_change_date\": \"2024-11-15\",\n  \"personal_approval\": null\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zOjbTxY29Pb9u7I6EZiqds",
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
        "inputTokens": 1171,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40567,
    "cacheReadInputTokens": 40567,
    "cacheWriteInputTokenCount": 1171,
    "cacheWriteInputTokens": 1171,
    "inputTokens": 1,
    "outputTokens": 8616,
    "serverToolUsage": {},
    "totalTokens": 50355
  },
  "metrics": {
    "latencyMs": 84900
  }
}
```

### Model text, verbatim

لديّ الآن كامل مادة الوثيقة. سأشرع في إعداد الملفين.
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
        "text": "لديّ الآن كامل مادة الوثيقة. سأشرع في إعداد الملفين."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-exception-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة بالإمارات\n\n> **المصدر:** الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1 — الهيئة الاتحادية للضرائب، ديسمبر 2025  \n> **الرابط:** https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf\n\n---\n\n## 1. ماهية الاستثناء الإداري\n\nالاستثناء الإداري لضريبة القيمة المضافة آليةٌ تمنح المسجّلين استثناءات بموجب قانون ضريبة القيمة المضافة واللائحة التنفيذية. الغرض منه تقديم مزيد من المعلومات حول المعايير ذات الصلة ليكون الشخص مؤهلاً لتقديم الطلب.\n\n---\n\n## 2. النطاق: ما يدخل وما لا يدخل في الاستثناء الإداري\n\n### 2.1 الحالات المشمولة (أربع فئات حصراً)\n\n| # | الفئة | المرجع التشريعي |\n|---|-------|----------------|\n| 1 | **بيانات الفاتورة الضريبية** — تعديل التفاصيل المطلوبة أو الإعفاء من إصدارها كلياً | البند (7) من المادة (59) من اللائحة التنفيذية |\n| 2 | **بيانات الإشعار الدائن الضريبي** — تعديل التفاصيل المطلوبة أو الإعفاء من إصداره كلياً | البند (2) من المادة (60) من اللائحة التنفيذية |\n| 3 | **الأدلة البديلة لإثبات تصدير السلع** — قبول مستندات بديلة عند تعذّر الحصول على المستندات المقررة | البند (6) من المادة (30) من اللائحة التنفيذية |\n| 4 | **تمديد مهلة تصدير السلع** — تمديد مهلة الـ 90 يوماً من تاريخ التوريد | البند (7) من المادة (30) من اللائحة التنفيذية |\n\n### 2.2 الحالات خارج النطاق (يُرفض الطلب فوراً)\n\n- **تعديل الفترة الضريبية** (دورتها أو طولها): أُزيلت من نطاق الاستثناء الإداري منذ يونيو 2023، ويمكن إجراؤها مباشرةً عبر بوابة إمارات تاكس دون الحاجة إلى طلب استثناء إداري.\n- **الإعفاء من الغرامات الإدارية**: لا يشمل نطاق الاستثناءات الإدارية الإعفاءَ من الغرامات (المستند: المادة 50 من قانون الإجراءات الضريبية، وليس اللائحة التنفيذية لضريبة القيمة المضافة).\n- **طلب استرداد ضريبة القيمة المضافة**: الاسترداد مسار مستقل يُعالَج عبر طلب استرداد منفصل؛ يُرفض أي طلب استثناء إداري يتضمن طلب استرداد.\n- الاستثناء من التسجيل لضريبة القيمة المضافة.\n- المتطلبات الفنية العامة الأخرى لفرض ضريبة القيمة المضافة.\n\n> **جدول التمييز السريع**\n>\n> | الحاجة | المسار الصحيح |\n> |--------|---------------|\n> | حذف بيان من الفاتورة أو إلغاء التزام إصدارها | استثناء إداري — فئة الفواتير |\n> | حذف بيان من الإشعار الدائن أو إلغاء التزام إصداره | استثناء إداري — فئة الإشعارات الدائنة |\n> | إثبات التصدير بمستند غير معياري | استثناء إداري — فئة الأدلة البديلة |\n> | تصدير سيتأخر عن 90 يوماً | استثناء إداري — فئة تمديد مهلة التصدير |\n> | تغيير دورة الفترة الضريبية أو طولها | بوابة إمارات تاكس مباشرةً |\n> | إعفاء من غرامة إدارية | قانون الإجراءات الضريبية (م. 50) — مسار مستقل |\n> | استرداد ضريبة القيمة المضافة | طلب استرداد منفصل |\n\n---\n\n## 3. الأهلية: من يحق له التقديم؟\n\n### 3.1 شرط التسجيل\n\nفقط **المسجَّلون** لضريبة القيمة المضافة في الدولة (أي الخاضعون للضريبة الذين صدرت لهم أرقام تسجيل ضريبي) هم المؤهلون لتقديم الطلب. لا يُقبل طلب من شخص غير مسجّل.\n\n### 3.2 التمثيل: من يُقدّم الطلب؟\n\nيجوز تقديم الطلب من قِبل أيٍّ مما يلي:\n\n1. **المسجَّل نفسه** (في حالة الشخص الطبيعي) أو **المخوَّل بالتوقيع** عن المسجَّل.\n2. **الوكيل الضريبي** المعيَّن من قِبل المسجَّل — **شرط** أن يكون مُقيَّداً للضرائب غير المباشرة (ضريبة القيمة المضافة)؛ لا يكفي القيد لضريبة الشركات (المباشرة) وحده إلا إذا كان مُقيَّداً لكليهما مع استيفاء ساعات التطوير المهني المستمر.\n3. **الممثل القانوني** المعيَّن من قِبل المحكمة (ولي أمر، وصي، قيّم، أمين تفليسة).\n\n### 3.3 حالة المجموعة الضريبية\n\nيجب أن يتولى تقديم الطلب المخوَّلُ بالتوقيع عن **العضو الممثِّل** للمجموعة، أو الوكيل الضريبي المعيَّن لها. لا تُقبل طلبات الأعضاء الآخرين، ولا طلبات المستشارين الضريبيين غير المقيَّدين وكلاءَ ضريبيين.\n\n---\n\n## 4. المستندات الداعمة المطلوبة\n\nيجب تحميل جميع ما يلي عبر بوابة إمارات تاكس:\n\n### 4.1 الخطاب الرسمي (إلزامي في جميع الحالات)\n\nخطاب رسمي مطبوع على الورق الرسمي للمسجَّل، موقَّع من المخوَّل بالتوقيع، يتضمن:\n- خلفية عمليات الأعمال (بما في ذلك: هل تعمل داخل البر الرئيسي أم داخل منطقة محددة).\n- تفاصيل الفئة المحددة للاستثناء المطلوب.\n- شرح أسباب عدم القدرة على الوفاء بالالتزام القانوني/الإداري، وإثبات أن ذلك غير عملي أو مستحيل.\n- إقرار بصحة ودقة المعلومات المقدَّمة.\n- التاريخ الذي يطلب مقدِّم الطلب أن يسري منه الاستثناء (في حال الموافقة).\n\n### 4.2 مستندات داعمة إضافية حسب الفئة\n\n| الفئة | ما يُقدَّم إضافةً |\n|-------|------------------|\n| **الفواتير والإشعارات الدائنة** | مستند ثبوتي يُثبت وجود سجلات كافية لإثبات بيانات التوريد |\n| **الأدلة البديلة للتصدير** | أسباب عدم إمكانية الحصول على المستندات المعيارية + عيّنة من المستندات البديلة المقترحة |\n| **تمديد مهلة التصدير** | أدلة ظروف خارجة عن إرادة المورد والمستلم حالت دون التصدير خلال 90 يوماً، أو دليل على استحالة التصدير بسبب طبيعة التوريد |\n\n### 4.3 الأنواع والحجم المقبولان\n- أنواع الملفات: PDF، DOC، XLS، XLSX، JPG، PNG، JPEG.\n- الحد الأقصى لحجم الملف: **15 ميغابايت**.\n\n---\n\n## 5. مسار الأدلة الثبوتية لتصدير السلع — تغيير جوهري منذ 15 نوفمبر 2024\n\n### قبل 15 نوفمبر 2024\nكان يشترط الجمع بين **دليل رسمي** (شهادة الخروج الجمركية) **و**دليل تجاري معاً للادعاء بتطبيق نسبة الصفر.\n\n### اعتباراً من 15 نوفمبر 2024 (التعديل لا يسري بأثر رجعي)\nيكفي الحصول على **إحدى** المجموعات التالية:\n- (أ) بيان جمركي + دليل تجاري، أو\n- (ب) شهادة شحن + دليل رسمي، أو\n- (ج) بيان جمركي يُثبت الوضع المعلَّق للرسوم الجمركية (للسلع تحت هذا الوضع).\n\n**متى يُلجأ للاستثناء الإداري؟** — حين يتعذَّر الحصول على أيٍّ من مجموعات المستندات الثلاثة أعلاه.\n\n> ⚠️ **للتصديرات السابقة لـ 15 نوفمبر 2024:** لا يزال يُشترط الاحتفاظ بكلا الدليلين (الرسمي والتجاري معاً).\n\n---\n\n## 6. خطوات التقديم عبر بوابة إمارات تاكس\n\n1. الدخول إلى لوحة التحكم في بوابة إمارات تاكس.\n2. الضغط على «عرض» للدخول إلى حساب الخاضع للضريبة.\n3. الضغط على «ضريبة القيمة المضافة» ثم اختيار «خدمات أخرى».\n4. الضغط على «عرض» تحت «استثناءات إدارية لضريبة القيمة المضافة».\n5. الضغط على «طلب جديد» ثم «استمرار».\n6. إكمال عملية تقديم الطلب ورفع المستندات.\n\n---\n\n## 7. مواعيد الاستجابة — التمييز بين الاستلام والموافقة\n\n### 7.1 مهل مسودة الطلب (قبل إرساله للهيئة)\n\n| الحدث | المهلة | نوع الأيام | تبدأ من |\n|-------|--------|-----------|--------|\n| تذكير إلكتروني باستكمال المسودة | **20 يوم عمل** من بدء الطلب | أيام عمل | تاريخ بدء الطلب على البوابة |\n| إغلاق المسودة تلقائياً | **40 يوم عمل** من بدء الطلب | أيام عمل | تاريخ بدء الطلب على البوابة |\n\n> **نوع الأيام:** «يوم عمل» = أي يوم من أيام الأسبوع باستثناء عطلة نهاية الأسبوع والعطلات الرسمية للحكومة الاتحادية.\n\n### 7.2 مهل رد الهيئة على الطلب المقدَّم (قرار)\n\nهذه مهل «عادةً ما» تستجيب فيها الهيئة؛ **الاستلام يثبت بتقديم الطلب، أما الموافقة فتصدر بقرار رسمي مستقل.**\n\n| الفئة | المهلة المعتادة | نوع الأيام | تبدأ من |\n|-------|----------------|-----------|--------|\n| تمديد مهلة التصدير (فقط) | **25 يوم عمل** | أيام عمل | بعد تقديم الطلب (أو بعد إعادة تقديمه كاملاً عقب طلب معلومات إضافية) |\n| جميع الفئات الأخرى | **45 يوم عمل** | أيام عمل | بعد تقديم الطلب (أو بعد إعادة تقديمه كاملاً عقب طلب معلومات إضافية) |\n\n> **أثر طلب المعلومات الإضافية:** إذا طلبت الهيئة معلومات إضافية، يتعين على مقدِّم الطلب الرد خلال **40 يوم عمل** من تاريخ الطلب؛ يسري هذا الأجل من **تاريخ طلب المعلومات** وليس من تاريخ التقديم الأصلي. بعد تقديم المعلومات كاملةً، **تبدأ مهلة الـ 25 أو 45 يوم عمل من جديد** من تاريخ اكتمال الطلب المحدَّث. إذا لم يستجب مقدِّم الطلب خلال 40 يوم عمل، يُغلق الطلب.\n\n> ⚠️ **استثناء التأخر:** إذا كان إصدار القرار سيستغرق أكثر من 25/45 يوم عمل، ستُبلّغ الهيئة مقدِّم الطلب بتمديد الفترة.\n\n### 7.3 صدور القرار وإبلاغه\n- يظهر القرار على لوحة التحكم في حساب مقدِّم الطلب على بوابة إمارات تاكس.\n- يُرسَل أيضاً بالبريد الإلكتروني إلى العنوان المسجَّل لدى الهيئة.\n- مسؤولية التأكد من صحة معلومات الاتصال تقع على مقدِّم الطلب.\n\n---\n\n## 8. شروط استمرار القرار وانتهاء سريانه\n\n### 8.1 مدة السريان الافتراضية\nتسري قرارات الاستثناءات الإدارية بوجه عام من **تاريخ صدور القرار** ولمدة **3 سنوات** من ذلك التاريخ.\n\n### 8.2 إمكانية الأثر الرجعي\nيجوز لمقدِّم الطلب طلب أن يسري الاستثناء من تاريخ سابق يصل إلى **5 سنوات قبل تاريخ تقديم الطلب**.\n\n### 8.3 حالات انتهاء القرار قبل مدته\n1. **تعديل أو إلغاء التشريع** الذي يستند إليه القرار: يتوقف سريان القرار في تاريخ نفاذ الإلغاء أو التعديل.\n2. **تطبيق نظام الفوترة الإلكترونية**: تنتهي صلاحية جميع قرارات الاستثناءات المتعلقة بمحتوى الفواتير الضريبية أو الإشعارات الدائنة عند تطبيق هذا النظام على الخاضع للضريبة — يصبح إصدار الفواتير الإلكترونية إلزامياً حينئذٍ.\n3. يجوز للهيئة تحديد **فترة أقصر** بناءً على طبيعة التصدير وطبيعة السلع.\n\n### 8.4 ما لا يُقدّمه القرار\nقرار الاستثناء الإداري لا يُشكّل توضيحاً صريحاً أو ضمنياً بشأن المعاملة الضريبية الصحيحة؛ فهو يعالج المسألة المحددة التي صدر بشأنها فقط.\n\n### 8.5 التجديد\nيجوز للمسجَّل طلب تجديد الاستثناء بتقديم **طلب جديد** كامل مع الإشارة إلى القرار السابق، ويجب تقديمه **قبل انتهاء** مدة سريان القرار الأصلي.\n\n---\n\n## 9. مقارنة الفئات الأربع\n\n| | **الفواتير** | **الإشعارات الدائنة** | **الأدلة البديلة للتصدير** | **تمديد مهلة التصدير** |\n|---|---|---|---|---|\n| **السيناريو** | حذف بيان مطلوب أو إلغاء التزام الإصدار | حذف بيان مطلوب أو إلغاء التزام الإصدار | الحصول على مستندات بديلة | تجاوز 90 يوماً من تاريخ التوريد |\n| **الشرط الجوهري** | سجلات كافية + تبرير معقول لعدم العملية | سجلات كافية + تبرير معقول لعدم العملية | إثبات تعذّر الحصول على المستندات المعيارية + عيّنة مقترحة | ظروف خارجة عن الإرادة أو طبيعة توريد تحول دون التصدير |\n| **المرجع** | م. 59/7 لائحة تنفيذية | م. 60/2 لائحة تنفيذية | م. 30/6 لائحة تنفيذية | م. 30/7 لائحة تنفيذية |\n| **مهلة الرد** | 45 يوم عمل | 45 يوم عمل | 45 يوم عمل | **25 يوم عمل** (عاجل) |\n| **تأثير الفوترة الإلكترونية** | ينتهي سريان القرار عند تطبيق النظام | ينتهي سريان القرار عند تطبيق النظام | لا أثر مباشر | لا أثر مباشر |\n\n---\n\n## 10. أخطاء شائعة يجب تجنبها\n\n- تقديم طلب استثناء ضمن فئة خاطئة (مثلاً: وضع طلب الأدلة البديلة للتصدير تحت فئة الفواتير).\n- طلب إعفاء من غرامة إدارية عبر مسار الاستثناء الإداري (خارج النطاق).\n- طلب استرداد ضريبة القيمة المضافة كجزء من الطلب (يُرفض فوراً).\n- عدم تقديم خطاب توضيحي كافٍ.\n- تقديم طلب يتعلق بإصدار فواتير لتصدير سلع/خدمات بموجب م. 59/3 (غير مؤهل).\n- تقديم الطلب من شخص طبيعي نيابةً عن شخص اعتباري.\n- تقديم الطلب من وكيل ضريبي مُقيَّد للضريبة المباشرة فقط.\n- تقديم طلب من عضو غير العضو الممثِّل في المجموعة الضريبية.\n- تقديم طلب لحالات الخدمات المعنية المشمولة بالفعل في التوضيح العام VATP044.\n\n---\n\n## 11. قائمة التحقق قبل التقديم\n\n- [ ] مقدِّم الطلب مسجَّل في ضريبة القيمة المضافة.\n- [ ] يُقدَّم الطلب من قِبل شخص مؤهَّل (انظر القسم 3).\n- [ ] الطلب متعلق بحالة مؤهَّلة (إحدى الفئات الأربع).\n- [ ] تم تحميل خطاب رسمي يتضمن جميع التفاصيل المطلوبة.\n- [ ] تم تحميل أدلة ثبوتية تُثبت عدم القدرة على الوفاء بالالتزام.\n- [ ] تم تحميل المستندات البديلة المقترحة.\n- [ ] أنواع الملفات مقبولة (PDF، DOC، XLS، XLSX، JPG، PNG، JPEG).\n- [ ] الحجم الإجمالي أقل من 15 ميغابايت.\n- [ ] في حالة طلب معلومات إضافية: سيُقدَّم الرد خلال 40 يوم عمل.\n\n---\n\n## ملاحظة حول حالة الدليل\n\nهذا الدليل ليس نصاً ملزماً قانونياً، وقد يتغير دون إشعار مسبق. يجب النظر في الظروف الخاصة بكل حالة على حدة.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_source\": \"الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر 2025\",\n  \"_document_id\": \"AE-VAT-EXCEPTIONS\",\n  \"_url\": \"https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf\",\n  \"_notes\": {\n    \"original_export_window_days\": \"مدة الـ 90 يوماً هي مهلة تصدير السلع المقررة ابتداءً من تاريخ التوريد (البند 7 من المادة 30 من اللائحة التنفيذية). الأيام تقويمية (calendar days) لأن النص يقول فقط '90 يوما' دون قيد 'عمل'.\",\n    \"draft_reminder_workdays\": \"الهيئة ترسل تذكيراً إلكترونياً بعد 20 يوم عمل من تاريخ بدء الطلب على البوابة (أيام عمل = باستثناء عطلة نهاية الأسبوع والعطلات الرسمية).\",\n    \"draft_close_workdays\": \"المسودة تُغلق بعد 40 يوم عمل من تاريخ بدء الطلب على البوابة إذا لم يُكتمل التقديم.\",\n    \"additional_info_workdays\": \"يتعين تقديم المعلومات الإضافية خلال 40 يوم عمل من تاريخ طلب الهيئة للمعلومات (وليس من تاريخ التقديم الأصلي). عدم الاستجابة يُغلق الطلب.\",\n    \"export_extension_response_workdays\": \"مهلة رد الهيئة على طلبات تمديد فترة تصدير السلع تحديداً هي 25 يوم عمل من تاريخ تقديم الطلب كاملاً. وتُعاد بعد تقديم معلومات إضافية.\",\n    \"other_response_workdays\": \"مهلة رد الهيئة على جميع فئات الاستثناءات الأخرى (الفواتير، الإشعارات الدائنة، الأدلة البديلة) هي 45 يوم عمل من تقديم الطلب كاملاً.\",\n    \"period_change_uses_exception\": \"تغيير الفترة الضريبية (دورتها أو طولها) حُذف من نطاق الاستثناء الإداري في يونيو 2023؛ يتم مباشرةً عبر بوابة إمارات تاكس.\",\n    \"penalty_waiver_in_scope\": \"الإعفاء من الغرامات الإدارية خارج نطاق الاستثناء الإداري لضريبة القيمة المضافة صراحةً (المرجع: م. 50 من قانون الإجراءات الضريبية).\",\n    \"refund_in_scope\": \"طلبات الاسترداد خارج نطاق الاستثناء الإداري؛ طلب استثناء يتضمن طلب استرداد يُرفض.\",\n    \"export_evidence_change_date\": \"اعتباراً من هذا التاريخ تغيّرت شروط إثبات تصدير السلع: يكفي مجموعة واحدة من المستندات بدلاً من اشتراط الدليل الرسمي والتجاري معاً. التعديل لا يسري بأثر رجعي.\",\n    \"personal_approval\": \"القرار يصدر من الهيئة ويتضمن شروط سريانه؛ لا توجد في الدليل آلية 'موافقة شخصية' منفصلة أو موقَّعة من فرد بعينه. القيمة null لأن الوثيقة لا تُحدد جهة أو شخصاً بعينه للموافقة.\"\n  },\n  \"original_export_window_days\": 90,\n  \"draft_reminder_workdays\": 20,\n  \"draft_close_workdays\": 40,\n  \"additional_info_workdays\": 40,\n  \"export_extension_response_workdays\": 25,\n  \"other_response_workdays\": 45,\n  \"period_change_uses_exception\": false,\n  \"penalty_waiver_in_scope\": false,\n  \"refund_in_scope\": false,\n  \"export_evidence_change_date\": \"2024-11-15\",\n  \"personal_approval\": null\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zOjbTxY29Pb9u7I6EZiqds",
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
          "toolUseId": "tooluse_zOjbTxY29Pb9u7I6EZiqds",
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
```

### Attempt outcome

```json
{
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79446,
    "output_tokens": 27,
    "total_tokens": 79473,
    "provider_total_tokens": 79473,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41738,
    "cache_write_input_tokens": 37707
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.008357939000234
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
            "toolUseId": "tooluse_kGF8wo2CMke6IhYUR3LWUx",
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
        "inputTokens": 37707,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41738,
    "cacheReadInputTokens": 41738,
    "cacheWriteInputTokenCount": 37707,
    "cacheWriteInputTokens": 37707,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 79473
  },
  "metrics": {
    "latencyMs": 1530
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_kGF8wo2CMke6IhYUR3LWUx",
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
          "toolUseId": "tooluse_kGF8wo2CMke6IhYUR3LWUx",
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
                        "path": "bundle/revision-1/guide.md",
                        "sha256": "58a13cf99cc715fd25f7275f95397c38a6c2b727f2ea704463b9a68755ee95f3",
                        "bytes": 18113
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "86f50f56db65312b074347d63098f1ab0b234b49219645a8e09673eefe9efd8f",
                        "bytes": 3713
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79646,
    "output_tokens": 3446,
    "total_tokens": 83092,
    "provider_total_tokens": 83092,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 79445,
    "cache_write_input_tokens": 200
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 35.89800403800018
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الملخص الشامل مع المسارات المحلية:\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `guide.md` | `bundle/revision-1/guide.md` | 18,113 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 3,713 بايت |\n\n---\n\n## 📘 دليل اختيار المسار الصحيح — ملخص تنفيذي\n\n---\n\n### 1. النطاق: ما يدخل وما لا يدخل\n\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجّلين استثناءات بموجب القانون واللائحة التنفيذية [AE-VAT-EXCEPTIONS#p5:L2-L3]. يقتصر نطاقه على **أربع فئات حصراً**:\n\n| # | الفئة | المرجع التشريعي |\n|---|-------|----------------|\n| 1 | **بيانات الفاتورة الضريبية** | البند (7) م. (59) اللائحة التنفيذية |\n| 2 | **بيانات الإشعار الدائن الضريبي** | البند (2) م. (60) اللائحة التنفيذية |\n| 3 | **الأدلة البديلة لإثبات تصدير السلع** | البند (6) م. (30) اللائحة التنفيذية |\n| 4 | **تمديد مهلة تصدير السلع (90 يوماً)** | البند (7) م. (30) اللائحة التنفيذية |\n\n[AE-VAT-EXCEPTIONS#p5:L7-L11]\n\n**خارج النطاق** — يُرفض الطلب فوراً في:\n- تعديل الفترة الضريبية (دورتها أو طولها) → أُزيلت من نطاق الاستثناء الإداري منذ يونيو 2023، وتُجرى مباشرةً عبر بوابة إمارات تاكس [AE-VAT-EXCEPTIONS#p5:L12-L13] [AE-VAT-EXCEPTIONS#p16:L14-L18]\n- الإعفاء من الغرامات الإدارية → المادة (50) من قانون الإجراءات الضريبية (مسار مستقل) [AE-VAT-EXCEPTIONS#p5:L14-L16]\n- طلب استرداد ضريبة القيمة المضافة → يُعالج عبر طلب استرداد منفصل [AE-VAT-EXCEPTIONS#p15:L8-L10]\n\n---\n\n### 2. الأهلية والتمثيل\n\n**شرط التسجيل:** فقط المسجَّلون (الخاضعون للضريبة الذين صدرت لهم أرقام تسجيل ضريبي) [AE-VAT-EXCEPTIONS#p7:L15-L16].\n\n**من يقدّم الطلب؟**\n- المسجَّل نفسه (الشخص الطبيعي) أو المخوَّل بالتوقيع عنه\n- **الوكيل الضريبي**: مقيَّد للضرائب **غير المباشرة** حتماً؛ لا يكفي القيد لضريبة الشركات وحده [AE-VAT-EXCEPTIONS#p8:L1-L6]\n- الممثل القانوني المعيَّن من المحكمة\n\n**المجموعة الضريبية:** الطلب من المخوَّل بالتوقيع عن **العضو الممثِّل** حصراً [AE-VAT-EXCEPTIONS#p8:L7-L10]\n\n---\n\n### 3. مقارنة الفئات الأربع\n\n| | الفواتير | الإشعارات الدائنة | الأدلة البديلة للتصدير | تمديد مهلة التصدير |\n|---|---|---|---|---|\n| **الشرط الجوهري** | سجلات كافية + تبرير معقول لعدم العملية | سجلات كافية + تبرير معقول لعدم العملية | إثبات تعذّر الحصول على المستندات المعيارية + عيّنة مقترحة | ظروف خارجة عن الإرادة أو طبيعة توريد تحول دون التصدير في 90 يوماً |\n| **مهلة رد الهيئة** | 45 يوم عمل | 45 يوم عمل | 45 يوم عمل | **25 يوم عمل** (عاجل) |\n| **أثر الفوترة الإلكترونية** | ينتهي سريان القرار عند تطبيق النظام | ينتهي سريان القرار عند تطبيق النظام | لا أثر مباشر | لا أثر مباشر |\n\n[AE-VAT-EXCEPTIONS#p13:L6-L9]\n\n---\n\n### 4. تغيير جوهري في أدلة التصدير منذ 15 نوفمبر 2024\n\n- **قبل 15 نوفمبر 2024:** كان يشترط الجمع بين دليل رسمي **ودليل تجاري** معاً [AE-VAT-EXCEPTIONS#p9:L30-L32]\n- **من 15 نوفمبر 2024 فصاعداً (لا رجعية):** يكفي الحصول على **إحدى** المجموعات الثلاث [AE-VAT-EXCEPTIONS#p10:L4-L10]:\n  - (أ) بيان جمركي + دليل تجاري، أو\n  - (ب) شهادة شحن + دليل رسمي، أو\n  - (ج) بيان جمركي يُثبت الوضع المعلَّق للرسوم الجمركية\n\n**→ اللجوء للاستثناء الإداري فقط عند تعذّر الحصول على أيٍّ من المجموعات الثلاث** [AE-VAT-EXCEPTIONS#p10:L11-L13]\n\n---\n\n### 5. المواعيد — التمييز بين الاستلام والموافقة وطلب المعلومات\n\n```\nتاريخ البدء على البوابة\n     │\n     ├── 20 يوم عمل → تذكير إلكتروني باستكمال المسودة\n     └── 40 يوم عمل → إغلاق تلقائي إذا لم يُقدَّم الطلب\n                        [AE-VAT-EXCEPTIONS#p11:L14-L17]\n\nبعد التقديم الكامل للطلب:\n     │\n     ├── هيئة تطلب معلومات إضافية\n     │        └── 40 يوم عمل على مقدِّم الطلب (من تاريخ الطلب)\n     │            → إغلاق الطلب إن لم يُرَدّ [AE-VAT-EXCEPTIONS#p12:L20-L22]\n     │            → بعد الرد الكامل: تبدأ مهلة الـ 25/45 يوم عمل من جديد\n     │\n     └── قرار الهيئة:\n              ├── تمديد التصدير: 25 يوم عمل\n              └── باقي الفئات:  45 يوم عمل\n                        [AE-VAT-EXCEPTIONS#p13:L6-L12]\n```\n\n> **الاستلام ≠ الموافقة:** تسليم الطلب يُثبت وصوله فقط. الموافقة تصدر بـ**قرار رسمي** يظهر على لوحة التحكم ويُرسَل بالبريد الإلكتروني [AE-VAT-EXCEPTIONS#p12:L13-L16] [AE-VAT-EXCEPTIONS#p13:L18-L21]\n\n---\n\n### 6. شروط استمرار القرار\n\n- **المدة:** 3 سنوات من تاريخ صدور القرار (الافتراضي) [AE-VAT-EXCEPTIONS#p14:L2-L3]\n- **الأثر الرجعي:** يجوز طلب سريان يصل إلى 5 سنوات قبل تاريخ التقديم [AE-VAT-EXCEPTIONS#p14:L2-L4]\n- **الانتهاء المبكر:** عند تعديل أو إلغاء التشريع الذي يستند إليه القرار [AE-VAT-EXCEPTIONS#p14:L5-L7]\n- **الفوترة الإلكترونية:** تنتهي قرارات استثناءات الفواتير والإشعارات الدائنة تلقائياً عند تطبيق نظام الفوترة الإلكترونية على الخاضع [AE-VAT-EXCEPTIONS#p14:L17-L19]\n- **التجديد:** بطلب جديد كامل قبل انتهاء القرار الأصلي [AE-VAT-EXCEPTIONS#p14:L10-L12]\n- **personal_approval = null:** الدليل لا يُحدِّد شخصاً أو جهةً بعينها تُوقِّع الموافقة؛ القرار مؤسسي من الهيئة [AE-VAT-EXCEPTIONS#p12:L14-L15]\n\n---\n\n### 7. قيم result.json\n\n| الحقل | القيمة | التفسير |\n|-------|--------|---------|\n| `original_export_window_days` | **90** | أيام تقويمية (النص \"90 يوماً\" دون قيد \"عمل\") [AE-VAT-EXCEPTIONS#p9:L19-L20] |\n| `draft_reminder_workdays` | **20** | من تاريخ بدء الطلب [AE-VAT-EXCEPTIONS#p11:L15-L16] |\n| `draft_close_workdays` | **40** | من تاريخ بدء الطلب [AE-VAT-EXCEPTIONS#p11:L16-L17] |\n| `additional_info_workdays` | **40** | من تاريخ طلب الهيئة للمعلومات [AE-VAT-EXCEPTIONS#p12:L20-L22] |\n| `export_extension_response_workdays` | **25** | من تقديم الطلب كاملاً [AE-VAT-EXCEPTIONS#p13:L7-L8] |\n| `other_response_workdays` | **45** | من تقديم الطلب كاملاً [AE-VAT-EXCEPTIONS#p13:L9-L9] |\n| `period_change_uses_exception` | **false** | حُذف من النطاق يونيو 2023 [AE-VAT-EXCEPTIONS#p5:L12-L13] |\n| `penalty_waiver_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |\n| `refund_in_scope` | **false** | يُرفض الطلب الذي يتضمن استرداداً [AE-VAT-EXCEPTIONS#p15:L8-L10] |\n| `export_evidence_change_date` | **2024-11-15** | [AE-VAT-EXCEPTIONS#p9:L29-L30] |\n| `personal_approval` | **null** | لا يوجد في الدليل شخص بعينه يوقّع الموافقة |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 200,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 79445,
    "cacheReadInputTokens": 79445,
    "cacheWriteInputTokenCount": 200,
    "cacheWriteInputTokens": 200,
    "inputTokens": 1,
    "outputTokens": 3446,
    "serverToolUsage": {},
    "totalTokens": 83092
  },
  "metrics": {
    "latencyMs": 35463
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك الملخص الشامل مع المسارات المحلية:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `guide.md` | `bundle/revision-1/guide.md` | 18,113 بايت |
| `result.json` | `bundle/revision-1/result.json` | 3,713 بايت |

---

## 📘 دليل اختيار المسار الصحيح — ملخص تنفيذي

---

### 1. النطاق: ما يدخل وما لا يدخل

الاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجّلين استثناءات بموجب القانون واللائحة التنفيذية [AE-VAT-EXCEPTIONS#p5:L2-L3]. يقتصر نطاقه على **أربع فئات حصراً**:

| # | الفئة | المرجع التشريعي |
|---|-------|----------------|
| 1 | **بيانات الفاتورة الضريبية** | البند (7) م. (59) اللائحة التنفيذية |
| 2 | **بيانات الإشعار الدائن الضريبي** | البند (2) م. (60) اللائحة التنفيذية |
| 3 | **الأدلة البديلة لإثبات تصدير السلع** | البند (6) م. (30) اللائحة التنفيذية |
| 4 | **تمديد مهلة تصدير السلع (90 يوماً)** | البند (7) م. (30) اللائحة التنفيذية |

[AE-VAT-EXCEPTIONS#p5:L7-L11]

**خارج النطاق** — يُرفض الطلب فوراً في:
- تعديل الفترة الضريبية (دورتها أو طولها) → أُزيلت من نطاق الاستثناء الإداري منذ يونيو 2023، وتُجرى مباشرةً عبر بوابة إمارات تاكس [AE-VAT-EXCEPTIONS#p5:L12-L13] [AE-VAT-EXCEPTIONS#p16:L14-L18]
- الإعفاء من الغرامات الإدارية → المادة (50) من قانون الإجراءات الضريبية (مسار مستقل) [AE-VAT-EXCEPTIONS#p5:L14-L16]
- طلب استرداد ضريبة القيمة المضافة → يُعالج عبر طلب استرداد منفصل [AE-VAT-EXCEPTIONS#p15:L8-L10]

---

### 2. الأهلية والتمثيل

**شرط التسجيل:** فقط المسجَّلون (الخاضعون للضريبة الذين صدرت لهم أرقام تسجيل ضريبي) [AE-VAT-EXCEPTIONS#p7:L15-L16].

**من يقدّم الطلب؟**
- المسجَّل نفسه (الشخص الطبيعي) أو المخوَّل بالتوقيع عنه
- **الوكيل الضريبي**: مقيَّد للضرائب **غير المباشرة** حتماً؛ لا يكفي القيد لضريبة الشركات وحده [AE-VAT-EXCEPTIONS#p8:L1-L6]
- الممثل القانوني المعيَّن من المحكمة

**المجموعة الضريبية:** الطلب من المخوَّل بالتوقيع عن **العضو الممثِّل** حصراً [AE-VAT-EXCEPTIONS#p8:L7-L10]

---

### 3. مقارنة الفئات الأربع

| | الفواتير | الإشعارات الدائنة | الأدلة البديلة للتصدير | تمديد مهلة التصدير |
|---|---|---|---|---|
| **الشرط الجوهري** | سجلات كافية + تبرير معقول لعدم العملية | سجلات كافية + تبرير معقول لعدم العملية | إثبات تعذّر الحصول على المستندات المعيارية + عيّنة مقترحة | ظروف خارجة عن الإرادة أو طبيعة توريد تحول دون التصدير في 90 يوماً |
| **مهلة رد الهيئة** | 45 يوم عمل | 45 يوم عمل | 45 يوم عمل | **25 يوم عمل** (عاجل) |
| **أثر الفوترة الإلكترونية** | ينتهي سريان القرار عند تطبيق النظام | ينتهي سريان القرار عند تطبيق النظام | لا أثر مباشر | لا أثر مباشر |

[AE-VAT-EXCEPTIONS#p13:L6-L9]

---

### 4. تغيير جوهري في أدلة التصدير منذ 15 نوفمبر 2024

- **قبل 15 نوفمبر 2024:** كان يشترط الجمع بين دليل رسمي **ودليل تجاري** معاً [AE-VAT-EXCEPTIONS#p9:L30-L32]
- **من 15 نوفمبر 2024 فصاعداً (لا رجعية):** يكفي الحصول على **إحدى** المجموعات الثلاث [AE-VAT-EXCEPTIONS#p10:L4-L10]:
  - (أ) بيان جمركي + دليل تجاري، أو
  - (ب) شهادة شحن + دليل رسمي، أو
  - (ج) بيان جمركي يُثبت الوضع المعلَّق للرسوم الجمركية

**→ اللجوء للاستثناء الإداري فقط عند تعذّر الحصول على أيٍّ من المجموعات الثلاث** [AE-VAT-EXCEPTIONS#p10:L11-L13]

---

### 5. المواعيد — التمييز بين الاستلام والموافقة وطلب المعلومات

```
تاريخ البدء على البوابة
     │
     ├── 20 يوم عمل → تذكير إلكتروني باستكمال المسودة
     └── 40 يوم عمل → إغلاق تلقائي إذا لم يُقدَّم الطلب
                        [AE-VAT-EXCEPTIONS#p11:L14-L17]

بعد التقديم الكامل للطلب:
     │
     ├── هيئة تطلب معلومات إضافية
     │        └── 40 يوم عمل على مقدِّم الطلب (من تاريخ الطلب)
     │            → إغلاق الطلب إن لم يُرَدّ [AE-VAT-EXCEPTIONS#p12:L20-L22]
     │            → بعد الرد الكامل: تبدأ مهلة الـ 25/45 يوم عمل من جديد
     │
     └── قرار الهيئة:
              ├── تمديد التصدير: 25 يوم عمل
              └── باقي الفئات:  45 يوم عمل
                        [AE-VAT-EXCEPTIONS#p13:L6-L12]
```

> **الاستلام ≠ الموافقة:** تسليم الطلب يُثبت وصوله فقط. الموافقة تصدر بـ**قرار رسمي** يظهر على لوحة التحكم ويُرسَل بالبريد الإلكتروني [AE-VAT-EXCEPTIONS#p12:L13-L16] [AE-VAT-EXCEPTIONS#p13:L18-L21]

---

### 6. شروط استمرار القرار

- **المدة:** 3 سنوات من تاريخ صدور القرار (الافتراضي) [AE-VAT-EXCEPTIONS#p14:L2-L3]
- **الأثر الرجعي:** يجوز طلب سريان يصل إلى 5 سنوات قبل تاريخ التقديم [AE-VAT-EXCEPTIONS#p14:L2-L4]
- **الانتهاء المبكر:** عند تعديل أو إلغاء التشريع الذي يستند إليه القرار [AE-VAT-EXCEPTIONS#p14:L5-L7]
- **الفوترة الإلكترونية:** تنتهي قرارات استثناءات الفواتير والإشعارات الدائنة تلقائياً عند تطبيق نظام الفوترة الإلكترونية على الخاضع [AE-VAT-EXCEPTIONS#p14:L17-L19]
- **التجديد:** بطلب جديد كامل قبل انتهاء القرار الأصلي [AE-VAT-EXCEPTIONS#p14:L10-L12]
- **personal_approval = null:** الدليل لا يُحدِّد شخصاً أو جهةً بعينها تُوقِّع الموافقة؛ القرار مؤسسي من الهيئة [AE-VAT-EXCEPTIONS#p12:L14-L15]

---

### 7. قيم result.json

| الحقل | القيمة | التفسير |
|-------|--------|---------|
| `original_export_window_days` | **90** | أيام تقويمية (النص "90 يوماً" دون قيد "عمل") [AE-VAT-EXCEPTIONS#p9:L19-L20] |
| `draft_reminder_workdays` | **20** | من تاريخ بدء الطلب [AE-VAT-EXCEPTIONS#p11:L15-L16] |
| `draft_close_workdays` | **40** | من تاريخ بدء الطلب [AE-VAT-EXCEPTIONS#p11:L16-L17] |
| `additional_info_workdays` | **40** | من تاريخ طلب الهيئة للمعلومات [AE-VAT-EXCEPTIONS#p12:L20-L22] |
| `export_extension_response_workdays` | **25** | من تقديم الطلب كاملاً [AE-VAT-EXCEPTIONS#p13:L7-L8] |
| `other_response_workdays` | **45** | من تقديم الطلب كاملاً [AE-VAT-EXCEPTIONS#p13:L9-L9] |
| `period_change_uses_exception` | **false** | حُذف من النطاق يونيو 2023 [AE-VAT-EXCEPTIONS#p5:L12-L13] |
| `penalty_waiver_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |
| `refund_in_scope` | **false** | يُرفض الطلب الذي يتضمن استرداداً [AE-VAT-EXCEPTIONS#p15:L8-L10] |
| `export_evidence_change_date` | **2024-11-15** | [AE-VAT-EXCEPTIONS#p9:L29-L30] |
| `personal_approval` | **null** | لا يوجد في الدليل شخص بعينه يوقّع الموافقة |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 21,
    "agent_steps": 24,
    "user_turns": 0,
    "input_tokens": 690474,
    "output_tokens": 13402,
    "total_tokens": 703876,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 22,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 690474,
      "output_tokens": 13402,
      "total_tokens": 703876
    },
    "bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 623527,
      "cache_write_input_tokens": 66923,
      "output_tokens": 13402
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 623527,
      "cache_write_input_tokens": 66923,
      "output_tokens": 13402
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 18113 bytes; SHA-256 `58a13cf99cc715fd25f7275f95397c38a6c2b727f2ea704463b9a68755ee95f3`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3713 bytes; SHA-256 `86f50f56db65312b074347d63098f1ab0b234b49219645a8e09673eefe9efd8f`.
