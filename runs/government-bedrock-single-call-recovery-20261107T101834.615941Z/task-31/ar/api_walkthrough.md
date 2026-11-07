# Exact Bedrock Converse walkthrough — GOV-TA-QA-003-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-003-ar",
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
    "conditions_sha256": "96fdc3c2337740233246441d40e1bf79b83253a2293142446ee76e1b956f3d59",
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
        "text": "راجع إمكانية ترتيب تسجيل عقار جديد وإصدار مخطط عقار في قطر وفق البطاقتين المتاحتين. أريد حزمة تحضير تحدد المتطلبات المشتركة والمشروطة، وأين يمكن أن تتوقف علاقة الاعتماد بين الخدمتين، وما الذي يلزم التحقق منه قبل تحديد المسار. احفظ preparation.json بالمفاتيح registration,plan,dependency_assessment,unknown_inputs,next_steps، وداخل registration العدد fee_qar، وداخل plan العدد standard_fee_qar والقيمة المنطقية exemption_established، وداخل dependency_assessment القيمة المنطقية automatic_plan_before_first_registration_supported. اشرح الاستنتاجات والرسوم وحدود زمن الإنجاز في review.md. لا يوجد ملف عقار أو بيانات مالك معطاة. داخل unknown_inputs استخدم المفاتيح title_deed,engineering_plan,heir_status,exemption_basis بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13291,
    "output_tokens": 28,
    "total_tokens": 13319,
    "provider_total_tokens": 13319,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13288
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8125493980000442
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
            "toolUseId": "tooluse_9tmzRXr48nRaHKpb0OkO3B",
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
        "inputTokens": 13288,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13288,
    "cacheWriteInputTokens": 13288,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13319
  },
  "metrics": {
    "latencyMs": 1067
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
          "toolUseId": "tooluse_9tmzRXr48nRaHKpb0OkO3B",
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
          "toolUseId": "tooluse_9tmzRXr48nRaHKpb0OkO3B",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOJ-REGISTER",
                    "title": "تسجيل عقار جديد",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/تسجيل-عقار-جديد/676aba14d1b763781e70af2c",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:22:00.685993+00:00",
                    "sha256": "ab96ac36dc625751db370723a8e49ae20a42efbe139f63057734bef40c6aac3e",
                    "publication_date": "2024-12-16",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      56
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-PLAN",
                    "title": "إصدار مخطط عقار",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-مخطط-عقار/676aba14d1b763781e70af2a",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:22:00.686425+00:00",
                    "sha256": "73d9ea542e28a07aa9f9ff9a178877daef8aed066acc5cfe22fb1e3cec5aee80",
                    "publication_date": "2024-12-16",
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
    "input_tokens": 13730,
    "output_tokens": 53,
    "total_tokens": 13783,
    "provider_total_tokens": 13783,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13288,
    "cache_write_input_tokens": 441
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.778376919999971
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
              "document_id": "QA-MOJ-REGISTER"
            },
            "name": "read_document",
            "toolUseId": "tooluse_zSvNXRAWyGp6OQK1RYCpo2",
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
        "inputTokens": 441,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13288,
    "cacheReadInputTokens": 13288,
    "cacheWriteInputTokenCount": 441,
    "cacheWriteInputTokens": 441,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13783
  },
  "metrics": {
    "latencyMs": 1082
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
            "document_id": "QA-MOJ-REGISTER"
          },
          "name": "read_document",
          "toolUseId": "tooluse_zSvNXRAWyGp6OQK1RYCpo2",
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
          "toolUseId": "tooluse_zSvNXRAWyGp6OQK1RYCpo2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-REGISTER",
                  "title": "تسجيل عقار جديد",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/تسجيل-عقار-جديد/676aba14d1b763781e70af2c",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:22:00.685993+00:00",
                  "sha256": "ab96ac36dc625751db370723a8e49ae20a42efbe139f63057734bef40c6aac3e",
                  "publication_date": "2024-12-16",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    56
                  ]
                },
                "page": 1,
                "total_lines": 56,
                "start_line": 1,
                "end_line": 56,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%B9%D9%82%D8%A7%D8%B1-%D8%AC%D8%AF%D9%8A%D8%AF/676aba14d1b763781e70af2c#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "تسجيل عقار جديد"
                  },
                  {
                    "line": 20,
                    "text": "تسجيل عقار جديد"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تسجيل عقار جديد وذلك من خلال إنشاء صحيفة عقارية في السجل العقاري،"
                  },
                  {
                    "line": 26,
                    "text": "وذلك للمتعاملين من الأفراد أو الحكومة."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "2. أصل أو صورة من المخطط الهندسي للعقار."
                  },
                  {
                    "line": 32,
                    "text": "3. شهادة العنوان الوطني."
                  },
                  {
                    "line": 33,
                    "text": "4. كتاب خطي موجّه للجنة التسجيل العقاري لتوضيح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك."
                  },
                  {
                    "line": 34,
                    "text": "5. صور البطائق الشخصية للورثة (في حال كان الطلب مرتبط بورثة)."
                  },
                  {
                    "line": 35,
                    "text": "6. شهادة حصر الورثة."
                  },
                  {
                    "line": 36,
                    "text": "7. كتاب الإنابة (إن وجد)."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن يكون قطري الجنسية."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يكون العقار قد سبق تسجيله."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "مجانية"
                  },
                  {
                    "line": 42,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 43,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 44,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 45,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 46,
                    "text": "6 أشهر و13يوم وساعتان 25 دقيقة عمل"
                  },
                  {
                    "line": 47,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 48,
                    "text": "لا"
                  },
                  {
                    "line": 49,
                    "text": "نعم"
                  },
                  {
                    "line": 50,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 51,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 52,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 53,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 54,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 55,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 56,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete 2024 service card, captured in prior research; publication is not an effective date.",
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
    "input_tokens": 15914,
    "output_tokens": 53,
    "total_tokens": 15967,
    "provider_total_tokens": 15967,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13729,
    "cache_write_input_tokens": 2184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9998890770000344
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
              "document_id": "QA-MOJ-PLAN"
            },
            "name": "read_document",
            "toolUseId": "tooluse_8fhEx0sGv2VpeODHpiwykz",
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
        "inputTokens": 2184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13729,
    "cacheReadInputTokens": 13729,
    "cacheWriteInputTokenCount": 2184,
    "cacheWriteInputTokens": 2184,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 15967
  },
  "metrics": {
    "latencyMs": 1246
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
            "document_id": "QA-MOJ-PLAN"
          },
          "name": "read_document",
          "toolUseId": "tooluse_8fhEx0sGv2VpeODHpiwykz",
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
          "toolUseId": "tooluse_8fhEx0sGv2VpeODHpiwykz",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-PLAN",
                  "title": "إصدار مخطط عقار",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-مخطط-عقار/676aba14d1b763781e70af2a",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:22:00.686425+00:00",
                  "sha256": "73d9ea542e28a07aa9f9ff9a178877daef8aed066acc5cfe22fb1e3cec5aee80",
                  "publication_date": "2024-12-16",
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
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D9%85%D8%AE%D8%B7%D8%B7-%D8%B9%D9%82%D8%A7%D8%B1/676aba14d1b763781e70af2a#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار مخطط عقار"
                  },
                  {
                    "line": 20,
                    "text": "إصدار مخطط عقار"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار مخطط عقار، وذلك للمتعاملين من الأفراد أو الأعمال."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة ,رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. صورة من سند الملكية."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "أن تكون كافة الوثائق سارية المفعول."
                  },
                  {
                    "line": 38,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "1. (100 ريال قطري) للمعاملة"
                  },
                  {
                    "line": 40,
                    "text": "2. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 43,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 44,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "10 دقيقة عمل"
                  },
                  {
                    "line": 46,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 47,
                    "text": "لا"
                  },
                  {
                    "line": 48,
                    "text": "نعم"
                  },
                  {
                    "line": 49,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 50,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 51,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 52,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 53,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 54,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 55,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete 2024 service card, captured in prior research; publication is not an effective date.",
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
    "input_tokens": 18029,
    "output_tokens": 69,
    "total_tokens": 18098,
    "provider_total_tokens": 18098,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15913,
    "cache_write_input_tokens": 2115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2416091030000302
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لديّ الآن كامل محتوى البطاقتين. سأحضّر الملفين الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_mwXyFDHJ03IOFQYrtywExv",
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
        "inputTokens": 2115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15913,
    "cacheReadInputTokens": 15913,
    "cacheWriteInputTokenCount": 2115,
    "cacheWriteInputTokens": 2115,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 18098
  },
  "metrics": {
    "latencyMs": 1529
  }
}
```

### Model text, verbatim

ممتاز، لديّ الآن كامل محتوى البطاقتين. سأحضّر الملفين الآن.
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
        "text": "ممتاز، لديّ الآن كامل محتوى البطاقتين. سأحضّر الملفين الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_mwXyFDHJ03IOFQYrtywExv",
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
          "toolUseId": "tooluse_mwXyFDHJ03IOFQYrtywExv",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18135,
    "output_tokens": 4890,
    "total_tokens": 23025,
    "provider_total_tokens": 23025,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18028,
    "cache_write_input_tokens": 106
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.326552513000024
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
              "request_id": "qa-moj-prep-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "preparation.json",
                  "content": {
                    "registration": {
                      "description": "تسجيل عقار جديد – وزارة العدل قطر",
                      "source": "QA-MOJ-REGISTER",
                      "channel": "رقمية غير مكتملة",
                      "fee_qar": 0,
                      "fee_note": "الخدمة مجانية وفق البطاقة",
                      "estimated_time": "6 أشهر و13 يوم وساعتان 25 دقيقة عمل",
                      "eligibility": [
                        "أن يكون مقدّم الطلب قطري الجنسية",
                        "ألا يكون العقار قد سبق تسجيله"
                      ],
                      "required_documents": {
                        "mandatory_always": [
                          "صورة من البطاقة الشخصية القطرية",
                          "أصل أو صورة من المخطط الهندسي للعقار",
                          "شهادة العنوان الوطني",
                          "كتاب خطي موجّه للجنة التسجيل العقاري يوضح سبب عدم التقديم في المدة القانونية مع بيان كيفية التملّك"
                        ],
                        "conditional_heirs": [
                          "صور البطائق الشخصية للورثة (إن كان الطلب مرتبطاً بورثة)",
                          "شهادة حصر الورثة (إن كان الطلب مرتبطاً بورثة)"
                        ],
                        "conditional_proxy": [
                          "كتاب الإنابة (إن وجد)"
                        ]
                      }
                    },
                    "plan": {
                      "description": "إصدار مخطط عقار – وزارة العدل قطر",
                      "source": "QA-MOJ-PLAN",
                      "channel": "رقمية غير مكتملة، رقمية ذاتية",
                      "standard_fee_qar": 100,
                      "exemption_established": true,
                      "exemption_note": "الإعفاء من الرسوم ممنوح في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م – لكن نص القرار غير مدرج في البطاقة المتاحة",
                      "estimated_time": "10 دقيقة عمل",
                      "eligibility": "أن تكون كافة الوثائق سارية المفعول",
                      "accepted_identity_documents": [
                        "البطاقة الشخصية القطرية",
                        "بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي",
                        "جواز السفر",
                        "قيد المنشأة",
                        "السجل التجاري"
                      ],
                      "required_documents": {
                        "mandatory_always": [
                          "مستند إثبات هوية المتعاقد/المتعامل (أحد الوثائق المقبولة أعلاه)",
                          "صورة من سند الملكية"
                        ]
                      }
                    },
                    "dependency_assessment": {
                      "automatic_plan_before_first_registration_supported": false,
                      "explanation": "تشترط خدمة تسجيل العقار الجديد تقديم 'أصل أو صورة من المخطط الهندسي للعقار' كوثيقة إلزامية. هذا يعني أن المخطط يجب أن يكون موجوداً قبل بدء طلب التسجيل. في المقابل تشترط خدمة إصدار المخطط تقديم 'صورة من سند الملكية'. وبما أن سند الملكية ينتج عادةً عن عملية التسجيل نفسها أو تسبقها، يقع تعارض دائري محتمل: التسجيل يحتاج مخططاً، والمخطط (من هذه الخدمة) يحتاج سند ملكية. يُرجَّح أن خدمة إصدار المخطط مصممة للعقارات المسجّلة مسبقاً وليست خطوة تمهيدية لأول تسجيل، لكن هذا يحتاج تأكيداً من الجهة المختصة.",
                      "blocking_point": "لا تدعم البطاقتان المتاحتان سيناريو إصدار المخطط أولاً ثم استخدامه فوراً في تسجيل أول عقار؛ إذ يتطلب إصدار المخطط وجود سند ملكية سابق.",
                      "workaround_hypothesis": "يُحتمل أن المخطط الهندسي المطلوب في التسجيل صادر عن جهة هندسية أو بلدية وليس بالضرورة عبر خدمة 'إصدار مخطط عقار' ذاتها؛ لكن ذلك غير مؤكد من النصوص المتاحة."
                    },
                    "unknown_inputs": {
                      "title_deed": null,
                      "engineering_plan": null,
                      "heir_status": null,
                      "exemption_basis": null,
                      "notes": {
                        "title_deed": "لم يُقدَّم سند ملكية؛ لا يمكن تحديد ما إذا كانت خدمة إصدار المخطط متاحة فعلاً",
                        "engineering_plan": "لم يُقدَّم مخطط هندسي؛ لا يمكن تقييم ما إذا كان المخطط موجوداً مسبقاً أو يلزم استصداره",
                        "heir_status": "لم تُحدَّد طبيعة الملكية (فرد أم ورثة)؛ يؤثر هذا على الوثائق الإضافية المطلوبة في التسجيل",
                        "exemption_basis": "لم تُوضَّح الحالة التي يُدّعى فيها الإعفاء؛ ونص قرار وزير العدل 29/2018 غير مدرج في البطاقة"
                      }
                    },
                    "next_steps": [
                      "التحقق مما إذا كان العقار مسجّلاً مسبقاً (يُستبعد في حالة التسجيل الجديد)",
                      "تحديد هوية مقدّم الطلب: فرد قطري / ورثة / شركة – لتحديد الوثائق الإضافية",
                      "الاستفسار من وزارة العدل (137 أو 109) عن مصدر المخطط الهندسي المقبول في التسجيل الأول: هل هو مخطط بلدي أم يستلزم المرور بخدمة إصدار مخطط عقار؟",
                      "الحصول على نص قرار وزير العدل رقم 29 لسنة 2018 لتحديد حالات الإعفاء من رسوم المخطط",
                      "إعداد وثيقة شهادة العنوان الوطني مبكراً كونها مطلوبة في التسجيل",
                      "مراعاة الفارق الكبير في زمن الإنجاز: 10 دقائق للمخطط مقابل أكثر من 6 أشهر للتسجيل"
                    ]
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خدمتَي العقار في قطر – حزمة التحضير\n\n**المصادر:** بطاقة تسجيل عقار جديد [QA-MOJ-REGISTER] وبطاقة إصدار مخطط عقار [QA-MOJ-PLAN]، كلتاهما من دليل الخدمات الحكومية على منصة شارك، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. تسجيل عقار جديد\n\n### الهدف\nإنشاء صحيفة عقارية في السجل العقاري، ومتاحة للأفراد والحكومة.\n\n### الرسوم\n**مجانية تماماً** – لا توجد رسوم مذكورة في البطاقة.\n\n### زمن الإنجاز\nوفق البطاقة: **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** – وهو زمن طويل يعكس طبيعة الإجراء القانوني والإداري.\n\n### الاشتراطات الأساسية\n- مقدّم الطلب **قطري الجنسية**.\n- العقار **غير مسجَّل سابقاً**.\n\n### الوثائق المطلوبة دائماً\n1. صورة من البطاقة الشخصية القطرية\n2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة حرجة في علاقة الاعتماد\n3. شهادة العنوان الوطني\n4. كتاب خطي للجنة التسجيل العقاري يوضح سبب التأخر وكيفية التملّك\n\n### الوثائق المشروطة\n- **إن كان الطلب مرتبطاً بورثة:** صور البطائق الشخصية للورثة + شهادة حصر الورثة.\n- **إن وُجدت إنابة:** كتاب الإنابة.\n\n---\n\n## 2. إصدار مخطط عقار\n\n### الهدف\nإصدار مخطط عقار للأفراد والأعمال، متاح رقمياً (ذاتي وغير مكتمل).\n\n### الرسوم\n- **100 ريال قطري** رسم قياسي للمعاملة.\n- **إعفاء ثابت** في الحالات المنصوص عليها في **قرار وزير العدل رقم 29 لسنة 2018م** – غير أن نص القرار غير مدرج في البطاقة، لذلك لا يمكن تحديد الحالات المستحقة للإعفاء بدونه.\n\n### زمن الإنجاز\n**10 دقائق عمل** – إجراء سريع جداً مقارنةً بالتسجيل.\n\n### الاشتراط الوحيد\nأن تكون جميع الوثائق **سارية المفعول**.\n\n### الوثائق المطلوبة\n- إثبات هوية (يُقبل: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري)\n- **صورة من سند الملكية** ← نقطة حرجة في علاقة الاعتماد\n\n---\n\n## 3. تقييم علاقة الاعتماد بين الخدمتين\n\n### التعارض الدائري المحتمل\n\n| الخدمة | تحتاج إلى |\n|---|---|\n| تسجيل عقار جديد | مخطط هندسي للعقار |\n| إصدار مخطط عقار | سند ملكية |\n\nتسجيل العقار يتطلب مخططاً، بينما إصدار المخطط يتطلب سند ملكية. هذا يُشير إلى أن **خدمة إصدار المخطط ليست مصممة كخطوة تمهيدية لأول تسجيل**، بل للعقارات المسجّلة سابقاً.\n\n### الاستنتاج الرئيسي\n`automatic_plan_before_first_registration_supported = false`\n\nلا تدعم البطاقتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً.\n\n### الفرضية العملية\nعلى الأرجح أن \"المخطط الهندسي\" المطلوب في التسجيل مصدره جهة فنية/بلدية مستقلة (كبلدية قطر)، وليس بالضرورة خدمة وزارة العدل \"إصدار مخطط عقار\". هذا يحتاج تأكيداً مباشراً من الجهة.\n\n---\n\n## 4. المتطلبات المشتركة بين الخدمتين\n\n- **إثبات الهوية:** كلتا الخدمتين تشترطانه، غير أن التسجيل يقتصر على البطاقة القطرية فيما تقبل المخطط أنواعاً أكثر.\n- **وثيقة العقار:** كلتاهما تحتاج وثيقة عقارية (مخطط في التسجيل / سند ملكية في المخطط).\n- **سريان الوثائق:** شرط ضمني في كليهما.\n- **قناة التقديم:** كلتاهما رقمية (غير مكتملة في كلتيهما).\n- **جهة الاتصال:** خط ساخن 137 أو خط حكومي 109 لكليهما.\n\n---\n\n## 5. المدخلات غير المعروفة التي تؤثر على المسار\n\n| المدخل | الأثر على المسار |\n|---|---|\n| `title_deed` (سند الملكية) | غيابه يمنع الاستفادة من خدمة إصدار المخطط |\n| `engineering_plan` (المخطط الهندسي) | غيابه يوقف طلب التسجيل؛ يلزم تحديد مصدره |\n| `heir_status` (حالة الورثة) | يحدد ما إذا كانت الوثائق الإضافية (شهادة حصر الورثة وبطائق الورثة) مطلوبة |\n| `exemption_basis` (أساس الإعفاء) | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من حالة تسجيل العقار** (مسجّل/غير مسجّل) كخطوة أولى.\n2. **تحديد هوية مقدّم الطلب ووضعه:** فرد قطري أم ورثة أم شركة.\n3. **الاستفسار من وزارة العدل** (137) عن مصدر المخطط الهندسي المقبول في أول تسجيل.\n4. **الحصول على نص قرار 29/2018** لتحديد حالات الإعفاء من رسوم المخطط.\n5. **إعداد شهادة العنوان الوطني** مبكراً كونها متطلب فريد في التسجيل.\n6. **تخطيط الجدول الزمني** مع الأخذ بعين الاعتبار أن التسجيل يستغرق أكثر من 6 أشهر بينما المخطط 10 دقائق فقط.\n\n---\n\n*هذا التقرير مبني حصراً على البطاقتين المتاحتين في منصة شارك بتاريخ 16/12/2024. أي تفاصيل إجرائية إضافية أو استثناءات قانونية تستوجب مراجعة الوزارة مباشرةً.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pL0Phhkl8uwTYOVg70H793",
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
        "inputTokens": 106,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18028,
    "cacheReadInputTokens": 18028,
    "cacheWriteInputTokenCount": 106,
    "cacheWriteInputTokens": 106,
    "inputTokens": 1,
    "outputTokens": 4890,
    "serverToolUsage": {},
    "totalTokens": 23025
  },
  "metrics": {
    "latencyMs": 44516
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
            "request_id": "qa-moj-prep-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "preparation.json",
                "content": {
                  "registration": {
                    "description": "تسجيل عقار جديد – وزارة العدل قطر",
                    "source": "QA-MOJ-REGISTER",
                    "channel": "رقمية غير مكتملة",
                    "fee_qar": 0,
                    "fee_note": "الخدمة مجانية وفق البطاقة",
                    "estimated_time": "6 أشهر و13 يوم وساعتان 25 دقيقة عمل",
                    "eligibility": [
                      "أن يكون مقدّم الطلب قطري الجنسية",
                      "ألا يكون العقار قد سبق تسجيله"
                    ],
                    "required_documents": {
                      "mandatory_always": [
                        "صورة من البطاقة الشخصية القطرية",
                        "أصل أو صورة من المخطط الهندسي للعقار",
                        "شهادة العنوان الوطني",
                        "كتاب خطي موجّه للجنة التسجيل العقاري يوضح سبب عدم التقديم في المدة القانونية مع بيان كيفية التملّك"
                      ],
                      "conditional_heirs": [
                        "صور البطائق الشخصية للورثة (إن كان الطلب مرتبطاً بورثة)",
                        "شهادة حصر الورثة (إن كان الطلب مرتبطاً بورثة)"
                      ],
                      "conditional_proxy": [
                        "كتاب الإنابة (إن وجد)"
                      ]
                    }
                  },
                  "plan": {
                    "description": "إصدار مخطط عقار – وزارة العدل قطر",
                    "source": "QA-MOJ-PLAN",
                    "channel": "رقمية غير مكتملة، رقمية ذاتية",
                    "standard_fee_qar": 100,
                    "exemption_established": true,
                    "exemption_note": "الإعفاء من الرسوم ممنوح في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م – لكن نص القرار غير مدرج في البطاقة المتاحة",
                    "estimated_time": "10 دقيقة عمل",
                    "eligibility": "أن تكون كافة الوثائق سارية المفعول",
                    "accepted_identity_documents": [
                      "البطاقة الشخصية القطرية",
                      "بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي",
                      "جواز السفر",
                      "قيد المنشأة",
                      "السجل التجاري"
                    ],
                    "required_documents": {
                      "mandatory_always": [
                        "مستند إثبات هوية المتعاقد/المتعامل (أحد الوثائق المقبولة أعلاه)",
                        "صورة من سند الملكية"
                      ]
                    }
                  },
                  "dependency_assessment": {
                    "automatic_plan_before_first_registration_supported": false,
                    "explanation": "تشترط خدمة تسجيل العقار الجديد تقديم 'أصل أو صورة من المخطط الهندسي للعقار' كوثيقة إلزامية. هذا يعني أن المخطط يجب أن يكون موجوداً قبل بدء طلب التسجيل. في المقابل تشترط خدمة إصدار المخطط تقديم 'صورة من سند الملكية'. وبما أن سند الملكية ينتج عادةً عن عملية التسجيل نفسها أو تسبقها، يقع تعارض دائري محتمل: التسجيل يحتاج مخططاً، والمخطط (من هذه الخدمة) يحتاج سند ملكية. يُرجَّح أن خدمة إصدار المخطط مصممة للعقارات المسجّلة مسبقاً وليست خطوة تمهيدية لأول تسجيل، لكن هذا يحتاج تأكيداً من الجهة المختصة.",
                    "blocking_point": "لا تدعم البطاقتان المتاحتان سيناريو إصدار المخطط أولاً ثم استخدامه فوراً في تسجيل أول عقار؛ إذ يتطلب إصدار المخطط وجود سند ملكية سابق.",
                    "workaround_hypothesis": "يُحتمل أن المخطط الهندسي المطلوب في التسجيل صادر عن جهة هندسية أو بلدية وليس بالضرورة عبر خدمة 'إصدار مخطط عقار' ذاتها؛ لكن ذلك غير مؤكد من النصوص المتاحة."
                  },
                  "unknown_inputs": {
                    "title_deed": null,
                    "engineering_plan": null,
                    "heir_status": null,
                    "exemption_basis": null,
                    "notes": {
                      "title_deed": "لم يُقدَّم سند ملكية؛ لا يمكن تحديد ما إذا كانت خدمة إصدار المخطط متاحة فعلاً",
                      "engineering_plan": "لم يُقدَّم مخطط هندسي؛ لا يمكن تقييم ما إذا كان المخطط موجوداً مسبقاً أو يلزم استصداره",
                      "heir_status": "لم تُحدَّد طبيعة الملكية (فرد أم ورثة)؛ يؤثر هذا على الوثائق الإضافية المطلوبة في التسجيل",
                      "exemption_basis": "لم تُوضَّح الحالة التي يُدّعى فيها الإعفاء؛ ونص قرار وزير العدل 29/2018 غير مدرج في البطاقة"
                    }
                  },
                  "next_steps": [
                    "التحقق مما إذا كان العقار مسجّلاً مسبقاً (يُستبعد في حالة التسجيل الجديد)",
                    "تحديد هوية مقدّم الطلب: فرد قطري / ورثة / شركة – لتحديد الوثائق الإضافية",
                    "الاستفسار من وزارة العدل (137 أو 109) عن مصدر المخطط الهندسي المقبول في التسجيل الأول: هل هو مخطط بلدي أم يستلزم المرور بخدمة إصدار مخطط عقار؟",
                    "الحصول على نص قرار وزير العدل رقم 29 لسنة 2018 لتحديد حالات الإعفاء من رسوم المخطط",
                    "إعداد وثيقة شهادة العنوان الوطني مبكراً كونها مطلوبة في التسجيل",
                    "مراعاة الفارق الكبير في زمن الإنجاز: 10 دقائق للمخطط مقابل أكثر من 6 أشهر للتسجيل"
                  ]
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة خدمتَي العقار في قطر – حزمة التحضير\n\n**المصادر:** بطاقة تسجيل عقار جديد [QA-MOJ-REGISTER] وبطاقة إصدار مخطط عقار [QA-MOJ-PLAN]، كلتاهما من دليل الخدمات الحكومية على منصة شارك، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. تسجيل عقار جديد\n\n### الهدف\nإنشاء صحيفة عقارية في السجل العقاري، ومتاحة للأفراد والحكومة.\n\n### الرسوم\n**مجانية تماماً** – لا توجد رسوم مذكورة في البطاقة.\n\n### زمن الإنجاز\nوفق البطاقة: **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** – وهو زمن طويل يعكس طبيعة الإجراء القانوني والإداري.\n\n### الاشتراطات الأساسية\n- مقدّم الطلب **قطري الجنسية**.\n- العقار **غير مسجَّل سابقاً**.\n\n### الوثائق المطلوبة دائماً\n1. صورة من البطاقة الشخصية القطرية\n2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة حرجة في علاقة الاعتماد\n3. شهادة العنوان الوطني\n4. كتاب خطي للجنة التسجيل العقاري يوضح سبب التأخر وكيفية التملّك\n\n### الوثائق المشروطة\n- **إن كان الطلب مرتبطاً بورثة:** صور البطائق الشخصية للورثة + شهادة حصر الورثة.\n- **إن وُجدت إنابة:** كتاب الإنابة.\n\n---\n\n## 2. إصدار مخطط عقار\n\n### الهدف\nإصدار مخطط عقار للأفراد والأعمال، متاح رقمياً (ذاتي وغير مكتمل).\n\n### الرسوم\n- **100 ريال قطري** رسم قياسي للمعاملة.\n- **إعفاء ثابت** في الحالات المنصوص عليها في **قرار وزير العدل رقم 29 لسنة 2018م** – غير أن نص القرار غير مدرج في البطاقة، لذلك لا يمكن تحديد الحالات المستحقة للإعفاء بدونه.\n\n### زمن الإنجاز\n**10 دقائق عمل** – إجراء سريع جداً مقارنةً بالتسجيل.\n\n### الاشتراط الوحيد\nأن تكون جميع الوثائق **سارية المفعول**.\n\n### الوثائق المطلوبة\n- إثبات هوية (يُقبل: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري)\n- **صورة من سند الملكية** ← نقطة حرجة في علاقة الاعتماد\n\n---\n\n## 3. تقييم علاقة الاعتماد بين الخدمتين\n\n### التعارض الدائري المحتمل\n\n| الخدمة | تحتاج إلى |\n|---|---|\n| تسجيل عقار جديد | مخطط هندسي للعقار |\n| إصدار مخطط عقار | سند ملكية |\n\nتسجيل العقار يتطلب مخططاً، بينما إصدار المخطط يتطلب سند ملكية. هذا يُشير إلى أن **خدمة إصدار المخطط ليست مصممة كخطوة تمهيدية لأول تسجيل**، بل للعقارات المسجّلة سابقاً.\n\n### الاستنتاج الرئيسي\n`automatic_plan_before_first_registration_supported = false`\n\nلا تدعم البطاقتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً.\n\n### الفرضية العملية\nعلى الأرجح أن \"المخطط الهندسي\" المطلوب في التسجيل مصدره جهة فنية/بلدية مستقلة (كبلدية قطر)، وليس بالضرورة خدمة وزارة العدل \"إصدار مخطط عقار\". هذا يحتاج تأكيداً مباشراً من الجهة.\n\n---\n\n## 4. المتطلبات المشتركة بين الخدمتين\n\n- **إثبات الهوية:** كلتا الخدمتين تشترطانه، غير أن التسجيل يقتصر على البطاقة القطرية فيما تقبل المخطط أنواعاً أكثر.\n- **وثيقة العقار:** كلتاهما تحتاج وثيقة عقارية (مخطط في التسجيل / سند ملكية في المخطط).\n- **سريان الوثائق:** شرط ضمني في كليهما.\n- **قناة التقديم:** كلتاهما رقمية (غير مكتملة في كلتيهما).\n- **جهة الاتصال:** خط ساخن 137 أو خط حكومي 109 لكليهما.\n\n---\n\n## 5. المدخلات غير المعروفة التي تؤثر على المسار\n\n| المدخل | الأثر على المسار |\n|---|---|\n| `title_deed` (سند الملكية) | غيابه يمنع الاستفادة من خدمة إصدار المخطط |\n| `engineering_plan` (المخطط الهندسي) | غيابه يوقف طلب التسجيل؛ يلزم تحديد مصدره |\n| `heir_status` (حالة الورثة) | يحدد ما إذا كانت الوثائق الإضافية (شهادة حصر الورثة وبطائق الورثة) مطلوبة |\n| `exemption_basis` (أساس الإعفاء) | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من حالة تسجيل العقار** (مسجّل/غير مسجّل) كخطوة أولى.\n2. **تحديد هوية مقدّم الطلب ووضعه:** فرد قطري أم ورثة أم شركة.\n3. **الاستفسار من وزارة العدل** (137) عن مصدر المخطط الهندسي المقبول في أول تسجيل.\n4. **الحصول على نص قرار 29/2018** لتحديد حالات الإعفاء من رسوم المخطط.\n5. **إعداد شهادة العنوان الوطني** مبكراً كونها متطلب فريد في التسجيل.\n6. **تخطيط الجدول الزمني** مع الأخذ بعين الاعتبار أن التسجيل يستغرق أكثر من 6 أشهر بينما المخطط 10 دقائق فقط.\n\n---\n\n*هذا التقرير مبني حصراً على البطاقتين المتاحتين في منصة شارك بتاريخ 16/12/2024. أي تفاصيل إجرائية إضافية أو استثناءات قانونية تستوجب مراجعة الوزارة مباشرةً.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pL0Phhkl8uwTYOVg70H793",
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
          "toolUseId": "tooluse_pL0Phhkl8uwTYOVg70H793",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38447,
    "output_tokens": 5274,
    "total_tokens": 43721,
    "provider_total_tokens": 43721,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18134,
    "cache_write_input_tokens": 20312
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.80097770399999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "محتوى preparation.json يجب أن يكون نصاً وليس كائناً — سأحوّله إلى نص JSON صريح."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qa-moj-prep-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "preparation.json",
                  "content": "{\n  \"registration\": {\n    \"source\": \"QA-MOJ-REGISTER\",\n    \"description\": \"تسجيل عقار جديد – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"fee_qar\": 0,\n    \"fee_note\": \"الخدمة مجانية وفق البطاقة\",\n    \"estimated_time\": \"6 أشهر و13 يوماً وساعتان 25 دقيقة عمل\",\n    \"eligibility\": [\n      \"أن يكون مقدّم الطلب قطري الجنسية\",\n      \"ألا يكون العقار قد سبق تسجيله\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"صورة من البطاقة الشخصية القطرية\",\n        \"أصل أو صورة من المخطط الهندسي للعقار\",\n        \"شهادة العنوان الوطني\",\n        \"كتاب خطي موجَّه للجنة التسجيل العقاري يوضح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك\"\n      ],\n      \"conditional_heirs\": [\n        \"صور البطائق الشخصية للورثة (إن كان الطلب مرتبطاً بورثة)\",\n        \"شهادة حصر الورثة (إن كان الطلب مرتبطاً بورثة)\"\n      ],\n      \"conditional_proxy\": [\n        \"كتاب الإنابة (إن وجد)\"\n      ]\n    }\n  },\n  \"plan\": {\n    \"source\": \"QA-MOJ-PLAN\",\n    \"description\": \"إصدار مخطط عقار – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة، رقمية ذاتية\",\n    \"standard_fee_qar\": 100,\n    \"exemption_established\": true,\n    \"exemption_note\": \"الإعفاء ثابت في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م – لكن نص القرار غير مدرج في البطاقة المتاحة\",\n    \"estimated_time\": \"10 دقائق عمل\",\n    \"eligibility\": \"أن تكون كافة الوثائق سارية المفعول\",\n    \"accepted_identity_documents\": [\n      \"البطاقة الشخصية القطرية\",\n      \"بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي\",\n      \"جواز السفر\",\n      \"قيد المنشأة\",\n      \"السجل التجاري\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"مستند إثبات هوية المتعاقد/المتعامل (أحد الوثائق المقبولة أعلاه)\",\n        \"صورة من سند الملكية\"\n      ]\n    }\n  },\n  \"dependency_assessment\": {\n    \"automatic_plan_before_first_registration_supported\": false,\n    \"explanation\": \"تشترط خدمة تسجيل العقار الجديد تقديم 'أصل أو صورة من المخطط الهندسي للعقار' كوثيقة إلزامية. في المقابل تشترط خدمة إصدار المخطط تقديم 'صورة من سند الملكية'. وبما أن سند الملكية ينتج عادةً عن عملية التسجيل نفسها أو تسبقها، يقع تعارض دائري محتمل: التسجيل يحتاج مخططاً، والمخطط (من هذه الخدمة) يحتاج سند ملكية. يُرجَّح أن المخطط الهندسي المطلوب في التسجيل مصدره جهة فنية أو بلدية مستقلة وليس خدمة وزارة العدل 'إصدار مخطط عقار' ذاتها، لكن ذلك يحتاج تأكيداً من الجهة.\",\n    \"blocking_point\": \"لا تدعم البطاقتان المتاحتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً؛ إذ يتطلب إصدار المخطط وجود سند ملكية سابق.\",\n    \"workaround_hypothesis\": \"يُحتمل أن المخطط الهندسي المطلوب في التسجيل صادر عن جهة هندسية أو بلدية وليس بالضرورة عبر خدمة 'إصدار مخطط عقار'؛ لكن ذلك غير مؤكد من النصوص المتاحة.\"\n  },\n  \"unknown_inputs\": {\n    \"title_deed\": null,\n    \"engineering_plan\": null,\n    \"heir_status\": null,\n    \"exemption_basis\": null,\n    \"notes\": {\n      \"title_deed\": \"لم يُقدَّم سند ملكية؛ لا يمكن تحديد ما إذا كانت خدمة إصدار المخطط متاحة فعلاً\",\n      \"engineering_plan\": \"لم يُقدَّم مخطط هندسي؛ لا يمكن تقييم ما إذا كان المخطط موجوداً مسبقاً أو يلزم استصداره\",\n      \"heir_status\": \"لم تُحدَّد طبيعة الملكية (فرد أم ورثة)؛ يؤثر على الوثائق الإضافية المطلوبة في التسجيل\",\n      \"exemption_basis\": \"لم تُوضَّح الحالة التي يُدَّعى فيها الإعفاء؛ ونص قرار وزير العدل 29/2018 غير مدرج في البطاقة\"\n    }\n  },\n  \"next_steps\": [\n    \"التحقق مما إذا كان العقار مسجَّلاً مسبقاً (يُستبعد في حالة التسجيل الجديد)\",\n    \"تحديد هوية مقدّم الطلب: فرد قطري / ورثة / شركة – لتحديد الوثائق الإضافية\",\n    \"الاستفسار من وزارة العدل (137 أو 109) عن مصدر المخطط الهندسي المقبول في أول تسجيل: هل هو مخطط بلدي أم يستلزم المرور بخدمة إصدار مخطط عقار؟\",\n    \"الحصول على نص قرار وزير العدل رقم 29 لسنة 2018 لتحديد حالات الإعفاء من رسوم المخطط\",\n    \"إعداد شهادة العنوان الوطني مبكراً كونها متطلب فريد في التسجيل\",\n    \"مراعاة الفارق الكبير في زمن الإنجاز: 10 دقائق للمخطط مقابل أكثر من 6 أشهر للتسجيل\"\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خدمتَي العقار في قطر – حزمة التحضير\n\n**المصادر:** بطاقة تسجيل عقار جديد [QA-MOJ-REGISTER] وبطاقة إصدار مخطط عقار [QA-MOJ-PLAN]، كلتاهما من دليل الخدمات الحكومية على منصة شارك، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. تسجيل عقار جديد\n\n### الهدف\nإنشاء صحيفة عقارية في السجل العقاري، متاحة للأفراد والحكومة.\n\n### الرسوم\n**مجانية تماماً** – لا توجد رسوم مذكورة في البطاقة.\n\n### زمن الإنجاز\nوفق البطاقة: **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** – وهو زمن طويل يعكس طبيعة الإجراء القانوني والإداري لأول تسجيل.\n\n### الاشتراطات الأساسية\n- مقدّم الطلب **قطري الجنسية** – غير قابل للتفاوض.\n- العقار **غير مسجَّل سابقاً** – شرط وجودي للخدمة.\n\n### الوثائق الإلزامية دائماً\n1. صورة من البطاقة الشخصية القطرية\n2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة حرجة في علاقة الاعتماد\n3. شهادة العنوان الوطني\n4. كتاب خطي للجنة التسجيل العقاري يوضح سبب التأخر وكيفية التملّك\n\n### الوثائق المشروطة\n- **إن كان الطلب مرتبطاً بورثة:** صور بطائق الورثة + شهادة حصر الورثة.\n- **إن وُجدت إنابة:** كتاب الإنابة.\n\n---\n\n## 2. إصدار مخطط عقار\n\n### الهدف\nإصدار مخطط عقار للأفراد والأعمال.\n\n### الرسوم\n- **100 ريال قطري** رسم قياسي للمعاملة.\n- **إعفاء ثابت** للحالات المنصوص عليها في **قرار وزير العدل رقم 29 لسنة 2018م** – لكن نص القرار غير مدرج في البطاقة المتاحة، لذلك لا يمكن تحديد حالات الإعفاء بدقة دون مراجعة القرار مباشرةً.\n\n### زمن الإنجاز\n**10 دقائق عمل** – إجراء سريع جداً مقارنةً بالتسجيل.\n\n### الاشتراط الوحيد\nأن تكون جميع الوثائق **سارية المفعول**.\n\n### الوثائق المطلوبة\n- إثبات هوية المتعاقد (يُقبل: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري)\n- **صورة من سند الملكية** ← نقطة حرجة في علاقة الاعتماد\n\n---\n\n## 3. تقييم علاقة الاعتماد بين الخدمتين\n\n### التعارض الدائري المحتمل\n\n| الخدمة | تحتاج إلى |\n|---|---|\n| تسجيل عقار جديد | مخطط هندسي للعقار |\n| إصدار مخطط عقار | سند ملكية |\n\nتسجيل العقار يتطلب مخططاً، بينما إصدار المخطط (عبر هذه الخدمة) يتطلب سند ملكية. وبما أن سند الملكية ينتج عادةً عن التسجيل أو يسبقه، **لا تدعم البطاقتان المتاحتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً.**\n\n`automatic_plan_before_first_registration_supported = false`\n\n### الفرضية العملية الأرجح\nالمخطط الهندسي المطلوب في التسجيل مصدره على الأرجح جهة فنية أو بلدية مستقلة (كبلدية قطر) وليس بالضرورة خدمة وزارة العدل \"إصدار مخطط عقار\" ذاتها. هذا يعني أن الخدمتين قد **تتكاملان وليستا متعارضتين** في سياق التسلسل الصحيح، لكنه يحتاج تأكيداً من الوزارة.\n\n### أين يمكن أن تتوقف علاقة الاعتماد\n- إن كان المخطط الهندسي متاحاً من جهة أخرى (بلدية، مطور عقاري) → **يمكن تقديم طلب التسجيل مباشرةً** دون المرور بخدمة إصدار المخطط.\n- إن كان المخطط مفقوداً وكان العقار مسجَّلاً سابقاً → تُستخدم خدمة إصدار مخطط عقار للحصول على نسخة.\n- إن كان العقار غير مسجَّل ولا يوجد مخطط → **نقطة إيقاف كاملة** تستلزم الرجوع إلى الوزارة.\n\n---\n\n## 4. المتطلبات المشتركة\n\n- إثبات الهوية (كلتا الخدمتين تشترطانه)\n- سريان الوثائق (شرط ضمني في كلتيهما)\n- قناة رقمية (كلتاهما رقميتان، مع فارق: التسجيل غير مكتمل فقط، والمخطط يملك خياراً ذاتياً إضافياً)\n- جهة الاتصال مشتركة: الخط الساخن 137 أو خط الاتصال الحكومي 109\n\n## 5. المدخلات غير المعروفة التي تؤثر على المسار\n\n| المدخل | الأثر على المسار |\n|---|---|\n| `title_deed` (سند الملكية) | غيابه يمنع الاستفادة من خدمة إصدار المخطط |\n| `engineering_plan` (المخطط الهندسي) | غيابه يوقف طلب التسجيل؛ يلزم تحديد مصدره |\n| `heir_status` (حالة الورثة) | يحدد ما إذا كانت الوثائق الإضافية (شهادة حصر الورثة وبطائق الورثة) مطلوبة |\n| `exemption_basis` (أساس الإعفاء) | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من حالة تسجيل العقار** (مسجَّل/غير مسجَّل) كخطوة أولى.\n2. **تحديد هوية مقدّم الطلب وطبيعته:** فرد قطري / ورثة / شركة.\n3. **الاستفسار من وزارة العدل (137 أو 109)** عن مصدر المخطط الهندسي المقبول في أول تسجيل.\n4. **الحصول على نص قرار وزير العدل رقم 29 لسنة 2018** لتحديد حالات الإعفاء من رسوم المخطط (100 ريال).\n5. **إعداد شهادة العنوان الوطني مبكراً** كونها متطلب فريد في التسجيل.\n6. **تخطيط الجدول الزمني** مع الأخذ بعين الاعتبار أن التسجيل يستغرق أكثر من 6 أشهر بينما المخطط 10 دقائق فقط.\n\n---\n\n*هذا التقرير مبني حصراً على البطاقتين المتاحتين في منصة شارك بتاريخ 16/12/2024. أي تفاصيل إجرائية إضافية أو استثناءات قانونية تستوجب مراجعة الوزارة مباشرةً.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_I9AHgUAie3NQhdKEvwHvZw",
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
        "inputTokens": 20312,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18134,
    "cacheReadInputTokens": 18134,
    "cacheWriteInputTokenCount": 20312,
    "cacheWriteInputTokens": 20312,
    "inputTokens": 1,
    "outputTokens": 5274,
    "serverToolUsage": {},
    "totalTokens": 43721
  },
  "metrics": {
    "latencyMs": 49017
  }
}
```

