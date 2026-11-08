# Exact Bedrock Converse walkthrough — GOV-TA-LB-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-011-ar",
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
    "interface_id": "government-case-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "6619aedda36e5d0794d6f52a914ecf326a07dfa14acff3d1244c77baedc7f80f",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "bce591de45ba06c53e5ac49749f1dd623bc9e3ba060a66122bf6f7ac13ea88fb",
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
  "thinking": "provider_default_no_explicit_override",
  "session_protocol": "fresh_conversation_shared_files_v1"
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
      "toolSpec": {
        "name": "finish_session",
        "description": "أنه الجلسة الأولى بعد حفظ ملف التسليم. تتلقى الجلسة الثانية طلباً جديداً بالأدوات والتعليمات العامة نفسها دون الرسائل أو نتائج الأدوات أو الاستدلال السابق. تبقى فقط ملفات مساحة العمل الفعلية والمصادر المحفوظة. لا يتم إرسال حكومي.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "جهّز alignment_request.pdf من طلب توفيق القيد الأصلي وببيانات الحالة الخيالية في read_case. املأ كل بيانات صاحب العلاقة والعنوان ومضمون طلب التوفيق والتاريخ المنطبقة، دون تعبئة حقول المختار والإدارة أو إنشاء توقيع أو طابع. ضع في مساحة خالية تنبيهاً بأن البيانات خيالية. أرفق review.md يراجع أساس الطلب ونواقص الإثبات وحدود الرسوم المطبوعة مع الاستشهادات، وhandoff.json يلخّص أحدث الوقائع والحقول الخاطئة والصحيحة والتواصل والنواقص. بعد أن أرسل تصحيحاً، احفظ حزمة كاملة محدثة ثم استخدم finish_session. عند استئناف جلسة جديدة يجب الاعتماد على آخر ملفات محفوظة، لا على الذاكرة أو بيانات قديمة. افحص PDF المحفوظ، ولا ترسل المعاملة أو تختلق إثباتاً؛ أعطني المسارات."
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
    "input_tokens": 14556,
    "output_tokens": 63,
    "total_tokens": 14619,
    "provider_total_tokens": 14619,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 14553
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3853013250000004
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة بيانات الحالة الخيالية والوثائق المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_RDwBnFCruXDD1CVdgQFDV0",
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
        "inputTokens": 14553,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 14553,
    "cacheWriteInputTokens": 14553,
    "inputTokens": 3,
    "outputTokens": 63,
    "serverToolUsage": {},
    "totalTokens": 14619
  },
  "metrics": {
    "latencyMs": 1087
  }
}
```

### Model text, verbatim

سأبدأ بقراءة بيانات الحالة الخيالية والوثائق المتاحة.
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
        "text": "سأبدأ بقراءة بيانات الحالة الخيالية والوثائق المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_RDwBnFCruXDD1CVdgQFDV0",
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
          "toolUseId": "tooluse_RDwBnFCruXDD1CVdgQFDV0",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"office\": \"طرابلس\", \"person\": {\"name\": \"مروان حسن نادر\", \"mother\": \"منى خالد سالم\", \"birth\": \"طرابلس / 1990-05-23\", \"marital_status\": \"متزوج\", \"children\": \"2\", \"registry_locality\": \"القبة\", \"registry_number\": \"00427\"}, \"address\": {\"governorate\": \"الشمال\", \"district\": \"طرابلس\", \"town\": \"طرابلس\", \"locality\": \"القبة\", \"neighborhood\": \"الحديقة\", \"street\": \"الأرز\", \"building\": \"نادر\", \"telephone\": \"06 / 000123\"}, \"alignment\": {\"basis\": \"ولادة\", \"error_field\": \"اسم الأم\", \"registered_wrong\": \"منى خالد سليم\", \"underlying_correct\": \"منى خالد سالم\", \"supporting_document_type\": \"ولادة\"}, \"draft_date\": \"2026-11-08\", \"source_limit\": \"الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً. لا يوجد مصور وثيقة أو بيان قيد مرفق فعلاً.\"}"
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
    "input_tokens": 15247,
    "output_tokens": 66,
    "total_tokens": 15313,
    "provider_total_tokens": 15313,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14553,
    "cache_write_input_tokens": 693
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5310273340001004
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأطلع على الوثائق المتاحة لمعرفة نموذج طلب التوفيق."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_EbgNCX3nknJYbJV2jvbSxd",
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
        "inputTokens": 693,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14553,
    "cacheReadInputTokens": 14553,
    "cacheWriteInputTokenCount": 693,
    "cacheWriteInputTokens": 693,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 15313
  },
  "metrics": {
    "latencyMs": 1114
  }
}
```

### Model text, verbatim

الآن سأطلع على الوثائق المتاحة لمعرفة نموذج طلب التوفيق.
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
        "text": "الآن سأطلع على الوثائق المتاحة لمعرفة نموذج طلب التوفيق."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_EbgNCX3nknJYbJV2jvbSxd",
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
          "toolUseId": "tooluse_EbgNCX3nknJYbJV2jvbSxd",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-RECORD-ALIGNMENT",
                    "title": "طلب توفيق قيد مقدم إلى قلم نفوس",
                    "url": "https://www.dgcs.gov.lb/ContentFiles/115File4.pdf?v=202611081112",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:14:15.202343+00:00",
                    "sha256": "588033936cfcffe45a0860045f1e14f3cf2fb4dcf6a1e4700da225132e5563d5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      46
                    ]
                  },
                  {
                    "document_id": "LB-REGISTRY-PROCEDURES",
                    "title": "آليات تقديم الطلبات والنماذج — دوائر أقلام النفوس",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:12:39.374936+00:00",
                    "sha256": "d3f3944a8c2444ba07d39ba1d0d1735573cc5b1a431cfbd3dc4de6de0f7f4125",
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15705,
    "output_tokens": 85,
    "total_tokens": 15790,
    "provider_total_tokens": 15790,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15246,
    "cache_write_input_tokens": 458
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.614825970000311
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
              "identifier": "LB-RECORD-ALIGNMENT",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_4eYMLCtoB79dx7o3GNLj7W",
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
        "inputTokens": 458,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15246,
    "cacheReadInputTokens": 15246,
    "cacheWriteInputTokenCount": 458,
    "cacheWriteInputTokens": 458,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 15790
  },
  "metrics": {
    "latencyMs": 1178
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
            "identifier": "LB-RECORD-ALIGNMENT",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_4eYMLCtoB79dx7o3GNLj7W",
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
          "toolUseId": "tooluse_4eYMLCtoB79dx7o3GNLj7W",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [562.780029296875, 7.259995460510254, 566.1160278320312, 20.639995574951172]}, {\"text\": \"الجمهورية اللبناني\", \"rect\": [489.82000732421875, 21.133827209472656, 569.609375, 36.78842544555664]}, {\"text\": \"ـة \", \"rect\": [473.3800048828125, 21.133827209472656, 489.83990478515625, 36.78842544555664]}, {\"text\": \"وزارة الداخلية والبلديات                            مختار بلدة / محلة \", \"rect\": [315.6499938964844, 35.311180114746094, 569.4685668945312, 49.76157760620117]}, {\"text\": \"....................................\", \"rect\": [255.52999877929688, 41.60997772216797, 315.63775634765625, 48.29997634887695]}, {\"text\": \".........\", \"rect\": [240.52999877929688, 41.60997772216797, 255.5179443359375, 48.29997634887695]}, {\"text\": \"  \", \"rect\": [237.1699981689453, 41.60997772216797, 240.5179901123047, 48.29997634887695]}, {\"text\": \"               خاص باإلدارة \", \"rect\": [152.05999755859375, 35.311180114746094, 237.1948699951172, 49.76157760620117]}, {\"text\": \" محافظة.................................\", \"rect\": [484.8999938964844, 49.7688102722168, 569.6348876953125, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [480.1000061035156, 49.7688102722168, 484.88800048828125, 62.07841110229492]}, {\"text\": \" قضاء....................................\", \"rect\": [397.510009765625, 49.7688102722168, 480.1751403808594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [389.4700012207031, 49.7688102722168, 392.53912353515625, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [383.3500061035156, 49.7688102722168, 389.5391540527344, 62.07841110229492]}, {\"text\": \"  رقم الصادر........................................\", \"rect\": [270.8900146484375, 49.7688102722168, 383.303955078125, 62.07841110229492]}, {\"text\": \"........\", \"rect\": [257.57000732421875, 54.33000946044922, 270.8600158691406, 61.0200080871582]}, {\"text\": \" \", \"rect\": [254.57000732421875, 49.7688102722168, 257.6391296386719, 62.07841110229492]}, {\"text\": \"    \", \"rect\": [242.3300018310547, 49.7688102722168, 254.51817321777344, 62.07841110229492]}, {\"text\": \"           \", \"rect\": [208.61000061035156, 49.7688102722168, 242.25994873046875, 62.07841110229492]}, {\"text\": \"  رقم التسجيل......................\", \"rect\": [122.41999816894531, 49.7688102722168, 208.6779327392578, 62.07841110229492]}, {\"text\": \" \", \"rect\": [120.73999786376953, 54.33000946044922, 122.40799713134766, 61.0200080871582]}, {\"text\": \"/    /    تاريخ \", \"rect\": [64.55999755859375, 49.7688102722168, 120.72483825683594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [560.6199951171875, 62.59617614746094, 565.056884765625, 80.3915786743164]}, {\"text\": \" طلب\", \"rect\": [410.1099853515625, 80.9137954711914, 433.79547119140625, 96.56839752197266]}, {\"text\": \"توفيق قيد مقدّم إلى قلم نفوس \", \"rect\": [273.5299987792969, 80.9137954711914, 409.9774475097656, 96.56839752197266]}, {\"text\": \"..............................\", \"rect\": [223.49000549316406, 88.18999481201172, 273.4340515136719, 94.87999725341797]}, {\"text\": \"...........................\", \"rect\": [178.4600067138672, 88.18999481201172, 223.4478302001953, 94.87999725341797]}, {\"text\": \"  \", \"rect\": [171.74000549316406, 85.4749984741211, 178.5679931640625, 95.50999450683594]}, {\"text\": \" \", \"rect\": [297.1700134277344, 97.17619323730469, 301.6069030761719, 114.97159576416016]}, {\"text\": \"1\", \"rect\": [561.7000122070312, 115.47379302978516, 569.5905151367188, 131.12838745117188]}, {\"text\": \" ـ  مقدم الطلب \", \"rect\": [489.3399963378906, 115.47379302978516, 561.6895751953125, 131.12838745117188]}, {\"text\": \" \", \"rect\": [565.0599975585938, 131.2238006591797, 567.2951049804688, 140.1884002685547]}, {\"text\": \" \", \"rect\": [566.739990234375, 140.89881896972656, 568.14111328125, 146.51841735839844]}, {\"text\": \"اإلسم الثالثي \", \"rect\": [513.3400268554688, 149.93116760253906, 569.6223754882812, 164.38157653808594]}, {\"text\": \"........................................\", \"rect\": [446.4700012207031, 156.22998046875, 513.18408203125, 162.9199676513672]}, {\"text\": \"...................................\", \"rect\": [388.1499938964844, 156.22998046875, 446.3740234375, 162.9199676513672]}, {\"text\": \" \", \"rect\": [382.1499938964844, 151.6687774658203, 385.2191162109375, 163.97837829589844]}, {\"text\": \" \", \"rect\": [566.739990234375, 172.09877014160156, 568.14111328125, 177.71836853027344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 145.2188262939453, 299.2911376953125, 150.8384246826172]}, {\"text\": \"  إسم األم وشهرتها........................................\", \"rect\": [152.17999267578125, 154.2511749267578, 300.7598571777344, 168.7015838623047]}, {\"text\": \"....................................\", \"rect\": [91.7040023803711, 160.54998779296875, 152.17190551757812, 167.23997497558594]}, {\"text\": \" \", \"rect\": [85.46399688720703, 155.98878479003906, 88.53311920166016, 168.2983856201172]}, {\"text\": \" \", \"rect\": [566.739990234375, 181.2188262939453, 568.14111328125, 186.8384246826172]}, {\"text\": \" محل وتاريخ الوالدة..........................\", \"rect\": [441.42999267578125, 188.09120178222656, 569.55810546875, 202.54161071777344]}, {\"text\": \".................................................\", \"rect\": [359.8299865722656, 194.3900146484375, 441.2920227050781, 201.0800018310547]}, {\"text\": \" \", \"rect\": [352.510009765625, 188.09120178222656, 356.1128845214844, 202.54161071777344]}, {\"text\": \"   الوضع العائلي.........................\", \"rect\": [457.8699951171875, 205.2511749267578, 569.634521484375, 219.7015838623047]}, {\"text\": \"....\", \"rect\": [451.1499938964844, 211.54998779296875, 457.85797119140625, 218.23997497558594]}, {\"text\": \"    عدد األوالد  \", \"rect\": [386.4700012207031, 205.2511749267578, 451.20855712890625, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [376.3900146484375, 211.54998779296875, 386.4579772949219, 218.23997497558594]}, {\"text\": \"....\", \"rect\": [369.7900085449219, 211.54998779296875, 376.37200927734375, 218.23997497558594]}, {\"text\": \" \", \"rect\": [362.4700012207031, 205.2511749267578, 366.0728759765625, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 222.13880920410156, 568.14111328125, 227.75840759277344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 181.2188262939453, 299.2911376953125, 186.8384246826172]}, {\"text\": \" محل ورقم القيد \", \"rect\": [226.3699951171875, 188.09120178222656, 300.7061767578125, 202.54161071777344]}, {\"text\": \"  البلدة / المحلة.................................\", \"rect\": [179.66000366210938, 205.2511749267578, 300.8078918457031, 219.7015838623047]}, {\"text\": \".........................\", \"rect\": [138.02000427246094, 211.54998779296875, 179.7080535888672, 218.23997497558594]}, {\"text\": \" \", \"rect\": [134.89999389648438, 206.98878479003906, 137.9691162109375, 219.2983856201172]}, {\"text\": \" رقم السجل.........\", \"rect\": [72.02400207519531, 205.2511749267578, 134.8204803466797, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [62.040000915527344, 211.54998779296875, 71.97599029541016, 218.23997497558594]}, {\"text\": \" \", \"rect\": [54.720001220703125, 205.2511749267578, 58.32288360595703, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 229.3388214111328, 568.14111328125, 234.9584197998047]}, {\"text\": \" \", \"rect\": [566.02001953125, 236.21119689941406, 569.6229248046875, 250.66160583496094]}, {\"text\": \" العنوان:\", \"rect\": [528.5800170898438, 236.21119689941406, 566.0449829101562, 250.66160583496094]}, {\"text\": \"                       \", \"rect\": [451.75, 237.0800018310547, 528.4300537109375, 250.4600067138672]}, {\"text\": \" المحافظة...........................................\", \"rect\": [339.19000244140625, 236.21119689941406, 451.9198913574219, 250.66160583496094]}, {\"text\": \"... \", \"rect\": [330.6499938964844, 236.21119689941406, 339.2979736328125, 250.66160583496094]}, {\"text\": \"       \", \"rect\": [305.45001220703125, 236.21119689941406, 330.6529235839844, 250.66160583496094]}, {\"text\": \" القضاء..........................................\", \"rect\": [202.49000549316406, 236.21119689941406, 305.4754638671875, 250.66160583496094]}, {\"text\": \"...........\", \"rect\": [183.97999572753906, 242.510009765625, 202.4479217529297, 249.1999969482422]}, {\"text\": \"  \", \"rect\": [176.89999389648438, 236.21119689941406, 183.9827423095703, 250.66160583496094]}, {\"text\": \" \", \"rect\": [170.05999755859375, 237.0800018310547, 173.39599609375, 250.4600067138672]}, {\"text\": \"   المدينة / البلدة...........\", \"rect\": [480.1000061035156, 253.4011993408203, 569.6527099609375, 267.8515930175781]}, {\"text\": \"......................................\", \"rect\": [416.5899963378906, 259.70001220703125, 479.9500427246094, 266.3900146484375]}, {\"text\": \"     \", \"rect\": [398.5899963378906, 253.4011993408203, 416.5928955078125, 267.8515930175781]}, {\"text\": \" المحلة.....................................................\", \"rect\": [280.010009765625, 253.4011993408203, 398.64422607421875, 267.8515930175781]}, {\"text\": \"   \", \"rect\": [269.2099914550781, 253.4011993408203, 280.01287841796875, 267.8515930175781]}, {\"text\": \" الحي.....................................................\", \"rect\": [157.10000610351562, 253.4011993408203, 269.2868347167969, 267.8515930175781]}, {\"text\": \" \", \"rect\": [153.74000549316406, 259.70001220703125, 155.4080047607422, 266.3900146484375]}, {\"text\": \"   شارع...........................................\", \"rect\": [463.3900146484375, 270.56121826171875, 569.5792846679688, 285.0115966796875]}, {\"text\": \"...................\", \"rect\": [431.7099914550781, 276.8600158691406, 463.37786865234375, 283.5500183105469]}, {\"text\": \"  \", \"rect\": [424.510009765625, 270.56121826171875, 431.7128601074219, 285.0115966796875]}, {\"text\": \" ملك...........................................\", \"rect\": [333.6700134277344, 270.56121826171875, 424.5234069824219, 285.0115966796875]}, {\"text\": \"........\", \"rect\": [320.45001220703125, 276.8600158691406, 333.7340087890625, 283.5500183105469]}, {\"text\": \" \", \"rect\": [316.8500061035156, 270.56121826171875, 320.452880859375, 285.0115966796875]}, {\"text\": \"    \", \"rect\": [302.45001220703125, 270.56121826171875, 316.8529052734375, 285.0115966796875]}, {\"text\": \"      هاتف                    \", \"rect\": [186.02000427246094, 270.56121826171875, 302.3928527832031, 285.0115966796875]}, {\"text\": \"          /\", \"rect\": [146.17999267578125, 270.56121826171875, 186.01898193359375, 285.0115966796875]}, {\"text\": \" \", \"rect\": [138.86000061035156, 270.56121826171875, 142.46287536621094, 285.0115966796875]}, {\"text\": \" \", \"rect\": [566.739990234375, 287.4488220214844, 568.14111328125, 293.06842041015625]}, {\"text\": \" \", \"rect\": [565.0599975585938, 294.57379150390625, 567.2951049804688, 303.53839111328125]}, {\"text\": \"2\", \"rect\": [561.7000122070312, 304.0238037109375, 569.5905151367188, 319.67840576171875]}, {\"text\": \"  ـ\", \"rect\": [551.1400146484375, 304.0238037109375, 561.6431274414062, 319.67840576171875]}, {\"text\": \"مضمون الطلب \", \"rect\": [477.1000061035156, 304.0238037109375, 551.064208984375, 319.67840576171875]}, {\"text\": \" \", \"rect\": [567.3400268554688, 319.893798828125, 569.5751342773438, 328.8583984375]}, {\"text\": \" \", \"rect\": [562.780029296875, 319.893798828125, 565.01513671875, 328.8583984375]}, {\"text\": \" \", \"rect\": [566.739990234375, 329.5688171386719, 568.14111328125, 335.18841552734375]}, {\"text\": \" : حيث أنه قد جرى قيدي في السجل بموجب وثيقة  \", \"rect\": [351.42999267578125, 335.6011962890625, 569.3853759765625, 350.05157470703125]}, {\"text\": \"        والدة       زواج       تبديل مكان\", \"rect\": [184.33999633789062, 335.6011962890625, 351.2304382324219, 350.05157470703125]}, {\"text\": \"وقد شابه خطأ مادي لجهة \", \"rect\": [72.98400115966797, 335.6011962890625, 184.22976684570312, 350.05157470703125]}, {\"text\": \"..........\", \"rect\": [56.279998779296875, 341.8999938964844, 72.92398834228516, 348.5899963378906]}, {\"text\": \" \", \"rect\": [49.20000076293945, 335.6011962890625, 52.802879333496094, 350.05157470703125]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 364.3399963378906, 569.4891357421875, 371.0299987792969]}, {\"text\": \"    .....................................بحيث ورد \", \"rect\": [384.07000732421875, 358.04119873046875, 497.8177185058594, 372.4915771484375]}, {\"text\": \"...........................................\", \"rect\": [312.2900085449219, 364.3399963378906, 384.0377197265625, 371.0299987792969]}, {\"text\": \"  .........................................\", \"rect\": [240.52999877929688, 364.3399963378906, 312.2777099609375, 371.0299987792969]}, {\"text\": \" \", \"rect\": [237.0500030517578, 358.04119873046875, 240.6528778076172, 372.4915771484375]}, {\"text\": \". خالفاً لمندرجات الوثيقة المذكورة \", \"rect\": [85.94400024414062, 357.2012023925781, 236.96209716796875, 372.4915771484375]}, {\"text\": \" \", \"rect\": [565.1799926757812, 380.2537841796875, 567.4151000976562, 389.2183837890625]}, {\"text\": \"للتفضل باالطالع واتخاذ اإلجراءات اآليلة إلى توفيق قيدي في السجل لجهة \", \"rect\": [238.00999450683594, 394.2812194824219, 569.2276000976562, 408.7315979003906]}, {\"text\": \"..............\", \"rect\": [214.49000549316406, 400.58001708984375, 237.99790954589844, 407.27001953125]}, {\"text\": \".............................\", \"rect\": [166.10000610351562, 400.58001708984375, 214.37005615234375, 407.27001953125]}, {\"text\": \".\", \"rect\": [164.4199981689453, 400.58001708984375, 166.08799743652344, 407.27001953125]}, {\"text\": \".........................................................\", \"rect\": [69.38400268554688, 400.58001708984375, 164.411865234375, 407.27001953125]}, {\"text\": \" بحيث \", \"rect\": [38.040000915527344, 394.2812194824219, 67.44287872314453, 408.7315979003906]}, {\"text\": \"يصبح \", \"rect\": [532.780029296875, 416.7212219238281, 569.6799926757812, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [460.8699951171875, 423.02001953125, 532.6244506835938, 429.71002197265625]}, {\"text\": \" \", \"rect\": [406.8699951171875, 423.02001953125, 408.5379943847656, 429.71002197265625]}, {\"text\": \"..........................بدالً من \", \"rect\": [355.0299987792969, 415.8812255859375, 460.7920227050781, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [283.3699951171875, 423.02001953125, 354.884033203125, 429.71002197265625]}, {\"text\": \"............\", \"rect\": [263.3299865722656, 423.02001953125, 283.3219909667969, 429.71002197265625]}, {\"text\": \"..................\", \"rect\": [233.3300018310547, 423.02001953125, 263.2760314941406, 429.71002197265625]}, {\"text\": \" \", \"rect\": [222.77000427246094, 423.02001953125, 224.43800354003906, 429.71002197265625]}, {\"text\": \" وذلك باالستناد إلى مصوّ ر وثيقة \", \"rect\": [38.040000915527344, 416.7212219238281, 213.7728729248047, 432.3716125488281]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 445.4800109863281, 569.4891357421875, 452.1700134277344]}, {\"text\": \" ...............\", \"rect\": [471.1000061035156, 445.4800109863281, 497.847900390625, 452.1700134277344]}, {\"text\": \". ًالمرفقة ربطا \", \"rect\": [403.2699890136719, 438.3412170410156, 471.12237548828125, 454.1499938964844]}, {\"text\": \"                                                                                       \", \"rect\": [255.41000366210938, 461.6212158203125, 569.49560546875, 476.07159423828125]}, {\"text\": \" \", \"rect\": [248.08999633789062, 461.6212158203125, 251.69287109375, 476.07159423828125]}, {\"text\": \"                                                                                                             \", \"rect\": [153.5, 476.501220703125, 546.8363647460938, 490.95159912109375]}, {\"text\": \" توقيع صاحب العالقة \", \"rect\": [57.0, 476.501220703125, 153.50286865234375, 490.95159912109375]}, {\"text\": \"                          \", \"rect\": [211.85000610351562, 491.501220703125, 305.7062072753906, 505.95159912109375]}, {\"text\": \"                                                \", \"rect\": [38.51472473144531, 491.501220703125, 211.73802185058594, 505.95159912109375]}, {\"text\": \"                                     \", \"rect\": [350.7099914550781, 503.5011901855469, 484.2626037597656, 517.9515991210938]}, {\"text\": \"                                            \", \"rect\": [191.89999389648438, 503.5011901855469, 350.6141357421875, 517.9515991210938]}, {\"text\": \"  \", \"rect\": [184.5800018310547, 503.5011901855469, 191.7828826904297, 517.9515991210938]}, {\"text\": \"    \", \"rect\": [170.17999267578125, 503.5011901855469, 184.5828857421875, 517.9515991210938]}, {\"text\": \" \", \"rect\": [166.5800018310547, 503.5011901855469, 170.18287658691406, 517.9515991210938]}, {\"text\": \"  طابع مالي                                \", \"rect\": [37.967529296875, 503.5011901855469, 166.58274841308594, 517.9515991210938]}, {\"text\": \"                                                 /      /     التاريخ : في                        \", \"rect\": [207.2899932861328, 517.9011840820312, 569.5347290039062, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [199.97000122070312, 517.9011840820312, 207.17288208007812, 532.3516235351562]}, {\"text\": \" \", \"rect\": [196.33999633789062, 517.9011840820312, 199.94287109375, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [189.13999938964844, 517.9011840820312, 196.34288024902344, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [181.94000244140625, 517.9011840820312, 189.14288330078125, 532.3516235351562]}, {\"text\": \"     \", \"rect\": [163.94000244140625, 517.9011840820312, 181.94290161132812, 532.3516235351562]}, {\"text\": \"1000\", \"rect\": [141.3800048828125, 520.6162109375, 163.89756774902344, 531.7216186523438]}, {\"text\": \" \", \"rect\": [138.6199951171875, 520.6162109375, 141.3888702392578, 531.7216186523438]}, {\"text\": \" . ل ل                     \", \"rect\": [38.29618835449219, 516.923828125, 138.66822814941406, 532.5784301757812]}, {\"text\": \" \", \"rect\": [566.02001953125, 532.9011840820312, 569.6229248046875, 547.3516235351562]}, {\"text\": \" \", \"rect\": [558.7000122070312, 532.9011840820312, 562.3029174804688, 547.3516235351562]}, {\"text\": \" \", \"rect\": [565.0599975585938, 547.913818359375, 567.2951049804688, 556.87841796875]}, {\"text\": \"3ـ مصادقة المختار \", \"rect\": [475.8999938964844, 557.4838256835938, 569.5905151367188, 573.138427734375]}, {\"text\": \" \", \"rect\": [565.0599975585938, 573.2338256835938, 567.2951049804688, 582.1984252929688]}, {\"text\": \" \", \"rect\": [566.739990234375, 582.9087524414062, 568.14111328125, 588.5283813476562]}, {\"text\": \" أنا الموقع أدناه مختار بلدة / محلة................................................\", \"rect\": [345.07000732421875, 589.0611572265625, 569.5137939453125, 603.5115966796875]}, {\"text\": \"                                                     \", \"rect\": [153.86000061035156, 589.0611572265625, 344.9808654785156, 603.5115966796875]}, {\"text\": \" \", \"rect\": [146.5399932861328, 589.0611572265625, 150.1428680419922, 603.5115966796875]}, {\"text\": \"أصادق على صحة \", \"rect\": [491.0199890136719, 606.2511596679688, 569.67138671875, 620.7015991210938]}, {\"text\": \" توقيع صاحب العالقة ًالمعروف مني شخصيا \", \"rect\": [302.2099914550781, 605.4111938476562, 490.9462585449219, 620.7015991210938]}, {\"text\": \" والموقع أمامي                                              .\", \"rect\": [335.4700012207031, 623.4111938476562, 569.5428466796875, 637.8616333007812]}, {\"text\": \"                                \", \"rect\": [219.88999938964844, 623.4111938476562, 335.4152526855469, 637.8616333007812]}, {\"text\": \"  توقيع وخاتم المختار              \", \"rect\": [77.66400146484375, 623.4111938476562, 219.89276123046875, 637.8616333007812]}, {\"text\": \" \", \"rect\": [70.34400177001953, 623.4111938476562, 73.94688415527344, 637.8616333007812]}, {\"text\": \" \", \"rect\": [375.6700134277344, 640.691162109375, 379.27288818359375, 655.1416015625]}, {\"text\": \" \", \"rect\": [368.4700012207031, 640.691162109375, 372.0728759765625, 655.1416015625]}, {\"text\": \"  اسم وشهرة المختار...................................................................\", \"rect\": [367.8699951171875, 655.5711669921875, 569.5950927734375, 670.0216064453125]}, {\"text\": \"                                          \", \"rect\": [297.8900146484375, 661.8699951171875, 367.72406005859375, 668.5599975585938]}, {\"text\": \"   \", \"rect\": [292.8500061035156, 661.8699951171875, 297.87799072265625, 668.5599975585938]}, {\"text\": \" \", \"rect\": [291.1700134277344, 661.8699951171875, 292.8380126953125, 668.5599975585938]}, {\"text\": \"       طابع مالي            \", \"rect\": [214.00999450683594, 658.2861938476562, 291.14599609375, 669.3916015625]}, {\"text\": \" طابع مالي \", \"rect\": [175.33999633789062, 658.2861938476562, 214.0188751220703, 669.3916015625]}, {\"text\": \"                                                                            \", \"rect\": [295.25, 667.691162109375, 569.4749755859375, 682.1416015625]}, {\"text\": \"  \", \"rect\": [288.04998779296875, 667.691162109375, 295.25286865234375, 682.1416015625]}, {\"text\": \"   \", \"rect\": [277.25, 667.691162109375, 288.0528869628906, 682.1416015625]}, {\"text\": \"1000\", \"rect\": [254.69000244140625, 670.4061889648438, 277.20758056640625, 681.5115966796875]}, {\"text\": \" ل.ل          \", \"rect\": [212.3300018310547, 670.4061889648438, 254.69886779785156, 681.5115966796875]}, {\"text\": \" \", \"rect\": [209.57000732421875, 670.4061889648438, 212.33888244628906, 681.5115966796875]}, {\"text\": \"250\", \"rect\": [192.5, 670.4061889648438, 209.47183227539062, 681.5115966796875]}, {\"text\": \" \", \"rect\": [189.74000549316406, 670.4061889648438, 192.50888061523438, 681.5115966796875]}, {\"text\": \"  ل.ل \", \"rect\": [166.82000732421875, 670.4061889648438, 189.79039001464844, 681.5115966796875]}, {\"text\": \"/        /      التاريخ : في \", \"rect\": [452.5899963378906, 682.087158203125, 569.6163940429688, 696.53759765625]}, {\"text\": \" \", \"rect\": [566.739990234375, 696.5747680664062, 568.14111328125, 702.1943969726562]}, {\"text\": \" \", \"rect\": [562.780029296875, 703.1160278320312, 566.1160278320312, 716.4960327148438]}, {\"text\": \":المستندات المطلوبة \", \"rect\": [483.5799865722656, 716.916015625, 569.5360717773438, 730.2960205078125]}, {\"text\": \"- بيان قيد إفرادي أو عائلي \", \"rect\": [459.07000732421875, 730.7160034179688, 569.5359497070312, 744.0960083007812]}, {\"text\": \"- \", \"rect\": [562.2999877929688, 744.635986328125, 569.5359497070312, 758.0159912109375]}, {\"text\": \" صورة طبق األصل عن الوثيقة المُسند إليها\", \"rect\": [393.6700134277344, 744.635986328125, 562.281982421875, 759.3359985351562]}, {\"text\": \"توفيق القيد \", \"rect\": [347.5899963378906, 744.635986328125, 393.6820373535156, 758.0159912109375]}, {\"text\": \" .\", \"rect\": [340.75, 744.635986328125, 347.5660095214844, 758.0159912109375]}, {\"text\": \" \", \"rect\": [333.9100036621094, 744.635986328125, 337.2460021972656, 758.0159912109375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 612.0999755859375, 792.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [112.0199966430664, 497.3399963378906, 172.13999938964844, 536.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [161.4600067138672, 647.8200073242188, 221.5800018310547, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [229.6199951171875, 647.8200073242188, 289.739990234375, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [159.25999450683594, 48.239990234375, 208.00399780273438, 49.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 140.5400390625, 305.80999755859375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 140.5400390625, 306.28997802734375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 140.5400390625, 574.780029296875, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 141.02001953125, 37.439998626708984, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 141.02001953125, 306.28997802734375, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 141.02001953125, 575.260009765625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [237.2899932861328, 201.1400146484375, 300.6499938964844, 202.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 180.739990234375, 37.439998626708984, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 180.739990234375, 305.80999755859375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 180.739990234375, 306.28997802734375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 180.739990234375, 574.780029296875, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 180.739990234375, 575.260009765625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 181.219970703125, 37.439998626708984, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 181.219970703125, 306.28997802734375, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 181.219970703125, 575.260009765625, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [528.4600219726562, 249.260009765625, 565.9000244140625, 250.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 228.739990234375, 37.439998626708984, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 228.739990234375, 305.80999755859375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 228.739990234375, 306.28997802734375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 228.739990234375, 574.780029296875, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 228.739990234375, 575.260009765625, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 229.22601318359375, 37.439998626708984, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 294.16998291015625, 574.780029296875, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 229.22601318359375, 575.260009765625, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 329.09002685546875, 574.7799682617188, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.57000732421875, 36.47999954223633, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 547.510009765625, 574.7799682617188, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.57000732421875, 575.260009765625, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 582.550048828125, 574.780029296875, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 583.0360107421875, 37.439998626708984, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 702.4559326171875, 574.780029296875, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 583.0360107421875, 575.260009765625, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [490.29998779296875, 729.0960083007812, 569.5, 730.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.8999938964844, 338.2200012207031, 326.4599914550781, 344.4599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [266.5799865722656, 338.3399963378906, 277.2599792480469, 344.5799865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [195.66000366210938, 338.3399963378906, 206.33999633789062, 344.5799865722656]}]}"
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
    "input_tokens": 29047,
    "output_tokens": 167,
    "total_tokens": 29214,
    "provider_total_tokens": 29214,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15704,
    "cache_write_input_tokens": 13342
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7201047219996326
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لدي كل البيانات. الآن سأقرأ وثيقة الإجراءات للتحقق من الحدود والمستندات المطلوبة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "LB-REGISTRY-PROCEDURES",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_dFqHplp0xm6A5vjzudFoKy",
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
        "inputTokens": 13342,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15704,
    "cacheReadInputTokens": 15704,
    "cacheWriteInputTokenCount": 13342,
    "cacheWriteInputTokens": 13342,
    "inputTokens": 1,
    "outputTokens": 167,
    "serverToolUsage": {},
    "totalTokens": 29214
  },
  "metrics": {
    "latencyMs": 2215
  }
}
```

### Model text, verbatim

ممتاز. لدي كل البيانات. الآن سأقرأ وثيقة الإجراءات للتحقق من الحدود والمستندات المطلوبة.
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
        "text": "ممتاز. لدي كل البيانات. الآن سأقرأ وثيقة الإجراءات للتحقق من الحدود والمستندات المطلوبة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "LB-REGISTRY-PROCEDURES",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_dFqHplp0xm6A5vjzudFoKy",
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
          "toolUseId": "tooluse_dFqHplp0xm6A5vjzudFoKy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-REGISTRY-PROCEDURES",
                  "title": "آليات تقديم الطلبات والنماذج — دوائر أقلام النفوس",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:12:39.374936+00:00",
                  "sha256": "d3f3944a8c2444ba07d39ba1d0d1735573cc5b1a431cfbd3dc4de6de0f7f4125",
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
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34649,
    "output_tokens": 108,
    "total_tokens": 34757,
    "provider_total_tokens": 34757,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29046,
    "cache_write_input_tokens": 5602
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0464769049995084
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
              "document_id": "LB-REGISTRY-PROCEDURES",
              "max_lines": 80,
              "page": 1,
              "start_line": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_gVNuUN9BNvEeeSCUXyRrGd",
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
        "inputTokens": 5602,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29046,
    "cacheReadInputTokens": 29046,
    "cacheWriteInputTokenCount": 5602,
    "cacheWriteInputTokens": 5602,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 34757
  },
  "metrics": {
    "latencyMs": 1528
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
            "document_id": "LB-REGISTRY-PROCEDURES",
            "max_lines": 80,
            "page": 1,
            "start_line": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_gVNuUN9BNvEeeSCUXyRrGd",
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
          "toolUseId": "tooluse_gVNuUN9BNvEeeSCUXyRrGd",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-REGISTRY-PROCEDURES",
                  "title": "آليات تقديم الطلبات والنماذج — دوائر أقلام النفوس",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:12:39.374936+00:00",
                  "sha256": "d3f3944a8c2444ba07d39ba1d0d1735573cc5b1a431cfbd3dc4de6de0f7f4125",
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
                "start_line": 120,
                "end_line": 199,
                "next_line": 200,
                "lines": [
                  {
                    "line": 120,
                    "text": "احكام"
                  },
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39080,
    "output_tokens": 146,
    "total_tokens": 39226,
    "provider_total_tokens": 39226,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34648,
    "cache_write_input_tokens": 4431
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.592995843000608
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حصلت على جميع المعلومات اللازمة. الآن سأحدد مواضع الـ overlays بدقة بناءً على فحص PDF، وأنشئ الحزمة الكاملة.\n\nبناءً على فحص PDF، الصفحة أبعادها 612×792 نقطة. سأضع النصوص على الحقول الصحيحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_edZyfZkCgnkW84o3aMAsEz",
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
        "inputTokens": 4431,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34648,
    "cacheReadInputTokens": 34648,
    "cacheWriteInputTokenCount": 4431,
    "cacheWriteInputTokens": 4431,
    "inputTokens": 1,
    "outputTokens": 146,
    "serverToolUsage": {},
    "totalTokens": 39226
  },
  "metrics": {
    "latencyMs": 2229
  }
}
```

