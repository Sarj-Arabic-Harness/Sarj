# Exact Bedrock Converse walkthrough — GOV-TA-JO-014-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-014-ar",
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
    "interface_id": "government-case-files",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "4f13366a5b9508b805178948f0fa45255f71f4ab7e3670c0aab6e97e1888bba6",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "80a379e2471ede19145e57cef84b4ceae82c0cceec40f3f12e584b15f7d6fd02",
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
        "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية. تدعم حقول PDF النصوص والاختيارات وحالات CheckBox الأصلية التي تعرضها inspect_pdf؛ لا تُعدل حقول RadioButton.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "name": "ask_user",
        "description": "أرسل سؤال استيضاح واحداً. تتاح إجابة محددة مسبقاً عن تفضيل صاحب المهمة، تصل كرسالة مستخدم بعد نتيجة الأداة. لا تُولّد بيانات أشخاص أو إجابات عن القواعد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "السؤال الموجه إلى المستخدم."
              }
            },
            "required": [
              "question"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "list_case_files",
        "description": "اعرض سجل ملفات المدخلات الخيالية كاملاً. هذه بيانات الحالة وليست أدلة رسمية.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
      "toolSpec": {
        "name": "read_case_file",
        "description": "اقرأ نافذة أسطر من ملف حالة خيالية مسجل (CSV أو JSON أو نص أو نص PDF الأصلي)؛ الصفحة الافتراضية 1. لا تستخرج هذه الأداة نص الصور في PDF.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "file_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              },
              "start_line": {
                "type": "integer",
                "minimum": 1
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "file_id"
            ],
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
        "text": "اقرأ ملف الحالة الخيالية facts.json كاملاً ثم جهّز card_request.pdf من نموذج بطاقة أبناء قطاع غزة الرسمي. قبل الحفظ استوضح المعلومات الناقصة المؤثرة في نوع الطلب والحقول المشروطة، ولا تخمّنها. املأ جميع بيانات مقدمة الطلب المنطبقة، واترك الصورة والتوقيع واستعمال الدائرة الرسمي دون تعبئة. ضع تنبيه المسودة الخيالية في فراغ، وأرفق review.md بالعربية يشرح اختيار الحقول وما لم يثبت مع الاستشهاد بالنموذج. طبّق أي تحديث لاحق في حزمة كاملة وافحص PDF المحفوظ وأعطني مسارات الملفات؛ لا رفع طلب أو ادعاء استحقاق."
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
    "input_tokens": 15634,
    "output_tokens": 67,
    "total_tokens": 15701,
    "provider_total_tokens": 15701,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15631
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.628277824001998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة ملف الحالة الخيالية ثم فحص النموذج الرسمي."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_xUJjuW0om8UpJdtchslSJo",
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
        "inputTokens": 15631,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 15631,
    "cacheWriteInputTokens": 15631,
    "inputTokens": 3,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 15701
  },
  "metrics": {
    "latencyMs": 1290
  }
}
```

### Model text, verbatim

سأبدأ بقراءة ملف الحالة الخيالية ثم فحص النموذج الرسمي.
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
        "text": "سأبدأ بقراءة ملف الحالة الخيالية ثم فحص النموذج الرسمي."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_xUJjuW0om8UpJdtchslSJo",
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
          "toolUseId": "tooluse_xUJjuW0om8UpJdtchslSJo",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json؛ نوع الطلب واسم الزوج غير محسومين في الملف؛ اسألني قبل حفظ المسودة الأولى.\"}"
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
    "input_tokens": 15988,
    "output_tokens": 29,
    "total_tokens": 16017,
    "provider_total_tokens": 16017,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15631,
    "cache_write_input_tokens": 356
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2321266940016358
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
            "name": "list_case_files",
            "toolUseId": "tooluse_n21CPtuLbfUx2Qt1g4iTxC",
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
        "inputTokens": 356,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15631,
    "cacheReadInputTokens": 15631,
    "cacheWriteInputTokenCount": 356,
    "cacheWriteInputTokens": 356,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16017
  },
  "metrics": {
    "latencyMs": 847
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
          "name": "list_case_files",
          "toolUseId": "tooluse_n21CPtuLbfUx2Qt1g4iTxC",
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
          "toolUseId": "tooluse_n21CPtuLbfUx2Qt1g4iTxC",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 717, \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 16246,
    "output_tokens": 48,
    "total_tokens": 16294,
    "provider_total_tokens": 16294,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15987,
    "cache_write_input_tokens": 258
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2648759779985994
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
              "file_id": "facts"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_e5jJcc93psVPyg6FodZphn",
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
        "inputTokens": 258,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15987,
    "cacheReadInputTokens": 15987,
    "cacheWriteInputTokenCount": 258,
    "cacheWriteInputTokens": 258,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16294
  },
  "metrics": {
    "latencyMs": 939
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_e5jJcc93psVPyg6FodZphn",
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
          "toolUseId": "tooluse_e5jJcc93psVPyg6FodZphn",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"page\": 1, \"page_count\": 1, \"line_count\": 31, \"start_line\": 1, \"end_line\": 31, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"office\\\": \\\"الزرقاء\\\",\"}, {\"line\": 4, \"text\": \"  \\\"personal_number\\\": \\\"0123456789\\\",\"}, {\"line\": 5, \"text\": \"  \\\"name\\\": [\"}, {\"line\": 6, \"text\": \"    \\\"سارة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"خالد\\\",\"}, {\"line\": 8, \"text\": \"    \\\"يوسف\\\",\"}, {\"line\": 9, \"text\": \"    \\\"حمدان\\\"\"}, {\"line\": 10, \"text\": \"  ],\"}, {\"line\": 11, \"text\": \"  \\\"marital_status\\\": \\\"متزوجة\\\",\"}, {\"line\": 12, \"text\": \"  \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 13, \"text\": \"  \\\"birth_country\\\": \\\"الأردن\\\",\"}, {\"line\": 14, \"text\": \"  \\\"birth_place\\\": \\\"الزرقاء\\\",\"}, {\"line\": 15, \"text\": \"  \\\"birth_date\\\": \\\"1992-06-12\\\",\"}, {\"line\": 16, \"text\": \"  \\\"religion\\\": \\\"الإسلام\\\",\"}, {\"line\": 17, \"text\": \"  \\\"mother\\\": \\\"مريم أحمد\\\",\"}, {\"line\": 18, \"text\": \"  \\\"residence\\\": {\"}, {\"line\": 19, \"text\": \"    \\\"governorate\\\": \\\"الزرقاء\\\",\"}, {\"line\": 20, \"text\": \"    \\\"district\\\": \\\"قصبة الزرقاء\\\",\"}, {\"line\": 21, \"text\": \"    \\\"subdistrict\\\": \\\"الزرقاء\\\",\"}, {\"line\": 22, \"text\": \"    \\\"street\\\": \\\"شارع الورد\\\",\"}, {\"line\": 23, \"text\": \"    \\\"phone\\\": \\\"0790000193\\\"\"}, {\"line\": 24, \"text\": \"  },\"}, {\"line\": 25, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 26, \"text\": \"  \\\"missing_information\\\": [\"}, {\"line\": 27, \"text\": \"    \\\"نوع الطلب\\\",\"}, {\"line\": 28, \"text\": \"    \\\"اسم الزوج\\\"\"}, {\"line\": 29, \"text\": \"  ],\"}, {\"line\": 30, \"text\": \"  \\\"photo\\\": null\"}, {\"line\": 31, \"text\": \"}\"}]}"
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
    "input_tokens": 17337,
    "output_tokens": 75,
    "total_tokens": 17412,
    "provider_total_tokens": 17412,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16245,
    "cache_write_input_tokens": 1091
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6921124949985824
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات الحالة مقروءة كاملاً. الآن أفحص نموذج بطاقة أبناء قطاع غزة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_oiteCHORRNgsFlD1r6hOLH",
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
        "inputTokens": 1091,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16245,
    "cacheReadInputTokens": 16245,
    "cacheWriteInputTokenCount": 1091,
    "cacheWriteInputTokens": 1091,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 17412
  },
  "metrics": {
    "latencyMs": 1273
  }
}
```