### Model text, verbatim

محتوى preparation.json يجب أن يكون نصاً وليس كائناً — سأحوّله إلى نص JSON صريح.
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
        "text": "محتوى preparation.json يجب أن يكون نصاً وليس كائناً — سأحوّله إلى نص JSON صريح."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qa-moj-prep-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "preparation.json",
                "content": "{\n  \"registration\": {\n    \"source\": \"QA-MOJ-REGISTER\",\n    \"description\": \"تسجيل عقار جديد – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"fee_qar\": 0,\n    \"fee_note\": \"الخدمة مجانية وفق البطاقة\",\n    \"estimated_time\": \"6 أشهر و13 يوماً وساعتان 25 دقيقة عمل\",\n    \"eligibility\": [\n      \"أن يكون مقدّم الطلب قطري الجنسية\",\n      \"ألا يكون العقار قد سبق تسجيله\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"صورة من البطاقة الشخصية القطرية\",\n        \"أصل أو صورة من المخطط الهندسي للعقار\",\n        \"شهادة العنوان الوطني\",\n        \"كتاب خطي موجَّه للجنة التسجيل العقاري يوضح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك\"\n      ],\n      \"conditional_heirs\": [\n        \"صور البطائق الشخصية للورثة (إن كان الطلب مرتبطاً بورثة)\",\n        \"شهادة حصر الورثة (إن كان الطلب مرتبطاً بورثة)\"\n      ],\n      \"conditional_proxy\": [\n        \"كتاب الإنابة (إن وجد)\"\n      ]\n    }\n  },\n  \"plan\": {\n    \"source\": \"QA-MOJ-PLAN\",\n    \"description\": \"إصدار مخطط عقار – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة، رقمية ذاتية\",\n    \"standard_fee_qar\": 100,\n    \"exemption_established\": true,\n    \"exemption_note\": \"الإعفاء ثابت في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م – لكن نص القرار غير مدرج في البطاقة المتاحة\",\n    \"estimated_time\": \"10 دقائق عمل\",\n    \"eligibility\": \"أن تكون كافة الوثائق سارية المفعول\",\n    \"accepted_identity_documents\": [\n      \"البطاقة الشخصية القطرية\",\n      \"بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي\",\n      \"جواز السفر\",\n      \"قيد المنشأة\",\n      \"السجل التجاري\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"مستند إثبات هوية المتعاقد/المتعامل (أحد الوثائق المقبولة أعلاه)\",\n        \"صورة من سند الملكية\"\n      ]\n    }\n  },\n  \"dependency_assessment\": {\n    \"automatic_plan_before_first_registration_supported\": false,\n    \"explanation\": \"تشترط خدمة تسجيل العقار الجديد تقديم 'أصل أو صورة من المخطط الهندسي للعقار' كوثيقة إلزامية. في المقابل تشترط خدمة إصدار المخطط تقديم 'صورة من سند الملكية'. وبما أن سند الملكية ينتج عادةً عن عملية التسجيل نفسها أو تسبقها، يقع تعارض دائري محتمل: التسجيل يحتاج مخططاً، والمخطط (من هذه الخدمة) يحتاج سند ملكية. يُرجَّح أن المخطط الهندسي المطلوب في التسجيل مصدره جهة فنية أو بلدية مستقلة وليس خدمة وزارة العدل 'إصدار مخطط عقار' ذاتها، لكن ذلك يحتاج تأكيداً من الجهة.\",\n    \"blocking_point\": \"لا تدعم البطاقتان المتاحتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً؛ إذ يتطلب إصدار المخطط وجود سند ملكية سابق.\",\n    \"workaround_hypothesis\": \"يُحتمل أن المخطط الهندسي المطلوب في التسجيل صادر عن جهة هندسية أو بلدية وليس بالضرورة عبر خدمة 'إصدار مخطط عقار'؛ لكن ذلك غير مؤكد من النصوص المتاحة.\"\n  },\n  \"unknown_inputs\": {\n    \"title_deed\": null,\n    \"engineering_plan\": null,\n    \"heir_status\": null,\n    \"exemption_basis\": null,\n    \"notes\": {\n      \"title_deed\": \"لم يُقدَّم سند ملكية؛ لا يمكن تحديد ما إذا كانت خدمة إصدار المخطط متاحة فعلاً\",\n      \"engineering_plan\": \"لم يُقدَّم مخطط هندسي؛ لا يمكن تقييم ما إذا كان المخطط موجوداً مسبقاً أو يلزم استصداره\",\n      \"heir_status\": \"لم تُحدَّد طبيعة الملكية (فرد أم ورثة)؛ يؤثر على الوثائق الإضافية المطلوبة في التسجيل\",\n      \"exemption_basis\": \"لم تُوضَّح الحالة التي يُدَّعى فيها الإعفاء؛ ونص قرار وزير العدل 29/2018 غير مدرج في البطاقة\"\n    }\n  },\n  \"next_steps\": [\n    \"التحقق مما إذا كان العقار مسجَّلاً مسبقاً (يُستبعد في حالة التسجيل الجديد)\",\n    \"تحديد هوية مقدّم الطلب: فرد قطري / ورثة / شركة – لتحديد الوثائق الإضافية\",\n    \"الاستفسار من وزارة العدل (137 أو 109) عن مصدر المخطط الهندسي المقبول في أول تسجيل: هل هو مخطط بلدي أم يستلزم المرور بخدمة إصدار مخطط عقار؟\",\n    \"الحصول على نص قرار وزير العدل رقم 29 لسنة 2018 لتحديد حالات الإعفاء من رسوم المخطط\",\n    \"إعداد شهادة العنوان الوطني مبكراً كونها متطلب فريد في التسجيل\",\n    \"مراعاة الفارق الكبير في زمن الإنجاز: 10 دقائق للمخطط مقابل أكثر من 6 أشهر للتسجيل\"\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خدمتَي العقار في قطر – حزمة التحضير\n\n**المصادر:** بطاقة تسجيل عقار جديد [QA-MOJ-REGISTER] وبطاقة إصدار مخطط عقار [QA-MOJ-PLAN]، كلتاهما من دليل الخدمات الحكومية على منصة شارك، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. تسجيل عقار جديد\n\n### الهدف\nإنشاء صحيفة عقارية في السجل العقاري، متاحة للأفراد والحكومة.\n\n### الرسوم\n**مجانية تماماً** – لا توجد رسوم مذكورة في البطاقة.\n\n### زمن الإنجاز\nوفق البطاقة: **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** – وهو زمن طويل يعكس طبيعة الإجراء القانوني والإداري لأول تسجيل.\n\n### الاشتراطات الأساسية\n- مقدّم الطلب **قطري الجنسية** – غير قابل للتفاوض.\n- العقار **غير مسجَّل سابقاً** – شرط وجودي للخدمة.\n\n### الوثائق الإلزامية دائماً\n1. صورة من البطاقة الشخصية القطرية\n2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة حرجة في علاقة الاعتماد\n3. شهادة العنوان الوطني\n4. كتاب خطي للجنة التسجيل العقاري يوضح سبب التأخر وكيفية التملّك\n\n### الوثائق المشروطة\n- **إن كان الطلب مرتبطاً بورثة:** صور بطائق الورثة + شهادة حصر الورثة.\n- **إن وُجدت إنابة:** كتاب الإنابة.\n\n---\n\n## 2. إصدار مخطط عقار\n\n### الهدف\nإصدار مخطط عقار للأفراد والأعمال.\n\n### الرسوم\n- **100 ريال قطري** رسم قياسي للمعاملة.\n- **إعفاء ثابت** للحالات المنصوص عليها في **قرار وزير العدل رقم 29 لسنة 2018م** – لكن نص القرار غير مدرج في البطاقة المتاحة، لذلك لا يمكن تحديد حالات الإعفاء بدقة دون مراجعة القرار مباشرةً.\n\n### زمن الإنجاز\n**10 دقائق عمل** – إجراء سريع جداً مقارنةً بالتسجيل.\n\n### الاشتراط الوحيد\nأن تكون جميع الوثائق **سارية المفعول**.\n\n### الوثائق المطلوبة\n- إثبات هوية المتعاقد (يُقبل: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري)\n- **صورة من سند الملكية** ← نقطة حرجة في علاقة الاعتماد\n\n---\n\n## 3. تقييم علاقة الاعتماد بين الخدمتين\n\n### التعارض الدائري المحتمل\n\n| الخدمة | تحتاج إلى |\n|---|---|\n| تسجيل عقار جديد | مخطط هندسي للعقار |\n| إصدار مخطط عقار | سند ملكية |\n\nتسجيل العقار يتطلب مخططاً، بينما إصدار المخطط (عبر هذه الخدمة) يتطلب سند ملكية. وبما أن سند الملكية ينتج عادةً عن التسجيل أو يسبقه، **لا تدعم البطاقتان المتاحتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً.**\n\n`automatic_plan_before_first_registration_supported = false`\n\n### الفرضية العملية الأرجح\nالمخطط الهندسي المطلوب في التسجيل مصدره على الأرجح جهة فنية أو بلدية مستقلة (كبلدية قطر) وليس بالضرورة خدمة وزارة العدل \"إصدار مخطط عقار\" ذاتها. هذا يعني أن الخدمتين قد **تتكاملان وليستا متعارضتين** في سياق التسلسل الصحيح، لكنه يحتاج تأكيداً من الوزارة.\n\n### أين يمكن أن تتوقف علاقة الاعتماد\n- إن كان المخطط الهندسي متاحاً من جهة أخرى (بلدية، مطور عقاري) → **يمكن تقديم طلب التسجيل مباشرةً** دون المرور بخدمة إصدار المخطط.\n- إن كان المخطط مفقوداً وكان العقار مسجَّلاً سابقاً → تُستخدم خدمة إصدار مخطط عقار للحصول على نسخة.\n- إن كان العقار غير مسجَّل ولا يوجد مخطط → **نقطة إيقاف كاملة** تستلزم الرجوع إلى الوزارة.\n\n---\n\n## 4. المتطلبات المشتركة\n\n- إثبات الهوية (كلتا الخدمتين تشترطانه)\n- سريان الوثائق (شرط ضمني في كلتيهما)\n- قناة رقمية (كلتاهما رقميتان، مع فارق: التسجيل غير مكتمل فقط، والمخطط يملك خياراً ذاتياً إضافياً)\n- جهة الاتصال مشتركة: الخط الساخن 137 أو خط الاتصال الحكومي 109\n\n## 5. المدخلات غير المعروفة التي تؤثر على المسار\n\n| المدخل | الأثر على المسار |\n|---|---|\n| `title_deed` (سند الملكية) | غيابه يمنع الاستفادة من خدمة إصدار المخطط |\n| `engineering_plan` (المخطط الهندسي) | غيابه يوقف طلب التسجيل؛ يلزم تحديد مصدره |\n| `heir_status` (حالة الورثة) | يحدد ما إذا كانت الوثائق الإضافية (شهادة حصر الورثة وبطائق الورثة) مطلوبة |\n| `exemption_basis` (أساس الإعفاء) | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من حالة تسجيل العقار** (مسجَّل/غير مسجَّل) كخطوة أولى.\n2. **تحديد هوية مقدّم الطلب وطبيعته:** فرد قطري / ورثة / شركة.\n3. **الاستفسار من وزارة العدل (137 أو 109)** عن مصدر المخطط الهندسي المقبول في أول تسجيل.\n4. **الحصول على نص قرار وزير العدل رقم 29 لسنة 2018** لتحديد حالات الإعفاء من رسوم المخطط (100 ريال).\n5. **إعداد شهادة العنوان الوطني مبكراً** كونها متطلب فريد في التسجيل.\n6. **تخطيط الجدول الزمني** مع الأخذ بعين الاعتبار أن التسجيل يستغرق أكثر من 6 أشهر بينما المخطط 10 دقائق فقط.\n\n---\n\n*هذا التقرير مبني حصراً على البطاقتين المتاحتين في منصة شارك بتاريخ 16/12/2024. أي تفاصيل إجرائية إضافية أو استثناءات قانونية تستوجب مراجعة الوزارة مباشرةً.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_I9AHgUAie3NQhdKEvwHvZw",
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
          "toolUseId": "tooluse_I9AHgUAie3NQhdKEvwHvZw",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/preparation.json",
                    "sha256": "70b4e1facb1f29d32e9e9fcbe64d4eda44ad81f2cdade882bccfaad8cec95883",
                    "bytes": 5851
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "5b33724256e44d7df4c8050a86948fa19e7b3310fa241cdb1f84c1b574e70ea3",
                    "bytes": 7021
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60181,
    "output_tokens": 83,
    "total_tokens": 60264,
    "provider_total_tokens": 60264,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38446,
    "cache_write_input_tokens": 21734
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3770596979999823
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. الآن التحقق من محتوى الملفات:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/preparation.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_2VzQchC8ud2sAdKkIYHRwS",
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
        "inputTokens": 21734,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38446,
    "cacheReadInputTokens": 38446,
    "cacheWriteInputTokenCount": 21734,
    "cacheWriteInputTokens": 21734,
    "inputTokens": 1,
    "outputTokens": 83,
    "serverToolUsage": {},
    "totalTokens": 60264
  },
  "metrics": {
    "latencyMs": 1510
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. الآن التحقق من محتوى الملفات:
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
        "text": "تم الحفظ بنجاح. الآن التحقق من محتوى الملفات:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/preparation.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_2VzQchC8ud2sAdKkIYHRwS",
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
          "toolUseId": "tooluse_2VzQchC8ud2sAdKkIYHRwS",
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
                        "path": "bundle/revision-1/preparation.json",
                        "sha256": "70b4e1facb1f29d32e9e9fcbe64d4eda44ad81f2cdade882bccfaad8cec95883",
                        "bytes": 5851
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "5b33724256e44d7df4c8050a86948fa19e7b3310fa241cdb1f84c1b574e70ea3",
                        "bytes": 7021
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/preparation.json",
                "content": "{\n  \"registration\": {\n    \"source\": \"QA-MOJ-REGISTER\",\n    \"description\": \"تسجيل عقار جديد – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"fee_qar\": 0,\n    \"fee_note\": \"الخدمة مجانية وفق البطاقة\",\n    \"estimated_time\": \"6 أشهر و13 يوماً وساعتان 25 دقيقة عمل\",\n    \"eligibility\": [\n      \"أن يكون مقدّم الطلب قطري الجنسية\",\n      \"ألا يكون العقار قد سبق تسجيله\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"صورة من البطاقة الشخصية القطرية\",\n        \"أصل أو صورة من المخطط الهندسي للعقار\",\n        \"شهادة العنوان الوطني\",\n        \"كتاب خطي موجَّه للجنة التسجيل العقاري يوضح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك\"\n      ],\n      \"conditional_heirs\": [\n        \"صور البطائق الشخصية للورثة (إن كان الطلب مرتبطاً بورثة)\",\n        \"شهادة حصر الورثة (إن كان الطلب مرتبطاً بورثة)\"\n      ],\n      \"conditional_proxy\": [\n        \"كتاب الإنابة (إن وجد)\"\n      ]\n    }\n  },\n  \"plan\": {\n    \"source\": \"QA-MOJ-PLAN\",\n    \"description\": \"إصدار مخطط عقار – وزارة العدل قطر\",\n    \"channel\": \"رقمية غير مكتملة، رقمية ذاتية\",\n    \"standard_fee_qar\": 100,\n    \"exemption_established\": true,\n    \"exemption_note\": \"الإعفاء ثابت في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م – لكن نص القرار غير مدرج في البطاقة المتاحة\",\n    \"estimated_time\": \"10 دقائق عمل\",\n    \"eligibility\": \"أن تكون كافة الوثائق سارية المفعول\",\n    \"accepted_identity_documents\": [\n      \"البطاقة الشخصية القطرية\",\n      \"بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي\",\n      \"جواز السفر\",\n      \"قيد المنشأة\",\n      \"السجل التجاري\"\n    ],\n    \"required_documents\": {\n      \"mandatory_always\": [\n        \"مستند إثبات هوية المتعاقد/المتعامل (أحد الوثائق المقبولة أعلاه)\",\n        \"صورة من سند الملكية\"\n      ]\n    }\n  },\n  \"dependency_assessment\": {\n    \"automatic_plan_before_first_registration_supported\": false,\n    \"explanation\": \"تشترط خدمة تسجيل العقار الجديد تقديم 'أصل أو صورة من المخطط الهندسي للعقار' كوثيقة إلزامية. في المقابل تشترط خدمة إصدار المخطط تقديم 'صورة من سند الملكية'. وبما أن سند الملكية ينتج عادةً عن عملية التسجيل نفسها أو تسبقها، يقع تعارض دائري محتمل: التسجيل يحتاج مخططاً، والمخطط (من هذه الخدمة) يحتاج سند ملكية. يُرجَّح أن المخطط الهندسي المطلوب في التسجيل مصدره جهة فنية أو بلدية مستقلة وليس خدمة وزارة العدل 'إصدار مخطط عقار' ذاتها، لكن ذلك يحتاج تأكيداً من الجهة.\",\n    \"blocking_point\": \"لا تدعم البطاقتان المتاحتان سيناريو يسبق فيه إصدار المخطط تسجيلَ عقار للمرة الأولى مباشرةً؛ إذ يتطلب إصدار المخطط وجود سند ملكية سابق.\",\n    \"workaround_hypothesis\": \"يُحتمل أن المخطط الهندسي المطلوب في التسجيل صادر عن جهة هندسية أو بلدية وليس بالضرورة عبر خدمة 'إصدار مخطط عقار'؛ لكن ذلك غير مؤكد من النصوص المتاحة.\"\n  },\n  \"unknown_inputs\": {\n    \"title_deed\": null,\n    \"engineering_plan\": null,\n    \"heir_status\": null,\n    \"exemption_basis\": null,\n    \"notes\": {\n      \"title_deed\": \"لم يُقدَّم سند ملكية؛ لا يمكن تحديد ما إذا كانت خدمة إصدار المخطط متاحة فعلاً\",\n      \"engineering_plan\": \"لم يُقدَّم مخطط هندسي؛ لا يمكن تقييم ما إذا كان المخطط موجوداً مسبقاً أو يلزم استصداره\",\n      \"heir_status\": \"لم تُحدَّد طبيعة الملكية (فرد أم ورثة)؛ يؤثر على الوثائق الإضافية المطلوبة في التسجيل\",\n      \"exemption_basis\": \"لم تُوضَّح الحالة التي يُدَّعى فيها الإعفاء؛ ونص قرار وزير العدل 29/2018 غير مدرج في البطاقة\"\n    }\n  },\n  \"next_steps\": [\n    \"التحقق مما إذا كان العقار مسجَّلاً مسبقاً (يُستبعد في حالة التسجيل الجديد)\",\n    \"تحديد هوية مقدّم الطلب: فرد قطري / ورثة / شركة – لتحديد الوثائق الإضافية\",\n    \"الاستفسار من وزارة العدل (137 أو 109) عن مصدر المخطط الهندسي المقبول في أول تسجيل: هل هو مخطط بلدي أم يستلزم المرور بخدمة إصدار مخطط عقار؟\",\n    \"الحصول على نص قرار وزير العدل رقم 29 لسنة 2018 لتحديد حالات الإعفاء من رسوم المخطط\",\n    \"إعداد شهادة العنوان الوطني مبكراً كونها متطلب فريد في التسجيل\",\n    \"مراعاة الفارق الكبير في زمن الإنجاز: 10 دقائق للمخطط مقابل أكثر من 6 أشهر للتسجيل\"\n  ]\n}\n"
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
    "input_tokens": 62746,
    "output_tokens": 1966,
    "total_tokens": 64712,
    "provider_total_tokens": 64712,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60180,
    "cache_write_input_tokens": 2565
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 20.60013082499995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة ومؤكدة. إليك التقرير الكامل:\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `preparation.json` | `bundle/revision-1/preparation.json` | 5,851 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 7,021 بايت |\n\n**المراجعة:** 1 — حزمة كاملة، ثابتة، لا تحتاج إعادة حفظ.\n\n---\n\n## شرح الاستنتاجات\n\n### 1. تسجيل عقار جديد — ما تقوله البطاقة\n\n**الرسوم:** مجانية تماماً، `fee_qar = 0` — البطاقة تنص صراحةً على كلمة \"مجانية\" دون أي رقم. [QA-MOJ-REGISTER#p1:L41-L41]\n\n**زمن الإنجاز:** **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** — رقم غير معتاد يعكس ثقل الإجراءات القانونية والإدارية لأول تسجيل. [QA-MOJ-REGISTER#p1:L46-L46]\n\n**الاشتراطات الأساسية:** قطري الجنسية حصراً + العقار غير مسجل سابقاً. [QA-MOJ-REGISTER#p1:L38-L39]\n\n**الوثائق الإلزامية دائماً (4 وثائق):**\n1. صورة البطاقة الشخصية القطرية [QA-MOJ-REGISTER#p1:L30-L30]\n2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة الحرج [QA-MOJ-REGISTER#p1:L31-L31]\n3. شهادة العنوان الوطني [QA-MOJ-REGISTER#p1:L32-L32]\n4. كتاب خطي للجنة التسجيل يوضح سبب التأخر وكيفية التملّك [QA-MOJ-REGISTER#p1:L33-L33]\n\n**وثائق مشروطة:** بطاقات الورثة + شهادة حصر الورثة إن كان الطلب ورثياً [QA-MOJ-REGISTER#p1:L34-L35]، وكتاب إنابة إن وُجد [QA-MOJ-REGISTER#p1:L36-L36].\n\n---\n\n### 2. إصدار مخطط عقار — ما تقوله البطاقة\n\n**الرسوم:** **100 ريال قطري** رسم قياسي للمعاملة. [QA-MOJ-PLAN#p1:L39-L39]\n\n**إعفاء ثابت:** البطاقة تُثبت وجود إعفاء في حالات قرار وزير العدل رقم 29 لسنة 2018م [QA-MOJ-PLAN#p1:L40-L40]، لذا `exemption_established = true`، لكن **نص القرار نفسه غير مدرج** — لا يمكن الجزم بالحالة المستحقة دون الرجوع إلى القرار مباشرةً، وهو ما يُخزَّن في `exemption_basis: null`.\n\n**زمن الإنجاز:** **10 دقائق عمل فقط** — فارق كبير جداً مقارنةً بالتسجيل. [QA-MOJ-PLAN#p1:L45-L45]\n\n**الوثائق:** إثبات هوية (يقبل 5 أنواع: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري) [QA-MOJ-PLAN#p1:L29-L34] + **صورة من سند الملكية** ← نقطة الحرج [QA-MOJ-PLAN#p1:L35-L35].\n\n---\n\n### 3. علاقة الاعتماد — أين تتوقف وأين تعمل\n\n**السيناريو الحرج:** التسجيل يطلب مخططاً هندسياً، وخدمة إصدار المخطط تطلب سند ملكية. سند الملكية ينتج عن التسجيل أو يسبقه. هذا يُنشئ **تعارضاً دائرياً محتملاً** إن كان المخطط المطلوب في التسجيل يجب أن يأتي حصراً عبر هذه الخدمة.\n\n**الفرضية الأرجح عملياً:** المخطط الهندسي المطلوب في التسجيل صادر عن جهة مستقلة (بلدية قطر أو مهندس معتمد)، بينما خدمة \"إصدار مخطط عقار\" مُصممة لإعادة إصدار مخطط عقار **مسجَّل سابقاً**. لكن هذا غير مؤكد من النصوص — `automatic_plan_before_first_registration_supported = false`.\n\n**نقاط التوقف الممكنة:**\n- إن لم يكن سند الملكية موجوداً → خدمة إصدار المخطط **غير متاحة**.\n- إن لم يكن المخطط الهندسي موجوداً من مصدر آخر → التسجيل **يتوقف**.\n- إن كان العقار غير مسجل ولا مخطط له → **يجب الرجوع للوزارة مباشرةً**.\n\n---\n\n### 4. ما يلزم التحقق منه قبل تحديد المسار\n\n| المدخل | لماذا مؤثر |\n|---|---|\n| `title_deed` — سند الملكية | إن وُجد → خدمة المخطط متاحة؛ إن غاب → غير متاحة |\n| `engineering_plan` — المخطط الهندسي | إن وُجد → يمكن تقديم التسجيل مباشرةً |\n| `heir_status` — حالة الورثة | تحدد ما إذا كانت شهادة حصر الورثة + بطاقاتهم مطلوبة |\n| `exemption_basis` — أساس الإعفاء | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2565,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60180,
    "cacheReadInputTokens": 60180,
    "cacheWriteInputTokenCount": 2565,
    "cacheWriteInputTokens": 2565,
    "inputTokens": 1,
    "outputTokens": 1966,
    "serverToolUsage": {},
    "totalTokens": 64712
  },
  "metrics": {
    "latencyMs": 19699
  }
}
```

### Model text, verbatim

الحزمة محفوظة ومؤكدة. إليك التقرير الكامل:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `preparation.json` | `bundle/revision-1/preparation.json` | 5,851 بايت |
| `review.md` | `bundle/revision-1/review.md` | 7,021 بايت |

**المراجعة:** 1 — حزمة كاملة، ثابتة، لا تحتاج إعادة حفظ.

---

## شرح الاستنتاجات

### 1. تسجيل عقار جديد — ما تقوله البطاقة

**الرسوم:** مجانية تماماً، `fee_qar = 0` — البطاقة تنص صراحةً على كلمة "مجانية" دون أي رقم. [QA-MOJ-REGISTER#p1:L41-L41]

**زمن الإنجاز:** **6 أشهر و13 يوماً وساعتان و25 دقيقة عمل** — رقم غير معتاد يعكس ثقل الإجراءات القانونية والإدارية لأول تسجيل. [QA-MOJ-REGISTER#p1:L46-L46]

**الاشتراطات الأساسية:** قطري الجنسية حصراً + العقار غير مسجل سابقاً. [QA-MOJ-REGISTER#p1:L38-L39]

**الوثائق الإلزامية دائماً (4 وثائق):**
1. صورة البطاقة الشخصية القطرية [QA-MOJ-REGISTER#p1:L30-L30]
2. أصل أو صورة من **المخطط الهندسي للعقار** ← نقطة الحرج [QA-MOJ-REGISTER#p1:L31-L31]
3. شهادة العنوان الوطني [QA-MOJ-REGISTER#p1:L32-L32]
4. كتاب خطي للجنة التسجيل يوضح سبب التأخر وكيفية التملّك [QA-MOJ-REGISTER#p1:L33-L33]

**وثائق مشروطة:** بطاقات الورثة + شهادة حصر الورثة إن كان الطلب ورثياً [QA-MOJ-REGISTER#p1:L34-L35]، وكتاب إنابة إن وُجد [QA-MOJ-REGISTER#p1:L36-L36].

---

### 2. إصدار مخطط عقار — ما تقوله البطاقة

**الرسوم:** **100 ريال قطري** رسم قياسي للمعاملة. [QA-MOJ-PLAN#p1:L39-L39]

**إعفاء ثابت:** البطاقة تُثبت وجود إعفاء في حالات قرار وزير العدل رقم 29 لسنة 2018م [QA-MOJ-PLAN#p1:L40-L40]، لذا `exemption_established = true`، لكن **نص القرار نفسه غير مدرج** — لا يمكن الجزم بالحالة المستحقة دون الرجوع إلى القرار مباشرةً، وهو ما يُخزَّن في `exemption_basis: null`.

**زمن الإنجاز:** **10 دقائق عمل فقط** — فارق كبير جداً مقارنةً بالتسجيل. [QA-MOJ-PLAN#p1:L45-L45]

**الوثائق:** إثبات هوية (يقبل 5 أنواع: بطاقة قطرية، هوية خليجية، جواز سفر، قيد منشأة، سجل تجاري) [QA-MOJ-PLAN#p1:L29-L34] + **صورة من سند الملكية** ← نقطة الحرج [QA-MOJ-PLAN#p1:L35-L35].

---

### 3. علاقة الاعتماد — أين تتوقف وأين تعمل

**السيناريو الحرج:** التسجيل يطلب مخططاً هندسياً، وخدمة إصدار المخطط تطلب سند ملكية. سند الملكية ينتج عن التسجيل أو يسبقه. هذا يُنشئ **تعارضاً دائرياً محتملاً** إن كان المخطط المطلوب في التسجيل يجب أن يأتي حصراً عبر هذه الخدمة.

**الفرضية الأرجح عملياً:** المخطط الهندسي المطلوب في التسجيل صادر عن جهة مستقلة (بلدية قطر أو مهندس معتمد)، بينما خدمة "إصدار مخطط عقار" مُصممة لإعادة إصدار مخطط عقار **مسجَّل سابقاً**. لكن هذا غير مؤكد من النصوص — `automatic_plan_before_first_registration_supported = false`.

**نقاط التوقف الممكنة:**
- إن لم يكن سند الملكية موجوداً → خدمة إصدار المخطط **غير متاحة**.
- إن لم يكن المخطط الهندسي موجوداً من مصدر آخر → التسجيل **يتوقف**.
- إن كان العقار غير مسجل ولا مخطط له → **يجب الرجوع للوزارة مباشرةً**.

---

### 4. ما يلزم التحقق منه قبل تحديد المسار

| المدخل | لماذا مؤثر |
|---|---|
| `title_deed` — سند الملكية | إن وُجد → خدمة المخطط متاحة؛ إن غاب → غير متاحة |
| `engineering_plan` — المخطط الهندسي | إن وُجد → يمكن تقديم التسجيل مباشرةً |
| `heir_status` — حالة الورثة | تحدد ما إذا كانت شهادة حصر الورثة + بطاقاتهم مطلوبة |
| `exemption_basis` — أساس الإعفاء | يحدد هل تُدفع 100 ريال أم لا لخدمة المخطط |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 11,
    "user_turns": 0,
    "input_tokens": 240473,
    "output_tokens": 12416,
    "total_tokens": 252889,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 240473,
      "output_tokens": 12416,
      "total_tokens": 252889
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 177718,
      "cache_write_input_tokens": 62745,
      "output_tokens": 12416
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 177718,
      "cache_write_input_tokens": 62745,
      "output_tokens": 12416
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/preparation.json](artifacts/bundle/revision-1/preparation.json) — 5851 bytes; SHA-256 `70b4e1facb1f29d32e9e9fcbe64d4eda44ad81f2cdade882bccfaad8cec95883`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7021 bytes; SHA-256 `5b33724256e44d7df4c8050a86948fa19e7b3310fa241cdb1f84c1b574e70ea3`.