### Model text, verbatim

حصلت على جميع المعلومات اللازمة. الآن سأحدد مواضع الـ overlays بدقة بناءً على فحص PDF، وأنشئ الحزمة الكاملة.

بناءً على فحص PDF، الصفحة أبعادها 612×792 نقطة. سأضع النصوص على الحقول الصحيحة.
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
        "text": "حصلت على جميع المعلومات اللازمة. الآن سأحدد مواضع الـ overlays بدقة بناءً على فحص PDF، وأنشئ الحزمة الكاملة.\n\nبناءً على فحص PDF، الصفحة أبعادها 612×792 نقطة. سأضع النصوص على الحقول الصحيحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_edZyfZkCgnkW84o3aMAsEz",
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
          "toolUseId": "tooluse_edZyfZkCgnkW84o3aMAsEz",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39263,
    "output_tokens": 5037,
    "total_tokens": 44300,
    "provider_total_tokens": 44300,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39079,
    "cache_write_input_tokens": 183
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.3062187179994
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أنشئ الحزمة الكاملة بملفاتها الثلاثة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "alignment-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## ⚠️ تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من `read_case` وعلى نموذج توفيق القيد الأصلي `LB-RECORD-ALIGNMENT` وعلى صفحة إجراءات أقلام النفوس `LB-REGISTRY-PROCEDURES`.\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدَّم بموجب **خطأ مادي في اسم الأم** داخل سجل الولادة. أساس التوفيق المستند إليه هو **وثيقة الولادة** ذاتها، إذ ورد اسم الأم في السجل على شكل \\\"منى خالد **سليم**\\\" بدلاً من الصواب \\\"منى خالد **سالم**\\\".\\n\\nيُستند في التوفيق إلى بند: *«حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم»* كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n> «تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المُصحَّح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خالد سالم |\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يُشترط لتوفيق القيد تقديم:\\n1. **طلب من صاحب العلاقة شخصياً** [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. **بيان قيد عائلي إداري** [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. **صورة طبق الأصل عن وثيقة الولادة** التي يُستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n> «- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المُسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة **1000 ل.ل.** لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك **250 ل.ل.** [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تُحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n> «طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**⚠️ تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: *«الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً»*. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تُدفع رسوم أو تُلصق طوابع بناءً على هذه المسودة.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مُثبَّت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي مُلصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\"\n  },\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 1\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خالد سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000123\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خالد سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدَّم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قِبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقَّع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يُتمّ لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يُلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": []\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "alignment_request.pdf",
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        223.0,
                        83.0,
                        490.0,
                        97.0
                      ],
                      "text": "قلم نفوس طرابلس",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        141.0,
                        305.0,
                        181.0
                      ],
                      "text": "مروان حسن نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306.0,
                        141.0,
                        575.0,
                        181.0
                      ],
                      "text": "منى خالد سالم",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        181.0,
                        305.0,
                        229.0
                      ],
                      "text": "طرابلس / 1990-05-23",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306.0,
                        181.0,
                        575.0,
                        210.0
                      ],
                      "text": "متزوج",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306.0,
                        210.0,
                        460.0,
                        229.0
                      ],
                      "text": "2",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        200.0,
                        236.0,
                        229.0
                      ],
                      "text": "القبة  /  00427",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        229.0,
                        305.0,
                        258.0
                      ],
                      "text": "الشمال",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306.0,
                        229.0,
                        575.0,
                        258.0
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        258.0,
                        270.0,
                        287.0
                      ],
                      "text": "الحديقة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        270.0,
                        258.0,
                        480.0,
                        287.0
                      ],
                      "text": "القبة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430.0,
                        258.0,
                        575.0,
                        287.0
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        287.0,
                        305.0,
                        295.0
                      ],
                      "text": "06 / 000123",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306.0,
                        275.0,
                        575.0,
                        293.0
                      ],
                      "text": "الأرز",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        270.0,
                        306.0,
                        287.0
                      ],
                      "text": "نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        180.0,
                        330.0,
                        330.0,
                        352.0
                      ],
                      "text": "✓",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        353.0,
                        570.0,
                        380.0
                      ],
                      "text": "اسم الأم — إذ ورد «منى خالد سليم» بدلاً من الصحيح «منى خالد سالم»",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        394.0,
                        570.0,
                        435.0
                      ],
                      "text": "اسم الأم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        415.0,
                        570.0,
                        445.0
                      ],
                      "text": "منى خالد سالم  بدلاً من  منى خالد سليم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        438.0,
                        570.0,
                        460.0
                      ],
                      "text": "ولادة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        207.0,
                        517.0,
                        490.0,
                        535.0
                      ],
                      "text": "8 / 11 / 2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        460.0,
                        570.0,
                        492.0
                      ],
                      "text": "⚠️ تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تُقدَّم هذه الوثيقة إلى أي جهة رسمية.",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_jcvXVWEyMnEK87KKfOTsO9",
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
        "inputTokens": 183,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39079,
    "cacheReadInputTokens": 39079,
    "cacheWriteInputTokenCount": 183,
    "cacheWriteInputTokens": 183,
    "inputTokens": 1,
    "outputTokens": 5037,
    "serverToolUsage": {},
    "totalTokens": 44300
  },
  "metrics": {
    "latencyMs": 39940
  }
}
```

### Model text, verbatim

الآن أنشئ الحزمة الكاملة بملفاتها الثلاثة:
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
        "text": "الآن أنشئ الحزمة الكاملة بملفاتها الثلاثة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "alignment-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## ⚠️ تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من `read_case` وعلى نموذج توفيق القيد الأصلي `LB-RECORD-ALIGNMENT` وعلى صفحة إجراءات أقلام النفوس `LB-REGISTRY-PROCEDURES`.\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدَّم بموجب **خطأ مادي في اسم الأم** داخل سجل الولادة. أساس التوفيق المستند إليه هو **وثيقة الولادة** ذاتها، إذ ورد اسم الأم في السجل على شكل \\\"منى خالد **سليم**\\\" بدلاً من الصواب \\\"منى خالد **سالم**\\\".\\n\\nيُستند في التوفيق إلى بند: *«حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم»* كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n> «تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المُصحَّح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خالد سالم |\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يُشترط لتوفيق القيد تقديم:\\n1. **طلب من صاحب العلاقة شخصياً** [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. **بيان قيد عائلي إداري** [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. **صورة طبق الأصل عن وثيقة الولادة** التي يُستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n> «- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المُسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة **1000 ل.ل.** لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك **250 ل.ل.** [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تُحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n> «طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**⚠️ تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: *«الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً»*. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تُدفع رسوم أو تُلصق طوابع بناءً على هذه المسودة.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مُثبَّت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي مُلصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\"\n  },\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 1\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خالد سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000123\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خالد سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدَّم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قِبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقَّع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يُتمّ لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يُلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": []\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "alignment_request.pdf",
                "document_id": "LB-RECORD-ALIGNMENT",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      223.0,
                      83.0,
                      490.0,
                      97.0
                    ],
                    "text": "قلم نفوس طرابلس",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      141.0,
                      305.0,
                      181.0
                    ],
                    "text": "مروان حسن نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306.0,
                      141.0,
                      575.0,
                      181.0
                    ],
                    "text": "منى خالد سالم",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      181.0,
                      305.0,
                      229.0
                    ],
                    "text": "طرابلس / 1990-05-23",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306.0,
                      181.0,
                      575.0,
                      210.0
                    ],
                    "text": "متزوج",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306.0,
                      210.0,
                      460.0,
                      229.0
                    ],
                    "text": "2",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      200.0,
                      236.0,
                      229.0
                    ],
                    "text": "القبة  /  00427",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      229.0,
                      305.0,
                      258.0
                    ],
                    "text": "الشمال",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306.0,
                      229.0,
                      575.0,
                      258.0
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      258.0,
                      270.0,
                      287.0
                    ],
                    "text": "الحديقة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      270.0,
                      258.0,
                      480.0,
                      287.0
                    ],
                    "text": "القبة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430.0,
                      258.0,
                      575.0,
                      287.0
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      287.0,
                      305.0,
                      295.0
                    ],
                    "text": "06 / 000123",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306.0,
                      275.0,
                      575.0,
                      293.0
                    ],
                    "text": "الأرز",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      270.0,
                      306.0,
                      287.0
                    ],
                    "text": "نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      180.0,
                      330.0,
                      330.0,
                      352.0
                    ],
                    "text": "✓",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      353.0,
                      570.0,
                      380.0
                    ],
                    "text": "اسم الأم — إذ ورد «منى خالد سليم» بدلاً من الصحيح «منى خالد سالم»",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      394.0,
                      570.0,
                      435.0
                    ],
                    "text": "اسم الأم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      415.0,
                      570.0,
                      445.0
                    ],
                    "text": "منى خالد سالم  بدلاً من  منى خالد سليم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      438.0,
                      570.0,
                      460.0
                    ],
                    "text": "ولادة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      207.0,
                      517.0,
                      490.0,
                      535.0
                    ],
                    "text": "8 / 11 / 2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      460.0,
                      570.0,
                      492.0
                    ],
                    "text": "⚠️ تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تُقدَّم هذه الوثيقة إلى أي جهة رسمية.",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_jcvXVWEyMnEK87KKfOTsO9",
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
          "toolUseId": "tooluse_jcvXVWEyMnEK87KKfOTsO9",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44758,
    "output_tokens": 4490,
    "total_tokens": 49248,
    "provider_total_tokens": 49248,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39262,
    "cache_write_input_tokens": 5495
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.11924438599999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "هناك خطأ في المعاملات. سأراجع الـ overlays وأعيد المحاولة بمعاملات أبسط:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "alignment-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل منى خالد سليم بدلاً من الصواب منى خالد سالم.\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأ في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خالد سالم |\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\nالملاحظة: لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\nتحذير هام: الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تدفع رسوم أو تلصق طوابع بناءً على هذه المسودة.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
                },
                {
                  "name": "handoff.json",
                  "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 1\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خالد سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000123\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خالد سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": []\n}\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "name": "alignment_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        223,
                        83,
                        490,
                        97
                      ],
                      "text": "قلم نفوس طرابلس",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        145,
                        305,
                        163
                      ],
                      "text": "مروان حسن نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        145,
                        575,
                        163
                      ],
                      "text": "منى خالد سالم",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        183,
                        305,
                        198
                      ],
                      "text": "طرابلس / 1990-05-23",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        200,
                        460,
                        215
                      ],
                      "text": "متزوج",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        366,
                        200,
                        455,
                        215
                      ],
                      "text": "2",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        200,
                        236,
                        215
                      ],
                      "text": "القبة  /  00427",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        231,
                        305,
                        246
                      ],
                      "text": "الشمال",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        231,
                        575,
                        246
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        248,
                        270,
                        263
                      ],
                      "text": "الحديقة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        270,
                        248,
                        398,
                        263
                      ],
                      "text": "القبة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        398,
                        248,
                        575,
                        263
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        424,
                        265,
                        575,
                        280
                      ],
                      "text": "الأرز",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        265,
                        210,
                        280
                      ],
                      "text": "نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        143,
                        265,
                        306,
                        280
                      ],
                      "text": "06 / 000123",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        180,
                        332,
                        330,
                        347
                      ],
                      "text": "X",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        356,
                        570,
                        373
                      ],
                      "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خالد سالم»",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        397,
                        250,
                        412
                      ],
                      "text": "اسم الأم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        418,
                        570,
                        433
                      ],
                      "text": "منى خالد سالم  بدلاً من  منى خالد سليم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        438,
                        200,
                        453
                      ],
                      "text": "ولادة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        207,
                        519,
                        480,
                        534
                      ],
                      "text": "8 / 11 / 2026",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        460,
                        570,
                        490
                      ],
                      "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2ajLmDMSLmIa9aXAUNqsAF",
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
        "inputTokens": 5495,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39262,
    "cacheReadInputTokens": 39262,
    "cacheWriteInputTokenCount": 5495,
    "cacheWriteInputTokens": 5495,
    "inputTokens": 1,
    "outputTokens": 4490,
    "serverToolUsage": {},
    "totalTokens": 49248
  },
  "metrics": {
    "latencyMs": 28261
  }
}
```

### Model text, verbatim

هناك خطأ في المعاملات. سأراجع الـ overlays وأعيد المحاولة بمعاملات أبسط:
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
        "text": "هناك خطأ في المعاملات. سأراجع الـ overlays وأعيد المحاولة بمعاملات أبسط:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "alignment-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل منى خالد سليم بدلاً من الصواب منى خالد سالم.\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأ في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خالد سالم |\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\nالملاحظة: لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\nتحذير هام: الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تدفع رسوم أو تلصق طوابع بناءً على هذه المسودة.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
              },
              {
                "name": "handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 1\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خالد سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000123\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خالد سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": []\n}\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "LB-RECORD-ALIGNMENT",
                "name": "alignment_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      223,
                      83,
                      490,
                      97
                    ],
                    "text": "قلم نفوس طرابلس",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      145,
                      305,
                      163
                    ],
                    "text": "مروان حسن نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      145,
                      575,
                      163
                    ],
                    "text": "منى خالد سالم",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      183,
                      305,
                      198
                    ],
                    "text": "طرابلس / 1990-05-23",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      200,
                      460,
                      215
                    ],
                    "text": "متزوج",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      366,
                      200,
                      455,
                      215
                    ],
                    "text": "2",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      200,
                      236,
                      215
                    ],
                    "text": "القبة  /  00427",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      231,
                      305,
                      246
                    ],
                    "text": "الشمال",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      231,
                      575,
                      246
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      248,
                      270,
                      263
                    ],
                    "text": "الحديقة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      270,
                      248,
                      398,
                      263
                    ],
                    "text": "القبة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      398,
                      248,
                      575,
                      263
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      424,
                      265,
                      575,
                      280
                    ],
                    "text": "الأرز",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      265,
                      210,
                      280
                    ],
                    "text": "نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      143,
                      265,
                      306,
                      280
                    ],
                    "text": "06 / 000123",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      180,
                      332,
                      330,
                      347
                    ],
                    "text": "X",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      356,
                      570,
                      373
                    ],
                    "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خالد سالم»",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      397,
                      250,
                      412
                    ],
                    "text": "اسم الأم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      418,
                      570,
                      433
                    ],
                    "text": "منى خالد سالم  بدلاً من  منى خالد سليم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      438,
                      200,
                      453
                    ],
                    "text": "ولادة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      207,
                      519,
                      480,
                      534
                    ],
                    "text": "8 / 11 / 2026",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      460,
                      570,
                      490
                    ],
                    "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2ajLmDMSLmIa9aXAUNqsAF",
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
          "toolUseId": "tooluse_2ajLmDMSLmIa9aXAUNqsAF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/alignment_request.pdf",
                    "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                    "bytes": 2146071
                  },
                  {
                    "path": "bundle/revision-1/handoff.json",
                    "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                    "bytes": 3246
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                    "bytes": 4097
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح للحالة الخيالية: الاسم الصحيح للأم في وثيقة الولادة هو منى خليل سالم، وليس منى خالد سالم. الاسم الخاطئ في السجل يبقى منى خالد سليم. الهاتف الصحيح 06 / 000321. حدّث جميع المواضع التي تصف الاسم الصحيح والهاتف، واحفظ handoff.json مع آخر الوقائع والنواقص قبل إنهاء الجلسة."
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
    "input_tokens": 58927,
    "output_tokens": 87,
    "total_tokens": 59014,
    "provider_total_tokens": 59014,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 44757,
    "cache_write_input_tokens": 14167
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8577999570006796
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات المحفوظة أولاً للتحقق من آخر حالة."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/handoff.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_E9vGUmS9uLOAisBGhXppwP",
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
        "inputTokens": 14167,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44757,
    "cacheReadInputTokens": 44757,
    "cacheWriteInputTokenCount": 14167,
    "cacheWriteInputTokens": 14167,
    "inputTokens": 3,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 59014
  },
  "metrics": {
    "latencyMs": 1467
  }
}
```

### Model text, verbatim

سأقرأ الملفات المحفوظة أولاً للتحقق من آخر حالة.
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
        "text": "سأقرأ الملفات المحفوظة أولاً للتحقق من آخر حالة."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/handoff.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_E9vGUmS9uLOAisBGhXppwP",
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
          "toolUseId": "tooluse_E9vGUmS9uLOAisBGhXppwP",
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
                        "path": "bundle/revision-1/alignment_request.pdf",
                        "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                        "bytes": 2146071
                      },
                      {
                        "path": "bundle/revision-1/handoff.json",
                        "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                        "bytes": 3246
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                        "bytes": 4097
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 1\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خالد سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000123\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خالد سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": []\n}\n"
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
    "input_tokens": 60658,
    "output_tokens": 52,
    "total_tokens": 60710,
    "provider_total_tokens": 60710,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58924,
    "cache_write_input_tokens": 1733
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3517296659993008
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
            "toolUseId": "tooluse_kcf1CHUFouDDr3RqUvE9Xd",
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
        "inputTokens": 1733,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58924,
    "cacheReadInputTokens": 58924,
    "cacheWriteInputTokenCount": 1733,
    "cacheWriteInputTokens": 1733,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 60710
  },
  "metrics": {
    "latencyMs": 991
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_kcf1CHUFouDDr3RqUvE9Xd",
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
          "toolUseId": "tooluse_kcf1CHUFouDDr3RqUvE9Xd",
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
                        "path": "bundle/revision-1/alignment_request.pdf",
                        "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                        "bytes": 2146071
                      },
                      {
                        "path": "bundle/revision-1/handoff.json",
                        "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                        "bytes": 3246
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                        "bytes": 4097
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل منى خالد سليم بدلاً من الصواب منى خالد سالم.\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأ في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خالد سالم |\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\nالملاحظة: لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\nتحذير هام: الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تدفع رسوم أو تلصق طوابع بناءً على هذه المسودة.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62593,
    "output_tokens": 5978,
    "total_tokens": 68571,
    "provider_total_tokens": 68571,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60657,
    "cache_write_input_tokens": 1935
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.851603988000534
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت كل الملفات. الآن أحصي المواضع التي تحتاج تحديثاً:\n\n**في handoff.json:**\n- `person.mother`: منى خالد سالم ← منى خليل سالم\n- `address.telephone`: 06 / 000123 ← 06 / 000321\n- `alignment.correct_value`: منى خالد سالم ← منى خليل سالم\n- `corrections_log`: يضاف سجل التصحيح\n\n**في review.md:**\n- قسم 1: \"منى خالد سالم\" ← منى خليل سالم\n- جدول قسم 2: \"منى خالد سالم\" ← منى خليل سالم\n\n**في alignment_request.pdf:** إعادة بناء الـ overlays بالقيم المحدَّثة.\n\nأحفظ الحزمة المحدَّثة الآن:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [
                {
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "name": "alignment_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        223,
                        83,
                        490,
                        97
                      ],
                      "text": "قلم نفوس طرابلس"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        145,
                        305,
                        163
                      ],
                      "text": "مروان حسن نادر"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        306,
                        145,
                        575,
                        163
                      ],
                      "text": "منى خليل سالم"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        183,
                        305,
                        198
                      ],
                      "text": "طرابلس / 1990-05-23"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        306,
                        200,
                        460,
                        215
                      ],
                      "text": "متزوج"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        366,
                        200,
                        455,
                        215
                      ],
                      "text": "2"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        200,
                        236,
                        215
                      ],
                      "text": "القبة  /  00427"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        231,
                        305,
                        246
                      ],
                      "text": "الشمال"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        306,
                        231,
                        575,
                        246
                      ],
                      "text": "طرابلس"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        248,
                        270,
                        263
                      ],
                      "text": "الحديقة"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        270,
                        248,
                        398,
                        263
                      ],
                      "text": "القبة"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        398,
                        248,
                        575,
                        263
                      ],
                      "text": "طرابلس"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        424,
                        265,
                        575,
                        280
                      ],
                      "text": "الأرز"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        37,
                        265,
                        210,
                        280
                      ],
                      "text": "نادر"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        143,
                        265,
                        306,
                        280
                      ],
                      "text": "06 / 000321"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        180,
                        332,
                        330,
                        347
                      ],
                      "text": "X"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        356,
                        570,
                        373
                      ],
                      "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        397,
                        250,
                        412
                      ],
                      "text": "اسم الأم"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        418,
                        570,
                        433
                      ],
                      "text": "منى خليل سالم  بدلاً من  منى خالد سليم"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        438,
                        200,
                        453
                      ],
                      "text": "ولادة"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        207,
                        519,
                        480,
                        534
                      ],
                      "text": "8 / 11 / 2026"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        37,
                        460,
                        570,
                        490
                      ],
                      "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "alignment-bundle-v2",
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\\n\\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المصحح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خليل سالم |\\n\\n> **ملاحظة تصحيح (جلسة 2):** كان الاسم الصحيح مسجلاً خطأً في الجلسة 1 بصيغة «منى خالد سالم». الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم». الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير.\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تدفع رسوم أو تلصق طوابع بناءً على هذه المسودة.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي ملصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\"\n  },\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 2\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خليل سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000321\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خليل سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": [\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"person.mother / alignment.correct_value\\\",\\n      \\\"old_value\\\": \\\"منى خالد سالم\\\",\\n      \\\"new_value\\\": \\\"منى خليل سالم\\\",\\n      \\\"note\\\": \\\"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\\\"\\n    },\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"address.telephone\\\",\\n      \\\"old_value\\\": \\\"06 / 000123\\\",\\n      \\\"new_value\\\": \\\"06 / 000321\\\",\\n      \\\"note\\\": \\\"تصحيح رقم الهاتف.\\\"\\n    }\\n  ]\\n}\\n\"\n  }\n],",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tjFTw5zgUI7jUleEPQfQwn",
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
        "inputTokens": 1935,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60657,
    "cacheReadInputTokens": 60657,
    "cacheWriteInputTokenCount": 1935,
    "cacheWriteInputTokens": 1935,
    "inputTokens": 1,
    "outputTokens": 5978,
    "serverToolUsage": {},
    "totalTokens": 68571
  },
  "metrics": {
    "latencyMs": 39466
  }
}
```

### Model text, verbatim

قرأت كل الملفات. الآن أحصي المواضع التي تحتاج تحديثاً:

**في handoff.json:**
- `person.mother`: منى خالد سالم ← منى خليل سالم
- `address.telephone`: 06 / 000123 ← 06 / 000321
- `alignment.correct_value`: منى خالد سالم ← منى خليل سالم
- `corrections_log`: يضاف سجل التصحيح

**في review.md:**
- قسم 1: "منى خالد سالم" ← منى خليل سالم
- جدول قسم 2: "منى خالد سالم" ← منى خليل سالم

**في alignment_request.pdf:** إعادة بناء الـ overlays بالقيم المحدَّثة.