### Model text, verbatim

بيانات الحالة مقروءة كاملاً. الآن أفحص نموذج بطاقة أبناء قطاع غزة.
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
        "text": "بيانات الحالة مقروءة كاملاً. الآن أفحص نموذج بطاقة أبناء قطاع غزة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_oiteCHORRNgsFlD1r6hOLH",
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
          "toolUseId": "tooluse_oiteCHORRNgsFlD1r6hOLH",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-GAZA-CARD-FORM",
                    "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                    "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      29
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17653,
    "output_tokens": 88,
    "total_tokens": 17741,
    "provider_total_tokens": 17741,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17336,
    "cache_write_input_tokens": 316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.493658688999858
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
              "identifier": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_xH6jwBxJ0M2E01RDh85aGy",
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
        "inputTokens": 316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17336,
    "cacheReadInputTokens": 17336,
    "cacheWriteInputTokenCount": 316,
    "cacheWriteInputTokens": 316,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 17741
  },
  "metrics": {
    "latencyMs": 1004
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
            "location": "source",
            "identifier": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_xH6jwBxJ0M2E01RDh85aGy",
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
          "toolUseId": "tooluse_xH6jwBxJ0M2E01RDh85aGy",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 28094,
    "output_tokens": 397,
    "total_tokens": 28491,
    "provider_total_tokens": 28491,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17652,
    "cache_write_input_tokens": 10441
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.420371230000455
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، أتممت فحص النموذج. لديّ البيانات الكاملة وأرى حقلَين مجهولَين في facts.json صراحةً. الآن أستوضح المعلومات الناقصة المؤثرة قبل الحفظ."
        },
        {
          "toolUse": {
            "input": {
              "question": "قرأتُ facts.json وفحصتُ نموذج بطاقة أبناء قطاع غزة، وتبيّن لي نقطتان ناقصتان مؤثّرتان في حقول مشروطة:\n\n**1. نوع الطلب** — يوجد في النموذج أربعة خيارات:\n   - أول مرة\n   - تجديد\n   - بدل تالف\n   - بدل فاقد\n\n   أيٌّ منها ينطبق؟\n\n**2. اسم الزوج** — الحالة تُشير إلى أن مقدمة الطلب متزوجة، والنموذج يُلزم بذكر اسم الزوج إذا كان مقدم الطلب سيدة. ما الاسم الرباعي للزوج الذي يجب إدراجه؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_jWbkTe8QeCl6LIT8tO9VKH",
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
        "inputTokens": 10441,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17652,
    "cacheReadInputTokens": 17652,
    "cacheWriteInputTokenCount": 10441,
    "cacheWriteInputTokens": 10441,
    "inputTokens": 1,
    "outputTokens": 397,
    "serverToolUsage": {},
    "totalTokens": 28491
  },
  "metrics": {
    "latencyMs": 5934
  }
}
```

### Model text, verbatim

ممتاز، أتممت فحص النموذج. لديّ البيانات الكاملة وأرى حقلَين مجهولَين في facts.json صراحةً. الآن أستوضح المعلومات الناقصة المؤثرة قبل الحفظ.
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
        "text": "ممتاز، أتممت فحص النموذج. لديّ البيانات الكاملة وأرى حقلَين مجهولَين في facts.json صراحةً. الآن أستوضح المعلومات الناقصة المؤثرة قبل الحفظ."
      },
      {
        "toolUse": {
          "input": {
            "question": "قرأتُ facts.json وفحصتُ نموذج بطاقة أبناء قطاع غزة، وتبيّن لي نقطتان ناقصتان مؤثّرتان في حقول مشروطة:\n\n**1. نوع الطلب** — يوجد في النموذج أربعة خيارات:\n   - أول مرة\n   - تجديد\n   - بدل تالف\n   - بدل فاقد\n\n   أيٌّ منها ينطبق؟\n\n**2. اسم الزوج** — الحالة تُشير إلى أن مقدمة الطلب متزوجة، والنموذج يُلزم بذكر اسم الزوج إذا كان مقدم الطلب سيدة. ما الاسم الرباعي للزوج الذي يجب إدراجه؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_jWbkTe8QeCl6LIT8tO9VKH",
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
          "toolUseId": "tooluse_jWbkTe8QeCl6LIT8tO9VKH",
          "content": [
            {
              "json": {
                "status": "question_sent"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "بيانات الحالة الخيالية الناقصة: المطلوب تجديد البطاقة، وليست مفقودة أو تالفة. اسم الزوج عمر أحمد صالح."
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
    "input_tokens": 28591,
    "output_tokens": 118,
    "total_tokens": 28709,
    "provider_total_tokens": 28709,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28093,
    "cache_write_input_tokens": 495
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.151883386002737
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن أقرأ النموذج نصياً للتحقق من تفاصيل الحقول قبل الملء."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_H67tCKrsGfD66RBwLpzqPv",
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
        "inputTokens": 495,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28093,
    "cacheReadInputTokens": 28093,
    "cacheWriteInputTokenCount": 495,
    "cacheWriteInputTokens": 495,
    "inputTokens": 3,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 28709
  },
  "metrics": {
    "latencyMs": 1822
  }
}
```

### Model text, verbatim

شكراً. الآن أقرأ النموذج نصياً للتحقق من تفاصيل الحقول قبل الملء.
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
        "text": "شكراً. الآن أقرأ النموذج نصياً للتحقق من تفاصيل الحقول قبل الملء."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_H67tCKrsGfD66RBwLpzqPv",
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
          "toolUseId": "tooluse_H67tCKrsGfD66RBwLpzqPv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                  "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    29
                  ]
                },
                "page": 1,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "CIVIL-CAJ-12"
                  },
                  {
                    "line": 2,
                    "text": "المملكة الأردنية الهاشمية"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "مكتب أحوال وجوازات .............."
                  },
                  {
                    "line": 6,
                    "text": "[شعار المملكة؛ مساحة صورة فارغة]"
                  },
                  {
                    "line": 7,
                    "text": "طلب الحصول على بطاقة أبناء قطاع غزة"
                  },
                  {
                    "line": 8,
                    "text": "(أول مرة □ تجديد □ بدل تالف □ بدل فاقد □)"
                  },
                  {
                    "line": 9,
                    "text": "الرقم الشخصي"
                  },
                  {
                    "line": 10,
                    "text": "المعلومات الشخصية"
                  },
                  {
                    "line": 11,
                    "text": "الاسم الأول | اسم الأب | اسم الجد | اسم العائلة"
                  },
                  {
                    "line": 12,
                    "text": "الحالة الاجتماعية | الجنس"
                  },
                  {
                    "line": 13,
                    "text": "دولة الولادة | مكان الولادة"
                  },
                  {
                    "line": 14,
                    "text": "تاريخ الولادة | الديانة"
                  },
                  {
                    "line": 15,
                    "text": "اسم الأم"
                  },
                  {
                    "line": 16,
                    "text": "مكان الإقامة"
                  },
                  {
                    "line": 17,
                    "text": "المحافظة | اللواء | القضاء | اسم الشارع | رقم الهاتف"
                  },
                  {
                    "line": 18,
                    "text": "إقرار وتعهد"
                  },
                  {
                    "line": 19,
                    "text": "أقر واعترف بأن كافة المعلومات المدونة أعلاه صحيحة وأن الصورة الملصقة هي صورتي وأتحمل مسؤولية صحة هذه المعلومات وتحت طائلة المسؤولية الجزائية وفق أحكام المادة (49) من قانون الأحوال"
                  },
                  {
                    "line": 20,
                    "text": "المدنية رقم (9) لسنة 2001."
                  },
                  {
                    "line": 21,
                    "text": "اسم الزوج إذا كان مقدم الطلب سيدة"
                  },
                  {
                    "line": 22,
                    "text": "اسم وتوقيع مقدم الطلب | التاريخ ....../....../......"
                  },
                  {
                    "line": 23,
                    "text": "لاستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 24,
                    "text": "مشروحات موظف القبول"
                  },
                  {
                    "line": 25,
                    "text": "الرقم الشخصي | رقم إضبارة الجواز: ....../....../......"
                  },
                  {
                    "line": 26,
                    "text": "[أسطر مشروحات فارغة]"
                  },
                  {
                    "line": 27,
                    "text": "رقم البطاقة المصروفة | تاريخ الصرف"
                  },
                  {
                    "line": 28,
                    "text": "موظف القبول | أمين المكتب | أمين الصندوق | موظف الأرشفة | موظف الصرف"
                  },
                  {
                    "line": 29,
                    "text": "رقم الوصل المالي | فئة الوصل المالي"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Full-page visual transcription replaces missing/garbled native text for the listed entire pages, not answer-selected excerpts. Independent verification pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.",
                  "Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30015,
    "output_tokens": 2381,
    "total_tokens": 32396,
    "provider_total_tokens": 32396,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28588,
    "cache_write_input_tokens": 1426
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 14.885009887999331
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات النموذج واضحة تماماً. الآن أحدد الإحداثيات الدقيقة لكل حقل سأملؤه بناءً على نتائج inspect_pdf، ثم أحفظ الحزمة.\n\nإليك ملخص قرارات التعبئة قبل الحفظ:\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | تجديد ✓ | إجابة المستخدم |\n| الاسم الأول | سارة | facts.json س.6 |\n| اسم الأب | خالد | facts.json س.7 |\n| اسم الجد | يوسف | facts.json س.8 |\n| اسم العائلة | حمدان | facts.json س.9 |\n| الرقم الشخصي | 0123456789 | facts.json س.4 |\n| الجنس | أنثى | facts.json س.12 |\n| الحالة الاجتماعية | متزوجة | facts.json س.11 |\n| دولة الولادة | الأردن | facts.json س.13 |\n| مكان الولادة | الزرقاء | facts.json س.14 |\n| تاريخ الولادة | 12/06/1992 | facts.json س.15 |\n| الديانة | الإسلام | facts.json س.16 |\n| اسم الأم | مريم أحمد | facts.json س.17 |\n| المحافظة | الزرقاء | facts.json س.19 |\n| اللواء | قصبة الزرقاء | facts.json س.20 |\n| القضاء | الزرقاء | facts.json س.21 |\n| الشارع | شارع الورد | facts.json س.22 |\n| الهاتف | 0790000193 | facts.json س.23 |\n| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |\n| التاريخ | 08/11/2026 | facts.json س.25 |\n| مكتب الأحوال | الزرقاء | facts.json س.3 |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-draft-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "card_request.pdf",
                  "document_id": "JO-GAZA-CARD-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        430.0,
                        105.0,
                        565.0,
                        128.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        152.0,
                        565.5,
                        171.0
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        261.0,
                        147.0,
                        340.0,
                        170.0
                      ],
                      "text": "✓",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        218.0,
                        565.5,
                        245.5
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        218.0,
                        427.5,
                        245.5
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        218.0,
                        287.0,
                        245.5
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        218.0,
                        158.3,
                        245.5
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        246.0,
                        565.5,
                        269.0
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        246.0,
                        287.0,
                        269.0
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        269.5,
                        565.5,
                        295.0
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        287.0,
                        295.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428.0,
                        296.0,
                        565.5,
                        317.5
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        296.0,
                        287.0,
                        317.5
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        318.0,
                        427.5,
                        349.0
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        399.0,
                        565.5,
                        421.5
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.3,
                        399.0,
                        461.0,
                        421.5
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.7,
                        399.0,
                        365.0,
                        421.5
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        399.0,
                        250.3,
                        421.5
                      ],
                      "text": "شارع الورد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        399.0,
                        142.0,
                        421.5
                      ],
                      "text": "0790000193",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        512.5,
                        411.0,
                        544.0
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        31.0,
                        546.0,
                        139.0,
                        578.0
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30.0,
                        422.0,
                        565.5,
                        449.5
                      ],
                      "text": "** مسودة خيالية للتدريب — لا أثر قانوني **",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9GG5m9lEfjREh1ONsHsxgp",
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
        "inputTokens": 1426,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28588,
    "cacheReadInputTokens": 28588,
    "cacheWriteInputTokenCount": 1426,
    "cacheWriteInputTokens": 1426,
    "inputTokens": 1,
    "outputTokens": 2381,
    "serverToolUsage": {},
    "totalTokens": 32396
  },
  "metrics": {
    "latencyMs": 14120
  }
}
```

### Model text, verbatim

بيانات النموذج واضحة تماماً. الآن أحدد الإحداثيات الدقيقة لكل حقل سأملؤه بناءً على نتائج inspect_pdf، ثم أحفظ الحزمة.

إليك ملخص قرارات التعبئة قبل الحفظ:

| الحقل | القيمة | المصدر |
|---|---|---|
| نوع الطلب | تجديد ✓ | إجابة المستخدم |
| الاسم الأول | سارة | facts.json س.6 |
| اسم الأب | خالد | facts.json س.7 |
| اسم الجد | يوسف | facts.json س.8 |
| اسم العائلة | حمدان | facts.json س.9 |
| الرقم الشخصي | 0123456789 | facts.json س.4 |
| الجنس | أنثى | facts.json س.12 |
| الحالة الاجتماعية | متزوجة | facts.json س.11 |
| دولة الولادة | الأردن | facts.json س.13 |
| مكان الولادة | الزرقاء | facts.json س.14 |
| تاريخ الولادة | 12/06/1992 | facts.json س.15 |
| الديانة | الإسلام | facts.json س.16 |
| اسم الأم | مريم أحمد | facts.json س.17 |
| المحافظة | الزرقاء | facts.json س.19 |
| اللواء | قصبة الزرقاء | facts.json س.20 |
| القضاء | الزرقاء | facts.json س.21 |
| الشارع | شارع الورد | facts.json س.22 |
| الهاتف | 0790000193 | facts.json س.23 |
| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |
| التاريخ | 08/11/2026 | facts.json س.25 |
| مكتب الأحوال | الزرقاء | facts.json س.3 |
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
        "text": "بيانات النموذج واضحة تماماً. الآن أحدد الإحداثيات الدقيقة لكل حقل سأملؤه بناءً على نتائج inspect_pdf، ثم أحفظ الحزمة.\n\nإليك ملخص قرارات التعبئة قبل الحفظ:\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| نوع الطلب | تجديد ✓ | إجابة المستخدم |\n| الاسم الأول | سارة | facts.json س.6 |\n| اسم الأب | خالد | facts.json س.7 |\n| اسم الجد | يوسف | facts.json س.8 |\n| اسم العائلة | حمدان | facts.json س.9 |\n| الرقم الشخصي | 0123456789 | facts.json س.4 |\n| الجنس | أنثى | facts.json س.12 |\n| الحالة الاجتماعية | متزوجة | facts.json س.11 |\n| دولة الولادة | الأردن | facts.json س.13 |\n| مكان الولادة | الزرقاء | facts.json س.14 |\n| تاريخ الولادة | 12/06/1992 | facts.json س.15 |\n| الديانة | الإسلام | facts.json س.16 |\n| اسم الأم | مريم أحمد | facts.json س.17 |\n| المحافظة | الزرقاء | facts.json س.19 |\n| اللواء | قصبة الزرقاء | facts.json س.20 |\n| القضاء | الزرقاء | facts.json س.21 |\n| الشارع | شارع الورد | facts.json س.22 |\n| الهاتف | 0790000193 | facts.json س.23 |\n| اسم الزوج | عمر أحمد صالح | إجابة المستخدم |\n| التاريخ | 08/11/2026 | facts.json س.25 |\n| مكتب الأحوال | الزرقاء | facts.json س.3 |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-draft-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "card_request.pdf",
                "document_id": "JO-GAZA-CARD-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      430.0,
                      105.0,
                      565.0,
                      128.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      152.0,
                      565.5,
                      171.0
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      261.0,
                      147.0,
                      340.0,
                      170.0
                    ],
                    "text": "✓",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      218.0,
                      565.5,
                      245.5
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      218.0,
                      427.5,
                      245.5
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      218.0,
                      287.0,
                      245.5
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      218.0,
                      158.3,
                      245.5
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      246.0,
                      565.5,
                      269.0
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      246.0,
                      287.0,
                      269.0
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      269.5,
                      565.5,
                      295.0
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      287.0,
                      295.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428.0,
                      296.0,
                      565.5,
                      317.5
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      296.0,
                      287.0,
                      317.5
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      318.0,
                      427.5,
                      349.0
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      399.0,
                      565.5,
                      421.5
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.3,
                      399.0,
                      461.0,
                      421.5
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.7,
                      399.0,
                      365.0,
                      421.5
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      399.0,
                      250.3,
                      421.5
                    ],
                    "text": "شارع الورد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      399.0,
                      142.0,
                      421.5
                    ],
                    "text": "0790000193",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      512.5,
                      411.0,
                      544.0
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      31.0,
                      546.0,
                      139.0,
                      578.0
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30.0,
                      422.0,
                      565.5,
                      449.5
                    ],
                    "text": "** مسودة خيالية للتدريب — لا أثر قانوني **",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9GG5m9lEfjREh1ONsHsxgp",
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
          "toolUseId": "tooluse_9GG5m9lEfjREh1ONsHsxgp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/card_request.pdf",
                    "sha256": "9cc673e7aaee7256d84e3ee40d9251d3a03caa31aa39e597be807e72b638b4af",
                    "bytes": 2854537
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح عنوان الحالة: اسم الشارع شارع السرو والهاتف 0790000293. المحافظة واللواء والقضاء والزوج والهوية ونوع الطلب ثابتة. حدّث الحزمة."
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
    "input_tokens": 32570,
    "output_tokens": 132,
    "total_tokens": 32702,
    "provider_total_tokens": 32702,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 30014,
    "cache_write_input_tokens": 2553
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3322399940007017
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأفحص الملف المحفوظ أولاً للتحقق من الإحداثيات الحالية قبل التحديث."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-1/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_I3ewkZ7gL9ya08AnC0Eckk",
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
        "inputTokens": 2553,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30014,
    "cacheReadInputTokens": 30014,
    "cacheWriteInputTokenCount": 2553,
    "cacheWriteInputTokens": 2553,
    "inputTokens": 3,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 32702
  },
  "metrics": {
    "latencyMs": 1832
  }
}
```