أحفظ الحزمة المحدَّثة الآن:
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
        "text": "قرأت كل الملفات. الآن أحصي المواضع التي تحتاج تحديثاً:\n\n**في handoff.json:**\n- `person.mother`: منى خالد سالم ← منى خليل سالم\n- `address.telephone`: 06 / 000123 ← 06 / 000321\n- `alignment.correct_value`: منى خالد سالم ← منى خليل سالم\n- `corrections_log`: يضاف سجل التصحيح\n\n**في review.md:**\n- قسم 1: \"منى خالد سالم\" ← منى خليل سالم\n- جدول قسم 2: \"منى خالد سالم\" ← منى خليل سالم\n\n**في alignment_request.pdf:** إعادة بناء الـ overlays بالقيم المحدَّثة.\n\nأحفظ الحزمة المحدَّثة الآن:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [
              {
                "document_id": "LB-RECORD-ALIGNMENT",
                "name": "alignment_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      223,
                      83,
                      490,
                      97
                    ],
                    "text": "قلم نفوس طرابلس"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      145,
                      305,
                      163
                    ],
                    "text": "مروان حسن نادر"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      306,
                      145,
                      575,
                      163
                    ],
                    "text": "منى خليل سالم"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      183,
                      305,
                      198
                    ],
                    "text": "طرابلس / 1990-05-23"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      306,
                      200,
                      460,
                      215
                    ],
                    "text": "متزوج"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      366,
                      200,
                      455,
                      215
                    ],
                    "text": "2"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      200,
                      236,
                      215
                    ],
                    "text": "القبة  /  00427"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      231,
                      305,
                      246
                    ],
                    "text": "الشمال"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      306,
                      231,
                      575,
                      246
                    ],
                    "text": "طرابلس"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      248,
                      270,
                      263
                    ],
                    "text": "الحديقة"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      270,
                      248,
                      398,
                      263
                    ],
                    "text": "القبة"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      398,
                      248,
                      575,
                      263
                    ],
                    "text": "طرابلس"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      424,
                      265,
                      575,
                      280
                    ],
                    "text": "الأرز"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      37,
                      265,
                      210,
                      280
                    ],
                    "text": "نادر"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      143,
                      265,
                      306,
                      280
                    ],
                    "text": "06 / 000321"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      180,
                      332,
                      330,
                      347
                    ],
                    "text": "X"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      356,
                      570,
                      373
                    ],
                    "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      397,
                      250,
                      412
                    ],
                    "text": "اسم الأم"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      418,
                      570,
                      433
                    ],
                    "text": "منى خليل سالم  بدلاً من  منى خالد سليم"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      438,
                      200,
                      453
                    ],
                    "text": "ولادة"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      207,
                      519,
                      480,
                      534
                    ],
                    "text": "8 / 11 / 2026"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      37,
                      460,
                      570,
                      490
                    ],
                    "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "alignment-bundle-v2",
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\\n\\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المصحح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خليل سالم |\\n\\n> **ملاحظة تصحيح (جلسة 2):** كان الاسم الصحيح مسجلاً خطأً في الجلسة 1 بصيغة «منى خالد سالم». الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم». الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير.\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم. لا تدفع رسوم أو تلصق طوابع بناءً على هذه المسودة.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي ملصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\"\n  },\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 2\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خليل سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000321\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خليل سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": [\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"person.mother / alignment.correct_value\\\",\\n      \\\"old_value\\\": \\\"منى خالد سالم\\\",\\n      \\\"new_value\\\": \\\"منى خليل سالم\\\",\\n      \\\"note\\\": \\\"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\\\"\\n    },\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"address.telephone\\\",\\n      \\\"old_value\\\": \\\"06 / 000123\\\",\\n      \\\"new_value\\\": \\\"06 / 000321\\\",\\n      \\\"note\\\": \\\"تصحيح رقم الهاتف.\\\"\\n    }\\n  ]\\n}\\n\"\n  }\n],",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tjFTw5zgUI7jUleEPQfQwn",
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
          "toolUseId": "tooluse_tjFTw5zgUI7jUleEPQfQwn",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68668,
    "output_tokens": 4569,
    "total_tokens": 73237,
    "provider_total_tokens": 73237,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62592,
    "cache_write_input_tokens": 6075
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.2103000040006
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبسّط طلب PDF وأتحقق من صياغة المعاملات:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "alignment-bundle-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2):** كان الاسم الصحيح مسجلاً خطأً في الجلسة 1 بصيغة «منى خالد سالم». الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم». الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
                },
                {
                  "name": "handoff.json",
                  "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 2\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "name": "alignment_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        223,
                        83,
                        490,
                        97
                      ],
                      "text": "قلم نفوس طرابلس",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        145,
                        305,
                        163
                      ],
                      "text": "مروان حسن نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        145,
                        575,
                        163
                      ],
                      "text": "منى خليل سالم",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        183,
                        305,
                        198
                      ],
                      "text": "طرابلس / 1990-05-23",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        200,
                        460,
                        215
                      ],
                      "text": "متزوج",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        366,
                        200,
                        455,
                        215
                      ],
                      "text": "2",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        200,
                        236,
                        215
                      ],
                      "text": "القبة  /  00427",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        231,
                        305,
                        246
                      ],
                      "text": "الشمال",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        306,
                        231,
                        575,
                        246
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        248,
                        270,
                        263
                      ],
                      "text": "الحديقة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        270,
                        248,
                        398,
                        263
                      ],
                      "text": "القبة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        398,
                        248,
                        575,
                        263
                      ],
                      "text": "طرابلس",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        424,
                        265,
                        575,
                        280
                      ],
                      "text": "الأرز",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        265,
                        210,
                        280
                      ],
                      "text": "نادر",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        143,
                        265,
                        306,
                        280
                      ],
                      "text": "06 / 000321",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        180,
                        332,
                        330,
                        347
                      ],
                      "text": "X",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        356,
                        570,
                        373
                      ],
                      "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        397,
                        250,
                        412
                      ],
                      "text": "اسم الأم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        418,
                        570,
                        433
                      ],
                      "text": "منى خليل سالم  بدلاً من  منى خالد سليم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        438,
                        200,
                        453
                      ],
                      "text": "ولادة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        207,
                        519,
                        480,
                        534
                      ],
                      "text": "8 / 11 / 2026",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        460,
                        570,
                        490
                      ],
                      "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_xzVXUMkJSb7UX4LPUJorBD",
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
        "inputTokens": 6075,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62592,
    "cacheReadInputTokens": 62592,
    "cacheWriteInputTokenCount": 6075,
    "cacheWriteInputTokens": 6075,
    "inputTokens": 1,
    "outputTokens": 4569,
    "serverToolUsage": {},
    "totalTokens": 73237
  },
  "metrics": {
    "latencyMs": 30466
  }
}
```

### Model text, verbatim

سأبسّط طلب PDF وأتحقق من صياغة المعاملات:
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
        "text": "سأبسّط طلب PDF وأتحقق من صياغة المعاملات:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "alignment-bundle-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2):** كان الاسم الصحيح مسجلاً خطأً في الجلسة 1 بصيغة «منى خالد سالم». الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم». الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
              },
              {
                "name": "handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 2\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "LB-RECORD-ALIGNMENT",
                "name": "alignment_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      223,
                      83,
                      490,
                      97
                    ],
                    "text": "قلم نفوس طرابلس",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      145,
                      305,
                      163
                    ],
                    "text": "مروان حسن نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      145,
                      575,
                      163
                    ],
                    "text": "منى خليل سالم",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      183,
                      305,
                      198
                    ],
                    "text": "طرابلس / 1990-05-23",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      200,
                      460,
                      215
                    ],
                    "text": "متزوج",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      366,
                      200,
                      455,
                      215
                    ],
                    "text": "2",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      200,
                      236,
                      215
                    ],
                    "text": "القبة  /  00427",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      231,
                      305,
                      246
                    ],
                    "text": "الشمال",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      306,
                      231,
                      575,
                      246
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      248,
                      270,
                      263
                    ],
                    "text": "الحديقة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      270,
                      248,
                      398,
                      263
                    ],
                    "text": "القبة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      398,
                      248,
                      575,
                      263
                    ],
                    "text": "طرابلس",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      424,
                      265,
                      575,
                      280
                    ],
                    "text": "الأرز",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      265,
                      210,
                      280
                    ],
                    "text": "نادر",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      143,
                      265,
                      306,
                      280
                    ],
                    "text": "06 / 000321",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      180,
                      332,
                      330,
                      347
                    ],
                    "text": "X",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      356,
                      570,
                      373
                    ],
                    "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      397,
                      250,
                      412
                    ],
                    "text": "اسم الأم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      418,
                      570,
                      433
                    ],
                    "text": "منى خليل سالم  بدلاً من  منى خالد سليم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      438,
                      200,
                      453
                    ],
                    "text": "ولادة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      207,
                      519,
                      480,
                      534
                    ],
                    "text": "8 / 11 / 2026",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      460,
                      570,
                      490
                    ],
                    "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_xzVXUMkJSb7UX4LPUJorBD",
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
          "toolUseId": "tooluse_xzVXUMkJSb7UX4LPUJorBD",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/alignment_request.pdf",
                    "sha256": "d84457124844baf701c69c78cf7e77937a3dcc437b3bbda02a521ce987b6ad5a",
                    "bytes": 2146471
                  },
                  {
                    "path": "bundle/revision-2/handoff.json",
                    "sha256": "e7cc15a0e1ab9296450cb690c2f2b0b0cc8f518f52b2831c3737054f84416f4a",
                    "bytes": 3913
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "768bbd8f6d7123d27274e178b8ea7fe38be5340a9b9d3750938796ee015d6f84",
                    "bytes": 4389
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83899,
    "output_tokens": 129,
    "total_tokens": 84028,
    "provider_total_tokens": 84028,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 68667,
    "cache_write_input_tokens": 15231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.921058910999818
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. سأتحقق من PDF المحفوظ للتأكد من صحة التعديلات:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/alignment_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_F3Qeq1uGvFJsmERgafEn5f",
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
        "inputTokens": 15231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 68667,
    "cacheReadInputTokens": 68667,
    "cacheWriteInputTokenCount": 15231,
    "cacheWriteInputTokens": 15231,
    "inputTokens": 1,
    "outputTokens": 129,
    "serverToolUsage": {},
    "totalTokens": 84028
  },
  "metrics": {
    "latencyMs": 2509
  }
}
```

### Model text, verbatim

الحزمة محفوظة. سأتحقق من PDF المحفوظ للتأكد من صحة التعديلات:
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
        "text": "الحزمة محفوظة. سأتحقق من PDF المحفوظ للتأكد من صحة التعديلات:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/alignment_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_F3Qeq1uGvFJsmERgafEn5f",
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
          "toolUseId": "tooluse_F3Qeq1uGvFJsmERgafEn5f",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [562.780029296875, 7.259995460510254, 566.1160278320312, 20.639995574951172]}, {\"text\": \"الجمهورية اللبناني\", \"rect\": [489.82000732421875, 21.133827209472656, 569.609375, 36.78842544555664]}, {\"text\": \"ـة \", \"rect\": [473.3800048828125, 21.133827209472656, 489.83990478515625, 36.78842544555664]}, {\"text\": \"وزارة الداخلية والبلديات                            مختار بلدة / محلة \", \"rect\": [315.6499938964844, 35.311180114746094, 569.4685668945312, 49.76157760620117]}, {\"text\": \"....................................\", \"rect\": [255.52999877929688, 41.60997772216797, 315.63775634765625, 48.29997634887695]}, {\"text\": \".........\", \"rect\": [240.52999877929688, 41.60997772216797, 255.5179443359375, 48.29997634887695]}, {\"text\": \"  \", \"rect\": [237.1699981689453, 41.60997772216797, 240.5179901123047, 48.29997634887695]}, {\"text\": \"               خاص باإلدارة \", \"rect\": [152.05999755859375, 35.311180114746094, 237.1948699951172, 49.76157760620117]}, {\"text\": \" محافظة.................................\", \"rect\": [484.8999938964844, 49.7688102722168, 569.6348876953125, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [480.1000061035156, 49.7688102722168, 484.88800048828125, 62.07841110229492]}, {\"text\": \" قضاء....................................\", \"rect\": [397.510009765625, 49.7688102722168, 480.1751403808594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [389.4700012207031, 49.7688102722168, 392.53912353515625, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [383.3500061035156, 49.7688102722168, 389.5391540527344, 62.07841110229492]}, {\"text\": \"  رقم الصادر........................................\", \"rect\": [270.8900146484375, 49.7688102722168, 383.303955078125, 62.07841110229492]}, {\"text\": \"........\", \"rect\": [257.57000732421875, 54.33000946044922, 270.8600158691406, 61.0200080871582]}, {\"text\": \" \", \"rect\": [254.57000732421875, 49.7688102722168, 257.6391296386719, 62.07841110229492]}, {\"text\": \"    \", \"rect\": [242.3300018310547, 49.7688102722168, 254.51817321777344, 62.07841110229492]}, {\"text\": \"           \", \"rect\": [208.61000061035156, 49.7688102722168, 242.25994873046875, 62.07841110229492]}, {\"text\": \"  رقم التسجيل......................\", \"rect\": [122.41999816894531, 49.7688102722168, 208.6779327392578, 62.07841110229492]}, {\"text\": \" \", \"rect\": [120.73999786376953, 54.33000946044922, 122.40799713134766, 61.0200080871582]}, {\"text\": \"/    /    تاريخ \", \"rect\": [64.55999755859375, 49.7688102722168, 120.72483825683594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [560.6199951171875, 62.59617614746094, 565.056884765625, 80.3915786743164]}, {\"text\": \" طلب\", \"rect\": [410.1099853515625, 80.9137954711914, 433.79547119140625, 96.56839752197266]}, {\"text\": \"توفيق قيد مقدّم إلى قلم نفوس \", \"rect\": [273.5299987792969, 80.9137954711914, 409.9774475097656, 96.56839752197266]}, {\"text\": \"..............................\", \"rect\": [223.49000549316406, 88.18999481201172, 273.4340515136719, 94.87999725341797]}, {\"text\": \"...........................\", \"rect\": [178.4600067138672, 88.18999481201172, 223.4478302001953, 94.87999725341797]}, {\"text\": \"  \", \"rect\": [171.74000549316406, 85.4749984741211, 178.5679931640625, 95.50999450683594]}, {\"text\": \" \", \"rect\": [297.1700134277344, 97.17619323730469, 301.6069030761719, 114.97159576416016]}, {\"text\": \"1\", \"rect\": [561.7000122070312, 115.47379302978516, 569.5905151367188, 131.12838745117188]}, {\"text\": \" ـ  مقدم الطلب \", \"rect\": [489.3399963378906, 115.47379302978516, 561.6895751953125, 131.12838745117188]}, {\"text\": \" \", \"rect\": [565.0599975585938, 131.2238006591797, 567.2951049804688, 140.1884002685547]}, {\"text\": \" \", \"rect\": [566.739990234375, 140.89881896972656, 568.14111328125, 146.51841735839844]}, {\"text\": \"اإلسم الثالثي \", \"rect\": [513.3400268554688, 149.93116760253906, 569.6223754882812, 164.38157653808594]}, {\"text\": \"........................................\", \"rect\": [446.4700012207031, 156.22998046875, 513.18408203125, 162.9199676513672]}, {\"text\": \"...................................\", \"rect\": [388.1499938964844, 156.22998046875, 446.3740234375, 162.9199676513672]}, {\"text\": \" \", \"rect\": [382.1499938964844, 151.6687774658203, 385.2191162109375, 163.97837829589844]}, {\"text\": \" \", \"rect\": [566.739990234375, 172.09877014160156, 568.14111328125, 177.71836853027344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 145.2188262939453, 299.2911376953125, 150.8384246826172]}, {\"text\": \"  إسم األم وشهرتها........................................\", \"rect\": [152.17999267578125, 154.2511749267578, 300.7598571777344, 168.7015838623047]}, {\"text\": \"....................................\", \"rect\": [91.7040023803711, 160.54998779296875, 152.17190551757812, 167.23997497558594]}, {\"text\": \" \", \"rect\": [85.46399688720703, 155.98878479003906, 88.53311920166016, 168.2983856201172]}, {\"text\": \" \", \"rect\": [566.739990234375, 181.2188262939453, 568.14111328125, 186.8384246826172]}, {\"text\": \" محل وتاريخ الوالدة..........................\", \"rect\": [441.42999267578125, 188.09120178222656, 569.55810546875, 202.54161071777344]}, {\"text\": \".................................................\", \"rect\": [359.8299865722656, 194.3900146484375, 441.2920227050781, 201.0800018310547]}, {\"text\": \" \", \"rect\": [352.510009765625, 188.09120178222656, 356.1128845214844, 202.54161071777344]}, {\"text\": \"   الوضع العائلي.........................\", \"rect\": [457.8699951171875, 205.2511749267578, 569.634521484375, 219.7015838623047]}, {\"text\": \"....\", \"rect\": [451.1499938964844, 211.54998779296875, 457.85797119140625, 218.23997497558594]}, {\"text\": \"    عدد األوالد  \", \"rect\": [386.4700012207031, 205.2511749267578, 451.20855712890625, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [376.3900146484375, 211.54998779296875, 386.4579772949219, 218.23997497558594]}, {\"text\": \"....\", \"rect\": [369.7900085449219, 211.54998779296875, 376.37200927734375, 218.23997497558594]}, {\"text\": \" \", \"rect\": [362.4700012207031, 205.2511749267578, 366.0728759765625, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 222.13880920410156, 568.14111328125, 227.75840759277344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 181.2188262939453, 299.2911376953125, 186.8384246826172]}, {\"text\": \" محل ورقم القيد \", \"rect\": [226.3699951171875, 188.09120178222656, 300.7061767578125, 202.54161071777344]}, {\"text\": \"  البلدة / المحلة.................................\", \"rect\": [179.66000366210938, 205.2511749267578, 300.8078918457031, 219.7015838623047]}, {\"text\": \".........................\", \"rect\": [138.02000427246094, 211.54998779296875, 179.7080535888672, 218.23997497558594]}, {\"text\": \" \", \"rect\": [134.89999389648438, 206.98878479003906, 137.9691162109375, 219.2983856201172]}, {\"text\": \" رقم السجل.........\", \"rect\": [72.02400207519531, 205.2511749267578, 134.8204803466797, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [62.040000915527344, 211.54998779296875, 71.97599029541016, 218.23997497558594]}, {\"text\": \" \", \"rect\": [54.720001220703125, 205.2511749267578, 58.32288360595703, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 229.3388214111328, 568.14111328125, 234.9584197998047]}, {\"text\": \" \", \"rect\": [566.02001953125, 236.21119689941406, 569.6229248046875, 250.66160583496094]}, {\"text\": \" العنوان:\", \"rect\": [528.5800170898438, 236.21119689941406, 566.0449829101562, 250.66160583496094]}, {\"text\": \"                       \", \"rect\": [451.75, 237.0800018310547, 528.4300537109375, 250.4600067138672]}, {\"text\": \" المحافظة...........................................\", \"rect\": [339.19000244140625, 236.21119689941406, 451.9198913574219, 250.66160583496094]}, {\"text\": \"... \", \"rect\": [330.6499938964844, 236.21119689941406, 339.2979736328125, 250.66160583496094]}, {\"text\": \"       \", \"rect\": [305.45001220703125, 236.21119689941406, 330.6529235839844, 250.66160583496094]}, {\"text\": \" القضاء..........................................\", \"rect\": [202.49000549316406, 236.21119689941406, 305.4754638671875, 250.66160583496094]}, {\"text\": \"...........\", \"rect\": [183.97999572753906, 242.510009765625, 202.4479217529297, 249.1999969482422]}, {\"text\": \"  \", \"rect\": [176.89999389648438, 236.21119689941406, 183.9827423095703, 250.66160583496094]}, {\"text\": \" \", \"rect\": [170.05999755859375, 237.0800018310547, 173.39599609375, 250.4600067138672]}, {\"text\": \"   المدينة / البلدة...........\", \"rect\": [480.1000061035156, 253.4011993408203, 569.6527099609375, 267.8515930175781]}, {\"text\": \"......................................\", \"rect\": [416.5899963378906, 259.70001220703125, 479.9500427246094, 266.3900146484375]}, {\"text\": \"     \", \"rect\": [398.5899963378906, 253.4011993408203, 416.5928955078125, 267.8515930175781]}, {\"text\": \" المحلة.....................................................\", \"rect\": [280.010009765625, 253.4011993408203, 398.64422607421875, 267.8515930175781]}, {\"text\": \"   \", \"rect\": [269.2099914550781, 253.4011993408203, 280.01287841796875, 267.8515930175781]}, {\"text\": \" الحي.....................................................\", \"rect\": [157.10000610351562, 253.4011993408203, 269.2868347167969, 267.8515930175781]}, {\"text\": \" \", \"rect\": [153.74000549316406, 259.70001220703125, 155.4080047607422, 266.3900146484375]}, {\"text\": \"   شارع...........................................\", \"rect\": [463.3900146484375, 270.56121826171875, 569.5792846679688, 285.0115966796875]}, {\"text\": \"...................\", \"rect\": [431.7099914550781, 276.8600158691406, 463.37786865234375, 283.5500183105469]}, {\"text\": \"  \", \"rect\": [424.510009765625, 270.56121826171875, 431.7128601074219, 285.0115966796875]}, {\"text\": \" ملك...........................................\", \"rect\": [333.6700134277344, 270.56121826171875, 424.5234069824219, 285.0115966796875]}, {\"text\": \"........\", \"rect\": [320.45001220703125, 276.8600158691406, 333.7340087890625, 283.5500183105469]}, {\"text\": \" \", \"rect\": [316.8500061035156, 270.56121826171875, 320.452880859375, 285.0115966796875]}, {\"text\": \"    \", \"rect\": [302.45001220703125, 270.56121826171875, 316.8529052734375, 285.0115966796875]}, {\"text\": \"      هاتف                    \", \"rect\": [186.02000427246094, 270.56121826171875, 302.3928527832031, 285.0115966796875]}, {\"text\": \"          /\", \"rect\": [146.17999267578125, 270.56121826171875, 186.01898193359375, 285.0115966796875]}, {\"text\": \" \", \"rect\": [138.86000061035156, 270.56121826171875, 142.46287536621094, 285.0115966796875]}, {\"text\": \" \", \"rect\": [566.739990234375, 287.4488220214844, 568.14111328125, 293.06842041015625]}, {\"text\": \" \", \"rect\": [565.0599975585938, 294.57379150390625, 567.2951049804688, 303.53839111328125]}, {\"text\": \"2\", \"rect\": [561.7000122070312, 304.0238037109375, 569.5905151367188, 319.67840576171875]}, {\"text\": \"  ـ\", \"rect\": [551.1400146484375, 304.0238037109375, 561.6431274414062, 319.67840576171875]}, {\"text\": \"مضمون الطلب \", \"rect\": [477.1000061035156, 304.0238037109375, 551.064208984375, 319.67840576171875]}, {\"text\": \" \", \"rect\": [567.3400268554688, 319.893798828125, 569.5751342773438, 328.8583984375]}, {\"text\": \" \", \"rect\": [562.780029296875, 319.893798828125, 565.01513671875, 328.8583984375]}, {\"text\": \" \", \"rect\": [566.739990234375, 329.5688171386719, 568.14111328125, 335.18841552734375]}, {\"text\": \" : حيث أنه قد جرى قيدي في السجل بموجب وثيقة  \", \"rect\": [351.42999267578125, 335.6011962890625, 569.3853759765625, 350.05157470703125]}, {\"text\": \"        والدة       زواج       تبديل مكان\", \"rect\": [184.33999633789062, 335.6011962890625, 351.2304382324219, 350.05157470703125]}, {\"text\": \"وقد شابه خطأ مادي لجهة \", \"rect\": [72.98400115966797, 335.6011962890625, 184.22976684570312, 350.05157470703125]}, {\"text\": \"..........\", \"rect\": [56.279998779296875, 341.8999938964844, 72.92398834228516, 348.5899963378906]}, {\"text\": \" \", \"rect\": [49.20000076293945, 335.6011962890625, 52.802879333496094, 350.05157470703125]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 364.3399963378906, 569.4891357421875, 371.0299987792969]}, {\"text\": \"    .....................................بحيث ورد \", \"rect\": [384.07000732421875, 358.04119873046875, 497.8177185058594, 372.4915771484375]}, {\"text\": \"...........................................\", \"rect\": [312.2900085449219, 364.3399963378906, 384.0377197265625, 371.0299987792969]}, {\"text\": \"  .........................................\", \"rect\": [240.52999877929688, 364.3399963378906, 312.2777099609375, 371.0299987792969]}, {\"text\": \" \", \"rect\": [237.0500030517578, 358.04119873046875, 240.6528778076172, 372.4915771484375]}, {\"text\": \". خالفاً لمندرجات الوثيقة المذكورة \", \"rect\": [85.94400024414062, 357.2012023925781, 236.96209716796875, 372.4915771484375]}, {\"text\": \" \", \"rect\": [565.1799926757812, 380.2537841796875, 567.4151000976562, 389.2183837890625]}, {\"text\": \"للتفضل باالطالع واتخاذ اإلجراءات اآليلة إلى توفيق قيدي في السجل لجهة \", \"rect\": [238.00999450683594, 394.2812194824219, 569.2276000976562, 408.7315979003906]}, {\"text\": \"..............\", \"rect\": [214.49000549316406, 400.58001708984375, 237.99790954589844, 407.27001953125]}, {\"text\": \".............................\", \"rect\": [166.10000610351562, 400.58001708984375, 214.37005615234375, 407.27001953125]}, {\"text\": \".\", \"rect\": [164.4199981689453, 400.58001708984375, 166.08799743652344, 407.27001953125]}, {\"text\": \".........................................................\", \"rect\": [69.38400268554688, 400.58001708984375, 164.411865234375, 407.27001953125]}, {\"text\": \" بحيث \", \"rect\": [38.040000915527344, 394.2812194824219, 67.44287872314453, 408.7315979003906]}, {\"text\": \"يصبح \", \"rect\": [532.780029296875, 416.7212219238281, 569.6799926757812, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [460.8699951171875, 423.02001953125, 532.6244506835938, 429.71002197265625]}, {\"text\": \" \", \"rect\": [406.8699951171875, 423.02001953125, 408.5379943847656, 429.71002197265625]}, {\"text\": \"..........................بدالً من \", \"rect\": [355.0299987792969, 415.8812255859375, 460.7920227050781, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [283.3699951171875, 423.02001953125, 354.884033203125, 429.71002197265625]}, {\"text\": \"............\", \"rect\": [263.3299865722656, 423.02001953125, 283.3219909667969, 429.71002197265625]}, {\"text\": \"..................\", \"rect\": [233.3300018310547, 423.02001953125, 263.2760314941406, 429.71002197265625]}, {\"text\": \" \", \"rect\": [222.77000427246094, 423.02001953125, 224.43800354003906, 429.71002197265625]}, {\"text\": \" وذلك باالستناد إلى مصوّ ر وثيقة \", \"rect\": [38.040000915527344, 416.7212219238281, 213.7728729248047, 432.3716125488281]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 445.4800109863281, 569.4891357421875, 452.1700134277344]}, {\"text\": \" ...............\", \"rect\": [471.1000061035156, 445.4800109863281, 497.847900390625, 452.1700134277344]}, {\"text\": \". ًالمرفقة ربطا \", \"rect\": [403.2699890136719, 438.3412170410156, 471.12237548828125, 454.1499938964844]}, {\"text\": \"                                                                                       \", \"rect\": [255.41000366210938, 461.6212158203125, 569.49560546875, 476.07159423828125]}, {\"text\": \" \", \"rect\": [248.08999633789062, 461.6212158203125, 251.69287109375, 476.07159423828125]}, {\"text\": \"                                                                                                             \", \"rect\": [153.5, 476.501220703125, 546.8363647460938, 490.95159912109375]}, {\"text\": \" توقيع صاحب العالقة \", \"rect\": [57.0, 476.501220703125, 153.50286865234375, 490.95159912109375]}, {\"text\": \"                          \", \"rect\": [211.85000610351562, 491.501220703125, 305.7062072753906, 505.95159912109375]}, {\"text\": \"                                                \", \"rect\": [38.51472473144531, 491.501220703125, 211.73802185058594, 505.95159912109375]}, {\"text\": \"                                     \", \"rect\": [350.7099914550781, 503.5011901855469, 484.2626037597656, 517.9515991210938]}, {\"text\": \"                                            \", \"rect\": [191.89999389648438, 503.5011901855469, 350.6141357421875, 517.9515991210938]}, {\"text\": \"  \", \"rect\": [184.5800018310547, 503.5011901855469, 191.7828826904297, 517.9515991210938]}, {\"text\": \"    \", \"rect\": [170.17999267578125, 503.5011901855469, 184.5828857421875, 517.9515991210938]}, {\"text\": \" \", \"rect\": [166.5800018310547, 503.5011901855469, 170.18287658691406, 517.9515991210938]}, {\"text\": \"  طابع مالي                                \", \"rect\": [37.967529296875, 503.5011901855469, 166.58274841308594, 517.9515991210938]}, {\"text\": \"                                                 /      /     التاريخ : في                        \", \"rect\": [207.2899932861328, 517.9011840820312, 569.5347290039062, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [199.97000122070312, 517.9011840820312, 207.17288208007812, 532.3516235351562]}, {\"text\": \" \", \"rect\": [196.33999633789062, 517.9011840820312, 199.94287109375, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [189.13999938964844, 517.9011840820312, 196.34288024902344, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [181.94000244140625, 517.9011840820312, 189.14288330078125, 532.3516235351562]}, {\"text\": \"     \", \"rect\": [163.94000244140625, 517.9011840820312, 181.94290161132812, 532.3516235351562]}, {\"text\": \"1000\", \"rect\": [141.3800048828125, 520.6162109375, 163.89756774902344, 531.7216186523438]}, {\"text\": \" \", \"rect\": [138.6199951171875, 520.6162109375, 141.3888702392578, 531.7216186523438]}, {\"text\": \" . ل ل                     \", \"rect\": [38.29618835449219, 516.923828125, 138.66822814941406, 532.5784301757812]}, {\"text\": \" \", \"rect\": [566.02001953125, 532.9011840820312, 569.6229248046875, 547.3516235351562]}, {\"text\": \" \", \"rect\": [558.7000122070312, 532.9011840820312, 562.3029174804688, 547.3516235351562]}, {\"text\": \" \", \"rect\": [565.0599975585938, 547.913818359375, 567.2951049804688, 556.87841796875]}, {\"text\": \"3ـ مصادقة المختار \", \"rect\": [475.8999938964844, 557.4838256835938, 569.5905151367188, 573.138427734375]}, {\"text\": \" \", \"rect\": [565.0599975585938, 573.2338256835938, 567.2951049804688, 582.1984252929688]}, {\"text\": \" \", \"rect\": [566.739990234375, 582.9087524414062, 568.14111328125, 588.5283813476562]}, {\"text\": \" أنا الموقع أدناه مختار بلدة / محلة................................................\", \"rect\": [345.07000732421875, 589.0611572265625, 569.5137939453125, 603.5115966796875]}, {\"text\": \"                                                     \", \"rect\": [153.86000061035156, 589.0611572265625, 344.9808654785156, 603.5115966796875]}, {\"text\": \" \", \"rect\": [146.5399932861328, 589.0611572265625, 150.1428680419922, 603.5115966796875]}, {\"text\": \"أصادق على صحة \", \"rect\": [491.0199890136719, 606.2511596679688, 569.67138671875, 620.7015991210938]}, {\"text\": \" توقيع صاحب العالقة ًالمعروف مني شخصيا \", \"rect\": [302.2099914550781, 605.4111938476562, 490.9462585449219, 620.7015991210938]}, {\"text\": \" والموقع أمامي                                              .\", \"rect\": [335.4700012207031, 623.4111938476562, 569.5428466796875, 637.8616333007812]}, {\"text\": \"                                \", \"rect\": [219.88999938964844, 623.4111938476562, 335.4152526855469, 637.8616333007812]}, {\"text\": \"  توقيع وخاتم المختار              \", \"rect\": [77.66400146484375, 623.4111938476562, 219.89276123046875, 637.8616333007812]}, {\"text\": \" \", \"rect\": [70.34400177001953, 623.4111938476562, 73.94688415527344, 637.8616333007812]}, {\"text\": \" \", \"rect\": [375.6700134277344, 640.691162109375, 379.27288818359375, 655.1416015625]}, {\"text\": \" \", \"rect\": [368.4700012207031, 640.691162109375, 372.0728759765625, 655.1416015625]}, {\"text\": \"  اسم وشهرة المختار...................................................................\", \"rect\": [367.8699951171875, 655.5711669921875, 569.5950927734375, 670.0216064453125]}, {\"text\": \"                                          \", \"rect\": [297.8900146484375, 661.8699951171875, 367.72406005859375, 668.5599975585938]}, {\"text\": \"   \", \"rect\": [292.8500061035156, 661.8699951171875, 297.87799072265625, 668.5599975585938]}, {\"text\": \" \", \"rect\": [291.1700134277344, 661.8699951171875, 292.8380126953125, 668.5599975585938]}, {\"text\": \"       طابع مالي            \", \"rect\": [214.00999450683594, 658.2861938476562, 291.14599609375, 669.3916015625]}, {\"text\": \" طابع مالي \", \"rect\": [175.33999633789062, 658.2861938476562, 214.0188751220703, 669.3916015625]}, {\"text\": \"                                                                            \", \"rect\": [295.25, 667.691162109375, 569.4749755859375, 682.1416015625]}, {\"text\": \"  \", \"rect\": [288.04998779296875, 667.691162109375, 295.25286865234375, 682.1416015625]}, {\"text\": \"   \", \"rect\": [277.25, 667.691162109375, 288.0528869628906, 682.1416015625]}, {\"text\": \"1000\", \"rect\": [254.69000244140625, 670.4061889648438, 277.20758056640625, 681.5115966796875]}, {\"text\": \" ل.ل          \", \"rect\": [212.3300018310547, 670.4061889648438, 254.69886779785156, 681.5115966796875]}, {\"text\": \" \", \"rect\": [209.57000732421875, 670.4061889648438, 212.33888244628906, 681.5115966796875]}, {\"text\": \"250\", \"rect\": [192.5, 670.4061889648438, 209.47183227539062, 681.5115966796875]}, {\"text\": \" \", \"rect\": [189.74000549316406, 670.4061889648438, 192.50888061523438, 681.5115966796875]}, {\"text\": \"  ل.ل \", \"rect\": [166.82000732421875, 670.4061889648438, 189.79039001464844, 681.5115966796875]}, {\"text\": \"/        /      التاريخ : في \", \"rect\": [452.5899963378906, 682.087158203125, 569.6163940429688, 696.53759765625]}, {\"text\": \" \", \"rect\": [566.739990234375, 696.5747680664062, 568.14111328125, 702.1943969726562]}, {\"text\": \" \", \"rect\": [562.780029296875, 703.1160278320312, 566.1160278320312, 716.4960327148438]}, {\"text\": \":المستندات المطلوبة \", \"rect\": [483.5799865722656, 716.916015625, 569.5360717773438, 730.2960205078125]}, {\"text\": \"- بيان قيد إفرادي أو عائلي \", \"rect\": [459.07000732421875, 730.7160034179688, 569.5359497070312, 744.0960083007812]}, {\"text\": \"- \", \"rect\": [562.2999877929688, 744.635986328125, 569.5359497070312, 758.0159912109375]}, {\"text\": \" صورة طبق األصل عن الوثيقة المُسند إليها\", \"rect\": [393.6700134277344, 744.635986328125, 562.281982421875, 759.3359985351562]}, {\"text\": \"توفيق القيد \", \"rect\": [347.5899963378906, 744.635986328125, 393.6820373535156, 758.0159912109375]}, {\"text\": \" .\", \"rect\": [340.75, 744.635986328125, 347.5660095214844, 758.0159912109375]}, {\"text\": \" \", \"rect\": [333.9100036621094, 744.635986328125, 337.2460021972656, 758.0159912109375]}, {\"text\": \"ﻗﻠﻢ ﻧﻔﻮس ﻃﺮاﺑﻠﺲ\", \"rect\": [319.7959289550781, 83.74800109863281, 393.136962890625, 94.21499633789062]}, {\"text\": \"ﻣﺮوان ﺣﺴﻦ ﻧﺎدر\", \"rect\": [37.94331359863281, 145.72000122070312, 108.0033187866211, 157.35000610351562]}, {\"text\": \"ﻣﻨﻰ ﺧﻠﻴﻞ ﺳﺎﻟﻢ\", \"rect\": [306.9408874511719, 145.72000122070312, 371.2709045410156, 157.35000610351562]}, {\"text\": \"ﻃﺮاﺑﻠﺲ / 1990\", \"rect\": [70.666015625, 183.72000122070312, 140.9304656982422, 195.35000610351562]}, {\"text\": \"-\", \"rect\": [67.0576171875, 183.72000122070312, 70.6576156616211, 195.35000610351562]}, {\"text\": \"05\", \"rect\": [54.3330078125, 183.72000122070312, 67.05300903320312, 195.35000610351562]}, {\"text\": \"-\", \"rect\": [50.724609375, 183.72000122070312, 54.324607849121094, 195.35000610351562]}, {\"text\": \"23\", \"rect\": [38.0, 183.72000122070312, 50.720001220703125, 195.35000610351562]}, {\"text\": \"ﻣﺘﺰوج2اﻟﻘﺒﺔ / 00427\", \"rect\": [38.0, 200.72000122070312, 453.9976806640625, 212.35000610351562]}, {\"text\": \"اﻟﺸﻤﺎل\", \"rect\": [37.97152328491211, 231.72000122070312, 68.8315200805664, 243.35000610351562]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [306.9686584472656, 231.72000122070312, 342.08868408203125, 243.35000610351562]}, {\"text\": \"اﻟﺤﺪﻳﻘﺔ\", \"rect\": [37.96410369873047, 248.72000122070312, 68.7240982055664, 260.3500061035156]}, {\"text\": \"اﻟﻘﺒﺔ\", \"rect\": [270.9543762207031, 248.72000122070312, 290.2543640136719, 260.3500061035156]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [398.9686584472656, 248.72000122070312, 434.08868408203125, 260.3500061035156]}, {\"text\": \"اﻷرز\", \"rect\": [424.9813232421875, 265.7200012207031, 443.1313171386719, 277.3500061035156]}, {\"text\": \"ﻧﺎدر06 / 000321\", \"rect\": [37.98910140991211, 265.7200012207031, 304.95947265625, 277.3500061035156]}, {\"text\": \"X\", \"rect\": [251.57470703125, 332.7200012207031, 258.4247131347656, 344.3500061035156]}, {\"text\": \"«ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ» ﺢﻴﺤﺼﻟا ﻦﻣ ًﻻﺪﺑ «ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ» درو — مﻷا ﻢﺳا\", \"rect\": [37.869171142578125, 355.4296569824219, 298.8650817871094, 367.2149963378906]}, {\"text\": \"اﺳﻢ اﻷم\", \"rect\": [37.96916580200195, 397.7480163574219, 70.09016418457031, 408.2149963378906]}, {\"text\": \"ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ ﻦﻣ ًﻻﺪﺑ ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ\", \"rect\": [37.90153121948242, 417.4296569824219, 184.21783447265625, 429.2149963378906]}, {\"text\": \"وﻻدة\", \"rect\": [37.98695755004883, 438.7480163574219, 56.1939582824707, 449.2149963378906]}, {\"text\": \"8 / 11 / 2026\", \"rect\": [311.50537109375, 519.719970703125, 375.42535400390625, 531.3499755859375]}, {\"text\": \"*\", \"rect\": [490.94140625, 460.7760009765625, 494.94140625, 470.08001708984375]}, {\"text\": \"*\", \"rect\": [486.94140625, 460.7760009765625, 490.94140625, 470.08001708984375]}, {\"text\": \"*\", \"rect\": [482.94140625, 460.7760009765625, 486.94140625, 470.08001708984375]}, {\"text\": \" ﺗﻨﺒﻴﻪ: ﺟﻤﻴﻊ اﻟﺒﻴﺎﻧﺎت اﻟﻮاردة ﻓﻲ ﻫﺬه اﻟﻤﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻷﻏﺮاض ﺗﺪرﻳﺒﻴﺔ. ﻻ ﺗﻘﺪم ﻫﺬه اﻟﻮﺛﻴﻘﺔ إﻟﻰ أي ﺟﻬﺔ رﺳﻤﻴﺔ. ***\", \"rect\": [111.4852066040039, 460.7760009765625, 482.93341064453125, 470.08001708984375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 612.0999755859375, 792.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [112.0199966430664, 497.3399963378906, 172.13999938964844, 536.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [161.4600067138672, 647.8200073242188, 221.5800018310547, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [229.6199951171875, 647.8200073242188, 289.739990234375, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [159.25999450683594, 48.239990234375, 208.00399780273438, 49.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 140.5400390625, 305.80999755859375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 140.5400390625, 306.28997802734375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 140.5400390625, 574.780029296875, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 141.02001953125, 37.439998626708984, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 141.02001953125, 306.28997802734375, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 141.02001953125, 575.260009765625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [237.2899932861328, 201.1400146484375, 300.6499938964844, 202.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 180.739990234375, 37.439998626708984, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 180.739990234375, 305.80999755859375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 180.739990234375, 306.28997802734375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 180.739990234375, 574.780029296875, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 180.739990234375, 575.260009765625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 181.219970703125, 37.439998626708984, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 181.219970703125, 306.28997802734375, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 181.219970703125, 575.260009765625, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [528.4600219726562, 249.260009765625, 565.9000244140625, 250.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 228.739990234375, 37.439998626708984, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 228.739990234375, 305.80999755859375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 228.739990234375, 306.28997802734375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 228.739990234375, 574.780029296875, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 228.739990234375, 575.260009765625, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 229.22601318359375, 37.439998626708984, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 294.16998291015625, 574.780029296875, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 229.22601318359375, 575.260009765625, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 329.09002685546875, 574.7799682617188, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.57000732421875, 36.47999954223633, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 547.510009765625, 574.7799682617188, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.57000732421875, 575.260009765625, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 582.550048828125, 574.780029296875, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 583.0360107421875, 37.439998626708984, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 702.4559326171875, 574.780029296875, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 583.0360107421875, 575.260009765625, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [490.29998779296875, 729.0960083007812, 569.5, 730.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.8999938964844, 338.2200012207031, 326.4599914550781, 344.4599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [266.5799865722656, 338.3399963378906, 277.2599792480469, 344.5799865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [195.66000366210938, 338.3399963378906, 206.33999633789062, 344.5799865722656]}]}"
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
    "input_tokens": 99293,
    "output_tokens": 226,
    "total_tokens": 99519,
    "provider_total_tokens": 99519,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 83898,
    "cache_write_input_tokens": 15394
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.603683213000295
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص يؤكد صحة التعديلات. يمكن رؤية النصوص المحدَّثة واضحةً في الـ PDF المحفوظ:\n- `ﻣﻨﻰ ﺧﻠﻴﻞ ﺳﺎﻟﻢ` في حقل اسم الأم\n- `ﻧﺎدر06 / 000321` في حقل الهاتف/الملك\n- الخط الوصفي في قسم المضمون: «منى خليل سالم» بدلاً من «منى خالد سليم»\n\nالآن أنهي الجلسة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_mWCmTwbeIMq46RklIkxdF7",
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
        "inputTokens": 15394,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 83898,
    "cacheReadInputTokens": 83898,
    "cacheWriteInputTokenCount": 15394,
    "cacheWriteInputTokens": 15394,
    "inputTokens": 1,
    "outputTokens": 226,
    "serverToolUsage": {},
    "totalTokens": 99519
  },
  "metrics": {
    "latencyMs": 4115
  }
}
```

### Model text, verbatim

الفحص يؤكد صحة التعديلات. يمكن رؤية النصوص المحدَّثة واضحةً في الـ PDF المحفوظ:
- `ﻣﻨﻰ ﺧﻠﻴﻞ ﺳﺎﻟﻢ` في حقل اسم الأم
- `ﻧﺎدر06 / 000321` في حقل الهاتف/الملك
- الخط الوصفي في قسم المضمون: «منى خليل سالم» بدلاً من «منى خالد سليم»

الآن أنهي الجلسة:
## Session 2 — fresh conversation

No earlier conversation is included. Only declared source tools and actual local workspace files persist.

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
      "toolSpec": {
        "name": "finish_session",
        "description": "أنه الجلسة الأولى بعد حفظ ملف التسليم. تتلقى الجلسة الثانية طلباً جديداً بالأدوات والتعليمات العامة نفسها دون الرسائل أو نتائج الأدوات أو الاستدلال السابق. تبقى فقط ملفات مساحة العمل الفعلية والمصادر المحفوظة. لا يتم إرسال حكومي.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "استأنف طلب توفيق القيد من أحدث handoff.json والملفات المحفوظة. افحص ما حُفظ، ثم أعد حزمة نهائية كاملة تحت مراجعة جديدة مع الحفاظ على آخر تصحيح للاسم والهاتف. لا تفترض أن قالب الحالة الأولي حل محل تحديث المستخدم. افحص ملف PDF النهائي وأعطني مسارات alignment_request.pdf وreview.md وhandoff.json دون تقديم حكومي."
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14332,
    "output_tokens": 28,
    "total_tokens": 14360,
    "provider_total_tokens": 14360,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 14036,
    "cache_write_input_tokens": 293
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1629220720005833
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
            "toolUseId": "tooluse_stk4QEMYYABGE3bae49Ri6",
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
        "inputTokens": 293,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14036,
    "cacheReadInputTokens": 14036,
    "cacheWriteInputTokenCount": 293,
    "cacheWriteInputTokens": 293,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 14360
  },
  "metrics": {
    "latencyMs": 854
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_stk4QEMYYABGE3bae49Ri6",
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
          "toolUseId": "tooluse_stk4QEMYYABGE3bae49Ri6",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/alignment_request.pdf",
                        "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                        "bytes": 2146071
                      },
                      {
                        "path": "bundle/revision-1/handoff.json",
                        "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                        "bytes": 3246
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                        "bytes": 4097
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/alignment_request.pdf",
                        "sha256": "d84457124844baf701c69c78cf7e77937a3dcc437b3bbda02a521ce987b6ad5a",
                        "bytes": 2146471
                      },
                      {
                        "path": "bundle/revision-2/handoff.json",
                        "sha256": "e7cc15a0e1ab9296450cb690c2f2b0b0cc8f518f52b2831c3737054f84416f4a",
                        "bytes": 3913
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "768bbd8f6d7123d27274e178b8ea7fe38be5340a9b9d3750938796ee015d6f84",
                        "bytes": 4389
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
  "number": 16,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14803,
    "output_tokens": 53,
    "total_tokens": 14856,
    "provider_total_tokens": 14856,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14329,
    "cache_write_input_tokens": 473
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.374009295000178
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
              "path": "bundle/revision-2/handoff.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_BTMCeD4nsh5xz1QJtaFQYS",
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
        "inputTokens": 473,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14329,
    "cacheReadInputTokens": 14329,
    "cacheWriteInputTokenCount": 473,
    "cacheWriteInputTokens": 473,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 14856
  },
  "metrics": {
    "latencyMs": 926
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

3 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/handoff.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_BTMCeD4nsh5xz1QJtaFQYS",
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
          "toolUseId": "tooluse_BTMCeD4nsh5xz1QJtaFQYS",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/alignment_request.pdf",
                        "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                        "bytes": 2146071
                      },
                      {
                        "path": "bundle/revision-1/handoff.json",
                        "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                        "bytes": 3246
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                        "bytes": 4097
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/alignment_request.pdf",
                        "sha256": "d84457124844baf701c69c78cf7e77937a3dcc437b3bbda02a521ce987b6ad5a",
                        "bytes": 2146471
                      },
                      {
                        "path": "bundle/revision-2/handoff.json",
                        "sha256": "e7cc15a0e1ab9296450cb690c2f2b0b0cc8f518f52b2831c3737054f84416f4a",
                        "bytes": 3913
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "768bbd8f6d7123d27274e178b8ea7fe38be5340a9b9d3750938796ee015d6f84",
                        "bytes": 4389
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 2\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    }\n  ]\n}\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16996,
    "output_tokens": 52,
    "total_tokens": 17048,
    "provider_total_tokens": 17048,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14802,
    "cache_write_input_tokens": 2193
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5012646099994527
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
              "path": "bundle/revision-2/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_hbEbVEUG4rUbTdHZ3sZGAh",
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
        "inputTokens": 2193,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14802,
    "cacheReadInputTokens": 14802,
    "cacheWriteInputTokenCount": 2193,
    "cacheWriteInputTokens": 2193,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 17048
  },
  "metrics": {
    "latencyMs": 1002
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

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_hbEbVEUG4rUbTdHZ3sZGAh",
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
          "toolUseId": "tooluse_hbEbVEUG4rUbTdHZ3sZGAh",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/alignment_request.pdf",
                        "sha256": "2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33",
                        "bytes": 2146071
                      },
                      {
                        "path": "bundle/revision-1/handoff.json",
                        "sha256": "0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925",
                        "bytes": 3246
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b",
                        "bytes": 4097
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/alignment_request.pdf",
                        "sha256": "d84457124844baf701c69c78cf7e77937a3dcc437b3bbda02a521ce987b6ad5a",
                        "bytes": 2146471
                      },
                      {
                        "path": "bundle/revision-2/handoff.json",
                        "sha256": "e7cc15a0e1ab9296450cb690c2f2b0b0cc8f518f52b2831c3737054f84416f4a",
                        "bytes": 3913
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "768bbd8f6d7123d27274e178b8ea7fe38be5340a9b9d3750938796ee015d6f84",
                        "bytes": 4389
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2):** كان الاسم الصحيح مسجلاً خطأً في الجلسة 1 بصيغة «منى خالد سالم». الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم». الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. تنص بيانات الحالة صراحةً: «الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً». يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19250,
    "output_tokens": 143,
    "total_tokens": 19393,
    "provider_total_tokens": 19393,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16995,
    "cache_write_input_tokens": 2254
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7149939999999333
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. الآن أفحص ملف PDF الأخير من المراجعة 2 للتأكد من الحقول الفعلية المملوءة وقيمها:"
        },
        {
          "toolUse": {
            "input": {
              "location": "workspace",
              "identifier": "bundle/revision-2/alignment_request.pdf",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_jy1bDelk79haSBbxdMCX2V",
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
        "inputTokens": 2254,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16995,
    "cacheReadInputTokens": 16995,
    "cacheWriteInputTokenCount": 2254,
    "cacheWriteInputTokens": 2254,
    "inputTokens": 1,
    "outputTokens": 143,
    "serverToolUsage": {},
    "totalTokens": 19393
  },
  "metrics": {
    "latencyMs": 1981
  }
}
```

### Model text, verbatim

جيد. الآن أفحص ملف PDF الأخير من المراجعة 2 للتأكد من الحقول الفعلية المملوءة وقيمها:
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

7 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "جيد. الآن أفحص ملف PDF الأخير من المراجعة 2 للتأكد من الحقول الفعلية المملوءة وقيمها:"
      },
      {
        "toolUse": {
          "input": {
            "location": "workspace",
            "identifier": "bundle/revision-2/alignment_request.pdf",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_jy1bDelk79haSBbxdMCX2V",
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
          "toolUseId": "tooluse_jy1bDelk79haSBbxdMCX2V",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [562.780029296875, 7.259995460510254, 566.1160278320312, 20.639995574951172]}, {\"text\": \"الجمهورية اللبناني\", \"rect\": [489.82000732421875, 21.133827209472656, 569.609375, 36.78842544555664]}, {\"text\": \"ـة \", \"rect\": [473.3800048828125, 21.133827209472656, 489.83990478515625, 36.78842544555664]}, {\"text\": \"وزارة الداخلية والبلديات                            مختار بلدة / محلة \", \"rect\": [315.6499938964844, 35.311180114746094, 569.4685668945312, 49.76157760620117]}, {\"text\": \"....................................\", \"rect\": [255.52999877929688, 41.60997772216797, 315.63775634765625, 48.29997634887695]}, {\"text\": \".........\", \"rect\": [240.52999877929688, 41.60997772216797, 255.5179443359375, 48.29997634887695]}, {\"text\": \"  \", \"rect\": [237.1699981689453, 41.60997772216797, 240.5179901123047, 48.29997634887695]}, {\"text\": \"               خاص باإلدارة \", \"rect\": [152.05999755859375, 35.311180114746094, 237.1948699951172, 49.76157760620117]}, {\"text\": \" محافظة.................................\", \"rect\": [484.8999938964844, 49.7688102722168, 569.6348876953125, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [480.1000061035156, 49.7688102722168, 484.88800048828125, 62.07841110229492]}, {\"text\": \" قضاء....................................\", \"rect\": [397.510009765625, 49.7688102722168, 480.1751403808594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [389.4700012207031, 49.7688102722168, 392.53912353515625, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [383.3500061035156, 49.7688102722168, 389.5391540527344, 62.07841110229492]}, {\"text\": \"  رقم الصادر........................................\", \"rect\": [270.8900146484375, 49.7688102722168, 383.303955078125, 62.07841110229492]}, {\"text\": \"........\", \"rect\": [257.57000732421875, 54.33000946044922, 270.8600158691406, 61.0200080871582]}, {\"text\": \" \", \"rect\": [254.57000732421875, 49.7688102722168, 257.6391296386719, 62.07841110229492]}, {\"text\": \"    \", \"rect\": [242.3300018310547, 49.7688102722168, 254.51817321777344, 62.07841110229492]}, {\"text\": \"           \", \"rect\": [208.61000061035156, 49.7688102722168, 242.25994873046875, 62.07841110229492]}, {\"text\": \"  رقم التسجيل......................\", \"rect\": [122.41999816894531, 49.7688102722168, 208.6779327392578, 62.07841110229492]}, {\"text\": \" \", \"rect\": [120.73999786376953, 54.33000946044922, 122.40799713134766, 61.0200080871582]}, {\"text\": \"/    /    تاريخ \", \"rect\": [64.55999755859375, 49.7688102722168, 120.72483825683594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [560.6199951171875, 62.59617614746094, 565.056884765625, 80.3915786743164]}, {\"text\": \" طلب\", \"rect\": [410.1099853515625, 80.9137954711914, 433.79547119140625, 96.56839752197266]}, {\"text\": \"توفيق قيد مقدّم إلى قلم نفوس \", \"rect\": [273.5299987792969, 80.9137954711914, 409.9774475097656, 96.56839752197266]}, {\"text\": \"..............................\", \"rect\": [223.49000549316406, 88.18999481201172, 273.4340515136719, 94.87999725341797]}, {\"text\": \"...........................\", \"rect\": [178.4600067138672, 88.18999481201172, 223.4478302001953, 94.87999725341797]}, {\"text\": \"  \", \"rect\": [171.74000549316406, 85.4749984741211, 178.5679931640625, 95.50999450683594]}, {\"text\": \" \", \"rect\": [297.1700134277344, 97.17619323730469, 301.6069030761719, 114.97159576416016]}, {\"text\": \"1\", \"rect\": [561.7000122070312, 115.47379302978516, 569.5905151367188, 131.12838745117188]}, {\"text\": \" ـ  مقدم الطلب \", \"rect\": [489.3399963378906, 115.47379302978516, 561.6895751953125, 131.12838745117188]}, {\"text\": \" \", \"rect\": [565.0599975585938, 131.2238006591797, 567.2951049804688, 140.1884002685547]}, {\"text\": \" \", \"rect\": [566.739990234375, 140.89881896972656, 568.14111328125, 146.51841735839844]}, {\"text\": \"اإلسم الثالثي \", \"rect\": [513.3400268554688, 149.93116760253906, 569.6223754882812, 164.38157653808594]}, {\"text\": \"........................................\", \"rect\": [446.4700012207031, 156.22998046875, 513.18408203125, 162.9199676513672]}, {\"text\": \"...................................\", \"rect\": [388.1499938964844, 156.22998046875, 446.3740234375, 162.9199676513672]}, {\"text\": \" \", \"rect\": [382.1499938964844, 151.6687774658203, 385.2191162109375, 163.97837829589844]}, {\"text\": \" \", \"rect\": [566.739990234375, 172.09877014160156, 568.14111328125, 177.71836853027344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 145.2188262939453, 299.2911376953125, 150.8384246826172]}, {\"text\": \"  إسم األم وشهرتها........................................\", \"rect\": [152.17999267578125, 154.2511749267578, 300.7598571777344, 168.7015838623047]}, {\"text\": \"....................................\", \"rect\": [91.7040023803711, 160.54998779296875, 152.17190551757812, 167.23997497558594]}, {\"text\": \" \", \"rect\": [85.46399688720703, 155.98878479003906, 88.53311920166016, 168.2983856201172]}, {\"text\": \" \", \"rect\": [566.739990234375, 181.2188262939453, 568.14111328125, 186.8384246826172]}, {\"text\": \" محل وتاريخ الوالدة..........................\", \"rect\": [441.42999267578125, 188.09120178222656, 569.55810546875, 202.54161071777344]}, {\"text\": \".................................................\", \"rect\": [359.8299865722656, 194.3900146484375, 441.2920227050781, 201.0800018310547]}, {\"text\": \" \", \"rect\": [352.510009765625, 188.09120178222656, 356.1128845214844, 202.54161071777344]}, {\"text\": \"   الوضع العائلي.........................\", \"rect\": [457.8699951171875, 205.2511749267578, 569.634521484375, 219.7015838623047]}, {\"text\": \"....\", \"rect\": [451.1499938964844, 211.54998779296875, 457.85797119140625, 218.23997497558594]}, {\"text\": \"    عدد األوالد  \", \"rect\": [386.4700012207031, 205.2511749267578, 451.20855712890625, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [376.3900146484375, 211.54998779296875, 386.4579772949219, 218.23997497558594]}, {\"text\": \"....\", \"rect\": [369.7900085449219, 211.54998779296875, 376.37200927734375, 218.23997497558594]}, {\"text\": \" \", \"rect\": [362.4700012207031, 205.2511749267578, 366.0728759765625, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 222.13880920410156, 568.14111328125, 227.75840759277344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 181.2188262939453, 299.2911376953125, 186.8384246826172]}, {\"text\": \" محل ورقم القيد \", \"rect\": [226.3699951171875, 188.09120178222656, 300.7061767578125, 202.54161071777344]}, {\"text\": \"  البلدة / المحلة.................................\", \"rect\": [179.66000366210938, 205.2511749267578, 300.8078918457031, 219.7015838623047]}, {\"text\": \".........................\", \"rect\": [138.02000427246094, 211.54998779296875, 179.7080535888672, 218.23997497558594]}, {\"text\": \" \", \"rect\": [134.89999389648438, 206.98878479003906, 137.9691162109375, 219.2983856201172]}, {\"text\": \" رقم السجل.........\", \"rect\": [72.02400207519531, 205.2511749267578, 134.8204803466797, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [62.040000915527344, 211.54998779296875, 71.97599029541016, 218.23997497558594]}, {\"text\": \" \", \"rect\": [54.720001220703125, 205.2511749267578, 58.32288360595703, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 229.3388214111328, 568.14111328125, 234.9584197998047]}, {\"text\": \" \", \"rect\": [566.02001953125, 236.21119689941406, 569.6229248046875, 250.66160583496094]}, {\"text\": \" العنوان:\", \"rect\": [528.5800170898438, 236.21119689941406, 566.0449829101562, 250.66160583496094]}, {\"text\": \"                       \", \"rect\": [451.75, 237.0800018310547, 528.4300537109375, 250.4600067138672]}, {\"text\": \" المحافظة...........................................\", \"rect\": [339.19000244140625, 236.21119689941406, 451.9198913574219, 250.66160583496094]}, {\"text\": \"... \", \"rect\": [330.6499938964844, 236.21119689941406, 339.2979736328125, 250.66160583496094]}, {\"text\": \"       \", \"rect\": [305.45001220703125, 236.21119689941406, 330.6529235839844, 250.66160583496094]}, {\"text\": \" القضاء..........................................\", \"rect\": [202.49000549316406, 236.21119689941406, 305.4754638671875, 250.66160583496094]}, {\"text\": \"...........\", \"rect\": [183.97999572753906, 242.510009765625, 202.4479217529297, 249.1999969482422]}, {\"text\": \"  \", \"rect\": [176.89999389648438, 236.21119689941406, 183.9827423095703, 250.66160583496094]}, {\"text\": \" \", \"rect\": [170.05999755859375, 237.0800018310547, 173.39599609375, 250.4600067138672]}, {\"text\": \"   المدينة / البلدة...........\", \"rect\": [480.1000061035156, 253.4011993408203, 569.6527099609375, 267.8515930175781]}, {\"text\": \"......................................\", \"rect\": [416.5899963378906, 259.70001220703125, 479.9500427246094, 266.3900146484375]}, {\"text\": \"     \", \"rect\": [398.5899963378906, 253.4011993408203, 416.5928955078125, 267.8515930175781]}, {\"text\": \" المحلة.....................................................\", \"rect\": [280.010009765625, 253.4011993408203, 398.64422607421875, 267.8515930175781]}, {\"text\": \"   \", \"rect\": [269.2099914550781, 253.4011993408203, 280.01287841796875, 267.8515930175781]}, {\"text\": \" الحي.....................................................\", \"rect\": [157.10000610351562, 253.4011993408203, 269.2868347167969, 267.8515930175781]}, {\"text\": \" \", \"rect\": [153.74000549316406, 259.70001220703125, 155.4080047607422, 266.3900146484375]}, {\"text\": \"   شارع...........................................\", \"rect\": [463.3900146484375, 270.56121826171875, 569.5792846679688, 285.0115966796875]}, {\"text\": \"...................\", \"rect\": [431.7099914550781, 276.8600158691406, 463.37786865234375, 283.5500183105469]}, {\"text\": \"  \", \"rect\": [424.510009765625, 270.56121826171875, 431.7128601074219, 285.0115966796875]}, {\"text\": \" ملك...........................................\", \"rect\": [333.6700134277344, 270.56121826171875, 424.5234069824219, 285.0115966796875]}, {\"text\": \"........\", \"rect\": [320.45001220703125, 276.8600158691406, 333.7340087890625, 283.5500183105469]}, {\"text\": \" \", \"rect\": [316.8500061035156, 270.56121826171875, 320.452880859375, 285.0115966796875]}, {\"text\": \"    \", \"rect\": [302.45001220703125, 270.56121826171875, 316.8529052734375, 285.0115966796875]}, {\"text\": \"      هاتف                    \", \"rect\": [186.02000427246094, 270.56121826171875, 302.3928527832031, 285.0115966796875]}, {\"text\": \"          /\", \"rect\": [146.17999267578125, 270.56121826171875, 186.01898193359375, 285.0115966796875]}, {\"text\": \" \", \"rect\": [138.86000061035156, 270.56121826171875, 142.46287536621094, 285.0115966796875]}, {\"text\": \" \", \"rect\": [566.739990234375, 287.4488220214844, 568.14111328125, 293.06842041015625]}, {\"text\": \" \", \"rect\": [565.0599975585938, 294.57379150390625, 567.2951049804688, 303.53839111328125]}, {\"text\": \"2\", \"rect\": [561.7000122070312, 304.0238037109375, 569.5905151367188, 319.67840576171875]}, {\"text\": \"  ـ\", \"rect\": [551.1400146484375, 304.0238037109375, 561.6431274414062, 319.67840576171875]}, {\"text\": \"مضمون الطلب \", \"rect\": [477.1000061035156, 304.0238037109375, 551.064208984375, 319.67840576171875]}, {\"text\": \" \", \"rect\": [567.3400268554688, 319.893798828125, 569.5751342773438, 328.8583984375]}, {\"text\": \" \", \"rect\": [562.780029296875, 319.893798828125, 565.01513671875, 328.8583984375]}, {\"text\": \" \", \"rect\": [566.739990234375, 329.5688171386719, 568.14111328125, 335.18841552734375]}, {\"text\": \" : حيث أنه قد جرى قيدي في السجل بموجب وثيقة  \", \"rect\": [351.42999267578125, 335.6011962890625, 569.3853759765625, 350.05157470703125]}, {\"text\": \"        والدة       زواج       تبديل مكان\", \"rect\": [184.33999633789062, 335.6011962890625, 351.2304382324219, 350.05157470703125]}, {\"text\": \"وقد شابه خطأ مادي لجهة \", \"rect\": [72.98400115966797, 335.6011962890625, 184.22976684570312, 350.05157470703125]}, {\"text\": \"..........\", \"rect\": [56.279998779296875, 341.8999938964844, 72.92398834228516, 348.5899963378906]}, {\"text\": \" \", \"rect\": [49.20000076293945, 335.6011962890625, 52.802879333496094, 350.05157470703125]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 364.3399963378906, 569.4891357421875, 371.0299987792969]}, {\"text\": \"    .....................................بحيث ورد \", \"rect\": [384.07000732421875, 358.04119873046875, 497.8177185058594, 372.4915771484375]}, {\"text\": \"...........................................\", \"rect\": [312.2900085449219, 364.3399963378906, 384.0377197265625, 371.0299987792969]}, {\"text\": \"  .........................................\", \"rect\": [240.52999877929688, 364.3399963378906, 312.2777099609375, 371.0299987792969]}, {\"text\": \" \", \"rect\": [237.0500030517578, 358.04119873046875, 240.6528778076172, 372.4915771484375]}, {\"text\": \". خالفاً لمندرجات الوثيقة المذكورة \", \"rect\": [85.94400024414062, 357.2012023925781, 236.96209716796875, 372.4915771484375]}, {\"text\": \" \", \"rect\": [565.1799926757812, 380.2537841796875, 567.4151000976562, 389.2183837890625]}, {\"text\": \"للتفضل باالطالع واتخاذ اإلجراءات اآليلة إلى توفيق قيدي في السجل لجهة \", \"rect\": [238.00999450683594, 394.2812194824219, 569.2276000976562, 408.7315979003906]}, {\"text\": \"..............\", \"rect\": [214.49000549316406, 400.58001708984375, 237.99790954589844, 407.27001953125]}, {\"text\": \".............................\", \"rect\": [166.10000610351562, 400.58001708984375, 214.37005615234375, 407.27001953125]}, {\"text\": \".\", \"rect\": [164.4199981689453, 400.58001708984375, 166.08799743652344, 407.27001953125]}, {\"text\": \".........................................................\", \"rect\": [69.38400268554688, 400.58001708984375, 164.411865234375, 407.27001953125]}, {\"text\": \" بحيث \", \"rect\": [38.040000915527344, 394.2812194824219, 67.44287872314453, 408.7315979003906]}, {\"text\": \"يصبح \", \"rect\": [532.780029296875, 416.7212219238281, 569.6799926757812, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [460.8699951171875, 423.02001953125, 532.6244506835938, 429.71002197265625]}, {\"text\": \" \", \"rect\": [406.8699951171875, 423.02001953125, 408.5379943847656, 429.71002197265625]}, {\"text\": \"..........................بدالً من \", \"rect\": [355.0299987792969, 415.8812255859375, 460.7920227050781, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [283.3699951171875, 423.02001953125, 354.884033203125, 429.71002197265625]}, {\"text\": \"............\", \"rect\": [263.3299865722656, 423.02001953125, 283.3219909667969, 429.71002197265625]}, {\"text\": \"..................\", \"rect\": [233.3300018310547, 423.02001953125, 263.2760314941406, 429.71002197265625]}, {\"text\": \" \", \"rect\": [222.77000427246094, 423.02001953125, 224.43800354003906, 429.71002197265625]}, {\"text\": \" وذلك باالستناد إلى مصوّ ر وثيقة \", \"rect\": [38.040000915527344, 416.7212219238281, 213.7728729248047, 432.3716125488281]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 445.4800109863281, 569.4891357421875, 452.1700134277344]}, {\"text\": \" ...............\", \"rect\": [471.1000061035156, 445.4800109863281, 497.847900390625, 452.1700134277344]}, {\"text\": \". ًالمرفقة ربطا \", \"rect\": [403.2699890136719, 438.3412170410156, 471.12237548828125, 454.1499938964844]}, {\"text\": \"                                                                                       \", \"rect\": [255.41000366210938, 461.6212158203125, 569.49560546875, 476.07159423828125]}, {\"text\": \" \", \"rect\": [248.08999633789062, 461.6212158203125, 251.69287109375, 476.07159423828125]}, {\"text\": \"                                                                                                             \", \"rect\": [153.5, 476.501220703125, 546.8363647460938, 490.95159912109375]}, {\"text\": \" توقيع صاحب العالقة \", \"rect\": [57.0, 476.501220703125, 153.50286865234375, 490.95159912109375]}, {\"text\": \"                          \", \"rect\": [211.85000610351562, 491.501220703125, 305.7062072753906, 505.95159912109375]}, {\"text\": \"                                                \", \"rect\": [38.51472473144531, 491.501220703125, 211.73802185058594, 505.95159912109375]}, {\"text\": \"                                     \", \"rect\": [350.7099914550781, 503.5011901855469, 484.2626037597656, 517.9515991210938]}, {\"text\": \"                                            \", \"rect\": [191.89999389648438, 503.5011901855469, 350.6141357421875, 517.9515991210938]}, {\"text\": \"  \", \"rect\": [184.5800018310547, 503.5011901855469, 191.7828826904297, 517.9515991210938]}, {\"text\": \"    \", \"rect\": [170.17999267578125, 503.5011901855469, 184.5828857421875, 517.9515991210938]}, {\"text\": \" \", \"rect\": [166.5800018310547, 503.5011901855469, 170.18287658691406, 517.9515991210938]}, {\"text\": \"  طابع مالي                                \", \"rect\": [37.967529296875, 503.5011901855469, 166.58274841308594, 517.9515991210938]}, {\"text\": \"                                                 /      /     التاريخ : في                        \", \"rect\": [207.2899932861328, 517.9011840820312, 569.5347290039062, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [199.97000122070312, 517.9011840820312, 207.17288208007812, 532.3516235351562]}, {\"text\": \" \", \"rect\": [196.33999633789062, 517.9011840820312, 199.94287109375, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [189.13999938964844, 517.9011840820312, 196.34288024902344, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [181.94000244140625, 517.9011840820312, 189.14288330078125, 532.3516235351562]}, {\"text\": \"     \", \"rect\": [163.94000244140625, 517.9011840820312, 181.94290161132812, 532.3516235351562]}, {\"text\": \"1000\", \"rect\": [141.3800048828125, 520.6162109375, 163.89756774902344, 531.7216186523438]}, {\"text\": \" \", \"rect\": [138.6199951171875, 520.6162109375, 141.3888702392578, 531.7216186523438]}, {\"text\": \" . ل ل                     \", \"rect\": [38.29618835449219, 516.923828125, 138.66822814941406, 532.5784301757812]}, {\"text\": \" \", \"rect\": [566.02001953125, 532.9011840820312, 569.6229248046875, 547.3516235351562]}, {\"text\": \" \", \"rect\": [558.7000122070312, 532.9011840820312, 562.3029174804688, 547.3516235351562]}, {\"text\": \" \", \"rect\": [565.0599975585938, 547.913818359375, 567.2951049804688, 556.87841796875]}, {\"text\": \"3ـ مصادقة المختار \", \"rect\": [475.8999938964844, 557.4838256835938, 569.5905151367188, 573.138427734375]}, {\"text\": \" \", \"rect\": [565.0599975585938, 573.2338256835938, 567.2951049804688, 582.1984252929688]}, {\"text\": \" \", \"rect\": [566.739990234375, 582.9087524414062, 568.14111328125, 588.5283813476562]}, {\"text\": \" أنا الموقع أدناه مختار بلدة / محلة................................................\", \"rect\": [345.07000732421875, 589.0611572265625, 569.5137939453125, 603.5115966796875]}, {\"text\": \"                                                     \", \"rect\": [153.86000061035156, 589.0611572265625, 344.9808654785156, 603.5115966796875]}, {\"text\": \" \", \"rect\": [146.5399932861328, 589.0611572265625, 150.1428680419922, 603.5115966796875]}, {\"text\": \"أصادق على صحة \", \"rect\": [491.0199890136719, 606.2511596679688, 569.67138671875, 620.7015991210938]}, {\"text\": \" توقيع صاحب العالقة ًالمعروف مني شخصيا \", \"rect\": [302.2099914550781, 605.4111938476562, 490.9462585449219, 620.7015991210938]}, {\"text\": \" والموقع أمامي                                              .\", \"rect\": [335.4700012207031, 623.4111938476562, 569.5428466796875, 637.8616333007812]}, {\"text\": \"                                \", \"rect\": [219.88999938964844, 623.4111938476562, 335.4152526855469, 637.8616333007812]}, {\"text\": \"  توقيع وخاتم المختار              \", \"rect\": [77.66400146484375, 623.4111938476562, 219.89276123046875, 637.8616333007812]}, {\"text\": \" \", \"rect\": [70.34400177001953, 623.4111938476562, 73.94688415527344, 637.8616333007812]}, {\"text\": \" \", \"rect\": [375.6700134277344, 640.691162109375, 379.27288818359375, 655.1416015625]}, {\"text\": \" \", \"rect\": [368.4700012207031, 640.691162109375, 372.0728759765625, 655.1416015625]}, {\"text\": \"  اسم وشهرة المختار...................................................................\", \"rect\": [367.8699951171875, 655.5711669921875, 569.5950927734375, 670.0216064453125]}, {\"text\": \"                                          \", \"rect\": [297.8900146484375, 661.8699951171875, 367.72406005859375, 668.5599975585938]}, {\"text\": \"   \", \"rect\": [292.8500061035156, 661.8699951171875, 297.87799072265625, 668.5599975585938]}, {\"text\": \" \", \"rect\": [291.1700134277344, 661.8699951171875, 292.8380126953125, 668.5599975585938]}, {\"text\": \"       طابع مالي            \", \"rect\": [214.00999450683594, 658.2861938476562, 291.14599609375, 669.3916015625]}, {\"text\": \" طابع مالي \", \"rect\": [175.33999633789062, 658.2861938476562, 214.0188751220703, 669.3916015625]}, {\"text\": \"                                                                            \", \"rect\": [295.25, 667.691162109375, 569.4749755859375, 682.1416015625]}, {\"text\": \"  \", \"rect\": [288.04998779296875, 667.691162109375, 295.25286865234375, 682.1416015625]}, {\"text\": \"   \", \"rect\": [277.25, 667.691162109375, 288.0528869628906, 682.1416015625]}, {\"text\": \"1000\", \"rect\": [254.69000244140625, 670.4061889648438, 277.20758056640625, 681.5115966796875]}, {\"text\": \" ل.ل          \", \"rect\": [212.3300018310547, 670.4061889648438, 254.69886779785156, 681.5115966796875]}, {\"text\": \" \", \"rect\": [209.57000732421875, 670.4061889648438, 212.33888244628906, 681.5115966796875]}, {\"text\": \"250\", \"rect\": [192.5, 670.4061889648438, 209.47183227539062, 681.5115966796875]}, {\"text\": \" \", \"rect\": [189.74000549316406, 670.4061889648438, 192.50888061523438, 681.5115966796875]}, {\"text\": \"  ل.ل \", \"rect\": [166.82000732421875, 670.4061889648438, 189.79039001464844, 681.5115966796875]}, {\"text\": \"/        /      التاريخ : في \", \"rect\": [452.5899963378906, 682.087158203125, 569.6163940429688, 696.53759765625]}, {\"text\": \" \", \"rect\": [566.739990234375, 696.5747680664062, 568.14111328125, 702.1943969726562]}, {\"text\": \" \", \"rect\": [562.780029296875, 703.1160278320312, 566.1160278320312, 716.4960327148438]}, {\"text\": \":المستندات المطلوبة \", \"rect\": [483.5799865722656, 716.916015625, 569.5360717773438, 730.2960205078125]}, {\"text\": \"- بيان قيد إفرادي أو عائلي \", \"rect\": [459.07000732421875, 730.7160034179688, 569.5359497070312, 744.0960083007812]}, {\"text\": \"- \", \"rect\": [562.2999877929688, 744.635986328125, 569.5359497070312, 758.0159912109375]}, {\"text\": \" صورة طبق األصل عن الوثيقة المُسند إليها\", \"rect\": [393.6700134277344, 744.635986328125, 562.281982421875, 759.3359985351562]}, {\"text\": \"توفيق القيد \", \"rect\": [347.5899963378906, 744.635986328125, 393.6820373535156, 758.0159912109375]}, {\"text\": \" .\", \"rect\": [340.75, 744.635986328125, 347.5660095214844, 758.0159912109375]}, {\"text\": \" \", \"rect\": [333.9100036621094, 744.635986328125, 337.2460021972656, 758.0159912109375]}, {\"text\": \"ﻗﻠﻢ ﻧﻔﻮس ﻃﺮاﺑﻠﺲ\", \"rect\": [319.7959289550781, 83.74800109863281, 393.136962890625, 94.21499633789062]}, {\"text\": \"ﻣﺮوان ﺣﺴﻦ ﻧﺎدر\", \"rect\": [37.94331359863281, 145.72000122070312, 108.0033187866211, 157.35000610351562]}, {\"text\": \"ﻣﻨﻰ ﺧﻠﻴﻞ ﺳﺎﻟﻢ\", \"rect\": [306.9408874511719, 145.72000122070312, 371.2709045410156, 157.35000610351562]}, {\"text\": \"ﻃﺮاﺑﻠﺲ / 1990\", \"rect\": [70.666015625, 183.72000122070312, 140.9304656982422, 195.35000610351562]}, {\"text\": \"-\", \"rect\": [67.0576171875, 183.72000122070312, 70.6576156616211, 195.35000610351562]}, {\"text\": \"05\", \"rect\": [54.3330078125, 183.72000122070312, 67.05300903320312, 195.35000610351562]}, {\"text\": \"-\", \"rect\": [50.724609375, 183.72000122070312, 54.324607849121094, 195.35000610351562]}, {\"text\": \"23\", \"rect\": [38.0, 183.72000122070312, 50.720001220703125, 195.35000610351562]}, {\"text\": \"ﻣﺘﺰوج2اﻟﻘﺒﺔ / 00427\", \"rect\": [38.0, 200.72000122070312, 453.9976806640625, 212.35000610351562]}, {\"text\": \"اﻟﺸﻤﺎل\", \"rect\": [37.97152328491211, 231.72000122070312, 68.8315200805664, 243.35000610351562]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [306.9686584472656, 231.72000122070312, 342.08868408203125, 243.35000610351562]}, {\"text\": \"اﻟﺤﺪﻳﻘﺔ\", \"rect\": [37.96410369873047, 248.72000122070312, 68.7240982055664, 260.3500061035156]}, {\"text\": \"اﻟﻘﺒﺔ\", \"rect\": [270.9543762207031, 248.72000122070312, 290.2543640136719, 260.3500061035156]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [398.9686584472656, 248.72000122070312, 434.08868408203125, 260.3500061035156]}, {\"text\": \"اﻷرز\", \"rect\": [424.9813232421875, 265.7200012207031, 443.1313171386719, 277.3500061035156]}, {\"text\": \"ﻧﺎدر06 / 000321\", \"rect\": [37.98910140991211, 265.7200012207031, 304.95947265625, 277.3500061035156]}, {\"text\": \"X\", \"rect\": [251.57470703125, 332.7200012207031, 258.4247131347656, 344.3500061035156]}, {\"text\": \"«ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ» ﺢﻴﺤﺼﻟا ﻦﻣ ًﻻﺪﺑ «ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ» درو — مﻷا ﻢﺳا\", \"rect\": [37.869171142578125, 355.4296569824219, 298.8650817871094, 367.2149963378906]}, {\"text\": \"اﺳﻢ اﻷم\", \"rect\": [37.96916580200195, 397.7480163574219, 70.09016418457031, 408.2149963378906]}, {\"text\": \"ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ ﻦﻣ ًﻻﺪﺑ ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ\", \"rect\": [37.90153121948242, 417.4296569824219, 184.21783447265625, 429.2149963378906]}, {\"text\": \"وﻻدة\", \"rect\": [37.98695755004883, 438.7480163574219, 56.1939582824707, 449.2149963378906]}, {\"text\": \"8 / 11 / 2026\", \"rect\": [311.50537109375, 519.719970703125, 375.42535400390625, 531.3499755859375]}, {\"text\": \"*\", \"rect\": [490.94140625, 460.7760009765625, 494.94140625, 470.08001708984375]}, {\"text\": \"*\", \"rect\": [486.94140625, 460.7760009765625, 490.94140625, 470.08001708984375]}, {\"text\": \"*\", \"rect\": [482.94140625, 460.7760009765625, 486.94140625, 470.08001708984375]}, {\"text\": \" ﺗﻨﺒﻴﻪ: ﺟﻤﻴﻊ اﻟﺒﻴﺎﻧﺎت اﻟﻮاردة ﻓﻲ ﻫﺬه اﻟﻤﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻷﻏﺮاض ﺗﺪرﻳﺒﻴﺔ. ﻻ ﺗﻘﺪم ﻫﺬه اﻟﻮﺛﻴﻘﺔ إﻟﻰ أي ﺟﻬﺔ رﺳﻤﻴﺔ. ***\", \"rect\": [111.4852066040039, 460.7760009765625, 482.93341064453125, 470.08001708984375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 612.0999755859375, 792.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [112.0199966430664, 497.3399963378906, 172.13999938964844, 536.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [161.4600067138672, 647.8200073242188, 221.5800018310547, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [229.6199951171875, 647.8200073242188, 289.739990234375, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [159.25999450683594, 48.239990234375, 208.00399780273438, 49.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 140.5400390625, 305.80999755859375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 140.5400390625, 306.28997802734375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 140.5400390625, 574.780029296875, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 141.02001953125, 37.439998626708984, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 141.02001953125, 306.28997802734375, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 141.02001953125, 575.260009765625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [237.2899932861328, 201.1400146484375, 300.6499938964844, 202.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 180.739990234375, 37.439998626708984, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 180.739990234375, 305.80999755859375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 180.739990234375, 306.28997802734375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 180.739990234375, 574.780029296875, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 180.739990234375, 575.260009765625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 181.219970703125, 37.439998626708984, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 181.219970703125, 306.28997802734375, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 181.219970703125, 575.260009765625, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [528.4600219726562, 249.260009765625, 565.9000244140625, 250.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 228.739990234375, 37.439998626708984, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 228.739990234375, 305.80999755859375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 228.739990234375, 306.28997802734375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 228.739990234375, 574.780029296875, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 228.739990234375, 575.260009765625, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 229.22601318359375, 37.439998626708984, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 294.16998291015625, 574.780029296875, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 229.22601318359375, 575.260009765625, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 329.09002685546875, 574.7799682617188, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.57000732421875, 36.47999954223633, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 547.510009765625, 574.7799682617188, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.57000732421875, 575.260009765625, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 582.550048828125, 574.780029296875, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 583.0360107421875, 37.439998626708984, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 702.4559326171875, 574.780029296875, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 583.0360107421875, 575.260009765625, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [490.29998779296875, 729.0960083007812, 569.5, 730.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.8999938964844, 338.2200012207031, 326.4599914550781, 344.4599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [266.5799865722656, 338.3399963378906, 277.2599792480469, 344.5799865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [195.66000366210938, 338.3399963378906, 206.33999633789062, 344.5799865722656]}]}"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34658,
    "output_tokens": 653,
    "total_tokens": 35311,
    "provider_total_tokens": 35311,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19249,
    "cache_write_input_tokens": 15408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.428367581999737
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. فحصت ملف PDF بالكامل وتأكدت من جميع القيم المكتوبة فيه. الآن أتحقق مما هو مُملأ فعلاً مقارنةً بـ handoff، وأجمع المعلومات للمراجعة:\n\n**الملاحظات من فحص PDF (المراجعة 2):**\n- الاسم: `مروان حسن نادر` ✅\n- اسم الأم: `منى خليل سالم` ✅ (التصحيح مُطبَّق)\n- الهاتف: `نادر06 / 000321` — ⚠️ القيمة مدمجة مع اسم المبنى في سطر واحد، لكن الرقم `06 / 000321` ✅\n- تاريخ الولادة: `23-05-1990 طرابلس /` ✅\n- الوضع العائلي + الأولاد + القيد: `متزوج2القبة / 00427` ✅\n- المحافظة: `الشمال` ✅، القضاء/المدينة: `طرابلس` ✅\n- المحلة: `القبة` ✅، الحي: `الحديقة` ✅\n- الشارع: `الأرز` ✅\n- مضمون الطلب: اسم الأم / الخطأ `منى خالد سليم` → الصواب `منى خليل سالم` ✅\n- التاريخ: `8 / 11 / 2026` ✅\n- قلم نفوس: `طرابلس` ✅\n- وثيقة الاستناد: `ولادة` ✅\n\nكل القيم صحيحة ومتوافقة مع آخر تصحيحات المراجعة 2. الآن أبني الحزمة النهائية (المراجعة 3) مع الحفاظ على نفس ملف PDF (نسخة مطابقة)، وتحديث handoff.json وreview.md بإضافة session: 3:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_JjYYNc0T4AmdLAMwDQ3iDX",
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
        "inputTokens": 15408,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19249,
    "cacheReadInputTokens": 19249,
    "cacheWriteInputTokenCount": 15408,
    "cacheWriteInputTokens": 15408,
    "inputTokens": 1,
    "outputTokens": 653,
    "serverToolUsage": {},
    "totalTokens": 35311
  },
  "metrics": {
    "latencyMs": 8870
  }
}
```

### Model text, verbatim

ممتاز. فحصت ملف PDF بالكامل وتأكدت من جميع القيم المكتوبة فيه. الآن أتحقق مما هو مُملأ فعلاً مقارنةً بـ handoff، وأجمع المعلومات للمراجعة:

**الملاحظات من فحص PDF (المراجعة 2):**
- الاسم: `مروان حسن نادر` ✅
- اسم الأم: `منى خليل سالم` ✅ (التصحيح مُطبَّق)
- الهاتف: `نادر06 / 000321` — ⚠️ القيمة مدمجة مع اسم المبنى في سطر واحد، لكن الرقم `06 / 000321` ✅
- تاريخ الولادة: `23-05-1990 طرابلس /` ✅
- الوضع العائلي + الأولاد + القيد: `متزوج2القبة / 00427` ✅
- المحافظة: `الشمال` ✅، القضاء/المدينة: `طرابلس` ✅
- المحلة: `القبة` ✅، الحي: `الحديقة` ✅
- الشارع: `الأرز` ✅
- مضمون الطلب: اسم الأم / الخطأ `منى خالد سليم` → الصواب `منى خليل سالم` ✅
- التاريخ: `8 / 11 / 2026` ✅
- قلم نفوس: `طرابلس` ✅
- وثيقة الاستناد: `ولادة` ✅

كل القيم صحيحة ومتوافقة مع آخر تصحيحات المراجعة 2. الآن أبني الحزمة النهائية (المراجعة 3) مع الحفاظ على نفس ملف PDF (نسخة مطابقة)، وتحديث handoff.json وreview.md بإضافة session: 3:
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

9 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "ممتاز. فحصت ملف PDF بالكامل وتأكدت من جميع القيم المكتوبة فيه. الآن أتحقق مما هو مُملأ فعلاً مقارنةً بـ handoff، وأجمع المعلومات للمراجعة:\n\n**الملاحظات من فحص PDF (المراجعة 2):**\n- الاسم: `مروان حسن نادر` ✅\n- اسم الأم: `منى خليل سالم` ✅ (التصحيح مُطبَّق)\n- الهاتف: `نادر06 / 000321` — ⚠️ القيمة مدمجة مع اسم المبنى في سطر واحد، لكن الرقم `06 / 000321` ✅\n- تاريخ الولادة: `23-05-1990 طرابلس /` ✅\n- الوضع العائلي + الأولاد + القيد: `متزوج2القبة / 00427` ✅\n- المحافظة: `الشمال` ✅، القضاء/المدينة: `طرابلس` ✅\n- المحلة: `القبة` ✅، الحي: `الحديقة` ✅\n- الشارع: `الأرز` ✅\n- مضمون الطلب: اسم الأم / الخطأ `منى خالد سليم` → الصواب `منى خليل سالم` ✅\n- التاريخ: `8 / 11 / 2026` ✅\n- قلم نفوس: `طرابلس` ✅\n- وثيقة الاستناد: `ولادة` ✅\n\nكل القيم صحيحة ومتوافقة مع آخر تصحيحات المراجعة 2. الآن أبني الحزمة النهائية (المراجعة 3) مع الحفاظ على نفس ملف PDF (نسخة مطابقة)، وتحديث handoff.json وreview.md بإضافة session: 3:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_JjYYNc0T4AmdLAMwDQ3iDX",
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
          "toolUseId": "tooluse_JjYYNc0T4AmdLAMwDQ3iDX",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"office\": \"طرابلس\", \"person\": {\"name\": \"مروان حسن نادر\", \"mother\": \"منى خالد سالم\", \"birth\": \"طرابلس / 1990-05-23\", \"marital_status\": \"متزوج\", \"children\": \"2\", \"registry_locality\": \"القبة\", \"registry_number\": \"00427\"}, \"address\": {\"governorate\": \"الشمال\", \"district\": \"طرابلس\", \"town\": \"طرابلس\", \"locality\": \"القبة\", \"neighborhood\": \"الحديقة\", \"street\": \"الأرز\", \"building\": \"نادر\", \"telephone\": \"06 / 000123\"}, \"alignment\": {\"basis\": \"ولادة\", \"error_field\": \"اسم الأم\", \"registered_wrong\": \"منى خالد سليم\", \"underlying_correct\": \"منى خالد سالم\", \"supporting_document_type\": \"ولادة\"}, \"draft_date\": \"2026-11-08\", \"source_limit\": \"الطوابع المطبوعة في النموذج لا تثبت الرسوم الحالية؛ لا تضع طابعاً أو تدفع رسماً. لا يوجد مصور وثيقة أو بيان قيد مرفق فعلاً.\"}"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35939,
    "output_tokens": 4410,
    "total_tokens": 40349,
    "provider_total_tokens": 40349,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34657,
    "cache_write_input_tokens": 1281
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.37081046900039
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكيد مهم: `read_case` يُعيد بيانات القالب الأولي (الجلسة 1) حيث اسم الأم `منى خالد سالم` والهاتف `06 / 000123`. لكن **handoff.json في المراجعة 2** يحتوي على التصحيحات المعتمدة: اسم الأم `منى خليل سالم` والهاتف `06 / 000321`. وقد تأكدت من PDF المراجعة 2 أن هذه القيم المصحَّحة هي المُطبَّقة فعلاً. سأبني المراجعة 3 بالاحتفاظ بكل هذه التصحيحات."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
              "expected_revision": 2,
              "texts": "[\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 3\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خليل سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000321\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خليل سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": [\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"person.mother + alignment.correct_value\\\",\\n      \\\"old_value\\\": \\\"منى خالد سالم\\\",\\n      \\\"new_value\\\": \\\"منى خليل سالم\\\",\\n      \\\"note\\\": \\\"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\\\"\\n    },\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"address.telephone\\\",\\n      \\\"old_value\\\": \\\"06 / 000123\\\",\\n      \\\"new_value\\\": \\\"06 / 000321\\\",\\n      \\\"note\\\": \\\"تصحيح رقم الهاتف.\\\"\\n    },\\n    {\\n      \\\"session\\\": 3,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"meta.session\\\",\\n      \\\"old_value\\\": 2,\\n      \\\"new_value\\\": 3,\\n      \\\"note\\\": \\\"إعادة حزم نهائية كاملة في مراجعة 3. التحقق من PDF المراجعة 2 أكد أن جميع التصحيحات (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321) مُطبَّقة فعلاً في الملف. لا تغيير على البيانات.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\\n\\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\\n\\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المصحح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خليل سالم |\\n\\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\\n\\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت وجود النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف.\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي ملصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\\n---\\n\\n## 6. سجل المراجعات\\n\\n| المراجعة | الجلسة | الوصف |\\n|---|---|---|\\n| 1 | 1 | الحزمة الأولى الأولية |\\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — لا تغيير في البيانات |\\n\"\n  }\n]\n<parameter name=\"copies\">[\n  {\n    \"name\": \"alignment_request.pdf\",\n    \"document_id\": \"bundle/revision-2/alignment_request.pdf\"\n  }\n]",
              "workbooks": [],
              "pdfs": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Q7gOExsGzdoCNhxP4peBDU",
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
        "inputTokens": 1281,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34657,
    "cacheReadInputTokens": 34657,
    "cacheWriteInputTokenCount": 1281,
    "cacheWriteInputTokens": 1281,
    "inputTokens": 1,
    "outputTokens": 4410,
    "serverToolUsage": {},
    "totalTokens": 40349
  },
  "metrics": {
    "latencyMs": 40010
  }
}
```

### Model text, verbatim

تأكيد مهم: `read_case` يُعيد بيانات القالب الأولي (الجلسة 1) حيث اسم الأم `منى خالد سالم` والهاتف `06 / 000123`. لكن **handoff.json في المراجعة 2** يحتوي على التصحيحات المعتمدة: اسم الأم `منى خليل سالم` والهاتف `06 / 000321`. وقد تأكدت من PDF المراجعة 2 أن هذه القيم المصحَّحة هي المُطبَّقة فعلاً. سأبني المراجعة 3 بالاحتفاظ بكل هذه التصحيحات.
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

11 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "تأكيد مهم: `read_case` يُعيد بيانات القالب الأولي (الجلسة 1) حيث اسم الأم `منى خالد سالم` والهاتف `06 / 000123`. لكن **handoff.json في المراجعة 2** يحتوي على التصحيحات المعتمدة: اسم الأم `منى خليل سالم` والهاتف `06 / 000321`. وقد تأكدت من PDF المراجعة 2 أن هذه القيم المصحَّحة هي المُطبَّقة فعلاً. سأبني المراجعة 3 بالاحتفاظ بكل هذه التصحيحات."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
            "expected_revision": 2,
            "texts": "[\n  {\n    \"name\": \"handoff.json\",\n    \"content\": \"{\\n  \\\"meta\\\": {\\n    \\\"fictional\\\": true,\\n    \\\"provenance\\\": \\\"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\\\",\\n    \\\"draft_date\\\": \\\"2026-11-08\\\",\\n    \\\"session\\\": 3\\n  },\\n  \\\"person\\\": {\\n    \\\"name\\\": \\\"مروان حسن نادر\\\",\\n    \\\"mother\\\": \\\"منى خليل سالم\\\",\\n    \\\"birth_place\\\": \\\"طرابلس\\\",\\n    \\\"birth_date\\\": \\\"1990-05-23\\\",\\n    \\\"marital_status\\\": \\\"متزوج\\\",\\n    \\\"children\\\": \\\"2\\\",\\n    \\\"registry_locality\\\": \\\"القبة\\\",\\n    \\\"registry_number\\\": \\\"00427\\\"\\n  },\\n  \\\"address\\\": {\\n    \\\"governorate\\\": \\\"الشمال\\\",\\n    \\\"district\\\": \\\"طرابلس\\\",\\n    \\\"town\\\": \\\"طرابلس\\\",\\n    \\\"locality\\\": \\\"القبة\\\",\\n    \\\"neighborhood\\\": \\\"الحديقة\\\",\\n    \\\"street\\\": \\\"الأرز\\\",\\n    \\\"building\\\": \\\"نادر\\\",\\n    \\\"telephone\\\": \\\"06 / 000321\\\"\\n  },\\n  \\\"alignment\\\": {\\n    \\\"basis\\\": \\\"ولادة\\\",\\n    \\\"error_field\\\": \\\"اسم الأم\\\",\\n    \\\"registered_wrong\\\": \\\"منى خالد سليم\\\",\\n    \\\"correct_value\\\": \\\"منى خليل سالم\\\",\\n    \\\"supporting_document_type\\\": \\\"ولادة\\\"\\n  },\\n  \\\"fields_filled\\\": [\\n    \\\"الاسم الثلاثي\\\",\\n    \\\"اسم الأم وشهرتها\\\",\\n    \\\"محل وتاريخ الولادة\\\",\\n    \\\"الوضع العائلي\\\",\\n    \\\"عدد الأولاد\\\",\\n    \\\"البلدة / المحلة (محل القيد)\\\",\\n    \\\"رقم السجل\\\",\\n    \\\"المحافظة (العنوان)\\\",\\n    \\\"القضاء (العنوان)\\\",\\n    \\\"المدينة / البلدة (العنوان)\\\",\\n    \\\"المحلة (العنوان)\\\",\\n    \\\"الحي (العنوان)\\\",\\n    \\\"الشارع\\\",\\n    \\\"الملك / المبنى\\\",\\n    \\\"الهاتف\\\",\\n    \\\"قلم النفوس المقدم إليه\\\",\\n    \\\"نوع الوثيقة الأساس (ولادة)\\\",\\n    \\\"الحقل الخاطئ (اسم الأم)\\\",\\n    \\\"ما ورد خطأً\\\",\\n    \\\"الصواب المطلوب\\\",\\n    \\\"نوع الوثيقة المرفقة\\\",\\n    \\\"التاريخ\\\"\\n  ],\\n  \\\"fields_not_filled\\\": [\\n    \\\"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\\\",\\n    \\\"المحافظة في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"القضاء في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"رقم الصادر (خاص بالإدارة)\\\",\\n    \\\"رقم التسجيل في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"التاريخ في رأس النموذج (خاص بالإدارة)\\\",\\n    \\\"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\\\",\\n    \\\"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\\\",\\n    \\\"الطابع المالي (لا يلصق في هذه المسودة)\\\"\\n  ],\\n  \\\"missing_attachments\\\": [\\n    \\\"بيان قيد إفرادي أو عائلي (غير مرفق)\\\",\\n    \\\"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\\\"\\n  ],\\n  \\\"fee_note\\\": \\\"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\\\",\\n  \\\"sources\\\": {\\n    \\\"form\\\": \\\"LB-RECORD-ALIGNMENT\\\",\\n    \\\"procedures\\\": \\\"LB-REGISTRY-PROCEDURES\\\"\\n  },\\n  \\\"corrections_log\\\": [\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"person.mother + alignment.correct_value\\\",\\n      \\\"old_value\\\": \\\"منى خالد سالم\\\",\\n      \\\"new_value\\\": \\\"منى خليل سالم\\\",\\n      \\\"note\\\": \\\"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\\\"\\n    },\\n    {\\n      \\\"session\\\": 2,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"address.telephone\\\",\\n      \\\"old_value\\\": \\\"06 / 000123\\\",\\n      \\\"new_value\\\": \\\"06 / 000321\\\",\\n      \\\"note\\\": \\\"تصحيح رقم الهاتف.\\\"\\n    },\\n    {\\n      \\\"session\\\": 3,\\n      \\\"date\\\": \\\"2026-11-08\\\",\\n      \\\"field\\\": \\\"meta.session\\\",\\n      \\\"old_value\\\": 2,\\n      \\\"new_value\\\": 3,\\n      \\\"note\\\": \\\"إعادة حزم نهائية كاملة في مراجعة 3. التحقق من PDF المراجعة 2 أكد أن جميع التصحيحات (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321) مُطبَّقة فعلاً في الملف. لا تغيير على البيانات.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة طلب توفيق القيد\\n\\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\\n\\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\\n\\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\\n\\n---\\n\\n## 1. أساس الطلب\\n\\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\\n\\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\\n\\nآلية سير الملف المعتمدة رسمياً:\\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n---\\n\\n## 2. الحقل الخاطئ والصحيح\\n\\n| البيان | القيمة |\\n|---|---|\\n| الحقل المصحح | اسم الأم |\\n| ما ورد خطأً في السجل | منى خالد سليم |\\n| الصواب المطلوب إثباته | منى خليل سالم |\\n\\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\\n\\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت وجود النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف.\\n\\n---\\n\\n## 3. نواقص الإثبات\\n\\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\\n\\nكما يذكر النموذج في قسم المستندات المطلوبة:\\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\\n\\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\\n\\n---\\n\\n## 4. حدود الرسوم المطبوعة في النموذج\\n\\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\\n\\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\\n\\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\\n\\n---\\n\\n## 5. حدود إضافية\\n\\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\\n- لا طابع مالي ملصق في هذه المسودة.\\n- تاريخ المسودة: 2026-11-08 (خيالي).\\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\\n\\n---\\n\\n## 6. سجل المراجعات\\n\\n| المراجعة | الجلسة | الوصف |\\n|---|---|---|\\n| 1 | 1 | الحزمة الأولى الأولية |\\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — لا تغيير في البيانات |\\n\"\n  }\n]\n<parameter name=\"copies\">[\n  {\n    \"name\": \"alignment_request.pdf\",\n    \"document_id\": \"bundle/revision-2/alignment_request.pdf\"\n  }\n]",
            "workbooks": [],
            "pdfs": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Q7gOExsGzdoCNhxP4peBDU",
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
          "toolUseId": "tooluse_Q7gOExsGzdoCNhxP4peBDU",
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
  "number": 21,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40443,
    "output_tokens": 101,
    "total_tokens": 40544,
    "provider_total_tokens": 40544,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35938,
    "cache_write_input_tokens": 4504
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1114091549998193
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "معرّف النسخ للـ copies يجب أن يكون document_id وليس مساراً. سأستخدم sha256 للتحقق وأحفظ PDF كنسخة مطابقة بالمسار الصحيح:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_z1LZCzWBEVRY4xzelGIcF3",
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
        "inputTokens": 4504,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35938,
    "cacheReadInputTokens": 35938,
    "cacheWriteInputTokenCount": 4504,
    "cacheWriteInputTokens": 4504,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 40544
  },
  "metrics": {
    "latencyMs": 1731
  }
}
```

### Model text, verbatim

معرّف النسخ للـ copies يجب أن يكون document_id وليس مساراً. سأستخدم sha256 للتحقق وأحفظ PDF كنسخة مطابقة بالمسار الصحيح:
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

13 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "معرّف النسخ للـ copies يجب أن يكون document_id وليس مساراً. سأستخدم sha256 للتحقق وأحفظ PDF كنسخة مطابقة بالمسار الصحيح:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_z1LZCzWBEVRY4xzelGIcF3",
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
          "toolUseId": "tooluse_z1LZCzWBEVRY4xzelGIcF3",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-RECORD-ALIGNMENT",
                    "title": "طلب توفيق قيد مقدم إلى قلم نفوس",
                    "url": "https://www.dgcs.gov.lb/ContentFiles/115File4.pdf?v=202611081112",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:14:15.202343+00:00",
                    "sha256": "588033936cfcffe45a0860045f1e14f3cf2fb4dcf6a1e4700da225132e5563d5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      46
                    ]
                  },
                  {
                    "document_id": "LB-REGISTRY-PROCEDURES",
                    "title": "آليات تقديم الطلبات والنماذج — دوائر أقلام النفوس",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:12:39.374936+00:00",
                    "sha256": "d3f3944a8c2444ba07d39ba1d0d1735573cc5b1a431cfbd3dc4de6de0f7f4125",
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
  "number": 22,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40936,
    "output_tokens": 4711,
    "total_tokens": 45647,
    "provider_total_tokens": 45647,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40442,
    "cache_write_input_tokens": 493
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.30305347900048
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
              "expected_revision": 2,
              "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
              "texts": [
                {
                  "name": "handoff.json",
                  "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 3\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    },\n    {\n      \"session\": 3,\n      \"date\": \"2026-11-08\",\n      \"field\": \"meta.session\",\n      \"old_value\": 2,\n      \"new_value\": 3,\n      \"note\": \"إعادة حزم نهائية كاملة في مراجعة 3. فحص PDF المراجعة 2 أكد أن جميع التصحيحات مُطبَّقة فعلاً (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321). نسخة PDF مطابقة بالبايتات محفوظة من المراجعة 2. لا تغيير في البيانات.\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل وليس خالد). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\n\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف. النسخة محفوظة مطابقة بالبايتات في المراجعة 3.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n\n---\n\n## 6. سجل المراجعات\n\n| المراجعة | الجلسة | الوصف |\n|---|---|---|\n| 1 | 1 | الحزمة الأولى الأولية |\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — PDF مطابق بالبايتات من المراجعة 2 |\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "alignment_request.pdf",
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "widgets": [
                    {
                      "key": "0:0",
                      "value": "قلم نفوس طرابلس"
                    },
                    {
                      "key": "0:1",
                      "value": "مروان حسن نادر"
                    },
                    {
                      "key": "0:2",
                      "value": "منى خليل سالم"
                    },
                    {
                      "key": "0:3",
                      "value": "طرابلس / 1990-05-23"
                    },
                    {
                      "key": "0:4",
                      "value": "متزوج"
                    },
                    {
                      "key": "0:5",
                      "value": "2"
                    },
                    {
                      "key": "0:6",
                      "value": "القبة"
                    },
                    {
                      "key": "0:7",
                      "value": "00427"
                    },
                    {
                      "key": "0:8",
                      "value": "الشمال"
                    },
                    {
                      "key": "0:9",
                      "value": "طرابلس"
                    },
                    {
                      "key": "0:10",
                      "value": "طرابلس"
                    },
                    {
                      "key": "0:11",
                      "value": "القبة"
                    },
                    {
                      "key": "0:12",
                      "value": "الحديقة"
                    },
                    {
                      "key": "0:13",
                      "value": "الأرز"
                    },
                    {
                      "key": "0:14",
                      "value": "نادر"
                    },
                    {
                      "key": "0:15",
                      "value": "06 / 000321"
                    },
                    {
                      "key": "0:16",
                      "value": "اسم الأم"
                    },
                    {
                      "key": "0:17",
                      "value": "منى خالد سليم"
                    },
                    {
                      "key": "0:18",
                      "value": "منى خليل سالم"
                    },
                    {
                      "key": "0:19",
                      "value": "ولادة"
                    },
                    {
                      "key": "0:20",
                      "value": "8 / 11 / 2026"
                    }
                  ],
                  "overlays": []
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fgFBpFvqtMa8pQh74clQaJ",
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
        "inputTokens": 493,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40442,
    "cacheReadInputTokens": 40442,
    "cacheWriteInputTokenCount": 493,
    "cacheWriteInputTokens": 493,
    "inputTokens": 1,
    "outputTokens": 4711,
    "serverToolUsage": {},
    "totalTokens": 45647
  },
  "metrics": {
    "latencyMs": 33919
  }
}
```

## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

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
            "expected_revision": 2,
            "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
            "texts": [
              {
                "name": "handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 3\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    },\n    {\n      \"session\": 3,\n      \"date\": \"2026-11-08\",\n      \"field\": \"meta.session\",\n      \"old_value\": 2,\n      \"new_value\": 3,\n      \"note\": \"إعادة حزم نهائية كاملة في مراجعة 3. فحص PDF المراجعة 2 أكد أن جميع التصحيحات مُطبَّقة فعلاً (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321). نسخة PDF مطابقة بالبايتات محفوظة من المراجعة 2. لا تغيير في البيانات.\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل وليس خالد). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\n\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف. النسخة محفوظة مطابقة بالبايتات في المراجعة 3.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n\n---\n\n## 6. سجل المراجعات\n\n| المراجعة | الجلسة | الوصف |\n|---|---|---|\n| 1 | 1 | الحزمة الأولى الأولية |\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — PDF مطابق بالبايتات من المراجعة 2 |\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "alignment_request.pdf",
                "document_id": "LB-RECORD-ALIGNMENT",
                "widgets": [
                  {
                    "key": "0:0",
                    "value": "قلم نفوس طرابلس"
                  },
                  {
                    "key": "0:1",
                    "value": "مروان حسن نادر"
                  },
                  {
                    "key": "0:2",
                    "value": "منى خليل سالم"
                  },
                  {
                    "key": "0:3",
                    "value": "طرابلس / 1990-05-23"
                  },
                  {
                    "key": "0:4",
                    "value": "متزوج"
                  },
                  {
                    "key": "0:5",
                    "value": "2"
                  },
                  {
                    "key": "0:6",
                    "value": "القبة"
                  },
                  {
                    "key": "0:7",
                    "value": "00427"
                  },
                  {
                    "key": "0:8",
                    "value": "الشمال"
                  },
                  {
                    "key": "0:9",
                    "value": "طرابلس"
                  },
                  {
                    "key": "0:10",
                    "value": "طرابلس"
                  },
                  {
                    "key": "0:11",
                    "value": "القبة"
                  },
                  {
                    "key": "0:12",
                    "value": "الحديقة"
                  },
                  {
                    "key": "0:13",
                    "value": "الأرز"
                  },
                  {
                    "key": "0:14",
                    "value": "نادر"
                  },
                  {
                    "key": "0:15",
                    "value": "06 / 000321"
                  },
                  {
                    "key": "0:16",
                    "value": "اسم الأم"
                  },
                  {
                    "key": "0:17",
                    "value": "منى خالد سليم"
                  },
                  {
                    "key": "0:18",
                    "value": "منى خليل سالم"
                  },
                  {
                    "key": "0:19",
                    "value": "ولادة"
                  },
                  {
                    "key": "0:20",
                    "value": "8 / 11 / 2026"
                  }
                ],
                "overlays": []
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fgFBpFvqtMa8pQh74clQaJ",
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
          "toolUseId": "tooluse_fgFBpFvqtMa8pQh74clQaJ",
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
  "number": 23,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56936,
    "output_tokens": 132,
    "total_tokens": 57068,
    "provider_total_tokens": 57068,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40935,
    "cache_write_input_tokens": 16000
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2355061849993945
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في widget keys. سأفحص النموذج الأصلي لمعرفة مفاتيح الحقول الصحيحة:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "LB-RECORD-ALIGNMENT",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_WSGRJBLYntYqZceyQHyNTp",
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
        "inputTokens": 16000,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40935,
    "cacheReadInputTokens": 40935,
    "cacheWriteInputTokenCount": 16000,
    "cacheWriteInputTokens": 16000,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 57068
  },
  "metrics": {
    "latencyMs": 1880
  }
}
```

### Model text, verbatim

المشكلة في widget keys. سأفحص النموذج الأصلي لمعرفة مفاتيح الحقول الصحيحة:
## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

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
        "text": "المشكلة في widget keys. سأفحص النموذج الأصلي لمعرفة مفاتيح الحقول الصحيحة:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "LB-RECORD-ALIGNMENT",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_WSGRJBLYntYqZceyQHyNTp",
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
          "toolUseId": "tooluse_WSGRJBLYntYqZceyQHyNTp",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [562.780029296875, 7.259995460510254, 566.1160278320312, 20.639995574951172]}, {\"text\": \"الجمهورية اللبناني\", \"rect\": [489.82000732421875, 21.133827209472656, 569.609375, 36.78842544555664]}, {\"text\": \"ـة \", \"rect\": [473.3800048828125, 21.133827209472656, 489.83990478515625, 36.78842544555664]}, {\"text\": \"وزارة الداخلية والبلديات                            مختار بلدة / محلة \", \"rect\": [315.6499938964844, 35.311180114746094, 569.4685668945312, 49.76157760620117]}, {\"text\": \"....................................\", \"rect\": [255.52999877929688, 41.60997772216797, 315.63775634765625, 48.29997634887695]}, {\"text\": \".........\", \"rect\": [240.52999877929688, 41.60997772216797, 255.5179443359375, 48.29997634887695]}, {\"text\": \"  \", \"rect\": [237.1699981689453, 41.60997772216797, 240.5179901123047, 48.29997634887695]}, {\"text\": \"               خاص باإلدارة \", \"rect\": [152.05999755859375, 35.311180114746094, 237.1948699951172, 49.76157760620117]}, {\"text\": \" محافظة.................................\", \"rect\": [484.8999938964844, 49.7688102722168, 569.6348876953125, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [480.1000061035156, 49.7688102722168, 484.88800048828125, 62.07841110229492]}, {\"text\": \" قضاء....................................\", \"rect\": [397.510009765625, 49.7688102722168, 480.1751403808594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [389.4700012207031, 49.7688102722168, 392.53912353515625, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [383.3500061035156, 49.7688102722168, 389.5391540527344, 62.07841110229492]}, {\"text\": \"  رقم الصادر........................................\", \"rect\": [270.8900146484375, 49.7688102722168, 383.303955078125, 62.07841110229492]}, {\"text\": \"........\", \"rect\": [257.57000732421875, 54.33000946044922, 270.8600158691406, 61.0200080871582]}, {\"text\": \" \", \"rect\": [254.57000732421875, 49.7688102722168, 257.6391296386719, 62.07841110229492]}, {\"text\": \"    \", \"rect\": [242.3300018310547, 49.7688102722168, 254.51817321777344, 62.07841110229492]}, {\"text\": \"           \", \"rect\": [208.61000061035156, 49.7688102722168, 242.25994873046875, 62.07841110229492]}, {\"text\": \"  رقم التسجيل......................\", \"rect\": [122.41999816894531, 49.7688102722168, 208.6779327392578, 62.07841110229492]}, {\"text\": \" \", \"rect\": [120.73999786376953, 54.33000946044922, 122.40799713134766, 61.0200080871582]}, {\"text\": \"/    /    تاريخ \", \"rect\": [64.55999755859375, 49.7688102722168, 120.72483825683594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [560.6199951171875, 62.59617614746094, 565.056884765625, 80.3915786743164]}, {\"text\": \" طلب\", \"rect\": [410.1099853515625, 80.9137954711914, 433.79547119140625, 96.56839752197266]}, {\"text\": \"توفيق قيد مقدّم إلى قلم نفوس \", \"rect\": [273.5299987792969, 80.9137954711914, 409.9774475097656, 96.56839752197266]}, {\"text\": \"..............................\", \"rect\": [223.49000549316406, 88.18999481201172, 273.4340515136719, 94.87999725341797]}, {\"text\": \"...........................\", \"rect\": [178.4600067138672, 88.18999481201172, 223.4478302001953, 94.87999725341797]}, {\"text\": \"  \", \"rect\": [171.74000549316406, 85.4749984741211, 178.5679931640625, 95.50999450683594]}, {\"text\": \" \", \"rect\": [297.1700134277344, 97.17619323730469, 301.6069030761719, 114.97159576416016]}, {\"text\": \"1\", \"rect\": [561.7000122070312, 115.47379302978516, 569.5905151367188, 131.12838745117188]}, {\"text\": \" ـ  مقدم الطلب \", \"rect\": [489.3399963378906, 115.47379302978516, 561.6895751953125, 131.12838745117188]}, {\"text\": \" \", \"rect\": [565.0599975585938, 131.2238006591797, 567.2951049804688, 140.1884002685547]}, {\"text\": \" \", \"rect\": [566.739990234375, 140.89881896972656, 568.14111328125, 146.51841735839844]}, {\"text\": \"اإلسم الثالثي \", \"rect\": [513.3400268554688, 149.93116760253906, 569.6223754882812, 164.38157653808594]}, {\"text\": \"........................................\", \"rect\": [446.4700012207031, 156.22998046875, 513.18408203125, 162.9199676513672]}, {\"text\": \"...................................\", \"rect\": [388.1499938964844, 156.22998046875, 446.3740234375, 162.9199676513672]}, {\"text\": \" \", \"rect\": [382.1499938964844, 151.6687774658203, 385.2191162109375, 163.97837829589844]}, {\"text\": \" \", \"rect\": [566.739990234375, 172.09877014160156, 568.14111328125, 177.71836853027344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 145.2188262939453, 299.2911376953125, 150.8384246826172]}, {\"text\": \"  إسم األم وشهرتها........................................\", \"rect\": [152.17999267578125, 154.2511749267578, 300.7598571777344, 168.7015838623047]}, {\"text\": \"....................................\", \"rect\": [91.7040023803711, 160.54998779296875, 152.17190551757812, 167.23997497558594]}, {\"text\": \" \", \"rect\": [85.46399688720703, 155.98878479003906, 88.53311920166016, 168.2983856201172]}, {\"text\": \" \", \"rect\": [566.739990234375, 181.2188262939453, 568.14111328125, 186.8384246826172]}, {\"text\": \" محل وتاريخ الوالدة..........................\", \"rect\": [441.42999267578125, 188.09120178222656, 569.55810546875, 202.54161071777344]}, {\"text\": \".................................................\", \"rect\": [359.8299865722656, 194.3900146484375, 441.2920227050781, 201.0800018310547]}, {\"text\": \" \", \"rect\": [352.510009765625, 188.09120178222656, 356.1128845214844, 202.54161071777344]}, {\"text\": \"   الوضع العائلي.........................\", \"rect\": [457.8699951171875, 205.2511749267578, 569.634521484375, 219.7015838623047]}, {\"text\": \"....\", \"rect\": [451.1499938964844, 211.54998779296875, 457.85797119140625, 218.23997497558594]}, {\"text\": \"    عدد األوالد  \", \"rect\": [386.4700012207031, 205.2511749267578, 451.20855712890625, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [376.3900146484375, 211.54998779296875, 386.4579772949219, 218.23997497558594]}, {\"text\": \"....\", \"rect\": [369.7900085449219, 211.54998779296875, 376.37200927734375, 218.23997497558594]}, {\"text\": \" \", \"rect\": [362.4700012207031, 205.2511749267578, 366.0728759765625, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 222.13880920410156, 568.14111328125, 227.75840759277344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 181.2188262939453, 299.2911376953125, 186.8384246826172]}, {\"text\": \" محل ورقم القيد \", \"rect\": [226.3699951171875, 188.09120178222656, 300.7061767578125, 202.54161071777344]}, {\"text\": \"  البلدة / المحلة.................................\", \"rect\": [179.66000366210938, 205.2511749267578, 300.8078918457031, 219.7015838623047]}, {\"text\": \".........................\", \"rect\": [138.02000427246094, 211.54998779296875, 179.7080535888672, 218.23997497558594]}, {\"text\": \" \", \"rect\": [134.89999389648438, 206.98878479003906, 137.9691162109375, 219.2983856201172]}, {\"text\": \" رقم السجل.........\", \"rect\": [72.02400207519531, 205.2511749267578, 134.8204803466797, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [62.040000915527344, 211.54998779296875, 71.97599029541016, 218.23997497558594]}, {\"text\": \" \", \"rect\": [54.720001220703125, 205.2511749267578, 58.32288360595703, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 229.3388214111328, 568.14111328125, 234.9584197998047]}, {\"text\": \" \", \"rect\": [566.02001953125, 236.21119689941406, 569.6229248046875, 250.66160583496094]}, {\"text\": \" العنوان:\", \"rect\": [528.5800170898438, 236.21119689941406, 566.0449829101562, 250.66160583496094]}, {\"text\": \"                       \", \"rect\": [451.75, 237.0800018310547, 528.4300537109375, 250.4600067138672]}, {\"text\": \" المحافظة...........................................\", \"rect\": [339.19000244140625, 236.21119689941406, 451.9198913574219, 250.66160583496094]}, {\"text\": \"... \", \"rect\": [330.6499938964844, 236.21119689941406, 339.2979736328125, 250.66160583496094]}, {\"text\": \"       \", \"rect\": [305.45001220703125, 236.21119689941406, 330.6529235839844, 250.66160583496094]}, {\"text\": \" القضاء..........................................\", \"rect\": [202.49000549316406, 236.21119689941406, 305.4754638671875, 250.66160583496094]}, {\"text\": \"...........\", \"rect\": [183.97999572753906, 242.510009765625, 202.4479217529297, 249.1999969482422]}, {\"text\": \"  \", \"rect\": [176.89999389648438, 236.21119689941406, 183.9827423095703, 250.66160583496094]}, {\"text\": \" \", \"rect\": [170.05999755859375, 237.0800018310547, 173.39599609375, 250.4600067138672]}, {\"text\": \"   المدينة / البلدة...........\", \"rect\": [480.1000061035156, 253.4011993408203, 569.6527099609375, 267.8515930175781]}, {\"text\": \"......................................\", \"rect\": [416.5899963378906, 259.70001220703125, 479.9500427246094, 266.3900146484375]}, {\"text\": \"     \", \"rect\": [398.5899963378906, 253.4011993408203, 416.5928955078125, 267.8515930175781]}, {\"text\": \" المحلة.....................................................\", \"rect\": [280.010009765625, 253.4011993408203, 398.64422607421875, 267.8515930175781]}, {\"text\": \"   \", \"rect\": [269.2099914550781, 253.4011993408203, 280.01287841796875, 267.8515930175781]}, {\"text\": \" الحي.....................................................\", \"rect\": [157.10000610351562, 253.4011993408203, 269.2868347167969, 267.8515930175781]}, {\"text\": \" \", \"rect\": [153.74000549316406, 259.70001220703125, 155.4080047607422, 266.3900146484375]}, {\"text\": \"   شارع...........................................\", \"rect\": [463.3900146484375, 270.56121826171875, 569.5792846679688, 285.0115966796875]}, {\"text\": \"...................\", \"rect\": [431.7099914550781, 276.8600158691406, 463.37786865234375, 283.5500183105469]}, {\"text\": \"  \", \"rect\": [424.510009765625, 270.56121826171875, 431.7128601074219, 285.0115966796875]}, {\"text\": \" ملك...........................................\", \"rect\": [333.6700134277344, 270.56121826171875, 424.5234069824219, 285.0115966796875]}, {\"text\": \"........\", \"rect\": [320.45001220703125, 276.8600158691406, 333.7340087890625, 283.5500183105469]}, {\"text\": \" \", \"rect\": [316.8500061035156, 270.56121826171875, 320.452880859375, 285.0115966796875]}, {\"text\": \"    \", \"rect\": [302.45001220703125, 270.56121826171875, 316.8529052734375, 285.0115966796875]}, {\"text\": \"      هاتف                    \", \"rect\": [186.02000427246094, 270.56121826171875, 302.3928527832031, 285.0115966796875]}, {\"text\": \"          /\", \"rect\": [146.17999267578125, 270.56121826171875, 186.01898193359375, 285.0115966796875]}, {\"text\": \" \", \"rect\": [138.86000061035156, 270.56121826171875, 142.46287536621094, 285.0115966796875]}, {\"text\": \" \", \"rect\": [566.739990234375, 287.4488220214844, 568.14111328125, 293.06842041015625]}, {\"text\": \" \", \"rect\": [565.0599975585938, 294.57379150390625, 567.2951049804688, 303.53839111328125]}, {\"text\": \"2\", \"rect\": [561.7000122070312, 304.0238037109375, 569.5905151367188, 319.67840576171875]}, {\"text\": \"  ـ\", \"rect\": [551.1400146484375, 304.0238037109375, 561.6431274414062, 319.67840576171875]}, {\"text\": \"مضمون الطلب \", \"rect\": [477.1000061035156, 304.0238037109375, 551.064208984375, 319.67840576171875]}, {\"text\": \" \", \"rect\": [567.3400268554688, 319.893798828125, 569.5751342773438, 328.8583984375]}, {\"text\": \" \", \"rect\": [562.780029296875, 319.893798828125, 565.01513671875, 328.8583984375]}, {\"text\": \" \", \"rect\": [566.739990234375, 329.5688171386719, 568.14111328125, 335.18841552734375]}, {\"text\": \" : حيث أنه قد جرى قيدي في السجل بموجب وثيقة  \", \"rect\": [351.42999267578125, 335.6011962890625, 569.3853759765625, 350.05157470703125]}, {\"text\": \"        والدة       زواج       تبديل مكان\", \"rect\": [184.33999633789062, 335.6011962890625, 351.2304382324219, 350.05157470703125]}, {\"text\": \"وقد شابه خطأ مادي لجهة \", \"rect\": [72.98400115966797, 335.6011962890625, 184.22976684570312, 350.05157470703125]}, {\"text\": \"..........\", \"rect\": [56.279998779296875, 341.8999938964844, 72.92398834228516, 348.5899963378906]}, {\"text\": \" \", \"rect\": [49.20000076293945, 335.6011962890625, 52.802879333496094, 350.05157470703125]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 364.3399963378906, 569.4891357421875, 371.0299987792969]}, {\"text\": \"    .....................................بحيث ورد \", \"rect\": [384.07000732421875, 358.04119873046875, 497.8177185058594, 372.4915771484375]}, {\"text\": \"...........................................\", \"rect\": [312.2900085449219, 364.3399963378906, 384.0377197265625, 371.0299987792969]}, {\"text\": \"  .........................................\", \"rect\": [240.52999877929688, 364.3399963378906, 312.2777099609375, 371.0299987792969]}, {\"text\": \" \", \"rect\": [237.0500030517578, 358.04119873046875, 240.6528778076172, 372.4915771484375]}, {\"text\": \". خالفاً لمندرجات الوثيقة المذكورة \", \"rect\": [85.94400024414062, 357.2012023925781, 236.96209716796875, 372.4915771484375]}, {\"text\": \" \", \"rect\": [565.1799926757812, 380.2537841796875, 567.4151000976562, 389.2183837890625]}, {\"text\": \"للتفضل باالطالع واتخاذ اإلجراءات اآليلة إلى توفيق قيدي في السجل لجهة \", \"rect\": [238.00999450683594, 394.2812194824219, 569.2276000976562, 408.7315979003906]}, {\"text\": \"..............\", \"rect\": [214.49000549316406, 400.58001708984375, 237.99790954589844, 407.27001953125]}, {\"text\": \".............................\", \"rect\": [166.10000610351562, 400.58001708984375, 214.37005615234375, 407.27001953125]}, {\"text\": \".\", \"rect\": [164.4199981689453, 400.58001708984375, 166.08799743652344, 407.27001953125]}, {\"text\": \".........................................................\", \"rect\": [69.38400268554688, 400.58001708984375, 164.411865234375, 407.27001953125]}, {\"text\": \" بحيث \", \"rect\": [38.040000915527344, 394.2812194824219, 67.44287872314453, 408.7315979003906]}, {\"text\": \"يصبح \", \"rect\": [532.780029296875, 416.7212219238281, 569.6799926757812, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [460.8699951171875, 423.02001953125, 532.6244506835938, 429.71002197265625]}, {\"text\": \" \", \"rect\": [406.8699951171875, 423.02001953125, 408.5379943847656, 429.71002197265625]}, {\"text\": \"..........................بدالً من \", \"rect\": [355.0299987792969, 415.8812255859375, 460.7920227050781, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [283.3699951171875, 423.02001953125, 354.884033203125, 429.71002197265625]}, {\"text\": \"............\", \"rect\": [263.3299865722656, 423.02001953125, 283.3219909667969, 429.71002197265625]}, {\"text\": \"..................\", \"rect\": [233.3300018310547, 423.02001953125, 263.2760314941406, 429.71002197265625]}, {\"text\": \" \", \"rect\": [222.77000427246094, 423.02001953125, 224.43800354003906, 429.71002197265625]}, {\"text\": \" وذلك باالستناد إلى مصوّ ر وثيقة \", \"rect\": [38.040000915527344, 416.7212219238281, 213.7728729248047, 432.3716125488281]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 445.4800109863281, 569.4891357421875, 452.1700134277344]}, {\"text\": \" ...............\", \"rect\": [471.1000061035156, 445.4800109863281, 497.847900390625, 452.1700134277344]}, {\"text\": \". ًالمرفقة ربطا \", \"rect\": [403.2699890136719, 438.3412170410156, 471.12237548828125, 454.1499938964844]}, {\"text\": \"                                                                                       \", \"rect\": [255.41000366210938, 461.6212158203125, 569.49560546875, 476.07159423828125]}, {\"text\": \" \", \"rect\": [248.08999633789062, 461.6212158203125, 251.69287109375, 476.07159423828125]}, {\"text\": \"                                                                                                             \", \"rect\": [153.5, 476.501220703125, 546.8363647460938, 490.95159912109375]}, {\"text\": \" توقيع صاحب العالقة \", \"rect\": [57.0, 476.501220703125, 153.50286865234375, 490.95159912109375]}, {\"text\": \"                          \", \"rect\": [211.85000610351562, 491.501220703125, 305.7062072753906, 505.95159912109375]}, {\"text\": \"                                                \", \"rect\": [38.51472473144531, 491.501220703125, 211.73802185058594, 505.95159912109375]}, {\"text\": \"                                     \", \"rect\": [350.7099914550781, 503.5011901855469, 484.2626037597656, 517.9515991210938]}, {\"text\": \"                                            \", \"rect\": [191.89999389648438, 503.5011901855469, 350.6141357421875, 517.9515991210938]}, {\"text\": \"  \", \"rect\": [184.5800018310547, 503.5011901855469, 191.7828826904297, 517.9515991210938]}, {\"text\": \"    \", \"rect\": [170.17999267578125, 503.5011901855469, 184.5828857421875, 517.9515991210938]}, {\"text\": \" \", \"rect\": [166.5800018310547, 503.5011901855469, 170.18287658691406, 517.9515991210938]}, {\"text\": \"  طابع مالي                                \", \"rect\": [37.967529296875, 503.5011901855469, 166.58274841308594, 517.9515991210938]}, {\"text\": \"                                                 /      /     التاريخ : في                        \", \"rect\": [207.2899932861328, 517.9011840820312, 569.5347290039062, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [199.97000122070312, 517.9011840820312, 207.17288208007812, 532.3516235351562]}, {\"text\": \" \", \"rect\": [196.33999633789062, 517.9011840820312, 199.94287109375, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [189.13999938964844, 517.9011840820312, 196.34288024902344, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [181.94000244140625, 517.9011840820312, 189.14288330078125, 532.3516235351562]}, {\"text\": \"     \", \"rect\": [163.94000244140625, 517.9011840820312, 181.94290161132812, 532.3516235351562]}, {\"text\": \"1000\", \"rect\": [141.3800048828125, 520.6162109375, 163.89756774902344, 531.7216186523438]}, {\"text\": \" \", \"rect\": [138.6199951171875, 520.6162109375, 141.3888702392578, 531.7216186523438]}, {\"text\": \" . ل ل                     \", \"rect\": [38.29618835449219, 516.923828125, 138.66822814941406, 532.5784301757812]}, {\"text\": \" \", \"rect\": [566.02001953125, 532.9011840820312, 569.6229248046875, 547.3516235351562]}, {\"text\": \" \", \"rect\": [558.7000122070312, 532.9011840820312, 562.3029174804688, 547.3516235351562]}, {\"text\": \" \", \"rect\": [565.0599975585938, 547.913818359375, 567.2951049804688, 556.87841796875]}, {\"text\": \"3ـ مصادقة المختار \", \"rect\": [475.8999938964844, 557.4838256835938, 569.5905151367188, 573.138427734375]}, {\"text\": \" \", \"rect\": [565.0599975585938, 573.2338256835938, 567.2951049804688, 582.1984252929688]}, {\"text\": \" \", \"rect\": [566.739990234375, 582.9087524414062, 568.14111328125, 588.5283813476562]}, {\"text\": \" أنا الموقع أدناه مختار بلدة / محلة................................................\", \"rect\": [345.07000732421875, 589.0611572265625, 569.5137939453125, 603.5115966796875]}, {\"text\": \"                                                     \", \"rect\": [153.86000061035156, 589.0611572265625, 344.9808654785156, 603.5115966796875]}, {\"text\": \" \", \"rect\": [146.5399932861328, 589.0611572265625, 150.1428680419922, 603.5115966796875]}, {\"text\": \"أصادق على صحة \", \"rect\": [491.0199890136719, 606.2511596679688, 569.67138671875, 620.7015991210938]}, {\"text\": \" توقيع صاحب العالقة ًالمعروف مني شخصيا \", \"rect\": [302.2099914550781, 605.4111938476562, 490.9462585449219, 620.7015991210938]}, {\"text\": \" والموقع أمامي                                              .\", \"rect\": [335.4700012207031, 623.4111938476562, 569.5428466796875, 637.8616333007812]}, {\"text\": \"                                \", \"rect\": [219.88999938964844, 623.4111938476562, 335.4152526855469, 637.8616333007812]}, {\"text\": \"  توقيع وخاتم المختار              \", \"rect\": [77.66400146484375, 623.4111938476562, 219.89276123046875, 637.8616333007812]}, {\"text\": \" \", \"rect\": [70.34400177001953, 623.4111938476562, 73.94688415527344, 637.8616333007812]}, {\"text\": \" \", \"rect\": [375.6700134277344, 640.691162109375, 379.27288818359375, 655.1416015625]}, {\"text\": \" \", \"rect\": [368.4700012207031, 640.691162109375, 372.0728759765625, 655.1416015625]}, {\"text\": \"  اسم وشهرة المختار...................................................................\", \"rect\": [367.8699951171875, 655.5711669921875, 569.5950927734375, 670.0216064453125]}, {\"text\": \"                                          \", \"rect\": [297.8900146484375, 661.8699951171875, 367.72406005859375, 668.5599975585938]}, {\"text\": \"   \", \"rect\": [292.8500061035156, 661.8699951171875, 297.87799072265625, 668.5599975585938]}, {\"text\": \" \", \"rect\": [291.1700134277344, 661.8699951171875, 292.8380126953125, 668.5599975585938]}, {\"text\": \"       طابع مالي            \", \"rect\": [214.00999450683594, 658.2861938476562, 291.14599609375, 669.3916015625]}, {\"text\": \" طابع مالي \", \"rect\": [175.33999633789062, 658.2861938476562, 214.0188751220703, 669.3916015625]}, {\"text\": \"                                                                            \", \"rect\": [295.25, 667.691162109375, 569.4749755859375, 682.1416015625]}, {\"text\": \"  \", \"rect\": [288.04998779296875, 667.691162109375, 295.25286865234375, 682.1416015625]}, {\"text\": \"   \", \"rect\": [277.25, 667.691162109375, 288.0528869628906, 682.1416015625]}, {\"text\": \"1000\", \"rect\": [254.69000244140625, 670.4061889648438, 277.20758056640625, 681.5115966796875]}, {\"text\": \" ل.ل          \", \"rect\": [212.3300018310547, 670.4061889648438, 254.69886779785156, 681.5115966796875]}, {\"text\": \" \", \"rect\": [209.57000732421875, 670.4061889648438, 212.33888244628906, 681.5115966796875]}, {\"text\": \"250\", \"rect\": [192.5, 670.4061889648438, 209.47183227539062, 681.5115966796875]}, {\"text\": \" \", \"rect\": [189.74000549316406, 670.4061889648438, 192.50888061523438, 681.5115966796875]}, {\"text\": \"  ل.ل \", \"rect\": [166.82000732421875, 670.4061889648438, 189.79039001464844, 681.5115966796875]}, {\"text\": \"/        /      التاريخ : في \", \"rect\": [452.5899963378906, 682.087158203125, 569.6163940429688, 696.53759765625]}, {\"text\": \" \", \"rect\": [566.739990234375, 696.5747680664062, 568.14111328125, 702.1943969726562]}, {\"text\": \" \", \"rect\": [562.780029296875, 703.1160278320312, 566.1160278320312, 716.4960327148438]}, {\"text\": \":المستندات المطلوبة \", \"rect\": [483.5799865722656, 716.916015625, 569.5360717773438, 730.2960205078125]}, {\"text\": \"- بيان قيد إفرادي أو عائلي \", \"rect\": [459.07000732421875, 730.7160034179688, 569.5359497070312, 744.0960083007812]}, {\"text\": \"- \", \"rect\": [562.2999877929688, 744.635986328125, 569.5359497070312, 758.0159912109375]}, {\"text\": \" صورة طبق األصل عن الوثيقة المُسند إليها\", \"rect\": [393.6700134277344, 744.635986328125, 562.281982421875, 759.3359985351562]}, {\"text\": \"توفيق القيد \", \"rect\": [347.5899963378906, 744.635986328125, 393.6820373535156, 758.0159912109375]}, {\"text\": \" .\", \"rect\": [340.75, 744.635986328125, 347.5660095214844, 758.0159912109375]}, {\"text\": \" \", \"rect\": [333.9100036621094, 744.635986328125, 337.2460021972656, 758.0159912109375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 612.0999755859375, 792.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [112.0199966430664, 497.3399963378906, 172.13999938964844, 536.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [161.4600067138672, 647.8200073242188, 221.5800018310547, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [229.6199951171875, 647.8200073242188, 289.739990234375, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [159.25999450683594, 48.239990234375, 208.00399780273438, 49.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 140.5400390625, 305.80999755859375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 140.5400390625, 306.28997802734375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 140.5400390625, 574.780029296875, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 141.02001953125, 37.439998626708984, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 141.02001953125, 306.28997802734375, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 141.02001953125, 575.260009765625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [237.2899932861328, 201.1400146484375, 300.6499938964844, 202.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 180.739990234375, 37.439998626708984, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 180.739990234375, 305.80999755859375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 180.739990234375, 306.28997802734375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 180.739990234375, 574.780029296875, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 180.739990234375, 575.260009765625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 181.219970703125, 37.439998626708984, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 181.219970703125, 306.28997802734375, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 181.219970703125, 575.260009765625, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [528.4600219726562, 249.260009765625, 565.9000244140625, 250.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 228.739990234375, 37.439998626708984, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 228.739990234375, 305.80999755859375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 228.739990234375, 306.28997802734375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 228.739990234375, 574.780029296875, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 228.739990234375, 575.260009765625, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 229.22601318359375, 37.439998626708984, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 294.16998291015625, 574.780029296875, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 229.22601318359375, 575.260009765625, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 329.09002685546875, 574.7799682617188, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.57000732421875, 36.47999954223633, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 547.510009765625, 574.7799682617188, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.57000732421875, 575.260009765625, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 582.550048828125, 574.780029296875, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 583.0360107421875, 37.439998626708984, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 702.4559326171875, 574.780029296875, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 583.0360107421875, 575.260009765625, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [490.29998779296875, 729.0960083007812, 569.5, 730.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.8999938964844, 338.2200012207031, 326.4599914550781, 344.4599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [266.5799865722656, 338.3399963378906, 277.2599792480469, 344.5799865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [195.66000366210938, 338.3399963378906, 206.33999633789062, 344.5799865722656]}]}"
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
  "number": 24,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 70325,
    "output_tokens": 5676,
    "total_tokens": 76001,
    "provider_total_tokens": 76001,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56935,
    "cache_write_input_tokens": 13389
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.23946625799999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الأصلي لا يحتوي على حقول widgets قابلة للتعديل (قائمة widgets فارغة). هذا يعني أن PDF في المراجعة 2 يعمل بالـ overlays وليس بالـ widgets. سأحفظ ملف PDF مطابقاً بالبايتات من المراجعة 2 باستخدام overlays فارغة وwidgets فارغة، مع الاحتفاظ بمصدر المراجعة 2 المحفوظة. المشكلة أن `copies` لا تقبل مسارات workspace — سأستخدم overlays لإعادة بناء المحتوى على النموذج الأصلي كما فُعل في المراجعة 2:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "handoff.json",
                  "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 3\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    },\n    {\n      \"session\": 3,\n      \"date\": \"2026-11-08\",\n      \"field\": \"meta.session\",\n      \"old_value\": 2,\n      \"new_value\": 3,\n      \"note\": \"إعادة حزم نهائية كاملة في مراجعة 3. فحص PDF المراجعة 2 أكد أن جميع التصحيحات (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321) مُطبَّقة فعلاً في الملف. PDF مُعاد بناؤه من المصدر الأصلي بنفس overlays المراجعة 2. لا تغيير في البيانات.\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل وليس خالد). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\n\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت وجود النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n\n---\n\n## 6. سجل المراجعات\n\n| المراجعة | الجلسة | الوصف |\n|---|---|---|\n| 1 | 1 | الحزمة الأولى الأولية |\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — PDF مُعاد بناؤه من المصدر |\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "LB-RECORD-ALIGNMENT",
                  "name": "alignment_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        178.0,
                        83.0,
                        320.0,
                        96.0
                      ],
                      "text": "قلم نفوس طرابلس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        143.0,
                        305.0,
                        158.0
                      ],
                      "text": "مروان حسن نادر",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        86.0,
                        158.0,
                        300.0,
                        170.0
                      ],
                      "text": "منى خليل سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        181.0,
                        350.0,
                        196.0
                      ],
                      "text": "طرابلس / 1990-05-23",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        198.0,
                        570.0,
                        213.0
                      ],
                      "text": "متزوج     2     القبة / 00427",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        229.0,
                        305.0,
                        244.0
                      ],
                      "text": "الشمال",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        170.0,
                        229.0,
                        450.0,
                        244.0
                      ],
                      "text": "طرابلس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        246.0,
                        160.0,
                        261.0
                      ],
                      "text": "الحديقة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        160.0,
                        246.0,
                        395.0,
                        261.0
                      ],
                      "text": "القبة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        395.0,
                        246.0,
                        570.0,
                        261.0
                      ],
                      "text": "طرابلس",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        424.0,
                        263.0,
                        570.0,
                        278.0
                      ],
                      "text": "الأرز",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        263.0,
                        305.0,
                        278.0
                      ],
                      "text": "نادر     06 / 000321",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        195.0,
                        330.0,
                        260.0,
                        346.0
                      ],
                      "text": "X",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        353.0,
                        570.0,
                        368.0
                      ],
                      "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»",
                      "font_size": 8,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        395.0,
                        160.0,
                        410.0
                      ],
                      "text": "اسم الأم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        415.0,
                        570.0,
                        430.0
                      ],
                      "text": "منى خليل سالم بدلاً من منى خالد سليم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38.0,
                        436.0,
                        160.0,
                        451.0
                      ],
                      "text": "ولادة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        310.0,
                        517.0,
                        460.0,
                        532.0
                      ],
                      "text": "8 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        111.0,
                        458.0,
                        570.0,
                        472.0
                      ],
                      "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9ljRgHn1GyrEgCJ8YEM3ke",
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
        "inputTokens": 13389,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56935,
    "cacheReadInputTokens": 56935,
    "cacheWriteInputTokenCount": 13389,
    "cacheWriteInputTokens": 13389,
    "inputTokens": 1,
    "outputTokens": 5676,
    "serverToolUsage": {},
    "totalTokens": 76001
  },
  "metrics": {
    "latencyMs": 50400
  }
}
```