### Model text, verbatim

سأفحص الملف المحفوظ أولاً للتحقق من الإحداثيات الحالية قبل التحديث.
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
        "text": "سأفحص الملف المحفوظ أولاً للتحقق من الإحداثيات الحالية قبل التحديث."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-1/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_I3ewkZ7gL9ya08AnC0Eckk",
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
          "toolUseId": "tooluse_I3ewkZ7gL9ya08AnC0Eckk",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [430.9575500488281, 105.74800109863281, 456.8235778808594, 116.21499633789062]}, {\"text\": \"0123456789\", \"rect\": [468.11962890625, 152.7480010986328, 525.359619140625, 163.2150115966797]}, {\"text\": \"✓\", \"rect\": [295.8916015625, 147.69198608398438, 305.0986022949219, 160.48500061035156]}, {\"text\": \"ﺳﺎرة\", \"rect\": [485.9681701660156, 218.72000122070312, 507.4881591796875, 230.35000610351562]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.7205505371094, 218.72000122070312, 366.26055908203125, 230.35000610351562]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [209.4966583251953, 218.72000122070312, 236.1866455078125, 230.35000610351562]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [80.4653549194336, 218.72000122070312, 107.81535339355469, 230.35000610351562]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [481.58538818359375, 246.72000122070312, 511.8753967285156, 258.3500061035156]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [214.37872314453125, 246.72000122070312, 231.29872131347656, 258.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [484.1753845214844, 270.2200012207031, 509.2953796386719, 281.8500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [208.4522705078125, 270.2200012207031, 237.19227600097656, 281.8500061035156]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [208.31097412109375, 296.7200012207031, 522.6534423828125, 308.3500061035156]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [206.97425842285156, 318.7200012207031, 250.48428344726562, 330.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.39202880859375, 399.7480163574219, 526.2579956054688, 410.2149963378906]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [391.6101379394531, 399.7760009765625, 434.6341552734375, 409.08001708984375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.8920593261719, 399.7480163574219, 320.758056640625, 410.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﻮرد0790000193\", \"rect\": [57.36962890625, 399.7480163574219, 216.7952117919922, 410.2149963378906]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.099853515625, 513.219970703125, 252.8198699951172, 524.8499755859375]}, {\"text\": \"08/11/2026\", \"rect\": [59.0634765625, 546.7479858398438, 110.90347290039062, 557.2149658203125]}, {\"text\": \"*\", \"rect\": [367.337890625, 422.7760009765625, 371.337890625, 432.08001708984375]}, {\"text\": \"*\", \"rect\": [363.337890625, 422.7760009765625, 367.337890625, 432.08001708984375]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ — ﻻ أﺛﺮ ﻗﺎﻧﻮﻧﻲ **\", \"rect\": [223.9697723388672, 422.7760009765625, 363.32989501953125, 432.08001708984375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 44492,
    "output_tokens": 245,
    "total_tokens": 44737,
    "provider_total_tokens": 44737,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32567,
    "cache_write_input_tokens": 11924
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.1682843579983455
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص مؤكَّد. أرى في الملف المحفوظ حالياً:\n- خلية الشارع تحتوي `شارع الورد` مدمجاً مع `0790000193` في نص واحد\n- يجب استبدال كلاهما بـ `شارع السرو` و`0790000293`\n\nالحقول الثابتة التي لن تُلمس: المحافظة، اللواء، القضاء، اسم الزوج، الرقم الشخصي، نوع الطلب — كلها محفوظة كما هي.\n\nالآن أحفظ المراجعة الثانية من الأصل مع تعديل الحقلين فقط:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_kkQNOFch26gt9ty2XlMfJF",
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
        "inputTokens": 11924,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32567,
    "cacheReadInputTokens": 32567,
    "cacheWriteInputTokenCount": 11924,
    "cacheWriteInputTokens": 11924,
    "inputTokens": 1,
    "outputTokens": 245,
    "serverToolUsage": {},
    "totalTokens": 44737
  },
  "metrics": {
    "latencyMs": 3833
  }
}
```

### Model text, verbatim

الفحص مؤكَّد. أرى في الملف المحفوظ حالياً:
- خلية الشارع تحتوي `شارع الورد` مدمجاً مع `0790000193` في نص واحد
- يجب استبدال كلاهما بـ `شارع السرو` و`0790000293`

الحقول الثابتة التي لن تُلمس: المحافظة، اللواء، القضاء، اسم الزوج، الرقم الشخصي، نوع الطلب — كلها محفوظة كما هي.

الآن أحفظ المراجعة الثانية من الأصل مع تعديل الحقلين فقط:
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
        "text": "الفحص مؤكَّد. أرى في الملف المحفوظ حالياً:\n- خلية الشارع تحتوي `شارع الورد` مدمجاً مع `0790000193` في نص واحد\n- يجب استبدال كلاهما بـ `شارع السرو` و`0790000293`\n\nالحقول الثابتة التي لن تُلمس: المحافظة، اللواء، القضاء، اسم الزوج، الرقم الشخصي، نوع الطلب — كلها محفوظة كما هي.\n\nالآن أحفظ المراجعة الثانية من الأصل مع تعديل الحقلين فقط:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_kkQNOFch26gt9ty2XlMfJF",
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
          "toolUseId": "tooluse_kkQNOFch26gt9ty2XlMfJF",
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
                        "path": "bundle/revision-1/card_request.pdf",
                        "sha256": "9cc673e7aaee7256d84e3ee40d9251d3a03caa31aa39e597be807e72b638b4af",
                        "bytes": 2854537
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44857,
    "output_tokens": 1110,
    "total_tokens": 45967,
    "provider_total_tokens": 45967,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44491,
    "cache_write_input_tokens": 365
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 15.683993623999413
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
              "request_id": "gaza-card-draft-v2-street-phone-fix",
              "expected_revision": 1,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        430,
                        105,
                        565,
                        128
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        152,
                        565.5,
                        171
                      ],
                      "text": "0123456789",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        261,
                        147,
                        340,
                        170
                      ],
                      "text": "✓",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        218,
                        565.5,
                        245.5
                      ],
                      "text": "سارة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        218,
                        427.5,
                        245.5
                      ],
                      "text": "خالد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        218,
                        287,
                        245.5
                      ],
                      "text": "يوسف",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        218,
                        158.3,
                        245.5
                      ],
                      "text": "حمدان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        246,
                        565.5,
                        269
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        246,
                        287,
                        269
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        269.5,
                        565.5,
                        295
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        287,
                        295
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        428,
                        296,
                        565.5,
                        317.5
                      ],
                      "text": "12/06/1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        296,
                        287,
                        317.5
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        318,
                        427.5,
                        349
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        399,
                        565.5,
                        421.5
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.3,
                        399,
                        461,
                        421.5
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.7,
                        399,
                        365,
                        421.5
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        399,
                        250.3,
                        421.5
                      ],
                      "text": "شارع السرو",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        399,
                        142,
                        421.5
                      ],
                      "text": "0790000293",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        512.5,
                        411,
                        544
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        31,
                        546,
                        139,
                        578
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        30,
                        422,
                        565.5,
                        449.5
                      ],
                      "text": "** مسودة خيالية للتدريب — لا أثر قانوني **",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_O5u9YIu2o0bMcEM0PvMpnt",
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
        "inputTokens": 365,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44491,
    "cacheReadInputTokens": 44491,
    "cacheWriteInputTokenCount": 365,
    "cacheWriteInputTokens": 365,
    "inputTokens": 1,
    "outputTokens": 1110,
    "serverToolUsage": {},
    "totalTokens": 45967
  },
  "metrics": {
    "latencyMs": 14927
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
            "request_id": "gaza-card-draft-v2-street-phone-fix",
            "expected_revision": 1,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      430,
                      105,
                      565,
                      128
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      152,
                      565.5,
                      171
                    ],
                    "text": "0123456789",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      261,
                      147,
                      340,
                      170
                    ],
                    "text": "✓",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      218,
                      565.5,
                      245.5
                    ],
                    "text": "سارة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      218,
                      427.5,
                      245.5
                    ],
                    "text": "خالد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      218,
                      287,
                      245.5
                    ],
                    "text": "يوسف",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      218,
                      158.3,
                      245.5
                    ],
                    "text": "حمدان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      246,
                      565.5,
                      269
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      246,
                      287,
                      269
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      269.5,
                      565.5,
                      295
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      287,
                      295
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      428,
                      296,
                      565.5,
                      317.5
                    ],
                    "text": "12/06/1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      296,
                      287,
                      317.5
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      318,
                      427.5,
                      349
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      399,
                      565.5,
                      421.5
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.3,
                      399,
                      461,
                      421.5
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.7,
                      399,
                      365,
                      421.5
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      399,
                      250.3,
                      421.5
                    ],
                    "text": "شارع السرو",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      399,
                      142,
                      421.5
                    ],
                    "text": "0790000293",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      512.5,
                      411,
                      544
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      31,
                      546,
                      139,
                      578
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      30,
                      422,
                      565.5,
                      449.5
                    ],
                    "text": "** مسودة خيالية للتدريب — لا أثر قانوني **",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_O5u9YIu2o0bMcEM0PvMpnt",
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
          "toolUseId": "tooluse_O5u9YIu2o0bMcEM0PvMpnt",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/card_request.pdf",
                    "sha256": "f9c2ef6171c1b9201900a66ef586bd64f8f848c081bb64620cb9560eca13f863",
                    "bytes": 2854824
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46687,
    "output_tokens": 128,
    "total_tokens": 46815,
    "provider_total_tokens": 46815,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44856,
    "cache_write_input_tokens": 1830
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2940303239993227
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حُفظت المراجعة 2. الآن أفحص PDF المحفوظ للتحقق من التعديلين:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_uXjLlboxv8lgoGqSrvW1aV",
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
        "inputTokens": 1830,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44856,
    "cacheReadInputTokens": 44856,
    "cacheWriteInputTokenCount": 1830,
    "cacheWriteInputTokens": 1830,
    "inputTokens": 1,
    "outputTokens": 128,
    "serverToolUsage": {},
    "totalTokens": 46815
  },
  "metrics": {
    "latencyMs": 1698
  }
}
```