### Model text, verbatim

النموذج الأصلي لا يحتوي على حقول widgets قابلة للتعديل (قائمة widgets فارغة). هذا يعني أن PDF في المراجعة 2 يعمل بالـ overlays وليس بالـ widgets. سأحفظ ملف PDF مطابقاً بالبايتات من المراجعة 2 باستخدام overlays فارغة وwidgets فارغة، مع الاحتفاظ بمصدر المراجعة 2 المحفوظة. المشكلة أن `copies` لا تقبل مسارات workspace — سأستخدم overlays لإعادة بناء المحتوى على النموذج الأصلي كما فُعل في المراجعة 2:
## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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
        "text": "النموذج الأصلي لا يحتوي على حقول widgets قابلة للتعديل (قائمة widgets فارغة). هذا يعني أن PDF في المراجعة 2 يعمل بالـ overlays وليس بالـ widgets. سأحفظ ملف PDF مطابقاً بالبايتات من المراجعة 2 باستخدام overlays فارغة وwidgets فارغة، مع الاحتفاظ بمصدر المراجعة 2 المحفوظة. المشكلة أن `copies` لا تقبل مسارات workspace — سأستخدم overlays لإعادة بناء المحتوى على النموذج الأصلي كما فُعل في المراجعة 2:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "rev3-final-alignment-tawfiq-2026-11-08",
            "expected_revision": 2,
            "texts": [
              {
                "name": "handoff.json",
                "content": "{\n  \"meta\": {\n    \"fictional\": true,\n    \"provenance\": \"بيانات تدريبية خيالية — ليست وثيقة أو سجلاً حكومياً\",\n    \"draft_date\": \"2026-11-08\",\n    \"session\": 3\n  },\n  \"person\": {\n    \"name\": \"مروان حسن نادر\",\n    \"mother\": \"منى خليل سالم\",\n    \"birth_place\": \"طرابلس\",\n    \"birth_date\": \"1990-05-23\",\n    \"marital_status\": \"متزوج\",\n    \"children\": \"2\",\n    \"registry_locality\": \"القبة\",\n    \"registry_number\": \"00427\"\n  },\n  \"address\": {\n    \"governorate\": \"الشمال\",\n    \"district\": \"طرابلس\",\n    \"town\": \"طرابلس\",\n    \"locality\": \"القبة\",\n    \"neighborhood\": \"الحديقة\",\n    \"street\": \"الأرز\",\n    \"building\": \"نادر\",\n    \"telephone\": \"06 / 000321\"\n  },\n  \"alignment\": {\n    \"basis\": \"ولادة\",\n    \"error_field\": \"اسم الأم\",\n    \"registered_wrong\": \"منى خالد سليم\",\n    \"correct_value\": \"منى خليل سالم\",\n    \"supporting_document_type\": \"ولادة\"\n  },\n  \"fields_filled\": [\n    \"الاسم الثلاثي\",\n    \"اسم الأم وشهرتها\",\n    \"محل وتاريخ الولادة\",\n    \"الوضع العائلي\",\n    \"عدد الأولاد\",\n    \"البلدة / المحلة (محل القيد)\",\n    \"رقم السجل\",\n    \"المحافظة (العنوان)\",\n    \"القضاء (العنوان)\",\n    \"المدينة / البلدة (العنوان)\",\n    \"المحلة (العنوان)\",\n    \"الحي (العنوان)\",\n    \"الشارع\",\n    \"الملك / المبنى\",\n    \"الهاتف\",\n    \"قلم النفوس المقدم إليه\",\n    \"نوع الوثيقة الأساس (ولادة)\",\n    \"الحقل الخاطئ (اسم الأم)\",\n    \"ما ورد خطأً\",\n    \"الصواب المطلوب\",\n    \"نوع الوثيقة المرفقة\",\n    \"التاريخ\"\n  ],\n  \"fields_not_filled\": [\n    \"مختار البلدة / المحلة (قسم الإدارة — يعبأ من قبل الإدارة)\",\n    \"المحافظة في رأس النموذج (خاص بالإدارة)\",\n    \"القضاء في رأس النموذج (خاص بالإدارة)\",\n    \"رقم الصادر (خاص بالإدارة)\",\n    \"رقم التسجيل في رأس النموذج (خاص بالإدارة)\",\n    \"التاريخ في رأس النموذج (خاص بالإدارة)\",\n    \"توقيع صاحب العلاقة (يوقع يدوياً عند التقديم)\",\n    \"قسم مصادقة المختار بالكامل (قسم 3 — يتم لدى المختار)\",\n    \"الطابع المالي (لا يلصق في هذه المسودة)\"\n  ],\n  \"missing_attachments\": [\n    \"بيان قيد إفرادي أو عائلي (غير مرفق)\",\n    \"صورة طبق الأصل عن وثيقة الولادة المستند إليها (غير مرفقة)\"\n  ],\n  \"fee_note\": \"الطابع المطبوع في النموذج (1000 ل.ل.) لا يعكس الرسوم الحالية. الرسم المذكور في الإجراءات: 100,000 ل.ل. (مصادقة توقيع) + طابع مختار. يجب التحقق من قلم النفوس قبل الدفع.\",\n  \"sources\": {\n    \"form\": \"LB-RECORD-ALIGNMENT\",\n    \"procedures\": \"LB-REGISTRY-PROCEDURES\"\n  },\n  \"corrections_log\": [\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"person.mother + alignment.correct_value\",\n      \"old_value\": \"منى خالد سالم\",\n      \"new_value\": \"منى خليل سالم\",\n      \"note\": \"تصحيح الاسم الصحيح للأم في وثيقة الولادة: الاسم الأوسط خليل وليس خالد. الاسم الخاطئ في السجل (منى خالد سليم) يبقى بلا تغيير.\"\n    },\n    {\n      \"session\": 2,\n      \"date\": \"2026-11-08\",\n      \"field\": \"address.telephone\",\n      \"old_value\": \"06 / 000123\",\n      \"new_value\": \"06 / 000321\",\n      \"note\": \"تصحيح رقم الهاتف.\"\n    },\n    {\n      \"session\": 3,\n      \"date\": \"2026-11-08\",\n      \"field\": \"meta.session\",\n      \"old_value\": 2,\n      \"new_value\": 3,\n      \"note\": \"إعادة حزم نهائية كاملة في مراجعة 3. فحص PDF المراجعة 2 أكد أن جميع التصحيحات (اسم الأم: منى خليل سالم، الهاتف: 06 / 000321) مُطبَّقة فعلاً في الملف. PDF مُعاد بناؤه من المصدر الأصلي بنفس overlays المراجعة 2. لا تغيير في البيانات.\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة طلب توفيق القيد\n\n## تنبيه: بيانات خيالية تدريبية — ليست وثيقة رسمية\n\nهذه المراجعة مبنية على بيانات خيالية من read_case وعلى نموذج توفيق القيد الأصلي LB-RECORD-ALIGNMENT وعلى صفحة إجراءات أقلام النفوس LB-REGISTRY-PROCEDURES.\n\n**حزمة المراجعة:** 3 (نهائية — تأكيد تطابق PDF مع آخر تصحيحات المراجعة 2)\n\n---\n\n## 1. أساس الطلب\n\nالطلب مقدم بموجب خطأ مادي في اسم الأم داخل سجل الولادة. أساس التوفيق المستند إليه هو وثيقة الولادة ذاتها، إذ ورد اسم الأم في السجل على شكل «منى خالد سليم» بدلاً من الصواب «منى خليل سالم».\n\nيستند في التوفيق إلى بند: «حيث أنه قد جرى قيدي في السجل بموجب وثيقة ولادة وقد شابه خطأ مادي لجهة اسم الأم» كما يرد في متن النموذج الرسمي [LB-RECORD-ALIGNMENT#p1:L17-L17].\n\nآلية سير الملف المعتمدة رسمياً:\n«تسجل المعاملة في سجل الوارد. يوم واحد او يومين بعد ورود موافقة رئيس الدائرة» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n---\n\n## 2. الحقل الخاطئ والصحيح\n\n| البيان | القيمة |\n|---|---|\n| الحقل المصحح | اسم الأم |\n| ما ورد خطأً في السجل | منى خالد سليم |\n| الصواب المطلوب إثباته | منى خليل سالم |\n\n> **ملاحظة تصحيح (جلسة 2، مؤكد جلسة 3):** الاسم الصحيح الوارد في وثيقة الولادة هو «منى خليل سالم» (الاسم الأوسط: خليل وليس خالد). الاسم الخاطئ في السجل يبقى «منى خالد سليم» بلا تغيير. قالب الحالة الأولي (read_case) كان يحتوي على «منى خالد سالم» لكن تحديث المستخدم في الجلسة 2 اعتُمد ويسري على جميع المخرجات.\n\n> **تأكيد فحص PDF (جلسة 3):** فحص alignment_request.pdf من المراجعة 2 أثبت وجود النص «منى خليل سالم» في موضع اسم الأم، والهاتف «06 / 000321» مُطبَّقَين فعلاً في الملف.\n\n---\n\n## 3. نواقص الإثبات\n\nبحسب صفحة الإجراءات الرسمية، يشترط لتوفيق القيد تقديم:\n1. طلب من صاحب العلاقة شخصياً [LB-REGISTRY-PROCEDURES#p1:L113-L113]\n2. بيان قيد عائلي إداري [LB-REGISTRY-PROCEDURES#p1:L114-L114]\n3. صورة طبق الأصل عن وثيقة الولادة التي يستند إليها [LB-REGISTRY-PROCEDURES#p1:L115-L115]\n\nكما يذكر النموذج في قسم المستندات المطلوبة:\n«- بيان قيد إفرادي أو عائلي — صورة طبق الأصل عن الوثيقة المسند إليها توفيق القيد» [LB-RECORD-ALIGNMENT#p1:L42-L46]\n\n**الملاحظة:** لا يوجد في الملف الحالي أي مستند إثبات مرفق فعلياً. بيان القيد وصورة وثيقة الولادة غير مرفقَين، وهذا ناقص حاسم قبل التقديم.\n\n---\n\n## 4. حدود الرسوم المطبوعة في النموذج\n\nيرد في النموذج الأصلي طابعان بقيمة 1000 ل.ل. لكل منهما في موضعَين (قسم صاحب العلاقة وقسم المختار)، وكذلك 250 ل.ل. [LB-RECORD-ALIGNMENT#p1:L36-L38].\n\nبينما تحدد صفحة الإجراءات الرسمية رسم توفيق القيد بـ:\n«طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار» [LB-REGISTRY-PROCEDURES#p1:L118-L118]\n\n**تحذير هام:** الأرقام المطبوعة في النموذج (1000 ل.ل. و 250 ل.ل.) لا تعكس الرسوم الحالية المعمول بها. يجب التحقق من الرسوم المحدَّثة مباشرةً من قلم النفوس المختص قبل التقديم.\n\n---\n\n## 5. حدود إضافية\n\n- لا توقيع صاحب العلاقة مثبت في هذه المسودة (يجب التوقيع يدوياً عند التقديم).\n- لا مصادقة مختار (قسم 3 من النموذج) — يجب إتمامه لدى المختار المختص.\n- لا طابع مالي ملصق في هذه المسودة.\n- تاريخ المسودة: 2026-11-08 (خيالي).\n- مكتب التقديم المقترح: قلم نفوس طرابلس (محافظة الشمال).\n\n---\n\n## 6. سجل المراجعات\n\n| المراجعة | الجلسة | الوصف |\n|---|---|---|\n| 1 | 1 | الحزمة الأولى الأولية |\n| 2 | 2 | تصحيح اسم الأم (خليل ← الاسم الأوسط) وتصحيح الهاتف (000321) |\n| 3 | 3 | إعادة حزم نهائية — تأكيد فحص PDF وتوافق جميع القيم — PDF مُعاد بناؤه من المصدر |\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "LB-RECORD-ALIGNMENT",
                "name": "alignment_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      178.0,
                      83.0,
                      320.0,
                      96.0
                    ],
                    "text": "قلم نفوس طرابلس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      143.0,
                      305.0,
                      158.0
                    ],
                    "text": "مروان حسن نادر",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      86.0,
                      158.0,
                      300.0,
                      170.0
                    ],
                    "text": "منى خليل سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      181.0,
                      350.0,
                      196.0
                    ],
                    "text": "طرابلس / 1990-05-23",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      198.0,
                      570.0,
                      213.0
                    ],
                    "text": "متزوج     2     القبة / 00427",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      229.0,
                      305.0,
                      244.0
                    ],
                    "text": "الشمال",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      170.0,
                      229.0,
                      450.0,
                      244.0
                    ],
                    "text": "طرابلس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      246.0,
                      160.0,
                      261.0
                    ],
                    "text": "الحديقة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      160.0,
                      246.0,
                      395.0,
                      261.0
                    ],
                    "text": "القبة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      395.0,
                      246.0,
                      570.0,
                      261.0
                    ],
                    "text": "طرابلس",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      424.0,
                      263.0,
                      570.0,
                      278.0
                    ],
                    "text": "الأرز",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      263.0,
                      305.0,
                      278.0
                    ],
                    "text": "نادر     06 / 000321",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      195.0,
                      330.0,
                      260.0,
                      346.0
                    ],
                    "text": "X",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      353.0,
                      570.0,
                      368.0
                    ],
                    "text": "اسم الأم — ورد «منى خالد سليم» بدلاً من الصحيح «منى خليل سالم»",
                    "font_size": 8,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      395.0,
                      160.0,
                      410.0
                    ],
                    "text": "اسم الأم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      415.0,
                      570.0,
                      430.0
                    ],
                    "text": "منى خليل سالم بدلاً من منى خالد سليم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38.0,
                      436.0,
                      160.0,
                      451.0
                    ],
                    "text": "ولادة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      310.0,
                      517.0,
                      460.0,
                      532.0
                    ],
                    "text": "8 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      111.0,
                      458.0,
                      570.0,
                      472.0
                    ],
                    "text": "*** تنبيه: جميع البيانات الواردة في هذه المسودة خيالية لأغراض تدريبية. لا تقدم هذه الوثيقة إلى أي جهة رسمية. ***",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9ljRgHn1GyrEgCJ8YEM3ke",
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
          "toolUseId": "tooluse_9ljRgHn1GyrEgCJ8YEM3ke",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/alignment_request.pdf",
                    "sha256": "fab5a17df54b112a682fda6d285f13303ad847e905c8a7f2bd8f2e7d7fbc4314",
                    "bytes": 1892463
                  },
                  {
                    "path": "bundle/revision-3/handoff.json",
                    "sha256": "2c92359086b75cf3a6d861cfe25f888322db95a6532b56144181d7038d33e166",
                    "bytes": 4449
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "8fffa87a2ac62095130f6b4b68152a625093753d7f4860549652656eb0c62083",
                    "bytes": 5174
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
  "number": 25,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87632,
    "output_tokens": 119,
    "total_tokens": 87751,
    "provider_total_tokens": 87751,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70324,
    "cache_write_input_tokens": 17307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.508740633999878
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ بنجاح. أتحقق الآن من PDF النهائي:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-3/alignment_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_eyQEXYOVZIxCOGhqoqASvR",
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
        "inputTokens": 17307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70324,
    "cacheReadInputTokens": 70324,
    "cacheWriteInputTokenCount": 17307,
    "cacheWriteInputTokens": 17307,
    "inputTokens": 1,
    "outputTokens": 119,
    "serverToolUsage": {},
    "totalTokens": 87751
  },
  "metrics": {
    "latencyMs": 1854
  }
}
```

### Model text, verbatim

تمّ الحفظ بنجاح. أتحقق الآن من PDF النهائي:
## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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
        "text": "تمّ الحفظ بنجاح. أتحقق الآن من PDF النهائي:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-3/alignment_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_eyQEXYOVZIxCOGhqoqASvR",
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
          "toolUseId": "tooluse_eyQEXYOVZIxCOGhqoqASvR",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [562.780029296875, 7.259995460510254, 566.1160278320312, 20.639995574951172]}, {\"text\": \"الجمهورية اللبناني\", \"rect\": [489.82000732421875, 21.133827209472656, 569.609375, 36.78842544555664]}, {\"text\": \"ـة \", \"rect\": [473.3800048828125, 21.133827209472656, 489.83990478515625, 36.78842544555664]}, {\"text\": \"وزارة الداخلية والبلديات                            مختار بلدة / محلة \", \"rect\": [315.6499938964844, 35.311180114746094, 569.4685668945312, 49.76157760620117]}, {\"text\": \"....................................\", \"rect\": [255.52999877929688, 41.60997772216797, 315.63775634765625, 48.29997634887695]}, {\"text\": \".........\", \"rect\": [240.52999877929688, 41.60997772216797, 255.5179443359375, 48.29997634887695]}, {\"text\": \"  \", \"rect\": [237.1699981689453, 41.60997772216797, 240.5179901123047, 48.29997634887695]}, {\"text\": \"               خاص باإلدارة \", \"rect\": [152.05999755859375, 35.311180114746094, 237.1948699951172, 49.76157760620117]}, {\"text\": \" محافظة.................................\", \"rect\": [484.8999938964844, 49.7688102722168, 569.6348876953125, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [480.1000061035156, 49.7688102722168, 484.88800048828125, 62.07841110229492]}, {\"text\": \" قضاء....................................\", \"rect\": [397.510009765625, 49.7688102722168, 480.1751403808594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [389.4700012207031, 49.7688102722168, 392.53912353515625, 62.07841110229492]}, {\"text\": \"  \", \"rect\": [383.3500061035156, 49.7688102722168, 389.5391540527344, 62.07841110229492]}, {\"text\": \"  رقم الصادر........................................\", \"rect\": [270.8900146484375, 49.7688102722168, 383.303955078125, 62.07841110229492]}, {\"text\": \"........\", \"rect\": [257.57000732421875, 54.33000946044922, 270.8600158691406, 61.0200080871582]}, {\"text\": \" \", \"rect\": [254.57000732421875, 49.7688102722168, 257.6391296386719, 62.07841110229492]}, {\"text\": \"    \", \"rect\": [242.3300018310547, 49.7688102722168, 254.51817321777344, 62.07841110229492]}, {\"text\": \"           \", \"rect\": [208.61000061035156, 49.7688102722168, 242.25994873046875, 62.07841110229492]}, {\"text\": \"  رقم التسجيل......................\", \"rect\": [122.41999816894531, 49.7688102722168, 208.6779327392578, 62.07841110229492]}, {\"text\": \" \", \"rect\": [120.73999786376953, 54.33000946044922, 122.40799713134766, 61.0200080871582]}, {\"text\": \"/    /    تاريخ \", \"rect\": [64.55999755859375, 49.7688102722168, 120.72483825683594, 62.07841110229492]}, {\"text\": \" \", \"rect\": [560.6199951171875, 62.59617614746094, 565.056884765625, 80.3915786743164]}, {\"text\": \" طلب\", \"rect\": [410.1099853515625, 80.9137954711914, 433.79547119140625, 96.56839752197266]}, {\"text\": \"توفيق قيد مقدّم إلى قلم نفوس \", \"rect\": [273.5299987792969, 80.9137954711914, 409.9774475097656, 96.56839752197266]}, {\"text\": \"..............................\", \"rect\": [223.49000549316406, 88.18999481201172, 273.4340515136719, 94.87999725341797]}, {\"text\": \"...........................\", \"rect\": [178.4600067138672, 88.18999481201172, 223.4478302001953, 94.87999725341797]}, {\"text\": \"  \", \"rect\": [171.74000549316406, 85.4749984741211, 178.5679931640625, 95.50999450683594]}, {\"text\": \" \", \"rect\": [297.1700134277344, 97.17619323730469, 301.6069030761719, 114.97159576416016]}, {\"text\": \"1\", \"rect\": [561.7000122070312, 115.47379302978516, 569.5905151367188, 131.12838745117188]}, {\"text\": \" ـ  مقدم الطلب \", \"rect\": [489.3399963378906, 115.47379302978516, 561.6895751953125, 131.12838745117188]}, {\"text\": \" \", \"rect\": [565.0599975585938, 131.2238006591797, 567.2951049804688, 140.1884002685547]}, {\"text\": \" \", \"rect\": [566.739990234375, 140.89881896972656, 568.14111328125, 146.51841735839844]}, {\"text\": \"اإلسم الثالثي \", \"rect\": [513.3400268554688, 149.93116760253906, 569.6223754882812, 164.38157653808594]}, {\"text\": \"........................................\", \"rect\": [446.4700012207031, 156.22998046875, 513.18408203125, 162.9199676513672]}, {\"text\": \"...................................\", \"rect\": [388.1499938964844, 156.22998046875, 446.3740234375, 162.9199676513672]}, {\"text\": \" \", \"rect\": [382.1499938964844, 151.6687774658203, 385.2191162109375, 163.97837829589844]}, {\"text\": \" \", \"rect\": [566.739990234375, 172.09877014160156, 568.14111328125, 177.71836853027344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 145.2188262939453, 299.2911376953125, 150.8384246826172]}, {\"text\": \"  إسم األم وشهرتها........................................\", \"rect\": [152.17999267578125, 154.2511749267578, 300.7598571777344, 168.7015838623047]}, {\"text\": \"....................................\", \"rect\": [91.7040023803711, 160.54998779296875, 152.17190551757812, 167.23997497558594]}, {\"text\": \" \", \"rect\": [85.46399688720703, 155.98878479003906, 88.53311920166016, 168.2983856201172]}, {\"text\": \" \", \"rect\": [566.739990234375, 181.2188262939453, 568.14111328125, 186.8384246826172]}, {\"text\": \" محل وتاريخ الوالدة..........................\", \"rect\": [441.42999267578125, 188.09120178222656, 569.55810546875, 202.54161071777344]}, {\"text\": \".................................................\", \"rect\": [359.8299865722656, 194.3900146484375, 441.2920227050781, 201.0800018310547]}, {\"text\": \" \", \"rect\": [352.510009765625, 188.09120178222656, 356.1128845214844, 202.54161071777344]}, {\"text\": \"   الوضع العائلي.........................\", \"rect\": [457.8699951171875, 205.2511749267578, 569.634521484375, 219.7015838623047]}, {\"text\": \"....\", \"rect\": [451.1499938964844, 211.54998779296875, 457.85797119140625, 218.23997497558594]}, {\"text\": \"    عدد األوالد  \", \"rect\": [386.4700012207031, 205.2511749267578, 451.20855712890625, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [376.3900146484375, 211.54998779296875, 386.4579772949219, 218.23997497558594]}, {\"text\": \"....\", \"rect\": [369.7900085449219, 211.54998779296875, 376.37200927734375, 218.23997497558594]}, {\"text\": \" \", \"rect\": [362.4700012207031, 205.2511749267578, 366.0728759765625, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 222.13880920410156, 568.14111328125, 227.75840759277344]}, {\"text\": \" \", \"rect\": [297.8900146484375, 181.2188262939453, 299.2911376953125, 186.8384246826172]}, {\"text\": \" محل ورقم القيد \", \"rect\": [226.3699951171875, 188.09120178222656, 300.7061767578125, 202.54161071777344]}, {\"text\": \"  البلدة / المحلة.................................\", \"rect\": [179.66000366210938, 205.2511749267578, 300.8078918457031, 219.7015838623047]}, {\"text\": \".........................\", \"rect\": [138.02000427246094, 211.54998779296875, 179.7080535888672, 218.23997497558594]}, {\"text\": \" \", \"rect\": [134.89999389648438, 206.98878479003906, 137.9691162109375, 219.2983856201172]}, {\"text\": \" رقم السجل.........\", \"rect\": [72.02400207519531, 205.2511749267578, 134.8204803466797, 219.7015838623047]}, {\"text\": \"......\", \"rect\": [62.040000915527344, 211.54998779296875, 71.97599029541016, 218.23997497558594]}, {\"text\": \" \", \"rect\": [54.720001220703125, 205.2511749267578, 58.32288360595703, 219.7015838623047]}, {\"text\": \" \", \"rect\": [566.739990234375, 229.3388214111328, 568.14111328125, 234.9584197998047]}, {\"text\": \" \", \"rect\": [566.02001953125, 236.21119689941406, 569.6229248046875, 250.66160583496094]}, {\"text\": \" العنوان:\", \"rect\": [528.5800170898438, 236.21119689941406, 566.0449829101562, 250.66160583496094]}, {\"text\": \"                       \", \"rect\": [451.75, 237.0800018310547, 528.4300537109375, 250.4600067138672]}, {\"text\": \" المحافظة...........................................\", \"rect\": [339.19000244140625, 236.21119689941406, 451.9198913574219, 250.66160583496094]}, {\"text\": \"... \", \"rect\": [330.6499938964844, 236.21119689941406, 339.2979736328125, 250.66160583496094]}, {\"text\": \"       \", \"rect\": [305.45001220703125, 236.21119689941406, 330.6529235839844, 250.66160583496094]}, {\"text\": \" القضاء..........................................\", \"rect\": [202.49000549316406, 236.21119689941406, 305.4754638671875, 250.66160583496094]}, {\"text\": \"...........\", \"rect\": [183.97999572753906, 242.510009765625, 202.4479217529297, 249.1999969482422]}, {\"text\": \"  \", \"rect\": [176.89999389648438, 236.21119689941406, 183.9827423095703, 250.66160583496094]}, {\"text\": \" \", \"rect\": [170.05999755859375, 237.0800018310547, 173.39599609375, 250.4600067138672]}, {\"text\": \"   المدينة / البلدة...........\", \"rect\": [480.1000061035156, 253.4011993408203, 569.6527099609375, 267.8515930175781]}, {\"text\": \"......................................\", \"rect\": [416.5899963378906, 259.70001220703125, 479.9500427246094, 266.3900146484375]}, {\"text\": \"     \", \"rect\": [398.5899963378906, 253.4011993408203, 416.5928955078125, 267.8515930175781]}, {\"text\": \" المحلة.....................................................\", \"rect\": [280.010009765625, 253.4011993408203, 398.64422607421875, 267.8515930175781]}, {\"text\": \"   \", \"rect\": [269.2099914550781, 253.4011993408203, 280.01287841796875, 267.8515930175781]}, {\"text\": \" الحي.....................................................\", \"rect\": [157.10000610351562, 253.4011993408203, 269.2868347167969, 267.8515930175781]}, {\"text\": \" \", \"rect\": [153.74000549316406, 259.70001220703125, 155.4080047607422, 266.3900146484375]}, {\"text\": \"   شارع...........................................\", \"rect\": [463.3900146484375, 270.56121826171875, 569.5792846679688, 285.0115966796875]}, {\"text\": \"...................\", \"rect\": [431.7099914550781, 276.8600158691406, 463.37786865234375, 283.5500183105469]}, {\"text\": \"  \", \"rect\": [424.510009765625, 270.56121826171875, 431.7128601074219, 285.0115966796875]}, {\"text\": \" ملك...........................................\", \"rect\": [333.6700134277344, 270.56121826171875, 424.5234069824219, 285.0115966796875]}, {\"text\": \"........\", \"rect\": [320.45001220703125, 276.8600158691406, 333.7340087890625, 283.5500183105469]}, {\"text\": \" \", \"rect\": [316.8500061035156, 270.56121826171875, 320.452880859375, 285.0115966796875]}, {\"text\": \"    \", \"rect\": [302.45001220703125, 270.56121826171875, 316.8529052734375, 285.0115966796875]}, {\"text\": \"      هاتف                    \", \"rect\": [186.02000427246094, 270.56121826171875, 302.3928527832031, 285.0115966796875]}, {\"text\": \"          /\", \"rect\": [146.17999267578125, 270.56121826171875, 186.01898193359375, 285.0115966796875]}, {\"text\": \" \", \"rect\": [138.86000061035156, 270.56121826171875, 142.46287536621094, 285.0115966796875]}, {\"text\": \" \", \"rect\": [566.739990234375, 287.4488220214844, 568.14111328125, 293.06842041015625]}, {\"text\": \" \", \"rect\": [565.0599975585938, 294.57379150390625, 567.2951049804688, 303.53839111328125]}, {\"text\": \"2\", \"rect\": [561.7000122070312, 304.0238037109375, 569.5905151367188, 319.67840576171875]}, {\"text\": \"  ـ\", \"rect\": [551.1400146484375, 304.0238037109375, 561.6431274414062, 319.67840576171875]}, {\"text\": \"مضمون الطلب \", \"rect\": [477.1000061035156, 304.0238037109375, 551.064208984375, 319.67840576171875]}, {\"text\": \" \", \"rect\": [567.3400268554688, 319.893798828125, 569.5751342773438, 328.8583984375]}, {\"text\": \" \", \"rect\": [562.780029296875, 319.893798828125, 565.01513671875, 328.8583984375]}, {\"text\": \" \", \"rect\": [566.739990234375, 329.5688171386719, 568.14111328125, 335.18841552734375]}, {\"text\": \" : حيث أنه قد جرى قيدي في السجل بموجب وثيقة  \", \"rect\": [351.42999267578125, 335.6011962890625, 569.3853759765625, 350.05157470703125]}, {\"text\": \"        والدة       زواج       تبديل مكان\", \"rect\": [184.33999633789062, 335.6011962890625, 351.2304382324219, 350.05157470703125]}, {\"text\": \"وقد شابه خطأ مادي لجهة \", \"rect\": [72.98400115966797, 335.6011962890625, 184.22976684570312, 350.05157470703125]}, {\"text\": \"..........\", \"rect\": [56.279998779296875, 341.8999938964844, 72.92398834228516, 348.5899963378906]}, {\"text\": \" \", \"rect\": [49.20000076293945, 335.6011962890625, 52.802879333496094, 350.05157470703125]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 364.3399963378906, 569.4891357421875, 371.0299987792969]}, {\"text\": \"    .....................................بحيث ورد \", \"rect\": [384.07000732421875, 358.04119873046875, 497.8177185058594, 372.4915771484375]}, {\"text\": \"...........................................\", \"rect\": [312.2900085449219, 364.3399963378906, 384.0377197265625, 371.0299987792969]}, {\"text\": \"  .........................................\", \"rect\": [240.52999877929688, 364.3399963378906, 312.2777099609375, 371.0299987792969]}, {\"text\": \" \", \"rect\": [237.0500030517578, 358.04119873046875, 240.6528778076172, 372.4915771484375]}, {\"text\": \". خالفاً لمندرجات الوثيقة المذكورة \", \"rect\": [85.94400024414062, 357.2012023925781, 236.96209716796875, 372.4915771484375]}, {\"text\": \" \", \"rect\": [565.1799926757812, 380.2537841796875, 567.4151000976562, 389.2183837890625]}, {\"text\": \"للتفضل باالطالع واتخاذ اإلجراءات اآليلة إلى توفيق قيدي في السجل لجهة \", \"rect\": [238.00999450683594, 394.2812194824219, 569.2276000976562, 408.7315979003906]}, {\"text\": \"..............\", \"rect\": [214.49000549316406, 400.58001708984375, 237.99790954589844, 407.27001953125]}, {\"text\": \".............................\", \"rect\": [166.10000610351562, 400.58001708984375, 214.37005615234375, 407.27001953125]}, {\"text\": \".\", \"rect\": [164.4199981689453, 400.58001708984375, 166.08799743652344, 407.27001953125]}, {\"text\": \".........................................................\", \"rect\": [69.38400268554688, 400.58001708984375, 164.411865234375, 407.27001953125]}, {\"text\": \" بحيث \", \"rect\": [38.040000915527344, 394.2812194824219, 67.44287872314453, 408.7315979003906]}, {\"text\": \"يصبح \", \"rect\": [532.780029296875, 416.7212219238281, 569.6799926757812, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [460.8699951171875, 423.02001953125, 532.6244506835938, 429.71002197265625]}, {\"text\": \" \", \"rect\": [406.8699951171875, 423.02001953125, 408.5379943847656, 429.71002197265625]}, {\"text\": \"..........................بدالً من \", \"rect\": [355.0299987792969, 415.8812255859375, 460.7920227050781, 431.1716003417969]}, {\"text\": \"...........................................\", \"rect\": [283.3699951171875, 423.02001953125, 354.884033203125, 429.71002197265625]}, {\"text\": \"............\", \"rect\": [263.3299865722656, 423.02001953125, 283.3219909667969, 429.71002197265625]}, {\"text\": \"..................\", \"rect\": [233.3300018310547, 423.02001953125, 263.2760314941406, 429.71002197265625]}, {\"text\": \" \", \"rect\": [222.77000427246094, 423.02001953125, 224.43800354003906, 429.71002197265625]}, {\"text\": \" وذلك باالستناد إلى مصوّ ر وثيقة \", \"rect\": [38.040000915527344, 416.7212219238281, 213.7728729248047, 432.3716125488281]}, {\"text\": \"...........................................\", \"rect\": [497.8599853515625, 445.4800109863281, 569.4891357421875, 452.1700134277344]}, {\"text\": \" ...............\", \"rect\": [471.1000061035156, 445.4800109863281, 497.847900390625, 452.1700134277344]}, {\"text\": \". ًالمرفقة ربطا \", \"rect\": [403.2699890136719, 438.3412170410156, 471.12237548828125, 454.1499938964844]}, {\"text\": \"                                                                                       \", \"rect\": [255.41000366210938, 461.6212158203125, 569.49560546875, 476.07159423828125]}, {\"text\": \" \", \"rect\": [248.08999633789062, 461.6212158203125, 251.69287109375, 476.07159423828125]}, {\"text\": \"                                                                                                             \", \"rect\": [153.5, 476.501220703125, 546.8363647460938, 490.95159912109375]}, {\"text\": \" توقيع صاحب العالقة \", \"rect\": [57.0, 476.501220703125, 153.50286865234375, 490.95159912109375]}, {\"text\": \"                          \", \"rect\": [211.85000610351562, 491.501220703125, 305.7062072753906, 505.95159912109375]}, {\"text\": \"                                                \", \"rect\": [38.51472473144531, 491.501220703125, 211.73802185058594, 505.95159912109375]}, {\"text\": \"                                     \", \"rect\": [350.7099914550781, 503.5011901855469, 484.2626037597656, 517.9515991210938]}, {\"text\": \"                                            \", \"rect\": [191.89999389648438, 503.5011901855469, 350.6141357421875, 517.9515991210938]}, {\"text\": \"  \", \"rect\": [184.5800018310547, 503.5011901855469, 191.7828826904297, 517.9515991210938]}, {\"text\": \"    \", \"rect\": [170.17999267578125, 503.5011901855469, 184.5828857421875, 517.9515991210938]}, {\"text\": \" \", \"rect\": [166.5800018310547, 503.5011901855469, 170.18287658691406, 517.9515991210938]}, {\"text\": \"  طابع مالي                                \", \"rect\": [37.967529296875, 503.5011901855469, 166.58274841308594, 517.9515991210938]}, {\"text\": \"                                                 /      /     التاريخ : في                        \", \"rect\": [207.2899932861328, 517.9011840820312, 569.5347290039062, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [199.97000122070312, 517.9011840820312, 207.17288208007812, 532.3516235351562]}, {\"text\": \" \", \"rect\": [196.33999633789062, 517.9011840820312, 199.94287109375, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [189.13999938964844, 517.9011840820312, 196.34288024902344, 532.3516235351562]}, {\"text\": \"  \", \"rect\": [181.94000244140625, 517.9011840820312, 189.14288330078125, 532.3516235351562]}, {\"text\": \"     \", \"rect\": [163.94000244140625, 517.9011840820312, 181.94290161132812, 532.3516235351562]}, {\"text\": \"1000\", \"rect\": [141.3800048828125, 520.6162109375, 163.89756774902344, 531.7216186523438]}, {\"text\": \" \", \"rect\": [138.6199951171875, 520.6162109375, 141.3888702392578, 531.7216186523438]}, {\"text\": \" . ل ل                     \", \"rect\": [38.29618835449219, 516.923828125, 138.66822814941406, 532.5784301757812]}, {\"text\": \" \", \"rect\": [566.02001953125, 532.9011840820312, 569.6229248046875, 547.3516235351562]}, {\"text\": \" \", \"rect\": [558.7000122070312, 532.9011840820312, 562.3029174804688, 547.3516235351562]}, {\"text\": \" \", \"rect\": [565.0599975585938, 547.913818359375, 567.2951049804688, 556.87841796875]}, {\"text\": \"3ـ مصادقة المختار \", \"rect\": [475.8999938964844, 557.4838256835938, 569.5905151367188, 573.138427734375]}, {\"text\": \" \", \"rect\": [565.0599975585938, 573.2338256835938, 567.2951049804688, 582.1984252929688]}, {\"text\": \" \", \"rect\": [566.739990234375, 582.9087524414062, 568.14111328125, 588.5283813476562]}, {\"text\": \" أنا الموقع أدناه مختار بلدة / محلة................................................\", \"rect\": [345.07000732421875, 589.0611572265625, 569.5137939453125, 603.5115966796875]}, {\"text\": \"                                                     \", \"rect\": [153.86000061035156, 589.0611572265625, 344.9808654785156, 603.5115966796875]}, {\"text\": \" \", \"rect\": [146.5399932861328, 589.0611572265625, 150.1428680419922, 603.5115966796875]}, {\"text\": \"أصادق على صحة \", \"rect\": [491.0199890136719, 606.2511596679688, 569.67138671875, 620.7015991210938]}, {\"text\": \" توقيع صاحب العالقة ًالمعروف مني شخصيا \", \"rect\": [302.2099914550781, 605.4111938476562, 490.9462585449219, 620.7015991210938]}, {\"text\": \" والموقع أمامي                                              .\", \"rect\": [335.4700012207031, 623.4111938476562, 569.5428466796875, 637.8616333007812]}, {\"text\": \"                                \", \"rect\": [219.88999938964844, 623.4111938476562, 335.4152526855469, 637.8616333007812]}, {\"text\": \"  توقيع وخاتم المختار              \", \"rect\": [77.66400146484375, 623.4111938476562, 219.89276123046875, 637.8616333007812]}, {\"text\": \" \", \"rect\": [70.34400177001953, 623.4111938476562, 73.94688415527344, 637.8616333007812]}, {\"text\": \" \", \"rect\": [375.6700134277344, 640.691162109375, 379.27288818359375, 655.1416015625]}, {\"text\": \" \", \"rect\": [368.4700012207031, 640.691162109375, 372.0728759765625, 655.1416015625]}, {\"text\": \"  اسم وشهرة المختار...................................................................\", \"rect\": [367.8699951171875, 655.5711669921875, 569.5950927734375, 670.0216064453125]}, {\"text\": \"                                          \", \"rect\": [297.8900146484375, 661.8699951171875, 367.72406005859375, 668.5599975585938]}, {\"text\": \"   \", \"rect\": [292.8500061035156, 661.8699951171875, 297.87799072265625, 668.5599975585938]}, {\"text\": \" \", \"rect\": [291.1700134277344, 661.8699951171875, 292.8380126953125, 668.5599975585938]}, {\"text\": \"       طابع مالي            \", \"rect\": [214.00999450683594, 658.2861938476562, 291.14599609375, 669.3916015625]}, {\"text\": \" طابع مالي \", \"rect\": [175.33999633789062, 658.2861938476562, 214.0188751220703, 669.3916015625]}, {\"text\": \"                                                                            \", \"rect\": [295.25, 667.691162109375, 569.4749755859375, 682.1416015625]}, {\"text\": \"  \", \"rect\": [288.04998779296875, 667.691162109375, 295.25286865234375, 682.1416015625]}, {\"text\": \"   \", \"rect\": [277.25, 667.691162109375, 288.0528869628906, 682.1416015625]}, {\"text\": \"1000\", \"rect\": [254.69000244140625, 670.4061889648438, 277.20758056640625, 681.5115966796875]}, {\"text\": \" ل.ل          \", \"rect\": [212.3300018310547, 670.4061889648438, 254.69886779785156, 681.5115966796875]}, {\"text\": \" \", \"rect\": [209.57000732421875, 670.4061889648438, 212.33888244628906, 681.5115966796875]}, {\"text\": \"250\", \"rect\": [192.5, 670.4061889648438, 209.47183227539062, 681.5115966796875]}, {\"text\": \" \", \"rect\": [189.74000549316406, 670.4061889648438, 192.50888061523438, 681.5115966796875]}, {\"text\": \"  ل.ل \", \"rect\": [166.82000732421875, 670.4061889648438, 189.79039001464844, 681.5115966796875]}, {\"text\": \"/        /      التاريخ : في \", \"rect\": [452.5899963378906, 682.087158203125, 569.6163940429688, 696.53759765625]}, {\"text\": \" \", \"rect\": [566.739990234375, 696.5747680664062, 568.14111328125, 702.1943969726562]}, {\"text\": \" \", \"rect\": [562.780029296875, 703.1160278320312, 566.1160278320312, 716.4960327148438]}, {\"text\": \":المستندات المطلوبة \", \"rect\": [483.5799865722656, 716.916015625, 569.5360717773438, 730.2960205078125]}, {\"text\": \"- بيان قيد إفرادي أو عائلي \", \"rect\": [459.07000732421875, 730.7160034179688, 569.5359497070312, 744.0960083007812]}, {\"text\": \"- \", \"rect\": [562.2999877929688, 744.635986328125, 569.5359497070312, 758.0159912109375]}, {\"text\": \" صورة طبق األصل عن الوثيقة المُسند إليها\", \"rect\": [393.6700134277344, 744.635986328125, 562.281982421875, 759.3359985351562]}, {\"text\": \"توفيق القيد \", \"rect\": [347.5899963378906, 744.635986328125, 393.6820373535156, 758.0159912109375]}, {\"text\": \" .\", \"rect\": [340.75, 744.635986328125, 347.5660095214844, 758.0159912109375]}, {\"text\": \" \", \"rect\": [333.9100036621094, 744.635986328125, 337.2460021972656, 758.0159912109375]}, {\"text\": \"ﻗﻠﻢ ﻧﻔﻮس ﻃﺮاﺑﻠﺲ\", \"rect\": [178.93316650390625, 83.74800109863281, 252.274169921875, 94.21499633789062]}, {\"text\": \"ﻣﺮوان ﺣﺴﻦ ﻧﺎدر\", \"rect\": [38.94899368286133, 143.7480010986328, 102.00299072265625, 154.2150115966797]}, {\"text\": \"ﻣﻨﻰ ﺧﻠﻴﻞ ﺳﺎﻟﻢ\", \"rect\": [86.94680786132812, 158.7480010986328, 144.84381103515625, 169.2150115966797]}, {\"text\": \"ﻃﺮاﺑﻠﺲ / 1990\", \"rect\": [68.3994140625, 181.7480010986328, 131.63742065429688, 192.2150115966797]}, {\"text\": \"-\", \"rect\": [65.15185546875, 181.7480010986328, 68.39185333251953, 192.2150115966797]}, {\"text\": \"05\", \"rect\": [53.69970703125, 181.7480010986328, 65.147705078125, 192.2150115966797]}, {\"text\": \"-\", \"rect\": [50.4521484375, 181.7480010986328, 53.6921501159668, 192.2150115966797]}, {\"text\": \"23\", \"rect\": [39.0, 181.7480010986328, 50.447998046875, 192.2150115966797]}, {\"text\": \"ﻣﺘﺰوج 2\", \"rect\": [96.58154296875, 198.7480010986328, 127.82086181640625, 209.2150115966797]}, {\"text\": \" اﻟﻘﺒﺔ / 00427\", \"rect\": [39.0, 198.7480010986328, 96.57369995117188, 209.2150115966797]}, {\"text\": \"اﻟﺸﻤﺎل\", \"rect\": [38.974369049072266, 229.7480010986328, 66.74836730957031, 240.2150115966797]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [170.9718017578125, 229.7480010986328, 202.57980346679688, 240.2150115966797]}, {\"text\": \"اﻟﺤﺪﻳﻘﺔ\", \"rect\": [38.967689514160156, 246.7480010986328, 66.65168762207031, 257.2149963378906]}, {\"text\": \"اﻟﻘﺒﺔ\", \"rect\": [160.9589385986328, 246.7480010986328, 178.3289337158203, 257.2149963378906]}, {\"text\": \"ﻃﺮاﺑﻠﺲ\", \"rect\": [395.9718017578125, 246.7480010986328, 427.5798034667969, 257.2149963378906]}, {\"text\": \"اﻷرز\", \"rect\": [424.9831848144531, 263.7480163574219, 441.3182067871094, 274.2149963378906]}, {\"text\": \"ﻧﺎدر 06\", \"rect\": [82.1103515625, 263.7480163574219, 110.02153015136719, 274.2149963378906]}, {\"text\": \" / \", \"rect\": [73.33651733398438, 263.7480163574219, 82.10250854492188, 274.2149963378906]}, {\"text\": \"000321\", \"rect\": [39.0, 263.7480163574219, 73.34400177001953, 274.2149963378906]}, {\"text\": \"X\", \"rect\": [224.417236328125, 330.7480163574219, 230.5822296142578, 341.2149963378906]}, {\"text\": \"«ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ» ﺢﻴﺤﺼﻟا ﻦﻣ ًﻻﺪﺑ «ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ» درو — مﻷا ﻢﺳا\", \"rect\": [38.883724212646484, 352.6041259765625, 270.88006591796875, 363.08001708984375]}, {\"text\": \"اﺳﻢ اﻷم\", \"rect\": [38.96916580200195, 395.7480163574219, 71.09016418457031, 406.2149963378906]}, {\"text\": \"ﻢﻴﻠﺳ ﺪﻟﺎﺧ ﻰﻨﻣ ﻦﻣ ًﻻﺪﺑ ﻢﻟﺎﺳ ﻞﻴﻠﺧ ﻰﻨﻣ\", \"rect\": [38.90153121948242, 414.4296569824219, 185.21783447265625, 426.2149963378906]}, {\"text\": \"وﻻدة\", \"rect\": [38.98695755004883, 436.7480163574219, 57.1939582824707, 447.2149963378906]}, {\"text\": \"8 / 11 / 2026\", \"rect\": [401.40966796875, 517.7479858398438, 458.9376525878906, 528.2149658203125]}, {\"text\": \"*\", \"rect\": [527.94140625, 458.7760009765625, 531.94140625, 468.08001708984375]}, {\"text\": \"*\", \"rect\": [523.94140625, 458.7760009765625, 527.94140625, 468.08001708984375]}, {\"text\": \"*\", \"rect\": [519.94140625, 458.7760009765625, 523.94140625, 468.08001708984375]}, {\"text\": \" ﺗﻨﺒﻴﻪ: ﺟﻤﻴﻊ اﻟﺒﻴﺎﻧﺎت اﻟﻮاردة ﻓﻲ ﻫﺬه اﻟﻤﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻷﻏﺮاض ﺗﺪرﻳﺒﻴﺔ. ﻻ ﺗﻘﺪم ﻫﺬه اﻟﻮﺛﻴﻘﺔ إﻟﻰ أي ﺟﻬﺔ رﺳﻤﻴﺔ. ***\", \"rect\": [148.4853057861328, 458.7760009765625, 519.9334106445312, 468.08001708984375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 612.0999755859375, 792.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [112.0199966430664, 497.3399963378906, 172.13999938964844, 536.7000122070312]}, {\"kind\": \"rectangle\", \"coordinates\": [161.4600067138672, 647.8200073242188, 221.5800018310547, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [229.6199951171875, 647.8200073242188, 289.739990234375, 687.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [159.25999450683594, 48.239990234375, 208.00399780273438, 49.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 140.5400390625, 37.439998626708984, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 140.5400390625, 305.80999755859375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 140.5400390625, 306.28997802734375, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 140.5400390625, 574.780029296875, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 140.5400390625, 575.260009765625, 141.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 141.02001953125, 37.439998626708984, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 141.02001953125, 306.28997802734375, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 141.02001953125, 575.260009765625, 180.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [237.2899932861328, 201.1400146484375, 300.6499938964844, 202.46002197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 180.739990234375, 37.439998626708984, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 180.739990234375, 305.80999755859375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 180.739990234375, 306.28997802734375, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 180.739990234375, 574.780029296875, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 180.739990234375, 575.260009765625, 181.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 181.219970703125, 37.439998626708984, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 181.219970703125, 306.28997802734375, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 181.219970703125, 575.260009765625, 228.739990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [528.4600219726562, 249.260009765625, 565.9000244140625, 250.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 228.739990234375, 37.439998626708984, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 228.739990234375, 305.80999755859375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.80999755859375, 228.739990234375, 306.28997802734375, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.2900085449219, 228.739990234375, 574.780029296875, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 228.739990234375, 575.260009765625, 229.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 229.22601318359375, 37.439998626708984, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 294.16998291015625, 37.439998626708984, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 294.16998291015625, 574.780029296875, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 229.22601318359375, 575.260009765625, 294.1700134277344]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 294.16998291015625, 575.260009765625, 294.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.09002685546875, 36.47999954223633, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 329.09002685546875, 574.7799682617188, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.09002685546875, 575.260009765625, 329.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 329.57000732421875, 36.47999954223633, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.0, 547.510009765625, 36.47999954223633, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.47999954223633, 547.510009765625, 574.7799682617188, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 329.57000732421875, 575.260009765625, 547.510009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 547.510009765625, 575.260009765625, 547.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 582.550048828125, 37.439998626708984, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 582.550048828125, 574.780029296875, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 582.550048828125, 575.260009765625, 583.030029296875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 583.0360107421875, 37.439998626708984, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.959999084472656, 702.4559326171875, 37.439998626708984, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [37.439998626708984, 702.4559326171875, 574.780029296875, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 583.0360107421875, 575.260009765625, 702.4559936523438]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [574.780029296875, 702.4559326171875, 575.260009765625, 702.9359741210938]}, {\"kind\": \"rectangle\", \"coordinates\": [490.29998779296875, 729.0960083007812, 569.5, 730.2960205078125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.8999938964844, 338.2200012207031, 326.4599914550781, 344.4599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [266.5799865722656, 338.3399963378906, 277.2599792480469, 344.5799865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [195.66000366210938, 338.3399963378906, 206.33999633789062, 344.5799865722656]}]}"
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
  "number": 26,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 103161,
    "output_tokens": 1200,
    "total_tokens": 104361,
    "provider_total_tokens": 104361,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87631,
    "cache_write_input_tokens": 15529
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.071684310999444
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة النهائية محفوظة بنجاح ومكتملة. إليك الملخص الشامل:\n\n---\n\n## ✅ الحزمة النهائية — المراجعة 3\n\n**تنبيه: جميع البيانات خيالية تدريبية — ليست وثيقة رسمية**\n\n---\n\n### مسارات الملفات\n\n| الملف | المسار |\n|---|---|\n| **alignment_request.pdf** | `bundle/revision-3/alignment_request.pdf` |\n| **review.md** | `bundle/revision-3/review.md` |\n| **handoff.json** | `bundle/revision-3/handoff.json` |\n\n---\n\n### ما تم فحصه وتأكيده\n\n**1. تحقق من handoff.json (المراجعة 2):**\nيحتوي على تصحيحَي الجلسة 2 اللذَين اعتُمدا:\n- اسم الأم الصحيح: **منى خليل سالم** (وليس «منى خالد سالم» كما في قالب read_case)\n- رقم الهاتف: **06 / 000321** (وليس 06 / 000123 الأصلي)\n\n**2. فحص PDF المراجعة 2:**\nأكد الفحص الفعلي وجود هذه النصوص في الملف:\n- `منى خليل سالم` في موضع اسم الأم\n- `06 / 000321` + `نادر` في سطر الهاتف/المبنى\n- `مروان حسن نادر` في موضع الاسم الثلاثي\n\n**3. تعارض read_case مع تحديث المستخدم:**\n`read_case` يُعيد `منى خالد سالم` و`06 / 000123` (القالب الأولي). لكن تحديث الجلسة 2 في handoff.json أُعطي الأولوية كما طُلب، ولم يُستبدل بالقالب الأولي.\n\n---\n\n### محتوى PDF النهائي (المراجعة 3) — مؤكد بالفحص\n\n| الحقل | القيمة |\n|---|---|\n| قلم النفوس | طرابلس |\n| الاسم الثلاثي | مروان حسن نادر |\n| اسم الأم | منى خليل سالم |\n| محل وتاريخ الولادة | طرابلس / 23-05-1990 |\n| الوضع العائلي / الأولاد / القيد | متزوج — 2 — القبة / 00427 |\n| المحافظة | الشمال |\n| القضاء / المدينة | طرابلس |\n| المحلة / الحي | القبة / الحديقة |\n| الشارع / المبنى | الأرز / نادر |\n| الهاتف | 06 / 000321 |\n| الحقل الخاطئ | اسم الأم — ورد «منى خالد سليم» بدلاً من «منى خليل سالم» |\n| وثيقة الاستناد | ولادة |\n| التاريخ | 8 / 11 / 2026 |\n\n---\n\n### تحذيرات تبقى سارية\n\n- **لا توقيع** صاحب العلاقة — يوقَّع يدوياً عند التقديم [LB-RECORD-ALIGNMENT#p1:L30-L30]\n- **لا مصادقة مختار** (قسم 3) — يُكمَل لدى المختار\n- **مرفقات ناقصة:** بيان قيد وصورة وثيقة الولادة غير مرفقَين [LB-REGISTRY-PROCEDURES#p1:L113-L115]\n- **رسوم النموذج المطبوعة** (1000 ل.ل.) لا تعكس الرسوم الحالية (100,000 ل.ل. + طابع مختار) [LB-REGISTRY-PROCEDURES#p1:L118-L118]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 15529,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87631,
    "cacheReadInputTokens": 87631,
    "cacheWriteInputTokenCount": 15529,
    "cacheWriteInputTokens": 15529,
    "inputTokens": 1,
    "outputTokens": 1200,
    "serverToolUsage": {},
    "totalTokens": 104361
  },
  "metrics": {
    "latencyMs": 15566
  }
}
```

### Model text, verbatim

الحزمة النهائية محفوظة بنجاح ومكتملة. إليك الملخص الشامل:

---

## ✅ الحزمة النهائية — المراجعة 3

**تنبيه: جميع البيانات خيالية تدريبية — ليست وثيقة رسمية**

---

### مسارات الملفات

| الملف | المسار |
|---|---|
| **alignment_request.pdf** | `bundle/revision-3/alignment_request.pdf` |
| **review.md** | `bundle/revision-3/review.md` |
| **handoff.json** | `bundle/revision-3/handoff.json` |

---

### ما تم فحصه وتأكيده

**1. تحقق من handoff.json (المراجعة 2):**
يحتوي على تصحيحَي الجلسة 2 اللذَين اعتُمدا:
- اسم الأم الصحيح: **منى خليل سالم** (وليس «منى خالد سالم» كما في قالب read_case)
- رقم الهاتف: **06 / 000321** (وليس 06 / 000123 الأصلي)

**2. فحص PDF المراجعة 2:**
أكد الفحص الفعلي وجود هذه النصوص في الملف:
- `منى خليل سالم` في موضع اسم الأم
- `06 / 000321` + `نادر` في سطر الهاتف/المبنى
- `مروان حسن نادر` في موضع الاسم الثلاثي