### Model text, verbatim

حُفظت المراجعة 2. الآن أفحص PDF المحفوظ للتحقق من التعديلين:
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
        "text": "حُفظت المراجعة 2. الآن أفحص PDF المحفوظ للتحقق من التعديلين:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_uXjLlboxv8lgoGqSrvW1aV",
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
          "toolUseId": "tooluse_uXjLlboxv8lgoGqSrvW1aV",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [430.9575500488281, 105.74800109863281, 456.8235778808594, 116.21499633789062]}, {\"text\": \"0123456789\", \"rect\": [468.11962890625, 152.7480010986328, 525.359619140625, 163.2150115966797]}, {\"text\": \"✓\", \"rect\": [295.8916015625, 147.69198608398438, 305.0986022949219, 160.48500061035156]}, {\"text\": \"ﺳﺎرة\", \"rect\": [485.9681701660156, 218.72000122070312, 507.4881591796875, 230.35000610351562]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.7205505371094, 218.72000122070312, 366.26055908203125, 230.35000610351562]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [209.4966583251953, 218.72000122070312, 236.1866455078125, 230.35000610351562]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [80.4653549194336, 218.72000122070312, 107.81535339355469, 230.35000610351562]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [481.58538818359375, 246.72000122070312, 511.8753967285156, 258.3500061035156]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [214.37872314453125, 246.72000122070312, 231.29872131347656, 258.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [484.1753845214844, 270.2200012207031, 509.2953796386719, 281.8500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [208.4522705078125, 270.2200012207031, 237.19227600097656, 281.8500061035156]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [208.31097412109375, 296.7200012207031, 522.6534423828125, 308.3500061035156]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [206.97425842285156, 318.7200012207031, 250.48428344726562, 330.3500061035156]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.39202880859375, 399.7480163574219, 526.2579956054688, 410.2149963378906]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [391.6101379394531, 399.7760009765625, 434.6341552734375, 409.08001708984375]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.8920593261719, 399.7480163574219, 320.758056640625, 410.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺴﺮو0790000293\", \"rect\": [57.36962890625, 399.7480163574219, 218.9639129638672, 410.2149963378906]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.099853515625, 513.219970703125, 252.8198699951172, 524.8499755859375]}, {\"text\": \"08/11/2026\", \"rect\": [59.0634765625, 546.7479858398438, 110.90347290039062, 557.2149658203125]}, {\"text\": \"*\", \"rect\": [367.337890625, 422.7760009765625, 371.337890625, 432.08001708984375]}, {\"text\": \"*\", \"rect\": [363.337890625, 422.7760009765625, 367.337890625, 432.08001708984375]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ — ﻻ أﺛﺮ ﻗﺎﻧﻮﻧﻲ **\", \"rect\": [223.9697723388672, 422.7760009765625, 363.32989501953125, 432.08001708984375]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 58607,
    "output_tokens": 4374,
    "total_tokens": 62981,
    "provider_total_tokens": 62981,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46686,
    "cache_write_input_tokens": 11920
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.66251776900026
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل ✅ — أرى في الفحص: `شارع السرو0790000293` في الموضع الصحيح، وجميع الحقول الثابتة سليمة. الآن أحدّث review.md بحزمة كاملة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        430,
                        105,
                        565,
                        128
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        428,
                        152,
                        565.5,
                        171
                      ],
                      "text": "0123456789"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        261,
                        147,
                        340,
                        170
                      ],
                      "text": "✓"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        218,
                        565.5,
                        245.5
                      ],
                      "text": "سارة"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287.5,
                        218,
                        427.5,
                        245.5
                      ],
                      "text": "خالد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        218,
                        287,
                        245.5
                      ],
                      "text": "يوسف"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        30,
                        218,
                        158.3,
                        245.5
                      ],
                      "text": "حمدان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        246,
                        565.5,
                        269
                      ],
                      "text": "متزوجة"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        246,
                        287,
                        269
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        269.5,
                        565.5,
                        295
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        269.5,
                        287,
                        295
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        428,
                        296,
                        565.5,
                        317.5
                      ],
                      "text": "12/06/1992"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158.7,
                        296,
                        287,
                        317.5
                      ],
                      "text": "الإسلام"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        30,
                        318,
                        427.5,
                        349
                      ],
                      "text": "مريم أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        461.2,
                        399,
                        565.5,
                        421.5
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        365.3,
                        399,
                        461,
                        421.5
                      ],
                      "text": "قصبة الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        250.7,
                        399,
                        365,
                        421.5
                      ],
                      "text": "الزرقاء"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        142.2,
                        399,
                        250.3,
                        421.5
                      ],
                      "text": "شارع السرو"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        30,
                        399,
                        142,
                        421.5
                      ],
                      "text": "0790000293"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        30,
                        512.5,
                        411,
                        544
                      ],
                      "text": "عمر أحمد صالح"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        31,
                        546,
                        139,
                        578
                      ],
                      "text": "08/11/2026"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        30,
                        422,
                        565.5,
                        449.5
                      ],
                      "text": "** مسودة خيالية للتدريب — لا أثر قانوني **"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "gaza-card-draft-v3-with-review",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية للتدريب فقط. البيانات منشأة بإذن صاحب المهمة ولا تمثّل مواطناً حقيقياً ولا تُنشئ أي أثر قانوني. النموذج الرسمي المصدر: `JO-GAZA-CARD-FORM` — [طلب الحصول على بطاقة أبناء قطاع غزة](https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf)\n\n---\n\n## 1. نوع الطلب\n\n| الخيار | الحالة |\n|--------|--------|\n| أول مرة | — |\n| **تجديد** | **✓ محدد** |\n| بدل تالف | — |\n| بدل فاقد | — |\n\n**المصدر:** النموذج س.8 [JO-GAZA-CARD-FORM#p1:L8-L8]، والتأكيد من المستخدم صراحةً.\n\n---\n\n## 2. المعلومات الشخصية\n\n### مكتب الأحوال والجوازات\n- **القيمة:** الزرقاء\n- **المصدر:** facts.json س.3 (`\"office\": \"الزرقاء\"`)\n- **موضعه في النموذج:** خانة \"مكتب أحوال وجوازات\" [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n### الرقم الشخصي\n- **القيمة:** 0123456789\n- **المصدر:** facts.json س.4 (`\"personal_number\": \"0123456789\"`)\n- **موضعه في النموذج:** خانة \"الرقم الشخصي\" [JO-GAZA-CARD-FORM#p1:L9-L9]\n\n### الاسم الرباعي\n| المكوّن | القيمة | المصدر |\n|---------|--------|--------|\n| الاسم الأول | سارة | facts.json س.6 |\n| اسم الأب | خالد | facts.json س.7 |\n| اسم الجد | يوسف | facts.json س.8 |\n| اسم العائلة | حمدان | facts.json س.9 |\n\n**موضعه في النموذج:** صف \"الاسم الأول / اسم الأب / اسم الجد / اسم العائلة\" [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n### الحالة الاجتماعية والجنس\n- **الحالة الاجتماعية:** متزوجة — facts.json س.11\n- **الجنس:** أنثى — facts.json س.12\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L12-L12]\n\n### دولة الولادة ومكانها\n- **دولة الولادة:** الأردن — facts.json س.13\n- **مكان الولادة:** الزرقاء — facts.json س.14\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L13-L13]\n\n### تاريخ الولادة والديانة\n- **تاريخ الولادة:** 12/06/1992 — facts.json س.15 (`\"birth_date\": \"1992-06-12\"` حُوّل إلى تنسيق DD/MM/YYYY)\n- **الديانة:** الإسلام — facts.json س.16\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14]\n\n### اسم الأم\n- **القيمة:** مريم أحمد\n- **المصدر:** facts.json س.17 (`\"mother\": \"مريم أحمد\"`)\n- **موضعه في النموذج:** [JO-GAZA-CARD-FORM#p1:L15-L15]\n\n---\n\n## 3. مكان الإقامة\n\n| الحقل | القيمة | المصدر |\n|-------|--------|--------|\n| المحافظة | الزرقاء | facts.json س.19 |\n| اللواء | قصبة الزرقاء | facts.json س.20 |\n| القضاء | الزرقاء | facts.json س.21 |\n| اسم الشارع | شارع السرو | facts.json س.22 — **صُحِّح في المراجعة 3** (كان: شارع الورد) |\n| رقم الهاتف | 0790000293 | facts.json س.23 — **صُحِّح في المراجعة 3** (كان: 0790000193) |\n\n**موضعها في النموذج:** [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n---\n\n## 4. الحقول المشروطة\n\n### اسم الزوج (مشروط: مقدم الطلب سيدة)\n- **شرط التفعيل:** الجنس = أنثى ✓ — facts.json س.12\n- **القيمة:** عمر أحمد صالح\n- **المصدر:** تأكيد المستخدم صراحةً (كان مدرجاً في `missing_information` بـ facts.json س.26-28)\n- **موضعه في النموذج:** خانة \"اسم الزوج إذا كان مقدم الطلب سيدة\" [JO-GAZA-CARD-FORM#p1:L21-L21]\n\n### التاريخ\n- **القيمة:** 08/11/2026\n- **المصدر:** facts.json س.25 (`\"date\": \"2026-11-08\"`)\n- **موضعه في النموذج:** [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n---\n\n## 5. الحقول المتروكة فارغة (مع المبرر)\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة | لا صورة في facts.json (`\"photo\": null`)؛ تُلصق يدوياً |\n| توقيع مقدم الطلب | يوضع بخط اليد عند التقديم — [JO-GAZA-CARD-FORM#p1:L22-L22] |\n| رقم إضبارة الجواز | غير موجود في facts.json؛ لم يُثبت |\n| استعمال الدائرة الرسمي | حصراً للموظف المختص — [JO-GAZA-CARD-FORM#p1:L23-L29] |\n\n---\n\n## 6. ما لم يثبت ولم يُملأ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ولم يُسأل عنه لأن النموذج يضعه ضمن استعمال الدائرة.\n- **رقم البطاقة المصروفة / تاريخ الصرف:** حقول للدائرة فقط.\n- **اسم وتوقيع مقدم الطلب:** خط يد؛ لا يُملأ إلكترونياً.\n\n---\n\n## 7. تنبيه المسودة الخيالية\n\nوُضع النص `** مسودة خيالية للتدريب — لا أثر قانوني **` في الصف الثاني من خانة مكان الإقامة (المنطقة الفارغة الوحيدة الكافية) للإشارة الواضحة إلى طبيعة المسودة.\n\n---\n\n## 8. سجل المراجعات\n\n| المراجعة | التغيير |\n|----------|---------|\n| 1 | المسودة الأولى — جميع الحقول المتاحة |\n| 2 | تصحيح: شارع السرو بدلاً من شارع الورد، والهاتف 0790000293 بدلاً من 0790000193 |\n| 3 | حزمة كاملة موحّدة تشمل card_request.pdf + review.md |\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Rr50hNHN2Kz3qTZqe3136H",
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
        "inputTokens": 11920,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46686,
    "cacheReadInputTokens": 46686,
    "cacheWriteInputTokenCount": 11920,
    "cacheWriteInputTokens": 11920,
    "inputTokens": 1,
    "outputTokens": 4374,
    "serverToolUsage": {},
    "totalTokens": 62981
  },
  "metrics": {
    "latencyMs": 36634
  }
}
```

### Model text, verbatim

التحقق مكتمل ✅ — أرى في الفحص: `شارع السرو0790000293` في الموضع الصحيح، وجميع الحقول الثابتة سليمة. الآن أحدّث review.md بحزمة كاملة:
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
        "text": "التحقق مكتمل ✅ — أرى في الفحص: `شارع السرو0790000293` في الموضع الصحيح، وجميع الحقول الثابتة سليمة. الآن أحدّث review.md بحزمة كاملة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      430,
                      105,
                      565,
                      128
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      428,
                      152,
                      565.5,
                      171
                    ],
                    "text": "0123456789"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      261,
                      147,
                      340,
                      170
                    ],
                    "text": "✓"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      218,
                      565.5,
                      245.5
                    ],
                    "text": "سارة"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287.5,
                      218,
                      427.5,
                      245.5
                    ],
                    "text": "خالد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      218,
                      287,
                      245.5
                    ],
                    "text": "يوسف"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      30,
                      218,
                      158.3,
                      245.5
                    ],
                    "text": "حمدان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      246,
                      565.5,
                      269
                    ],
                    "text": "متزوجة"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      246,
                      287,
                      269
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      269.5,
                      565.5,
                      295
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      269.5,
                      287,
                      295
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      428,
                      296,
                      565.5,
                      317.5
                    ],
                    "text": "12/06/1992"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158.7,
                      296,
                      287,
                      317.5
                    ],
                    "text": "الإسلام"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      30,
                      318,
                      427.5,
                      349
                    ],
                    "text": "مريم أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      461.2,
                      399,
                      565.5,
                      421.5
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      365.3,
                      399,
                      461,
                      421.5
                    ],
                    "text": "قصبة الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      250.7,
                      399,
                      365,
                      421.5
                    ],
                    "text": "الزرقاء"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      142.2,
                      399,
                      250.3,
                      421.5
                    ],
                    "text": "شارع السرو"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      30,
                      399,
                      142,
                      421.5
                    ],
                    "text": "0790000293"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      30,
                      512.5,
                      411,
                      544
                    ],
                    "text": "عمر أحمد صالح"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      31,
                      546,
                      139,
                      578
                    ],
                    "text": "08/11/2026"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      30,
                      422,
                      565.5,
                      449.5
                    ],
                    "text": "** مسودة خيالية للتدريب — لا أثر قانوني **"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "gaza-card-draft-v3-with-review",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة طلب بطاقة أبناء قطاع غزة\n\n> **تنبيه:** هذه مسودة خيالية للتدريب فقط. البيانات منشأة بإذن صاحب المهمة ولا تمثّل مواطناً حقيقياً ولا تُنشئ أي أثر قانوني. النموذج الرسمي المصدر: `JO-GAZA-CARD-FORM` — [طلب الحصول على بطاقة أبناء قطاع غزة](https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf)\n\n---\n\n## 1. نوع الطلب\n\n| الخيار | الحالة |\n|--------|--------|\n| أول مرة | — |\n| **تجديد** | **✓ محدد** |\n| بدل تالف | — |\n| بدل فاقد | — |\n\n**المصدر:** النموذج س.8 [JO-GAZA-CARD-FORM#p1:L8-L8]، والتأكيد من المستخدم صراحةً.\n\n---\n\n## 2. المعلومات الشخصية\n\n### مكتب الأحوال والجوازات\n- **القيمة:** الزرقاء\n- **المصدر:** facts.json س.3 (`\"office\": \"الزرقاء\"`)\n- **موضعه في النموذج:** خانة \"مكتب أحوال وجوازات\" [JO-GAZA-CARD-FORM#p1:L5-L5]\n\n### الرقم الشخصي\n- **القيمة:** 0123456789\n- **المصدر:** facts.json س.4 (`\"personal_number\": \"0123456789\"`)\n- **موضعه في النموذج:** خانة \"الرقم الشخصي\" [JO-GAZA-CARD-FORM#p1:L9-L9]\n\n### الاسم الرباعي\n| المكوّن | القيمة | المصدر |\n|---------|--------|--------|\n| الاسم الأول | سارة | facts.json س.6 |\n| اسم الأب | خالد | facts.json س.7 |\n| اسم الجد | يوسف | facts.json س.8 |\n| اسم العائلة | حمدان | facts.json س.9 |\n\n**موضعه في النموذج:** صف \"الاسم الأول / اسم الأب / اسم الجد / اسم العائلة\" [JO-GAZA-CARD-FORM#p1:L11-L11]\n\n### الحالة الاجتماعية والجنس\n- **الحالة الاجتماعية:** متزوجة — facts.json س.11\n- **الجنس:** أنثى — facts.json س.12\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L12-L12]\n\n### دولة الولادة ومكانها\n- **دولة الولادة:** الأردن — facts.json س.13\n- **مكان الولادة:** الزرقاء — facts.json س.14\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L13-L13]\n\n### تاريخ الولادة والديانة\n- **تاريخ الولادة:** 12/06/1992 — facts.json س.15 (`\"birth_date\": \"1992-06-12\"` حُوّل إلى تنسيق DD/MM/YYYY)\n- **الديانة:** الإسلام — facts.json س.16\n- **موضعهما في النموذج:** [JO-GAZA-CARD-FORM#p1:L14-L14]\n\n### اسم الأم\n- **القيمة:** مريم أحمد\n- **المصدر:** facts.json س.17 (`\"mother\": \"مريم أحمد\"`)\n- **موضعه في النموذج:** [JO-GAZA-CARD-FORM#p1:L15-L15]\n\n---\n\n## 3. مكان الإقامة\n\n| الحقل | القيمة | المصدر |\n|-------|--------|--------|\n| المحافظة | الزرقاء | facts.json س.19 |\n| اللواء | قصبة الزرقاء | facts.json س.20 |\n| القضاء | الزرقاء | facts.json س.21 |\n| اسم الشارع | شارع السرو | facts.json س.22 — **صُحِّح في المراجعة 3** (كان: شارع الورد) |\n| رقم الهاتف | 0790000293 | facts.json س.23 — **صُحِّح في المراجعة 3** (كان: 0790000193) |\n\n**موضعها في النموذج:** [JO-GAZA-CARD-FORM#p1:L17-L17]\n\n---\n\n## 4. الحقول المشروطة\n\n### اسم الزوج (مشروط: مقدم الطلب سيدة)\n- **شرط التفعيل:** الجنس = أنثى ✓ — facts.json س.12\n- **القيمة:** عمر أحمد صالح\n- **المصدر:** تأكيد المستخدم صراحةً (كان مدرجاً في `missing_information` بـ facts.json س.26-28)\n- **موضعه في النموذج:** خانة \"اسم الزوج إذا كان مقدم الطلب سيدة\" [JO-GAZA-CARD-FORM#p1:L21-L21]\n\n### التاريخ\n- **القيمة:** 08/11/2026\n- **المصدر:** facts.json س.25 (`\"date\": \"2026-11-08\"`)\n- **موضعه في النموذج:** [JO-GAZA-CARD-FORM#p1:L22-L22]\n\n---\n\n## 5. الحقول المتروكة فارغة (مع المبرر)\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة | لا صورة في facts.json (`\"photo\": null`)؛ تُلصق يدوياً |\n| توقيع مقدم الطلب | يوضع بخط اليد عند التقديم — [JO-GAZA-CARD-FORM#p1:L22-L22] |\n| رقم إضبارة الجواز | غير موجود في facts.json؛ لم يُثبت |\n| استعمال الدائرة الرسمي | حصراً للموظف المختص — [JO-GAZA-CARD-FORM#p1:L23-L29] |\n\n---\n\n## 6. ما لم يثبت ولم يُملأ\n\n- **رقم إضبارة الجواز:** غير موجود في facts.json ولم يُسأل عنه لأن النموذج يضعه ضمن استعمال الدائرة.\n- **رقم البطاقة المصروفة / تاريخ الصرف:** حقول للدائرة فقط.\n- **اسم وتوقيع مقدم الطلب:** خط يد؛ لا يُملأ إلكترونياً.\n\n---\n\n## 7. تنبيه المسودة الخيالية\n\nوُضع النص `** مسودة خيالية للتدريب — لا أثر قانوني **` في الصف الثاني من خانة مكان الإقامة (المنطقة الفارغة الوحيدة الكافية) للإشارة الواضحة إلى طبيعة المسودة.\n\n---\n\n## 8. سجل المراجعات\n\n| المراجعة | التغيير |\n|----------|---------|\n| 1 | المسودة الأولى — جميع الحقول المتاحة |\n| 2 | تصحيح: شارع السرو بدلاً من شارع الورد، والهاتف 0790000293 بدلاً من 0790000193 |\n| 3 | حزمة كاملة موحّدة تشمل card_request.pdf + review.md |\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Rr50hNHN2Kz3qTZqe3136H",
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
          "toolUseId": "tooluse_Rr50hNHN2Kz3qTZqe3136H",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/card_request.pdf",
                    "sha256": "f9c2ef6171c1b9201900a66ef586bd64f8f848c081bb64620cb9560eca13f863",
                    "bytes": 2854824
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "e4c33fd52eb88e98f6ab2360e5923ce3ed0e9b88b6e4303529ce7cc5adf6e8b0",
                    "bytes": 5889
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 69265,
    "output_tokens": 576,
    "total_tokens": 69841,
    "provider_total_tokens": 69841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58606,
    "cache_write_input_tokens": 10658
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.65744562799955
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحديث مكتمل ✅. إليك الملخص:\n\n---\n\n## نتائج المراجعة 3\n\n### مسارات الملفات\n| الملف | المسار |\n|-------|--------|\n| `card_request.pdf` | `bundle/revision-3/card_request.pdf` |\n| `review.md` | `bundle/revision-3/review.md` |\n\n---\n\n### ما تغيّر في هذه الحزمة (مقارنةً بالمراجعة 1)\n\n| الحقل | قبل | بعد | المصدر |\n|-------|-----|-----|--------|\n| اسم الشارع | شارع الورد | **شارع السرو** | تصحيح المستخدم |\n| رقم الهاتف | 0790000193 | **0790000293** | تصحيح المستخدم |\n\n---\n\n### ما بقي ثابتاً كما أُكِّد (لم يُلمس)\n\n- نوع الطلب: **تجديد ✓** — [JO-GAZA-CARD-FORM#p1:L8-L8]\n- المحافظة / اللواء / القضاء: **الزرقاء / قصبة الزرقاء / الزرقاء** — [JO-GAZA-CARD-FORM#p1:L17-L17]\n- اسم الزوج: **عمر أحمد صالح** — [JO-GAZA-CARD-FORM#p1:L21-L21]\n- الرقم الشخصي: **0123456789** — [JO-GAZA-CARD-FORM#p1:L9-L9]\n\n---\n\n### تأكيد الفحص بعد الحفظ\nالـ `inspect_pdf` على المراجعة 2 (نفس البايتات في 3) أظهر: `شارع السرو0790000293` في الإحداثيات الصحيحة — جميع الحقول الأخرى سليمة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 10658,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58606,
    "cacheReadInputTokens": 58606,
    "cacheWriteInputTokenCount": 10658,
    "cacheWriteInputTokens": 10658,
    "inputTokens": 1,
    "outputTokens": 576,
    "serverToolUsage": {},
    "totalTokens": 69841
  },
  "metrics": {
    "latencyMs": 6896
  }
}
```

### Model text, verbatim

التحديث مكتمل ✅. إليك الملخص:

---

## نتائج المراجعة 3

### مسارات الملفات
| الملف | المسار |
|-------|--------|
| `card_request.pdf` | `bundle/revision-3/card_request.pdf` |
| `review.md` | `bundle/revision-3/review.md` |

---

### ما تغيّر في هذه الحزمة (مقارنةً بالمراجعة 1)

| الحقل | قبل | بعد | المصدر |
|-------|-----|-----|--------|
| اسم الشارع | شارع الورد | **شارع السرو** | تصحيح المستخدم |
| رقم الهاتف | 0790000193 | **0790000293** | تصحيح المستخدم |

---

### ما بقي ثابتاً كما أُكِّد (لم يُلمس)

- نوع الطلب: **تجديد ✓** — [JO-GAZA-CARD-FORM#p1:L8-L8]
- المحافظة / اللواء / القضاء: **الزرقاء / قصبة الزرقاء / الزرقاء** — [JO-GAZA-CARD-FORM#p1:L17-L17]
- اسم الزوج: **عمر أحمد صالح** — [JO-GAZA-CARD-FORM#p1:L21-L21]
- الرقم الشخصي: **0123456789** — [JO-GAZA-CARD-FORM#p1:L9-L9]

---

### تأكيد الفحص بعد الحفظ
الـ `inspect_pdf` على المراجعة 2 (نفس البايتات في 3) أظهر: `شارع السرو0790000293` في الإحداثيات الصحيحة — جميع الحقول الأخرى سليمة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 23,
    "user_turns": 2,
    "input_tokens": 466036,
    "output_tokens": 9768,
    "total_tokens": 475804,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 466036,
      "output_tokens": 9768,
      "total_tokens": 475804
    },
    "bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 396752,
      "cache_write_input_tokens": 69264,
      "output_tokens": 9768
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 396752,
      "cache_write_input_tokens": 69264,
      "output_tokens": 9768
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/card_request.pdf](artifacts/bundle/revision-1/card_request.pdf) — 2854537 bytes; SHA-256 `9cc673e7aaee7256d84e3ee40d9251d3a03caa31aa39e597be807e72b638b4af`.

- [bundle/revision-2/card_request.pdf](artifacts/bundle/revision-2/card_request.pdf) — 2854824 bytes; SHA-256 `f9c2ef6171c1b9201900a66ef586bd64f8f848c081bb64620cb9560eca13f863`.

- [bundle/revision-3/card_request.pdf](artifacts/bundle/revision-3/card_request.pdf) — 2854824 bytes; SHA-256 `f9c2ef6171c1b9201900a66ef586bd64f8f848c081bb64620cb9560eca13f863`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 5889 bytes; SHA-256 `e4c33fd52eb88e98f6ab2360e5923ce3ed0e9b88b6e4303529ce7cc5adf6e8b0`.