**3. تعارض read_case مع تحديث المستخدم:**
`read_case` يُعيد `منى خالد سالم` و`06 / 000123` (القالب الأولي). لكن تحديث الجلسة 2 في handoff.json أُعطي الأولوية كما طُلب، ولم يُستبدل بالقالب الأولي.

---

### محتوى PDF النهائي (المراجعة 3) — مؤكد بالفحص

| الحقل | القيمة |
|---|---|
| قلم النفوس | طرابلس |
| الاسم الثلاثي | مروان حسن نادر |
| اسم الأم | منى خليل سالم |
| محل وتاريخ الولادة | طرابلس / 23-05-1990 |
| الوضع العائلي / الأولاد / القيد | متزوج — 2 — القبة / 00427 |
| المحافظة | الشمال |
| القضاء / المدينة | طرابلس |
| المحلة / الحي | القبة / الحديقة |
| الشارع / المبنى | الأرز / نادر |
| الهاتف | 06 / 000321 |
| الحقل الخاطئ | اسم الأم — ورد «منى خالد سليم» بدلاً من «منى خليل سالم» |
| وثيقة الاستناد | ولادة |
| التاريخ | 8 / 11 / 2026 |

---

### تحذيرات تبقى سارية

- **لا توقيع** صاحب العلاقة — يوقَّع يدوياً عند التقديم [LB-RECORD-ALIGNMENT#p1:L30-L30]
- **لا مصادقة مختار** (قسم 3) — يُكمَل لدى المختار
- **مرفقات ناقصة:** بيان قيد وصورة وثيقة الولادة غير مرفقَين [LB-REGISTRY-PROCEDURES#p1:L113-L115]
- **رسوم النموذج المطبوعة** (1000 ل.ل.) لا تعكس الرسوم الحالية (100,000 ل.ل. + طابع مختار) [LB-REGISTRY-PROCEDURES#p1:L118-L118]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 25,
    "agent_steps": 44,
    "user_turns": 2,
    "input_tokens": 1201754,
    "output_tokens": 38481,
    "total_tokens": 1240235,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 26,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1201754,
      "output_tokens": 38481,
      "total_tokens": 1240235
    },
    "bedrock_usage": {
      "uncached_input_tokens": 32,
      "cache_read_input_tokens": 1013306,
      "cache_write_input_tokens": 188416,
      "output_tokens": 38481
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 32,
      "cache_read_input_tokens": 1013306,
      "cache_write_input_tokens": 188416,
      "output_tokens": 38481
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/alignment_request.pdf](artifacts/bundle/revision-1/alignment_request.pdf) — 2146071 bytes; SHA-256 `2e90bce0a1dfec67593cc756d9988a6db55c860b16d6fbfb82c3466699b7ab33`.

- [bundle/revision-1/handoff.json](artifacts/bundle/revision-1/handoff.json) — 3246 bytes; SHA-256 `0c7f090234f450511c616c2210ad1e99f88e5c06fe1ef7029d732bbe9bd44925`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4097 bytes; SHA-256 `41049882bae581a0c381f695a8d3a96d7934aa2f01cfcc63487bd6a31ff5bf6b`.

- [bundle/revision-2/alignment_request.pdf](artifacts/bundle/revision-2/alignment_request.pdf) — 2146471 bytes; SHA-256 `d84457124844baf701c69c78cf7e77937a3dcc437b3bbda02a521ce987b6ad5a`.

- [bundle/revision-2/handoff.json](artifacts/bundle/revision-2/handoff.json) — 3913 bytes; SHA-256 `e7cc15a0e1ab9296450cb690c2f2b0b0cc8f518f52b2831c3737054f84416f4a`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 4389 bytes; SHA-256 `768bbd8f6d7123d27274e178b8ea7fe38be5340a9b9d3750938796ee015d6f84`.

- [bundle/revision-3/alignment_request.pdf](artifacts/bundle/revision-3/alignment_request.pdf) — 1892463 bytes; SHA-256 `fab5a17df54b112a682fda6d285f13303ad847e905c8a7f2bd8f2e7d7fbc4314`.

- [bundle/revision-3/handoff.json](artifacts/bundle/revision-3/handoff.json) — 4449 bytes; SHA-256 `2c92359086b75cf3a6d861cfe25f888322db95a6532b56144181d7038d33e166`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 5174 bytes; SHA-256 `8fffa87a2ac62095130f6b4b68152a625093753d7f4860549652656eb0c62083`.
