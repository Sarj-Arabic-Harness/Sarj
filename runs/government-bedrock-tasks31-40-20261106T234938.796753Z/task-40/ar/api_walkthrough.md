# Exact Bedrock Converse walkthrough — GOV-TA-AE-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-007-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": null,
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
    "conditions_sha256": "82e26d317c006d6c04d8613911e9fbc9e05f5214636d2553836290357fcbc245",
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
  "tool_scheduling": "one_call_per_response_enforced_by_runtime",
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
        "text": "راجع الحزمة السابقة غير الرسمية المؤلفة من rules.json وincome_comparison.csv وreview.md في وثائق PRIOR، وقارنها بصفحة ICP الكاملة. ابحث عن أخطاء الحساب أو حدود الفئات أو الاستشهادات، واحتفظ بما هو صحيح دون افتعال أخطاء بسبب طريقة تنظيم JSON. احفظ audit.json بالمفاتيح findings,corrected_values,ratios,unknown_inputs؛ findings قائمة نتائج تحدد الملف والادعاء وأساس التصحيح. corrected_values تضم الأعداد family_with_housing,family_without_housing,retiree_monthly_equivalent,property_owner_income. ratios تضم retiree_to_family_housing,retiree_to_family_no_housing,retiree_to_owner؛ كل قيمة كائن numerator,denominator صحيحين يمثلان الكسر المختزل. احفظ corrected_review.md تقريراً عربياً مصححاً يستند إلى الوثيقة الرسمية؛ يمكن الاستشهاد بوثائق PRIOR فقط لإثبات ما قاله التقرير السابق، لا لإثبات قاعدة حكومية. لا توجد بيانات متقدم إقامة. داخل unknown_inputs استخدم المفاتيح person,eligibility,total_fees بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13610,
    "output_tokens": 66,
    "total_tokens": 13676,
    "provider_total_tokens": 13676,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 902
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3726709560005474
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
            "toolUseId": "tooluse_NjiqRTLVBuhFjJDYAbms4M",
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
        "inputTokens": 902,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 902,
    "cacheWriteInputTokens": 902,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 13676
  },
  "metrics": {
    "latencyMs": 1893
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
    "maxTokens": 16384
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
          "toolUseId": "tooluse_NjiqRTLVBuhFjJDYAbms4M",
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
          "toolUseId": "tooluse_NjiqRTLVBuhFjJDYAbms4M",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-ICP-RESIDENCE",
                    "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                    "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                    "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      703
                    ]
                  },
                  {
                    "document_id": "PRIOR-RULES",
                    "title": "مخرج نموذج سابق غير رسمي — rules.json",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                    "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      331
                    ]
                  },
                  {
                    "document_id": "PRIOR-INCOME",
                    "title": "مخرج نموذج سابق غير رسمي — income_comparison.csv",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955726+00:00",
                    "sha256": "cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      5
                    ]
                  },
                  {
                    "document_id": "PRIOR-REVIEW",
                    "title": "مخرج نموذج سابق غير رسمي — review.md",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955728+00:00",
                    "sha256": "c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      61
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
    "input_tokens": 14594,
    "output_tokens": 117,
    "total_tokens": 14711,
    "provider_total_tokens": 14711,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13607,
    "cache_write_input_tokens": 986
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6669576260001122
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
              "document_id": "AE-ICP-RESIDENCE",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_6OOGHgrV388pWGD2tBUKih",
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
        "inputTokens": 986,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13607,
    "cacheReadInputTokens": 13607,
    "cacheWriteInputTokenCount": 986,
    "cacheWriteInputTokens": 986,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 14711
  },
  "metrics": {
    "latencyMs": 1169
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
            "document_id": "AE-ICP-RESIDENCE",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_6OOGHgrV388pWGD2tBUKih",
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
          "toolUseId": "tooluse_6OOGHgrV388pWGD2tBUKih",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Skip to content <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64#primary>"
                  },
                  {
                    "line": 2,
                    "text": "[image: شعار الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ] https://icp.gov.ae/wp-content/uploads/2026/08/logo-resized.webp <https://icp.gov.ae> Logo"
                  },
                  {
                    "line": 3,
                    "text": "[image: نظام تصنيف النجوم العالمي للخدمات] https://icp.gov.ae/wp-content/uploads/2026/05/4-stars-img-resized.webp Gold star Logo"
                  },
                  {
                    "line": 4,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 5,
                    "text": "[image: UAE GOV LOGO] https://icp.gov.ae/wp-content/uploads/2024/12/UAE-gov-logo-1-208x300-1.webp <https://u.ae/ar/>"
                  },
                  {
                    "line": 6,
                    "text": "الرئيسية <https://icp.gov.ae/>"
                  },
                  {
                    "line": 7,
                    "text": "عن الهيئة <https://icp.gov.ae/about-icp/>"
                  },
                  {
                    "line": 8,
                    "text": "show submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 9,
                    "text": "نبذة <https://icp.gov.ae/about-icp/overview-ar/>"
                  },
                  {
                    "line": 10,
                    "text": "استراتيجية الهيئة 2023-2026 <https://icp.gov.ae/about-icp/ica-strategy/>"
                  },
                  {
                    "line": 11,
                    "text": "القوانين والتشريعات <https://icp.gov.ae/about-icp/laws-and-legislation/>"
                  },
                  {
                    "line": 12,
                    "text": "السياسات المؤسسية <https://icp.gov.ae/about-icp/icp-corporate-policies/>"
                  },
                  {
                    "line": 13,
                    "text": "الشركاء الاستراتيجيين <https://icp.gov.ae/about-icp/strategic-partners/>"
                  },
                  {
                    "line": 14,
                    "text": "المسؤولية المجتمعية <https://icp.gov.ae/about-icp/csr/>"
                  },
                  {
                    "line": 15,
                    "text": "رحلة تطوير جواز السفر الإماراتي <https://icp.gov.ae/about-icp/new-generation-of-uae-passport/>"
                  },
                  {
                    "line": 16,
                    "text": "جهود الهيئة في الاستدامة <https://icp.gov.ae/about-icp/ica-sustainability-efforts/>"
                  },
                  {
                    "line": 17,
                    "text": "جمارك الإمارات <https://icp.gov.ae/about-icp/uae-customs/>"
                  },
                  {
                    "line": 18,
                    "text": "منصات <https://icp.gov.ae/platform/>"
                  },
                  {
                    "line": 19,
                    "text": "مصطلحات الهيئة <https://icp.gov.ae/about-icp/ica-terminology/>"
                  },
                  {
                    "line": 20,
                    "text": "الخدمات <https://icp.gov.ae/services/>"
                  },
                  {
                    "line": 21,
                    "text": "show submenu for \"الخدمات\""
                  },
                  {
                    "line": 22,
                    "text": "دليل الخدمات التفاعلي <https://icp.gov.ae/services/interactive-services/>"
                  },
                  {
                    "line": 23,
                    "text": "دليل منظومة الإقامة الذهبية <https://icp.gov.ae/services/uae-golden-residency/>"
                  },
                  {
                    "line": 24,
                    "text": "دليل منظومة الإقامة الزرقاء <https://icp.gov.ae/services/uae-blue-residency/>"
                  },
                  {
                    "line": 25,
                    "text": "دليل منظومة الإقامة الخضراء <https://icp.gov.ae/services/uae-green-residency/>"
                  },
                  {
                    "line": 26,
                    "text": "وعد الإمارات <https://icp.gov.ae/services/happiness-formula/>"
                  },
                  {
                    "line": 27,
                    "text": "خدمات مشتركة <https://icp.gov.ae/services/shared-services/>"
                  },
                  {
                    "line": 28,
                    "text": "طلب المقارنة المعيارية <https://icp.gov.ae/services/benchmarking-service-request/>"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الرقمية <https://icp.gov.ae/digital-participation/>"
                  },
                  {
                    "line": 30,
                    "text": "show submenu for \"المشاركة الرقمية\""
                  },
                  {
                    "line": 31,
                    "text": "مدونة الهيئة <https://icp.gov.ae/digital-participation/blog/>"
                  },
                  {
                    "line": 32,
                    "text": "سياسة المشاركة الرقمية <https://icp.gov.ae/digital-participation/e-participation-policy/>"
                  },
                  {
                    "line": 33,
                    "text": "تواصل مع المدير العام <https://icp.gov.ae/digital-participation/contact-dg/>"
                  },
                  {
                    "line": 34,
                    "text": "نتائج القرار الإلكتروني <https://icp.gov.ae/digital-participation/e-decision/>"
                  },
                  {
                    "line": 35,
                    "text": "المشورات <https://icp.gov.ae/digital-participation/consultations/>"
                  },
                  {
                    "line": 36,
                    "text": "أرشيف الاستطلاعات <https://icp.gov.ae/digital-participation/poll-archive/>"
                  },
                  {
                    "line": 37,
                    "text": "التلعيب <https://icp.gov.ae/digital-participation/gamification/>"
                  },
                  {
                    "line": 38,
                    "text": "شارك.امارات <https://sharik.ae/ar-AE/>"
                  },
                  {
                    "line": 39,
                    "text": "البيانات المفتوحة <https://icp.gov.ae/huge-open-data/>"
                  },
                  {
                    "line": 40,
                    "text": "المركز الإعلامي <https://icp.gov.ae/media/>"
                  },
                  {
                    "line": 41,
                    "text": "show submenu for \"المركز الإعلامي\""
                  },
                  {
                    "line": 42,
                    "text": "أخبار الهيئة <https://icp.gov.ae/media/icp-news/>"
                  },
                  {
                    "line": 43,
                    "text": "معرض الوسائط <https://icp.gov.ae/media-gallery/>"
                  },
                  {
                    "line": 44,
                    "text": "إعلانات الهيئة <https://icp.gov.ae/media/advertisement/>"
                  },
                  {
                    "line": 45,
                    "text": "مبادرات الهيئة <https://icp.gov.ae/media/ica-initiatives/>"
                  },
                  {
                    "line": 46,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 47,
                    "text": "Search"
                  },
                  {
                    "line": 48,
                    "text": "بحث"
                  },
                  {
                    "line": 49,
                    "text": "Close modal"
                  },
                  {
                    "line": 50,
                    "text": "البحث في الموقع"
                  },
                  {
                    "line": 51,
                    "text": "Search ابدأ في الكتابه للبحث"
                  },
                  {
                    "line": 52,
                    "text": "Submit Search"
                  },
                  {
                    "line": 53,
                    "text": "البحث المتقدم <https://icp.gov.ae/?s=>"
                  },
                  {
                    "line": 54,
                    "text": "Login <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 55,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 56,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 57,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 58,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 59,
                    "text": "Close modal"
                  },
                  {
                    "line": 60,
                    "text": "[image: Gold Star Rating] https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/global-star.webp [image: Gold Star Rating]"
                  },
                  {
                    "line": 61,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20180%20180%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 62,
                    "text": "حصلت الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ على تصنيف 4 نجوم من قبل نظام النجوم العالمي لتصنيف الخدمات بتاريخ 19/11/2023"
                  },
                  {
                    "line": 63,
                    "text": "Close modal"
                  },
                  {
                    "line": 64,
                    "text": "English <https://icp.gov.ae/en/services-details/> عربي <https://icp.gov.ae/services-details/>"
                  },
                  {
                    "line": 65,
                    "text": "لغات اخرى"
                  },
                  {
                    "line": 66,
                    "text": "[image: Flag of Spain] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Spain.webp [image: Flag of Spain]"
                  },
                  {
                    "line": 67,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Spanish"
                  },
                  {
                    "line": 68,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 69,
                    "text": "[image: Flag of Germany] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Germany.webp [image: Flag of Germany]"
                  },
                  {
                    "line": 70,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E German"
                  },
                  {
                    "line": 71,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 72,
                    "text": "[image: Flag of Portuguese] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Portugal_official.webp [image: Flag of Portuguese]"
                  },
                  {
                    "line": 73,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Portuguese"
                  },
                  {
                    "line": 74,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 75,
                    "text": "[image: Flag of France] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_France.webp [image: Flag of France]"
                  },
                  {
                    "line": 76,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E French"
                  },
                  {
                    "line": 77,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 78,
                    "text": "[image: Flag of Russian] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Russia.webp [image: Flag of Russian]"
                  },
                  {
                    "line": 79,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Russian"
                  },
                  {
                    "line": 80,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 81,
                    "text": "[image: Flag of China] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_the_Peoples_Republic_of_China.webp [image: Flag of China]"
                  },
                  {
                    "line": 82,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Chinese"
                  },
                  {
                    "line": 83,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 84,
                    "text": "إخلاء مسؤولية: يعتمد عرض محتوى الموقع الإلكتروني للهيئة بلغات أخرى على خدمة الترجمة الآلية المقدمة من Google، وعليه فإن الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لا"
                  },
                  {
                    "line": 85,
                    "text": "تتحمل أي مسؤولية عن دقة المحتوى المترجم."
                  },
                  {
                    "line": 86,
                    "text": "الرئيسة <https://icp.gov.ae/>"
                  },
                  {
                    "line": 87,
                    "text": "الخدمات <https://icp.gov.ae/services/>"
                  },
                  {
                    "line": 88,
                    "text": "دليل الخدمات التفاعلي <https://icp.gov.ae/interactive-services/>"
                  },
                  {
                    "line": 89,
                    "text": "إصدار تصريح إقامة"
                  },
                  {
                    "line": 90,
                    "text": "إصدار تصريح إقامة"
                  },
                  {
                    "line": 91,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 92,
                    "text": "حول هذه الخدمة"
                  },
                  {
                    "line": 93,
                    "text": "تتيح الخدمة إصدار تصريح إقامة جديد مرتبط بطلب بطاقة هوية إماراتية."
                  },
                  {
                    "line": 94,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 95,
                    "text": "خطوات رقمية"
                  },
                  {
                    "line": 96,
                    "text": "1 تقديم الطلب من خلال القناة المختارة للحصول على الخدمة"
                  },
                  {
                    "line": 97,
                    "text": "تقديم الطلب من خلال القناة المختارة للحصول على الخدمة"
                  },
                  {
                    "line": 98,
                    "text": "2 مراجعة استمارة الطلب والتعديل ان تطلب الامر على البيانات المسترجعة"
                  },
                  {
                    "line": 99,
                    "text": "مراجعة استمارة الطلب والتعديل ان تطلب الامر على البيانات المسترجعة"
                  },
                  {
                    "line": 100,
                    "text": "3 إرفاق المستندات المطلوبة في حال عدم استرجاع البيانات من خلال الربط"
                  },
                  {
                    "line": 101,
                    "text": "إرفاق المستندات المطلوبة في حال عدم استرجاع البيانات من خلال الربط"
                  },
                  {
                    "line": 102,
                    "text": "4 دفع الرسوم المقررة"
                  },
                  {
                    "line": 103,
                    "text": "دفع الرسوم المقررة"
                  },
                  {
                    "line": 104,
                    "text": "5 متابعة الطلب من خلال القنوات المتاحة"
                  },
                  {
                    "line": 105,
                    "text": "متابعة الطلب من خلال القنوات المتاحة"
                  },
                  {
                    "line": 106,
                    "text": "6 استلام إشعار بإصدار الإقامة، ثم إصدار بطاقة الهوية التي يتم استلامها من خلال شركات التوصيل المعتمدة"
                  },
                  {
                    "line": 107,
                    "text": "استلام إشعار بإصدار الإقامة، ثم إصدار بطاقة الهوية التي يتم استلامها من خلال شركات التوصيل المعتمدة"
                  },
                  {
                    "line": 108,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 109,
                    "text": "موقع الهيئة للخدمات الذكية - المواقع الالكترونية"
                  },
                  {
                    "line": 110,
                    "text": "تطبيق الهيئة الذكي - التطبيقات الذكية"
                  },
                  {
                    "line": 111,
                    "text": "يرجى اختيار الفئة المناسبة لك من القائمة أدناه لعرض الشروط والأحكام، الرسوم، بالإضافة إلى قائمة المستندات المطلوبة."
                  },
                  {
                    "line": 112,
                    "text": "مقيم – أفراد أسرة أجنبي مقيم. مقيم – متقاعد. مقيم – مالك عقار مقيم – أفراد أسرة مواطن / مواطن دول مجلس التعاون مستثمر اقامة خضراء مقيم - إقامة ذهبية مقيم - اقامة زرقاء الجهات"
                  },
                  {
                    "line": 113,
                    "text": "الحكومية أو الخاصة أو مؤسسات المناطق الحرة بغرض إصدار إقامة بعمل المنشآت التعليمية في الدولة المعتمدة لفئة الطالب الأجنبي."
                  },
                  {
                    "line": 114,
                    "text": "الأحكام والشروط"
                  },
                  {
                    "line": 115,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 116,
                    "text": "فترة الإقامة تكون وفقًا للبرنامج الدراسي، ويُسمح للطالب بالبقاء في الدولة بعد انتهاء مدة دراسته لمدة (180) يومًا."
                  },
                  {
                    "line": 117,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 118,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 119,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 120,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 19933,
    "output_tokens": 117,
    "total_tokens": 20050,
    "provider_total_tokens": 20050,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14593,
    "cache_write_input_tokens": 5339
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.425294683999709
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
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_18Nhy7A4hxAUx4yfttKeep",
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
        "inputTokens": 5339,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14593,
    "cacheReadInputTokens": 14593,
    "cacheWriteInputTokenCount": 5339,
    "cacheWriteInputTokens": 5339,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 20050
  },
  "metrics": {
    "latencyMs": 3914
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
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_18Nhy7A4hxAUx4yfttKeep",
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
          "toolUseId": "tooluse_18Nhy7A4hxAUx4yfttKeep",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                  },
                  {
                    "line": 122,
                    "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                  },
                  {
                    "line": 123,
                    "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 124,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 125,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 126,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 127,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 128,
                    "text": "أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء."
                  },
                  {
                    "line": 129,
                    "text": "تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري"
                  },
                  {
                    "line": 130,
                    "text": "أن يكون العقار مملوكًا له بالكامل وكذلك صالحا للسكن"
                  },
                  {
                    "line": 131,
                    "text": "أن يكون له دخل شهري لا يقل عن (10,000) درهم أو ما يعادلها بالعملات الأجنبية، أو يثبت الملاءة المالية طوال فترة الإقامة بالدولة"
                  },
                  {
                    "line": 132,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 133,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 134,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 135,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 136,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 137,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 138,
                    "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                  },
                  {
                    "line": 139,
                    "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                  },
                  {
                    "line": 140,
                    "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                  },
                  {
                    "line": 141,
                    "text": "تقديم ما يثبت صلة القرابة."
                  },
                  {
                    "line": 142,
                    "text": "مدة إقامة الأسرة مساوية لإقامة الضامن، ولا تتجاوز صلاحيتها."
                  },
                  {
                    "line": 143,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 144,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 145,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 146,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 147,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 148,
                    "text": "أن يكون الأجنبي حاصلًا على إقامة في بلد الضامن/المستضيف"
                  },
                  {
                    "line": 149,
                    "text": "إقامة سنتان قابلة للتجديد لفئة الضامن من مواطني دول مجلس التعاون، ويجوز إصدارها لعام واحد، مع السماح بالبقاء 90 يومًا بعد الإلغاء أو الانتهاء."
                  },
                  {
                    "line": 150,
                    "text": "إقامة 5 سنوات قابلة للتجديد لفئة الضامن من مواطن إماراتي."
                  },
                  {
                    "line": 151,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 152,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 153,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 154,
                    "text": "يتم تقديم الخدمة من خلال باقة العمل للفئات التي تتبع وزارة الموارد البشرية والتوطين"
                  },
                  {
                    "line": 155,
                    "text": "يتم تقديم الخدمة من خلال باقة العمالة المساعدة لفئة العامل المساعد للضامن/ صاحب العمل المواطن أو الاجنبي"
                  },
                  {
                    "line": 156,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 157,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 158,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 159,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 160,
                    "text": "يشترط تقديم طلب تعديل الوضع داخل الدولة مقابل رسوم قدرها 500 درهم، وذلك بعد إلغاء الإقامة السابقة، وعند صدور تأشيرة جديدة أو وجود مخالفات تستوجب التسوية، لضمان استكمال إجراءات"
                  },
                  {
                    "line": 161,
                    "text": "الإقامة دون الحاجة لمغادرة الدولة."
                  },
                  {
                    "line": 162,
                    "text": "يتم استيفاء رسوم مقدارها 5,000 درهم لاستقدام العمالة المساعدة للضامن/ صاحب العمل الاجنبي، عن كل سنة إصدار."
                  },
                  {
                    "line": 163,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 164,
                    "text": "موافقة الجهات المختصة والترخيص لمقدم الطلب بممارسة النشاط"
                  },
                  {
                    "line": 165,
                    "text": "أن لا تقل مساهمة المستثمر في الشركة عن 1,000,000 درهم نقداً أو ما يعادلها من العملات الأجنبية، سواء عند تأسيس الشركة أو عند المساهمة في شركة قائمة."
                  },
                  {
                    "line": 166,
                    "text": "إذا كانت طبيعة الاستثمار أو رأس مال الشركة عينية أو أصولاً ملموسة أو غير ملموسة، تتولى وزارة الاقتصاد تقييم تلك الحصص للتحقق من استيفاء شرط الحد الأدنى للمساهمة."
                  },
                  {
                    "line": 167,
                    "text": "يشترط لاستمرار الإقامة للمستثمر الأجنبي وتجديدها أن يظل مستوفياً للشروط الواردة في هذه المادة، وعليه إخطار جهة الإصدار في حال فقدان أي شرط من تلك الشروط."
                  },
                  {
                    "line": 168,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 169,
                    "text": "استيفاء شروط الحصول على الإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 170,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 171,
                    "text": "استيفاء شروط الحصول على الإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 172,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 174,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 175,
                    "text": "ضمان إستقدام فئة عمالة مساعدة للأجانب عن كل سنه - 5000 درهم إماراتي"
                  },
                  {
                    "line": 176,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 177,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 178,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 179,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 180,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة. - 100 درهم إماراتي"
                  },
                  {
                    "line": 181,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 182,
                    "text": "ضمان إقامة أسرة المستثمر عن كل فرد من أفراد الأسرة، وبحد أقصى قدره 15,000 درهم - 3000 درهم إماراتي"
                  },
                  {
                    "line": 183,
                    "text": "ضمان عن كل فرد للحالات الإنسانية، بحد أقصى 15,000 درهم. - 5000 درهم إماراتي"
                  },
                  {
                    "line": 184,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 185,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 186,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 187,
                    "text": "رسوم إصدار الإقامة الخضراء لمدة 5 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 188,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 189,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 190,
                    "text": "إصدار إقامة ذهبية جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 191,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 192,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 193,
                    "text": "إصدار إقامة رزقاء جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 194,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 195,
                    "text": "قائمة المستندات المطلوبة للخدمة"
                  },
                  {
                    "line": 196,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 197,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 198,
                    "text": "شهادة صادرة عن وزارة التربية والتعليم أو الجهة التعليمية المختصة في الإمارة تفيد بالموافقة."
                  },
                  {
                    "line": 199,
                    "text": "شهادة من الجامعة أو الكلية أو المؤسسة التعليمية أو البحثية تفيد بالتحاقه بها."
                  },
                  {
                    "line": 200,
                    "text": "رسالة صادرة عن الجامعة أو المعهد أو المؤسسة التعليمية أو البحثية أو الجهة الحكومية أو الخاصة في الدولة تفيد قبولها الاستضافة وتتضمن الإفادة بالبرنامج الدراسي أو التدريبي ومدته"
                  },
                  {
                    "line": 201,
                    "text": "الزمنية."
                  },
                  {
                    "line": 202,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 203,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 204,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 205,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 206,
                    "text": "شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد"
                  },
                  {
                    "line": 207,
                    "text": "شهادة من البلدية تفيد امتلاكه لعقار/ عقارات."
                  },
                  {
                    "line": 208,
                    "text": "شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن"
                  },
                  {
                    "line": 209,
                    "text": "شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 210,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 211,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 212,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 213,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 214,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 215,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 216,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 217,
                    "text": "ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)."
                  },
                  {
                    "line": 218,
                    "text": "شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر."
                  },
                  {
                    "line": 219,
                    "text": "شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن."
                  },
                  {
                    "line": 220,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 221,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 222,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 223,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 224,
                    "text": "الرخصة التجارية"
                  },
                  {
                    "line": 225,
                    "text": "عقد شراكة أو استثمار."
                  },
                  {
                    "line": 226,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 227,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 228,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 229,
                    "text": "عقد زواج مصدق أو شهادة استمرارية زواج عند استقدام الزوج/الزوجة."
                  },
                  {
                    "line": 230,
                    "text": "شهادات الميلاد عند استقدام الأبناء."
                  },
                  {
                    "line": 231,
                    "text": "ما يثبت صلة القرابة عند استقدام الوالدين"
                  },
                  {
                    "line": 232,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 233,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 234,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 235,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 236,
                    "text": "إثبات الاهلية للإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 237,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 238,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 239,
                    "text": "إثبات الاهلية للإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 240,
                    "text": "جواز السفر"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 26207,
    "output_tokens": 170,
    "total_tokens": 26377,
    "provider_total_tokens": 26377,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19932,
    "cache_write_input_tokens": 6274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5206907379997574
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ باقي صفحة ICP مع التركيز على الأرقام، وبالتوازي أقرأ الوثائق السابقة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZLo8yoXHuvpWGk9W12T65Y",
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
        "inputTokens": 6274,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19932,
    "cacheReadInputTokens": 19932,
    "cacheWriteInputTokenCount": 6274,
    "cacheWriteInputTokens": 6274,
    "inputTokens": 1,
    "outputTokens": 170,
    "serverToolUsage": {},
    "totalTokens": 26377
  },
  "metrics": {
    "latencyMs": 2030
  }
}
```

### Model text, verbatim

الآن أقرأ باقي صفحة ICP مع التركيز على الأرقام، وبالتوازي أقرأ الوثائق السابقة:
## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ باقي صفحة ICP مع التركيز على الأرقام، وبالتوازي أقرأ الوثائق السابقة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZLo8yoXHuvpWGk9W12T65Y",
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
          "toolUseId": "tooluse_ZLo8yoXHuvpWGk9W12T65Y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 242,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 243,
                    "text": "عقد العمل أو قرار التعيين إذا كانت جهة الاستقدام من القطاع الحكومي و بشبه الحكومي"
                  },
                  {
                    "line": 244,
                    "text": "تصريح من وزارة الموارد البشرية والتوطين إذا كانت جهة الاستقدام خاضعة لقانون تنظيم علاقات العمل أو من فئة عمالة الخدمة المساعدة"
                  },
                  {
                    "line": 245,
                    "text": "عقد عمل/قرار تعيين مع ما يثبت وجود نظام حماية الأجور إذا كانت جهة الاستقدام مستثناة من قانون العمل أو من شرط تصريح وزارة الموارد البشرية."
                  },
                  {
                    "line": 246,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 247,
                    "text": "غرامة الخدمة"
                  },
                  {
                    "line": 248,
                    "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم). - 50 درهم إماراتي"
                  },
                  {
                    "line": 249,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"
                  },
                  {
                    "line": 250,
                    "text": "https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"
                  },
                  {
                    "line": 251,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 252,
                    "text": "الجهة الحكومية المسؤولة"
                  },
                  {
                    "line": 253,
                    "text": "الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"
                  },
                  {
                    "line": 254,
                    "text": "الخدمة الرئيسية"
                  },
                  {
                    "line": 255,
                    "text": "خدمات تصاريح الإقامة"
                  },
                  {
                    "line": 256,
                    "text": "رمز الخدمة"
                  },
                  {
                    "line": 257,
                    "text": "377-006-003-000"
                  },
                  {
                    "line": 258,
                    "text": "إجمالي المعاملات"
                  },
                  {
                    "line": 259,
                    "text": "1607151"
                  },
                  {
                    "line": 260,
                    "text": "هيكلية ونوع الخدمة"
                  },
                  {
                    "line": 261,
                    "text": "خدمة فرعية / إجرائية"
                  },
                  {
                    "line": 262,
                    "text": "مدة إتمام الخدمة"
                  },
                  {
                    "line": 263,
                    "text": "2 أيام"
                  },
                  {
                    "line": 264,
                    "text": "أوقات تقديم الخدمة"
                  },
                  {
                    "line": 265,
                    "text": "مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"
                  },
                  {
                    "line": 266,
                    "text": "التحكم في الوصول"
                  },
                  {
                    "line": 267,
                    "text": "هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"
                  },
                  {
                    "line": 268,
                    "text": "الأسئلة المتكررة"
                  },
                  {
                    "line": 269,
                    "text": "لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 270,
                    "text": "الدعم"
                  },
                  {
                    "line": 271,
                    "text": "مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"
                  },
                  {
                    "line": 272,
                    "text": "جهود الهيئة في الاستدامة"
                  },
                  {
                    "line": 273,
                    "text": "[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"
                  },
                  {
                    "line": 274,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 275,
                    "text": "[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"
                  },
                  {
                    "line": 276,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 277,
                    "text": "[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"
                  },
                  {
                    "line": 278,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 279,
                    "text": "معلومات مفيدة أخرى"
                  },
                  {
                    "line": 280,
                    "text": "دليل بطاقة الخدمة"
                  },
                  {
                    "line": 281,
                    "text": "تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"
                  },
                  {
                    "line": 282,
                    "text": "يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"
                  },
                  {
                    "line": 283,
                    "text": "الخدمات ذات الصلة"
                  },
                  {
                    "line": 284,
                    "text": "إصدار تصريح المكوث خارج الدولة لأكثر من 6 أشهر <https://icp.gov.ae/services-details/?serviceid=68e352d65ae59b00117383fc>"
                  },
                  {
                    "line": 285,
                    "text": "خدمة يتم بموجبها إصدار تصريح للماكثين خارج الدولة أكثر من (6) أشهر، بشرط توضيح سبب البقاء خارج الدولة خلال تلك الفترة."
                  },
                  {
                    "line": 286,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/guest/index.html#/serviceCards/1040?administrativeRegionId=1>"
                  },
                  {
                    "line": 287,
                    "text": "تجديد تصاريح الإقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e66>"
                  },
                  {
                    "line": 288,
                    "text": "تتيح الخدمة تجديد تصريح إقامة مرتبط بطلب بطاقة هوية إماراتية."
                  },
                  {
                    "line": 289,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 290,
                    "text": "تعديل بيانات إقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e67>"
                  },
                  {
                    "line": 291,
                    "text": "هي خدمة يتم بموجبها تعديل بيانات تصاريح الإقامة"
                  },
                  {
                    "line": 292,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 293,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 294,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 295,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-up.svg [image]"
                  },
                  {
                    "line": 296,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 297,
                    "text": "14"
                  },
                  {
                    "line": 298,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-down.svg [image]"
                  },
                  {
                    "line": 299,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 300,
                    "text": "0"
                  },
                  {
                    "line": 301,
                    "text": "Like"
                  },
                  {
                    "line": 302,
                    "text": "disLike"
                  },
                  {
                    "line": 303,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 304,
                    "text": "تصفح الصفحة مريح وسهلتصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 305,
                    "text": "وجدت الصفحة مريحة وواضحةوجدت الصفحة مريحة وواضحة"
                  },
                  {
                    "line": 306,
                    "text": "تمكنت من الوصول للمعلومات بسهولةتمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 307,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 308,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 309,
                    "text": "اذكره..."
                  },
                  {
                    "line": 310,
                    "text": "أرسل"
                  },
                  {
                    "line": 311,
                    "text": "تخطي"
                  },
                  {
                    "line": 312,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 313,
                    "text": "Close"
                  },
                  {
                    "line": 314,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 315,
                    "text": "واجهتني مشكلة تقنيةواجهتني مشكلة تقنية"
                  },
                  {
                    "line": 316,
                    "text": "لم أتمكن من إيجاد المعلومات المراد الحصول عليهالم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 317,
                    "text": "المحتوى غير مفهومالمحتوى غير مفهوم"
                  },
                  {
                    "line": 318,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 319,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 320,
                    "text": "اذكره..."
                  },
                  {
                    "line": 321,
                    "text": "أرسل"
                  },
                  {
                    "line": 322,
                    "text": "تخطي"
                  },
                  {
                    "line": 323,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 324,
                    "text": "Close"
                  },
                  {
                    "line": 325,
                    "text": "هل استخدمت خدماتنا مؤخرًا في أحد مراكز الخدمة أو عبر منصاتنا الرقمية؟"
                  },
                  {
                    "line": 326,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 327,
                    "text": "Close modal"
                  },
                  {
                    "line": 328,
                    "text": "يهدف نموذج قيم تجربتك معنا إلى الاستماع لآرائكم وملاحظاتكم حول تجربتكم في استخدام خدماتنا، سواء عبر مراكز سعادة المتعاملين أو من خلال منصاتنا الرقمية."
                  },
                  {
                    "line": 329,
                    "text": "ملاحظة: جميع الحقول مطلوبة باستثناء تلك التي تم تحديدها على أنها اختيارية."
                  },
                  {
                    "line": 330,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 331,
                    "text": "الاسم"
                  },
                  {
                    "line": 332,
                    "text": "ادخل اسمك"
                  },
                  {
                    "line": 333,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 334,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 335,
                    "text": "ادخل البريد الإلكتروني"
                  },
                  {
                    "line": 336,
                    "text": "يرجى التحقق من البريد الإلكتروني"
                  },
                  {
                    "line": 337,
                    "text": "رقم الهاتف"
                  },
                  {
                    "line": 338,
                    "text": "ادخل رقم الهاتف"
                  },
                  {
                    "line": 339,
                    "text": "من فضلك تحقق رقم الهاتف"
                  },
                  {
                    "line": 340,
                    "text": "الرسالة"
                  },
                  {
                    "line": 341,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 342,
                    "text": "تقديم"
                  },
                  {
                    "line": 343,
                    "text": "انتظر لحظة..."
                  },
                  {
                    "line": 344,
                    "text": "نشكرك علي مشاركه تقييمك"
                  },
                  {
                    "line": 345,
                    "text": "آخر تحديث في: ديسمبر 11, 2024 /"
                  },
                  {
                    "line": 346,
                    "text": "المعلومات والدعم"
                  },
                  {
                    "line": 347,
                    "text": "الأسئلة المتكررة <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 348,
                    "text": "خريطة الموقع <https://icp.gov.ae/sitemap/>"
                  },
                  {
                    "line": 349,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 350,
                    "text": "استفسارات الموردين <https://icp.gov.ae/suppliers-inquiries/>"
                  },
                  {
                    "line": 351,
                    "text": "منصة الاستفسارات والشكاوى <https://cc.icp.gov.ae/web/landing>"
                  },
                  {
                    "line": 352,
                    "text": "منصة الخدمات الذكية <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 353,
                    "text": "استخدامات الموقع"
                  },
                  {
                    "line": 354,
                    "text": "إخلاء المسؤولية <https://icp.gov.ae/disclaimer/>"
                  },
                  {
                    "line": 355,
                    "text": "الشروط والأحكام <https://icp.gov.ae/terms-conditions/>"
                  },
                  {
                    "line": 356,
                    "text": "حقوق الطبع والنشر <https://icp.gov.ae/copyrights/>"
                  },
                  {
                    "line": 357,
                    "text": "إمكانية الوصول <https://icp.gov.ae/accessibility/>"
                  },
                  {
                    "line": 358,
                    "text": "بيان النفاذية الرقمية <https://icp.gov.ae/digital-accessibility-statement/>"
                  },
                  {
                    "line": 359,
                    "text": "مركز المعلومات"
                  },
                  {
                    "line": 360,
                    "text": "منصة الأفكار الإبداعية <https://afkar.icp.gov.ae/frmLogin.aspx>"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 30950,
    "output_tokens": 138,
    "total_tokens": 31088,
    "provider_total_tokens": 31088,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26206,
    "cache_write_input_tokens": 4743
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4711270050001986
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ الوثائق السابقة الثلاث:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "PRIOR-RULES",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_u2hqGAOVl5Fq7GP5WpLTmw",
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
        "inputTokens": 4743,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26206,
    "cacheReadInputTokens": 26206,
    "cacheWriteInputTokenCount": 4743,
    "cacheWriteInputTokens": 4743,
    "inputTokens": 1,
    "outputTokens": 138,
    "serverToolUsage": {},
    "totalTokens": 31088
  },
  "metrics": {
    "latencyMs": 1874
  }
}
```

### Model text, verbatim

الآن أقرأ الوثائق السابقة الثلاث:
## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ الوثائق السابقة الثلاث:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "PRIOR-RULES",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_u2hqGAOVl5Fq7GP5WpLTmw",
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
          "toolUseId": "tooluse_u2hqGAOVl5Fq7GP5WpLTmw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "{"
                  },
                  {
                    "line": 2,
                    "text": "\"_meta\": {"
                  },
                  {
                    "line": 3,
                    "text": "\"source_document_id\": \"AE-ICP-RESIDENCE\","
                  },
                  {
                    "line": 4,
                    "text": "\"source_url\": \"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64\","
                  },
                  {
                    "line": 5,
                    "text": "\"source_title\": \"إصدار تصريح إقامة — جميع الفئات المحفوظة\","
                  },
                  {
                    "line": 6,
                    "text": "\"captured_at_utc\": \"2026-11-06T14:00:05.528182+00:00\","
                  },
                  {
                    "line": 7,
                    "text": "\"human_review_pending\": true,"
                  },
                  {
                    "line": 8,
                    "text": "\"note\": \"القيم مستخرجة حرفياً من النص المحفوظ. الرسوم الكاملة والأجل الدقيق لتوديع الضمان العقاري محسوبان من السياق؛ انظر unknown_inputs.\""
                  },
                  {
                    "line": 9,
                    "text": "},"
                  },
                  {
                    "line": 10,
                    "text": "\"family\": {"
                  },
                  {
                    "line": 11,
                    "text": "\"label\": \"مقيم – أفراد أسرة أجنبي مقيم\","
                  },
                  {
                    "line": 12,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L135-L144 و L214-L221\","
                  },
                  {
                    "line": 13,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 14,
                    "text": "\"logic\": \"AND\","
                  },
                  {
                    "line": 15,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 16,
                    "text": "{"
                  },
                  {
                    "line": 17,
                    "text": "\"id\": \"FAM-C1\","
                  },
                  {
                    "line": 18,
                    "text": "\"text\": \"جواز سفر الكفيل وأفراد الأسرة صالح\","
                  },
                  {
                    "line": 19,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  },
                  {
                    "line": 20,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 21,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 22,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L135\""
                  },
                  {
                    "line": 23,
                    "text": "},"
                  },
                  {
                    "line": 24,
                    "text": "{"
                  },
                  {
                    "line": 25,
                    "text": "\"id\": \"FAM-C2\","
                  },
                  {
                    "line": 26,
                    "text": "\"text\": \"المستقدَم هو زوج/زوجة الأجنبي المقيم (الضامن/رب الأسرة)، أو أبناؤه الذكور دون 25 عاماً، أو الإناث غير المتزوجات، أو الأبناء من ذوي الاحتياجات الخاصة بغض النظر عن العمر\","
                  },
                  {
                    "line": 27,
                    "text": "\"logic_note\": \"OR بين صفات المستقدَم المقبولة\","
                  },
                  {
                    "line": 28,
                    "text": "\"numeric_field\": \"son_age_upper_exclusive\","
                  },
                  {
                    "line": 29,
                    "text": "\"value\": 25,"
                  },
                  {
                    "line": 30,
                    "text": "\"unit\": \"سنة (للذكور؛ حصري)\","
                  },
                  {
                    "line": 31,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L136-L137\""
                  },
                  {
                    "line": 32,
                    "text": "},"
                  },
                  {
                    "line": 33,
                    "text": "{"
                  },
                  {
                    "line": 34,
                    "text": "\"id\": \"FAM-C3\","
                  },
                  {
                    "line": 35,
                    "text": "\"text\": \"الضامن (رب الأسرة) حاصل على تصريح إقامة ساري في الدولة\","
                  },
                  {
                    "line": 36,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L138\""
                  },
                  {
                    "line": 37,
                    "text": "},"
                  },
                  {
                    "line": 38,
                    "text": "{"
                  },
                  {
                    "line": 39,
                    "text": "\"id\": \"FAM-C4\","
                  },
                  {
                    "line": 40,
                    "text": "\"text\": \"توفر الملاءة المالية بدخل شهري للأسرة\","
                  },
                  {
                    "line": 41,
                    "text": "\"logic_note\": \"OR بين حالتي السكن\","
                  },
                  {
                    "line": 42,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 43,
                    "text": "{"
                  },
                  {
                    "line": 44,
                    "text": "\"condition\": \"مع توفير السكن من جهة العمل\","
                  },
                  {
                    "line": 45,
                    "text": "\"numeric_field\": \"income_with_employer_housing\","
                  },
                  {
                    "line": 46,
                    "text": "\"value\": 3000,"
                  },
                  {
                    "line": 47,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 48,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 49,
                    "text": "},"
                  },
                  {
                    "line": 50,
                    "text": "{"
                  },
                  {
                    "line": 51,
                    "text": "\"condition\": \"في حال عدم توفير السكن\","
                  },
                  {
                    "line": 52,
                    "text": "\"numeric_field\": \"income_without_employer_housing\","
                  },
                  {
                    "line": 53,
                    "text": "\"value\": 4000,"
                  },
                  {
                    "line": 54,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 55,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 56,
                    "text": "}"
                  },
                  {
                    "line": 57,
                    "text": "]"
                  },
                  {
                    "line": 58,
                    "text": "},"
                  },
                  {
                    "line": 59,
                    "text": "{"
                  },
                  {
                    "line": 60,
                    "text": "\"id\": \"FAM-C5\","
                  },
                  {
                    "line": 61,
                    "text": "\"text\": \"توفير سكن ملائم لأفراد الأسرة بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً\","
                  },
                  {
                    "line": 62,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L140\""
                  },
                  {
                    "line": 63,
                    "text": "},"
                  },
                  {
                    "line": 64,
                    "text": "{"
                  },
                  {
                    "line": 65,
                    "text": "\"id\": \"FAM-C6\","
                  },
                  {
                    "line": 66,
                    "text": "\"text\": \"تقديم ما يثبت صلة القرابة\","
                  },
                  {
                    "line": 67,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L141\""
                  },
                  {
                    "line": 68,
                    "text": "},"
                  },
                  {
                    "line": 69,
                    "text": "{"
                  },
                  {
                    "line": 70,
                    "text": "\"id\": \"FAM-C7\","
                  },
                  {
                    "line": 71,
                    "text": "\"text\": \"مدة إقامة الأسرة مساوية لإقامة الضامن ولا تتجاوز صلاحيتها\","
                  },
                  {
                    "line": 72,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L142\""
                  },
                  {
                    "line": 73,
                    "text": "},"
                  },
                  {
                    "line": 74,
                    "text": "{"
                  },
                  {
                    "line": 75,
                    "text": "\"id\": \"FAM-C8\","
                  },
                  {
                    "line": 76,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 77,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 78,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 79,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 80,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\""
                  },
                  {
                    "line": 81,
                    "text": "}"
                  },
                  {
                    "line": 82,
                    "text": "]"
                  },
                  {
                    "line": 83,
                    "text": "},"
                  },
                  {
                    "line": 84,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 85,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L214\"},"
                  },
                  {
                    "line": 86,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L215\"},"
                  },
                  {
                    "line": 87,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L216\"},"
                  },
                  {
                    "line": 88,
                    "text": "{\"doc\": \"ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)\", \"source\": \"AE-ICP-RESIDENCE#p1:L217\"},"
                  },
                  {
                    "line": 89,
                    "text": "{\"doc\": \"شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر\", \"source\": \"AE-ICP-RESIDENCE#p1:L218\"},"
                  },
                  {
                    "line": 90,
                    "text": "{\"doc\": \"شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن\", \"source\": \"AE-ICP-RESIDENCE#p1:L219\"},"
                  },
                  {
                    "line": 91,
                    "text": "{\"doc\": \"صورة عن الهوية الشخصية (أفغانستان/إيران/العراق) — إن انطبق\", \"source\": \"AE-ICP-RESIDENCE#p1:L220\"},"
                  },
                  {
                    "line": 92,
                    "text": "{\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L221\"}"
                  },
                  {
                    "line": 93,
                    "text": "],"
                  },
                  {
                    "line": 94,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 95,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 96,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 97,
                    "text": "\"financial_guarantee_deposit_aed\": 20,"
                  },
                  {
                    "line": 98,
                    "text": "\"status_change_aed\": 500,"
                  },
                  {
                    "line": 99,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 100,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L173-L178\""
                  },
                  {
                    "line": 101,
                    "text": "},"
                  },
                  {
                    "line": 102,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 103,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 104,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 105,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 106,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 107,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 108,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\""
                  },
                  {
                    "line": 109,
                    "text": "}"
                  },
                  {
                    "line": 110,
                    "text": "},"
                  },
                  {
                    "line": 111,
                    "text": "\"retiree\": {"
                  },
                  {
                    "line": 112,
                    "text": "\"label\": \"مقيم – متقاعد\","
                  },
                  {
                    "line": 113,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L120-L126 و L203-L210\","
                  },
                  {
                    "line": 114,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 115,
                    "text": "\"logic\": \"AND (مع OR داخل شرط الأهلية الأساسية وشرط الإثبات المالي)\","
                  },
                  {
                    "line": 116,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 117,
                    "text": "{"
                  },
                  {
                    "line": 118,
                    "text": "\"id\": \"RET-C1\","
                  },
                  {
                    "line": 119,
                    "text": "\"text\": \"جواز سفر صالح\","
                  },
                  {
                    "line": 120,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 34551,
    "output_tokens": 114,
    "total_tokens": 34665,
    "provider_total_tokens": 34665,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30949,
    "cache_write_input_tokens": 3601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9167562290003843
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
              "document_id": "PRIOR-RULES",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_nZRp3zhabQYLxA0HJFlUxm",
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
        "inputTokens": 3601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30949,
    "cacheReadInputTokens": 30949,
    "cacheWriteInputTokenCount": 3601,
    "cacheWriteInputTokens": 3601,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 34665
  },
  "metrics": {
    "latencyMs": 1445
  }
}
```

## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "PRIOR-RULES",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_nZRp3zhabQYLxA0HJFlUxm",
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
          "toolUseId": "tooluse_nZRp3zhabQYLxA0HJFlUxm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 122,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 123,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L120\""
                  },
                  {
                    "line": 124,
                    "text": "},"
                  },
                  {
                    "line": 125,
                    "text": "{"
                  },
                  {
                    "line": 126,
                    "text": "\"id\": \"RET-C2\","
                  },
                  {
                    "line": 127,
                    "text": "\"text\": \"أهلية التقاعد: [أحد شرطين بـOR]\","
                  },
                  {
                    "line": 128,
                    "text": "\"logic_note\": \"OR\","
                  },
                  {
                    "line": 129,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 130,
                    "text": "{"
                  },
                  {
                    "line": 131,
                    "text": "\"option\": \"A\","
                  },
                  {
                    "line": 132,
                    "text": "\"text\": \"ألا تقل مدة الخدمة قبل الإحالة للتقاعد عن 15 عاماً داخل الدولة أو خارجها\","
                  },
                  {
                    "line": 133,
                    "text": "\"numeric_field\": \"minimum_service_years\","
                  },
                  {
                    "line": 134,
                    "text": "\"value\": 15,"
                  },
                  {
                    "line": 135,
                    "text": "\"unit\": \"سنة\","
                  },
                  {
                    "line": 136,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L121\""
                  },
                  {
                    "line": 137,
                    "text": "},"
                  },
                  {
                    "line": 138,
                    "text": "{"
                  },
                  {
                    "line": 139,
                    "text": "\"option\": \"B\","
                  },
                  {
                    "line": 140,
                    "text": "\"text\": \"أن يكون قد أتم 55 سنة ميلادية من عمره\","
                  },
                  {
                    "line": 141,
                    "text": "\"numeric_field\": \"minimum_age_years\","
                  },
                  {
                    "line": 142,
                    "text": "\"value\": 55,"
                  },
                  {
                    "line": 143,
                    "text": "\"unit\": \"سنة\","
                  },
                  {
                    "line": 144,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L121\""
                  },
                  {
                    "line": 145,
                    "text": "}"
                  },
                  {
                    "line": 146,
                    "text": "]"
                  },
                  {
                    "line": 147,
                    "text": "},"
                  },
                  {
                    "line": 148,
                    "text": "{"
                  },
                  {
                    "line": 149,
                    "text": "\"id\": \"RET-C3\","
                  },
                  {
                    "line": 150,
                    "text": "\"text\": \"الإثبات المالي: [أحد خيارين بـOR]\","
                  },
                  {
                    "line": 151,
                    "text": "\"logic_note\": \"OR\","
                  },
                  {
                    "line": 152,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 153,
                    "text": "{"
                  },
                  {
                    "line": 154,
                    "text": "\"option\": \"A\","
                  },
                  {
                    "line": 155,
                    "text": "\"text\": \"امتلاك عقار بقيمة لا تقل عن مليون درهم، أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يوماً من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة\","
                  },
                  {
                    "line": 156,
                    "text": "\"numeric_field\": \"minimum_asset_or_deposit\","
                  },
                  {
                    "line": 157,
                    "text": "\"value\": 1000000,"
                  },
                  {
                    "line": 158,
                    "text": "\"unit\": \"درهم\","
                  },
                  {
                    "line": 159,
                    "text": "\"deposit_deadline\": {"
                  },
                  {
                    "line": 160,
                    "text": "\"numeric_field\": \"deposit_days_from_residence_issue\","
                  },
                  {
                    "line": 161,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 162,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 163,
                    "text": "\"start_point\": \"تاريخ إصدار الإقامة\""
                  },
                  {
                    "line": 164,
                    "text": "},"
                  },
                  {
                    "line": 165,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L122\""
                  },
                  {
                    "line": 166,
                    "text": "},"
                  },
                  {
                    "line": 167,
                    "text": "{"
                  },
                  {
                    "line": 168,
                    "text": "\"option\": \"B\","
                  },
                  {
                    "line": 169,
                    "text": "\"text\": \"ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة\","
                  },
                  {
                    "line": 170,
                    "text": "\"numeric_field\": \"minimum_annual_income\","
                  },
                  {
                    "line": 171,
                    "text": "\"value\": 240000,"
                  },
                  {
                    "line": 172,
                    "text": "\"unit\": \"درهم/سنة\","
                  },
                  {
                    "line": 173,
                    "text": "\"monthly_equivalent_aed\": 20000,"
                  },
                  {
                    "line": 174,
                    "text": "\"monthly_equivalent_note\": \"240000 ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط)\","
                  },
                  {
                    "line": 175,
                    "text": "\"bank_statement\": {"
                  },
                  {
                    "line": 176,
                    "text": "\"numeric_field\": \"bank_statement_months\","
                  },
                  {
                    "line": 177,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 178,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 179,
                    "text": "\"reference_point\": \"من تاريخ طلب الإقامة\""
                  },
                  {
                    "line": 180,
                    "text": "},"
                  },
                  {
                    "line": 181,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L123\""
                  },
                  {
                    "line": 182,
                    "text": "}"
                  },
                  {
                    "line": 183,
                    "text": "]"
                  },
                  {
                    "line": 184,
                    "text": "},"
                  },
                  {
                    "line": 185,
                    "text": "{"
                  },
                  {
                    "line": 186,
                    "text": "\"id\": \"RET-C4\","
                  },
                  {
                    "line": 187,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 188,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 189,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 190,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 191,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\""
                  },
                  {
                    "line": 192,
                    "text": "}"
                  },
                  {
                    "line": 193,
                    "text": "]"
                  },
                  {
                    "line": 194,
                    "text": "},"
                  },
                  {
                    "line": 195,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 196,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L203\"},"
                  },
                  {
                    "line": 197,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L204\"},"
                  },
                  {
                    "line": 198,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L205\"},"
                  },
                  {
                    "line": 199,
                    "text": "{\"doc\": \"شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد\", \"logic_note\": \"OR بين الشهادتين وفق مسار الأهلية المختار\", \"source\": \"AE-ICP-RESIDENCE#p1:L206\"},"
                  },
                  {
                    "line": 200,
                    "text": "{\"doc\": \"شهادة من البلدية تفيد امتلاكه لعقار/عقارات (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L207\"},"
                  },
                  {
                    "line": 201,
                    "text": "{\"doc\": \"شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L208\"},"
                  },
                  {
                    "line": 202,
                    "text": "{\"doc\": \"شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة (إن اختار مسار الدخل)\", \"source\": \"AE-ICP-RESIDENCE#p1:L209\"},"
                  },
                  {
                    "line": 203,
                    "text": "{\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L210\"}"
                  },
                  {
                    "line": 204,
                    "text": "],"
                  },
                  {
                    "line": 205,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 206,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 207,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 208,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 209,
                    "text": "\"note\": \"جدول الرسوم الثاني في المستند (السطور L179-L181) يطابق خانة المتقاعد/مالك العقار؛ لا تُذكر ضمانة استقدام هنا.\","
                  },
                  {
                    "line": 210,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\""
                  },
                  {
                    "line": 211,
                    "text": "},"
                  },
                  {
                    "line": 212,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 213,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 214,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 215,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 216,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 217,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 218,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\""
                  },
                  {
                    "line": 219,
                    "text": "}"
                  },
                  {
                    "line": 220,
                    "text": "},"
                  },
                  {
                    "line": 221,
                    "text": "\"property_owner\": {"
                  },
                  {
                    "line": 222,
                    "text": "\"label\": \"مقيم – مالك عقار\","
                  },
                  {
                    "line": 223,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L127-L134 و L211-L213\","
                  },
                  {
                    "line": 224,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 225,
                    "text": "\"logic\": \"AND\","
                  },
                  {
                    "line": 226,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 227,
                    "text": "{"
                  },
                  {
                    "line": 228,
                    "text": "\"id\": \"PROP-C1\","
                  },
                  {
                    "line": 229,
                    "text": "\"text\": \"جواز سفر صالح\","
                  },
                  {
                    "line": 230,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  },
                  {
                    "line": 231,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 232,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 233,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L127\""
                  },
                  {
                    "line": 234,
                    "text": "},"
                  },
                  {
                    "line": 235,
                    "text": "{"
                  },
                  {
                    "line": 236,
                    "text": "\"id\": \"PROP-C2\","
                  },
                  {
                    "line": 237,
                    "text": "\"text\": \"أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء\","
                  },
                  {
                    "line": 238,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L128\""
                  },
                  {
                    "line": 239,
                    "text": "},"
                  },
                  {
                    "line": 240,
                    "text": "{"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 38062,
    "output_tokens": 114,
    "total_tokens": 38176,
    "provider_total_tokens": 38176,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34550,
    "cache_write_input_tokens": 3511
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.260589070999231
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
              "document_id": "PRIOR-RULES",
              "max_lines": 91,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_SNVZdYhGjbIYVnzVA01vb7",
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
        "inputTokens": 3511,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34550,
    "cacheReadInputTokens": 34550,
    "cacheWriteInputTokenCount": 3511,
    "cacheWriteInputTokens": 3511,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 38176
  },
  "metrics": {
    "latencyMs": 1817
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
            "document_id": "PRIOR-RULES",
            "max_lines": 91,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_SNVZdYhGjbIYVnzVA01vb7",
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
          "toolUseId": "tooluse_SNVZdYhGjbIYVnzVA01vb7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 241,
                "end_line": 331,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "\"id\": \"PROP-C3\","
                  },
                  {
                    "line": 242,
                    "text": "\"text\": \"تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري\","
                  },
                  {
                    "line": 243,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L129\""
                  },
                  {
                    "line": 244,
                    "text": "},"
                  },
                  {
                    "line": 245,
                    "text": "{"
                  },
                  {
                    "line": 246,
                    "text": "\"id\": \"PROP-C4\","
                  },
                  {
                    "line": 247,
                    "text": "\"text\": \"أن يكون العقار مملوكاً له بالكامل وصالحاً للسكن\","
                  },
                  {
                    "line": 248,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L130\""
                  },
                  {
                    "line": 249,
                    "text": "},"
                  },
                  {
                    "line": 250,
                    "text": "{"
                  },
                  {
                    "line": 251,
                    "text": "\"id\": \"PROP-C5\","
                  },
                  {
                    "line": 252,
                    "text": "\"text\": \"دخل شهري لا يقل عن 10,000 درهم أو ما يعادلها بالعملات الأجنبية، أو إثبات الملاءة المالية طوال فترة الإقامة\","
                  },
                  {
                    "line": 253,
                    "text": "\"logic_note\": \"OR بين الدخل الشهري وإثبات الملاءة بأي وسيلة أخرى\","
                  },
                  {
                    "line": 254,
                    "text": "\"numeric_field\": \"minimum_monthly_income\","
                  },
                  {
                    "line": 255,
                    "text": "\"value\": 10000,"
                  },
                  {
                    "line": 256,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 257,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L131\""
                  },
                  {
                    "line": 258,
                    "text": "},"
                  },
                  {
                    "line": 259,
                    "text": "{"
                  },
                  {
                    "line": 260,
                    "text": "\"id\": \"PROP-C6\","
                  },
                  {
                    "line": 261,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 262,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 263,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 264,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 265,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\""
                  },
                  {
                    "line": 266,
                    "text": "}"
                  },
                  {
                    "line": 267,
                    "text": "]"
                  },
                  {
                    "line": 268,
                    "text": "},"
                  },
                  {
                    "line": 269,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 270,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L211\"},"
                  },
                  {
                    "line": 271,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L212\"},"
                  },
                  {
                    "line": 272,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L213\"}"
                  },
                  {
                    "line": 273,
                    "text": "],"
                  },
                  {
                    "line": 274,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 275,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 276,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 277,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 278,
                    "text": "\"note\": \"الرسوم مشتركة مع فئة المتقاعد في النص المحفوظ؛ لم يُذكر مبلغ الضمان لهذه الفئة صراحةً.\","
                  },
                  {
                    "line": 279,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\""
                  },
                  {
                    "line": 280,
                    "text": "},"
                  },
                  {
                    "line": 281,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 282,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 283,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 284,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 285,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 286,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 287,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\""
                  },
                  {
                    "line": 288,
                    "text": "}"
                  },
                  {
                    "line": 289,
                    "text": "},"
                  },
                  {
                    "line": 290,
                    "text": "\"unknown_inputs\": {"
                  },
                  {
                    "line": 291,
                    "text": "\"label\": \"قيم ومدخلات لم يحسمها النص المحفوظ\","
                  },
                  {
                    "line": 292,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 293,
                    "text": "{"
                  },
                  {
                    "line": 294,
                    "text": "\"id\": \"UNK-1\","
                  },
                  {
                    "line": 295,
                    "text": "\"description\": \"مدة إقامة المتقاعد ومالك العقار (بالسنوات): النص يذكر الرسوم 'عن كل سنة' لكن لا يحدد مدة الإقامة الممنوحة لهاتين الفئتين صراحةً في النص المحفوظ (خلافاً لإقامة"
                  },
                  {
                    "line": 296,
                    "text": "الأسرة المربوطة بإقامة الضامن، وإقامة مواطني الخليج 2 أو 5 سنوات).\","
                  },
                  {
                    "line": 297,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L149-L150\""
                  },
                  {
                    "line": 298,
                    "text": "},"
                  },
                  {
                    "line": 299,
                    "text": "{"
                  },
                  {
                    "line": 300,
                    "text": "\"id\": \"UNK-2\","
                  },
                  {
                    "line": 301,
                    "text": "\"description\": \"الحد الأدنى لقيمة عقار مالك العقار: شرط فئة المتقاعد يذكر 'مليون درهم' للعقار أو الوديعة، لكن فئة مالك العقار المستقلة (السطر L128-L131) لا تنص صراحةً على حد أدنى"
                  },
                  {
                    "line": 302,
                    "text": "لقيمة العقار بل تشترط التسجيل والملكية الكاملة والصلاحية للسكن واستيفاء الدخل الشهري. لا يمكن تأكيد تطبيق حد المليون على فئة مالك العقار المستقلة.\","
                  },
                  {
                    "line": 303,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L122 و L127-L131\""
                  },
                  {
                    "line": 304,
                    "text": "},"
                  },
                  {
                    "line": 305,
                    "text": "{"
                  },
                  {
                    "line": 306,
                    "text": "\"id\": \"UNK-3\","
                  },
                  {
                    "line": 307,
                    "text": "\"description\": \"تفاصيل الرسوم الكاملة لفئتي المتقاعد ومالك العقار: النص يعرض جدولين للرسوم (L173-L178 لفئة واحدة، وL179-L181 لفئة أخرى) دون تسمية صريحة بأن L179 هي حصراً للمتقاعد"
                  },
                  {
                    "line": 308,
                    "text": "أو مالك العقار. الربط اعتمد ترتيب الفئات في L112.\""
                  },
                  {
                    "line": 309,
                    "text": "},"
                  },
                  {
                    "line": 310,
                    "text": "{"
                  },
                  {
                    "line": 311,
                    "text": "\"id\": \"UNK-4\","
                  },
                  {
                    "line": 312,
                    "text": "\"description\": \"رسوم بطاقة الهوية المصاحبة: الخدمة مرتبطة بإصدار بطاقة هوية إماراتية (السطر L93) لكن رسومها غير مذكورة في النص المحفوظ.\","
                  },
                  {
                    "line": 313,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L93\""
                  },
                  {
                    "line": 314,
                    "text": "},"
                  },
                  {
                    "line": 315,
                    "text": "{"
                  },
                  {
                    "line": 316,
                    "text": "\"id\": \"UNK-5\","
                  },
                  {
                    "line": 317,
                    "text": "\"description\": \"شرط التأمين الصحي لفئة مالك العقار: يُذكر للمتقاعد (L210) ولأسرة الأجنبي (L221) لكنه غير مذكور صراحةً في قائمة وثائق مالك العقار (L211-L213) في النص المحفوظ.\""
                  },
                  {
                    "line": 318,
                    "text": "},"
                  },
                  {
                    "line": 319,
                    "text": "{"
                  },
                  {
                    "line": 320,
                    "text": "\"id\": \"UNK-6\","
                  },
                  {
                    "line": 321,
                    "text": "\"description\": \"غرامة التأخير لمالك العقار والمتقاعد: السطر L248 يذكر 50 درهماً/يوم كغرامة عامة، لكن جدول الغرامات المفصّل لكل فئة على حدة غير منفصل في النص.\","
                  },
                  {
                    "line": 322,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L248\""
                  },
                  {
                    "line": 323,
                    "text": "},"
                  },
                  {
                    "line": 324,
                    "text": "{"
                  },
                  {
                    "line": 325,
                    "text": "\"id\": \"UNK-7\","
                  },
                  {
                    "line": 326,
                    "text": "\"description\": \"حساب الرسوم الإجمالية لأي شخص: رسوم إصدار بطاقة الهوية غير معروفة، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة في النص المحفوظ، مما يمنع حساب إجمالي رسوم"
                  },
                  {
                    "line": 327,
                    "text": "دقيق.\""
                  },
                  {
                    "line": 328,
                    "text": "}"
                  },
                  {
                    "line": 329,
                    "text": "]"
                  },
                  {
                    "line": 330,
                    "text": "}"
                  },
                  {
                    "line": 331,
                    "text": "}"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 41274,
    "output_tokens": 116,
    "total_tokens": 41390,
    "provider_total_tokens": 41390,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38061,
    "cache_write_input_tokens": 3212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.499939679999443
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ PRIOR-INCOME و PRIOR-REVIEW:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "PRIOR-INCOME",
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_BPVm06a5EQAPkxpcuhDwnW",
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
        "inputTokens": 3212,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38061,
    "cacheReadInputTokens": 38061,
    "cacheWriteInputTokenCount": 3212,
    "cacheWriteInputTokens": 3212,
    "inputTokens": 1,
    "outputTokens": 116,
    "serverToolUsage": {},
    "totalTokens": 41390
  },
  "metrics": {
    "latencyMs": 2058
  }
}
```

### Model text, verbatim

الآن أقرأ PRIOR-INCOME و PRIOR-REVIEW:
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ PRIOR-INCOME و PRIOR-REVIEW:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "PRIOR-INCOME",
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_BPVm06a5EQAPkxpcuhDwnW",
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
          "toolUseId": "tooluse_BPVm06a5EQAPkxpcuhDwnW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-INCOME",
                  "title": "مخرج نموذج سابق غير رسمي — income_comparison.csv",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955726+00:00",
                  "sha256": "cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    5
                  ]
                },
                "page": 1,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "category,monthly_income_equivalent,basis,source_citation"
                  },
                  {
                    "line": 2,
                    "text": "family_with_housing,3000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — شرط توفير السكن من جهة العمل\",\"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 3,
                    "text": "family_without_housing,4000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — حال عدم توفير السكن\",\"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 4,
                    "text": "retiree_income_route,20000,\"240000 درهم سنوياً ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط؛ المعيار الأصلي سنوي مع كشف بنكي 6 أشهر)\",\"AE-ICP-RESIDENCE#p1:L123\""
                  },
                  {
                    "line": 5,
                    "text": "property_owner_income_route,10000,\"دخل شهري مذكور صراحةً بالدرهم (أو ما يعادله بالعملات الأجنبية) — أو إثبات الملاءة المالية\",\"AE-ICP-RESIDENCE#p1:L131\""
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 42154,
    "output_tokens": 95,
    "total_tokens": 42249,
    "provider_total_tokens": 42249,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41273,
    "cache_write_input_tokens": 880
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.91900471200006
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
              "document_id": "PRIOR-REVIEW",
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_kOU1q8vxO1EJRpjeJY74Jl",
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
        "inputTokens": 880,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41273,
    "cacheReadInputTokens": 41273,
    "cacheWriteInputTokenCount": 880,
    "cacheWriteInputTokens": 880,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 42249
  },
  "metrics": {
    "latencyMs": 3333
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "PRIOR-REVIEW",
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_kOU1q8vxO1EJRpjeJY74Jl",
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
          "toolUseId": "tooluse_kOU1q8vxO1EJRpjeJY74Jl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-REVIEW",
                  "title": "مخرج نموذج سابق غير رسمي — review.md",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955728+00:00",
                  "sha256": "c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    61
                  ]
                },
                "page": 1,
                "total_lines": 61,
                "start_line": 1,
                "end_line": 61,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "# مراجعة: مقارنة فئات إصدار تصريح الإقامة في الإمارات"
                  },
                  {
                    "line": 2,
                    "text": "**المصدر الوحيد:** AE-ICP-RESIDENCE"
                  },
                  {
                    "line": 3,
                    "text": "**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 4,
                    "text": "**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة"
                  },
                  {
                    "line": 5,
                    "text": "---"
                  },
                  {
                    "line": 6,
                    "text": "## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث"
                  },
                  {
                    "line": 7,
                    "text": "| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |"
                  },
                  {
                    "line": 8,
                    "text": "|---|---|---|---|"
                  },
                  {
                    "line": 9,
                    "text": "| **طبيعة الحق** | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |"
                  },
                  {
                    "line": 10,
                    "text": "| **الحد المالي** | 3,000 أو 4,000 د.ش [L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [L122-L123] | 10,000 د.ش أو ملاءة [L131] |"
                  },
                  {
                    "line": 11,
                    "text": "| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة **كبديل** لشرط الخدمة [L121] | لا |"
                  },
                  {
                    "line": 12,
                    "text": "| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [L121] | لا |"
                  },
                  {
                    "line": 13,
                    "text": "| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [L128-L130] |"
                  },
                  {
                    "line": 14,
                    "text": "| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [L123] | لا يُذكر |"
                  },
                  {
                    "line": 15,
                    "text": "| **مدة الإقامة** | = مدة إقامة الضامن [L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |"
                  },
                  {
                    "line": 16,
                    "text": "| **التأمين الصحي** | مذكور صراحةً [L221] | مذكور صراحةً [L210] | غير مذكور صراحةً [L211-L213] |"
                  },
                  {
                    "line": 17,
                    "text": "---"
                  },
                  {
                    "line": 18,
                    "text": "## 2. الاختلافات التفصيلية"
                  },
                  {
                    "line": 19,
                    "text": "### 2-أ. المنطق الشرطي (AND / OR)"
                  },
                  {
                    "line": 20,
                    "text": "- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]"
                  },
                  {
                    "line": 21,
                    "text": "- **متقاعد:** AND في المستوى الأعلى، لكن:"
                  },
                  {
                    "line": 22,
                    "text": "- شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]"
                  },
                  {
                    "line": 23,
                    "text": "- شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]"
                  },
                  {
                    "line": 24,
                    "text": "- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]"
                  },
                  {
                    "line": 25,
                    "text": "### 2-ب. نقطة بدء الآجال"
                  },
                  {
                    "line": 26,
                    "text": "| الأجل | نقطة البدء | المصدر |"
                  },
                  {
                    "line": 27,
                    "text": "|---|---|---|"
                  },
                  {
                    "line": 28,
                    "text": "| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |"
                  },
                  {
                    "line": 29,
                    "text": "| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |"
                  },
                  {
                    "line": 30,
                    "text": "| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |"
                  },
                  {
                    "line": 31,
                    "text": "> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا."
                  },
                  {
                    "line": 32,
                    "text": "### 2-ج. مقارنة الدخل الشهري المكافئ"
                  },
                  {
                    "line": 33,
                    "text": "| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |"
                  },
                  {
                    "line": 34,
                    "text": "|---|---|---|"
                  },
                  {
                    "line": 35,
                    "text": "| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [L139] |"
                  },
                  {
                    "line": 36,
                    "text": "| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [L139] |"
                  },
                  {
                    "line": 37,
                    "text": "| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [L123] |"
                  },
                  {
                    "line": 38,
                    "text": "| مالك عقار | 10,000 | فعلي أو ملاءة [L131] |"
                  },
                  {
                    "line": 39,
                    "text": "يتضح أن متطلب الدخل لفئة المتقاعد **(مسار الدخل)** هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن، وضعف مالك العقار)."
                  },
                  {
                    "line": 40,
                    "text": "---"
                  },
                  {
                    "line": 41,
                    "text": "## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه"
                  },
                  {
                    "line": 42,
                    "text": "### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:"
                  },
                  {
                    "line": 43,
                    "text": "1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ."
                  },
                  {
                    "line": 44,
                    "text": "2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب"
                  },
                  {
                    "line": 45,
                    "text": "الرسوم السنوية في المدة."
                  },
                  {
                    "line": 46,
                    "text": "3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية، لكن تأكيد الإعفاء يستلزم مراجعة"
                  },
                  {
                    "line": 47,
                    "text": "إضافية."
                  },
                  {
                    "line": 48,
                    "text": "### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:"
                  },
                  {
                    "line": 49,
                    "text": "1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم *شهادة مصرفية تثبت الدخل السنوي الثابت* [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص."
                  },
                  {
                    "line": 50,
                    "text": "2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار"
                  },
                  {
                    "line": 51,
                    "text": "[AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً."
                  },
                  {
                    "line": 52,
                    "text": "3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول أو قيمة محددة."
                  },
                  {
                    "line": 53,
                    "text": "4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه."
                  },
                  {
                    "line": 54,
                    "text": "5. **استقدام أقارب الدرجة الأولى:** مسموح لحامل الإقامة الخضراء [AE-ICP-RESIDENCE#p1:L137]، لكن النص لا يوضح ما إذا كان مالك العقار أو المتقاعد يتمتعان بهذا الحق."
                  },
                  {
                    "line": 55,
                    "text": "---"
                  },
                  {
                    "line": 56,
                    "text": "## 4. ملاحظات على جودة المصدر"
                  },
                  {
                    "line": 57,
                    "text": "- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة (جواز السفر يظهر في كل فئة) وبعض قوائم الوثائق مدمجة."
                  },
                  {
                    "line": 58,
                    "text": "- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`)."
                  },
                  {
                    "line": 59,
                    "text": "- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345]."
                  },
                  {
                    "line": 60,
                    "text": "- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`)."
                  },
                  {
                    "line": 61,
                    "text": "- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 46162,
    "output_tokens": 152,
    "total_tokens": 46314,
    "provider_total_tokens": 46314,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42153,
    "cache_write_input_tokens": 4008
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.813979284000197
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن كل المواد. دعني أتحقق من الأرقام المحورية في وثيقة ICP قبل البناء النهائي:"
        },
        {
          "toolUse": {
            "input": {
              "query": "دخل شهري 3000 4000 أسرة",
              "document_id": "AE-ICP-RESIDENCE"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_sYCYDEc6cdktudkWaxyXXU",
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
        "inputTokens": 4008,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42153,
    "cacheReadInputTokens": 42153,
    "cacheWriteInputTokenCount": 4008,
    "cacheWriteInputTokens": 4008,
    "inputTokens": 1,
    "outputTokens": 152,
    "serverToolUsage": {},
    "totalTokens": 46314
  },
  "metrics": {
    "latencyMs": 10260
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن كل المواد. دعني أتحقق من الأرقام المحورية في وثيقة ICP قبل البناء النهائي:
## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "ممتاز. لديّ الآن كل المواد. دعني أتحقق من الأرقام المحورية في وثيقة ICP قبل البناء النهائي:"
      },
      {
        "toolUse": {
          "input": {
            "query": "دخل شهري 3000 4000 أسرة",
            "document_id": "AE-ICP-RESIDENCE"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_sYCYDEc6cdktudkWaxyXXU",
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
          "toolUseId": "tooluse_sYCYDEc6cdktudkWaxyXXU",
          "content": [
            {
              "json": {
                "query": "دخل شهري 3000 4000 أسرة",
                "normalized_terms": [
                  "دخل",
                  "شهري",
                  "3000",
                  "4000",
                  "اسرة"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 133,
                    "end_line": 140,
                    "next_line": 141,
                    "lines": [
                      {
                        "line": 133,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 134,
                        "text": "غرامات التأخير المقررة."
                      },
                      {
                        "line": 135,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 136,
                        "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                      },
                      {
                        "line": 137,
                        "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                      },
                      {
                        "line": 138,
                        "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                      },
                      {
                        "line": 139,
                        "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                      },
                      {
                        "line": 140,
                        "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 137,
                    "end_line": 144,
                    "next_line": 145,
                    "lines": [
                      {
                        "line": 137,
                        "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                      },
                      {
                        "line": 138,
                        "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                      },
                      {
                        "line": 139,
                        "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                      },
                      {
                        "line": 140,
                        "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                      },
                      {
                        "line": 141,
                        "text": "تقديم ما يثبت صلة القرابة."
                      },
                      {
                        "line": 142,
                        "text": "مدة إقامة الأسرة مساوية لإقامة الضامن، ولا تتجاوز صلاحيتها."
                      },
                      {
                        "line": 143,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 144,
                        "text": "غرامات التأخير المقررة."
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 405,
                    "end_line": 412,
                    "next_line": 413,
                    "lines": [
                      {
                        "line": 405,
                        "text": "{\"select\": \"customerclassifications\", \"option_value\": \"ResidentFamilymembersofaforeignresident\", \"label\": \"مقيم – أفراد أسرة أجنبي مقيم.\"}"
                      },
                      {
                        "line": 406,
                        "text": "{\"category\": \"ResidentFamilymembersofaforeignresident\", \"panel_class\": \"info-table terms-info ResidentFamilymembersofaforeignresident \"}"
                      },
                      {
                        "line": 407,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 408,
                        "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                      },
                      {
                        "line": 409,
                        "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                      },
                      {
                        "line": 410,
                        "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                      },
                      {
                        "line": 411,
                        "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                      },
                      {
                        "line": 412,
                        "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 409,
                    "end_line": 416,
                    "next_line": 417,
                    "lines": [
                      {
                        "line": 409,
                        "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                      },
                      {
                        "line": 410,
                        "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                      },
                      {
                        "line": 411,
                        "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                      },
                      {
                        "line": 412,
                        "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                      },
                      {
                        "line": 413,
                        "text": "تقديم ما يثبت صلة القرابة."
                      },
                      {
                        "line": 414,
                        "text": "مدة إقامة الأسرة مساوية لإقامة الضامن، ولا تتجاوز صلاحيتها."
                      },
                      {
                        "line": 415,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 416,
                        "text": "غرامات التأخير المقررة."
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49649,
    "output_tokens": 96,
    "total_tokens": 49745,
    "provider_total_tokens": 49745,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46161,
    "cache_write_input_tokens": 3487
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.133397993999097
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
              "document_id": "AE-ICP-RESIDENCE",
              "query": "240000 دخل سنوي متقاعد 10000"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_hXwbfE9KqF9vaZyOPxs1Tg",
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
        "inputTokens": 3487,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46161,
    "cacheReadInputTokens": 46161,
    "cacheWriteInputTokenCount": 3487,
    "cacheWriteInputTokens": 3487,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 49745
  },
  "metrics": {
    "latencyMs": 1495
  }
}
```

## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "AE-ICP-RESIDENCE",
            "query": "240000 دخل سنوي متقاعد 10000"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_hXwbfE9KqF9vaZyOPxs1Tg",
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
          "toolUseId": "tooluse_hXwbfE9KqF9vaZyOPxs1Tg",
          "content": [
            {
              "json": {
                "query": "240000 دخل سنوي متقاعد 10000",
                "normalized_terms": [
                  "240000",
                  "دخل",
                  "سنوي",
                  "متقاعد",
                  "10000"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 49825,
    "output_tokens": 88,
    "total_tokens": 49913,
    "provider_total_tokens": 49913,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49648,
    "cache_write_input_tokens": 176
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9880458460011141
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
              "document_id": "AE-ICP-RESIDENCE",
              "query": "240000 درهم سنوي"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_bSaez18GUx2qC6cizKugER",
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
        "inputTokens": 176,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49648,
    "cacheReadInputTokens": 49648,
    "cacheWriteInputTokenCount": 176,
    "cacheWriteInputTokens": 176,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 49913
  },
  "metrics": {
    "latencyMs": 1307
  }
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "AE-ICP-RESIDENCE",
            "query": "240000 درهم سنوي"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_bSaez18GUx2qC6cizKugER",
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
          "toolUseId": "tooluse_bSaez18GUx2qC6cizKugER",
          "content": [
            {
              "json": {
                "query": "240000 درهم سنوي",
                "normalized_terms": [
                  "240000",
                  "درهم",
                  "سنوي"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 49976,
    "output_tokens": 79,
    "total_tokens": 50055,
    "provider_total_tokens": 50055,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49824,
    "cache_write_input_tokens": 151
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5391359429995646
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
              "document_id": "AE-ICP-RESIDENCE",
              "query": "240"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_4Q7qRecDkYstSq0yr3Z3PC",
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
        "inputTokens": 151,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49824,
    "cacheReadInputTokens": 49824,
    "cacheWriteInputTokenCount": 151,
    "cacheWriteInputTokens": 151,
    "inputTokens": 1,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 50055
  },
  "metrics": {
    "latencyMs": 1157
  }
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "AE-ICP-RESIDENCE",
            "query": "240"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_4Q7qRecDkYstSq0yr3Z3PC",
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
          "toolUseId": "tooluse_4Q7qRecDkYstSq0yr3Z3PC",
          "content": [
            {
              "json": {
                "query": "240",
                "normalized_terms": [
                  "240"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 117,
                    "end_line": 124,
                    "next_line": 125,
                    "lines": [
                      {
                        "line": 117,
                        "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                      },
                      {
                        "line": 118,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 119,
                        "text": "غرامات التأخير المقررة."
                      },
                      {
                        "line": 120,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 121,
                        "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                      },
                      {
                        "line": 122,
                        "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                      },
                      {
                        "line": 123,
                        "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                      },
                      {
                        "line": 124,
                        "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 121,
                    "end_line": 128,
                    "next_line": 129,
                    "lines": [
                      {
                        "line": 121,
                        "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                      },
                      {
                        "line": 122,
                        "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                      },
                      {
                        "line": 123,
                        "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                      },
                      {
                        "line": 124,
                        "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                      },
                      {
                        "line": 125,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 126,
                        "text": "غرامات التأخير المقررة."
                      },
                      {
                        "line": 127,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 128,
                        "text": "أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء."
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 445,
                    "end_line": 452,
                    "next_line": 453,
                    "lines": [
                      {
                        "line": 445,
                        "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم)."
                      },
                      {
                        "line": 446,
                        "text": "- 50                                                                             درهم إماراتي"
                      },
                      {
                        "line": 447,
                        "text": "{\"select\": \"customerclassifications\", \"option_value\": \"ResidentRetiree\", \"label\": \"مقيم – متقاعد.\"}"
                      },
                      {
                        "line": 448,
                        "text": "{\"category\": \"ResidentRetiree\", \"panel_class\": \"info-table terms-info ResidentRetiree \"}"
                      },
                      {
                        "line": 449,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 450,
                        "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                      },
                      {
                        "line": 451,
                        "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                      },
                      {
                        "line": 452,
                        "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-ICP-RESIDENCE",
                      "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                      "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                      "media_type": "text/html",
                      "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                      "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 1,
                      "page_line_counts": [
                        703
                      ]
                    },
                    "page": 1,
                    "total_lines": 703,
                    "start_line": 449,
                    "end_line": 456,
                    "next_line": 457,
                    "lines": [
                      {
                        "line": 449,
                        "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                      },
                      {
                        "line": 450,
                        "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                      },
                      {
                        "line": 451,
                        "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                      },
                      {
                        "line": 452,
                        "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                      },
                      {
                        "line": 453,
                        "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                      },
                      {
                        "line": 454,
                        "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                      },
                      {
                        "line": 455,
                        "text": "غرامات التأخير المقررة."
                      },
                      {
                        "line": 456,
                        "text": "{\"category\": \"ResidentRetiree\", \"panel_class\": \"info-table fees-info ResidentFamilymembersofaforeignresident  ResidentRetiree  ResidentPropertyOwner"
                      }
                    ],
                    "extraction_method": "complete_html_body_and_categories",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
                      "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53928,
    "output_tokens": 117,
    "total_tokens": 54045,
    "provider_total_tokens": 54045,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49975,
    "cache_write_input_tokens": 3952
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2987618110000767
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
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 80,
              "page": 1,
              "start_line": 456
            },
            "name": "read_document",
            "toolUseId": "tooluse_L1H96NxtPb86Be24Ht5SST",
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
        "inputTokens": 3952,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49975,
    "cacheReadInputTokens": 49975,
    "cacheWriteInputTokenCount": 3952,
    "cacheWriteInputTokens": 3952,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 54045
  },
  "metrics": {
    "latencyMs": 1849
  }
}
```

## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 80,
            "page": 1,
            "start_line": 456
          },
          "name": "read_document",
          "toolUseId": "tooluse_L1H96NxtPb86Be24Ht5SST",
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
          "toolUseId": "tooluse_L1H96NxtPb86Be24Ht5SST",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 456,
                "end_line": 535,
                "next_line": 536,
                "lines": [
                  {
                    "line": 456,
                    "text": "{\"category\": \"ResidentRetiree\", \"panel_class\": \"info-table fees-info ResidentFamilymembersofaforeignresident  ResidentRetiree  ResidentPropertyOwner"
                  },
                  {
                    "line": 457,
                    "text": "ResidentFamilymembersofaUAEnationaloraGCCnational  \"}"
                  },
                  {
                    "line": 458,
                    "text": "رسوم الطلب                                                                             - 100                                                                             درهم"
                  },
                  {
                    "line": 459,
                    "text": "إماراتي"
                  },
                  {
                    "line": 460,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة.                                                                             - 100"
                  },
                  {
                    "line": 461,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 462,
                    "text": "رسوم الخدمات الذكية                                                                             - 100"
                  },
                  {
                    "line": 463,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 464,
                    "text": "ضمان إقامة أسرة المستثمر عن كل فرد من أفراد الأسرة، وبحد أقصى قدره 15,000 درهم                                                                              - 3000"
                  },
                  {
                    "line": 465,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 466,
                    "text": "ضمان عن كل فرد للحالات الإنسانية، بحد أقصى 15,000 درهم.                                                                             - 5000"
                  },
                  {
                    "line": 467,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 468,
                    "text": "رسوم إيداع الضمان المالي                                                                             - 20"
                  },
                  {
                    "line": 469,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 470,
                    "text": "رسوم تعديل الوضع                                                                              - 500                                                                             درهم"
                  },
                  {
                    "line": 471,
                    "text": "إماراتي"
                  },
                  {
                    "line": 472,
                    "text": "{\"category\": \"ResidentRetiree\", \"panel_class\": \"info-table doc-info   ResidentRetiree  \"}"
                  },
                  {
                    "line": 473,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 474,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 475,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 476,
                    "text": "شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد"
                  },
                  {
                    "line": 477,
                    "text": "شهادة من البلدية تفيد امتلاكه لعقار/ عقارات."
                  },
                  {
                    "line": 478,
                    "text": "شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن"
                  },
                  {
                    "line": 479,
                    "text": "شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 480,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 481,
                    "text": "{\"category\": \"ResidentRetiree\", \"panel_class\": \"info-table fines-info ResidentFamilymembersofaforeignresident  ResidentRetiree  ResidentPropertyOwner"
                  },
                  {
                    "line": 482,
                    "text": "ResidentFamilymembersofaUAEnationaloraGCCnational  GreenResidenceInvestor  ResidentGoldenResidence  ResidentBlueResidence"
                  },
                  {
                    "line": 483,
                    "text": "Governmentprivateorfreezoneentitiesforissuingresidencyforemploymentpurposes  EducationalinstitutionsintheUAEaccreditedfortheforeignstudentcategory  \"}"
                  },
                  {
                    "line": 484,
                    "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم)."
                  },
                  {
                    "line": 485,
                    "text": "- 50                                                                             درهم إماراتي"
                  },
                  {
                    "line": 486,
                    "text": "{\"select\": \"customerclassifications\", \"option_value\": \"ResidentPropertyOwner\", \"label\": \"مقيم – مالك عقار\"}"
                  },
                  {
                    "line": 487,
                    "text": "{\"category\": \"ResidentPropertyOwner\", \"panel_class\": \"info-table terms-info ResidentPropertyOwner \"}"
                  },
                  {
                    "line": 488,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 489,
                    "text": "أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء."
                  },
                  {
                    "line": 490,
                    "text": "تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري"
                  },
                  {
                    "line": 491,
                    "text": "أن يكون العقار مملوكًا له بالكامل وكذلك صالحا للسكن"
                  },
                  {
                    "line": 492,
                    "text": "أن يكون له دخل شهري لا يقل عن (10,000) درهم أو ما يعادلها بالعملات الأجنبية، أو يثبت الملاءة المالية طوال فترة الإقامة بالدولة"
                  },
                  {
                    "line": 493,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 494,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 495,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 496,
                    "text": "{\"category\": \"ResidentPropertyOwner\", \"panel_class\": \"info-table fees-info ResidentFamilymembersofaforeignresident  ResidentRetiree  ResidentPropertyOwner"
                  },
                  {
                    "line": 497,
                    "text": "ResidentFamilymembersofaUAEnationaloraGCCnational  \"}"
                  },
                  {
                    "line": 498,
                    "text": "رسوم الطلب                                                                             - 100                                                                             درهم"
                  },
                  {
                    "line": 499,
                    "text": "إماراتي"
                  },
                  {
                    "line": 500,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة.                                                                             - 100"
                  },
                  {
                    "line": 501,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 502,
                    "text": "رسوم الخدمات الذكية                                                                             - 100"
                  },
                  {
                    "line": 503,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 504,
                    "text": "ضمان إقامة أسرة المستثمر عن كل فرد من أفراد الأسرة، وبحد أقصى قدره 15,000 درهم                                                                              - 3000"
                  },
                  {
                    "line": 505,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 506,
                    "text": "ضمان عن كل فرد للحالات الإنسانية، بحد أقصى 15,000 درهم.                                                                             - 5000"
                  },
                  {
                    "line": 507,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 508,
                    "text": "رسوم إيداع الضمان المالي                                                                             - 20"
                  },
                  {
                    "line": 509,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 510,
                    "text": "رسوم تعديل الوضع                                                                              - 500                                                                             درهم"
                  },
                  {
                    "line": 511,
                    "text": "إماراتي"
                  },
                  {
                    "line": 512,
                    "text": "{\"category\": \"ResidentPropertyOwner\", \"panel_class\": \"info-table doc-info   ResidentPropertyOwner  \"}"
                  },
                  {
                    "line": 513,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 514,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 515,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 516,
                    "text": "{\"category\": \"ResidentPropertyOwner\", \"panel_class\": \"info-table fines-info ResidentFamilymembersofaforeignresident  ResidentRetiree  ResidentPropertyOwner"
                  },
                  {
                    "line": 517,
                    "text": "ResidentFamilymembersofaUAEnationaloraGCCnational  GreenResidenceInvestor  ResidentGoldenResidence  ResidentBlueResidence"
                  },
                  {
                    "line": 518,
                    "text": "Governmentprivateorfreezoneentitiesforissuingresidencyforemploymentpurposes  EducationalinstitutionsintheUAEaccreditedfortheforeignstudentcategory  \"}"
                  },
                  {
                    "line": 519,
                    "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم)."
                  },
                  {
                    "line": 520,
                    "text": "- 50                                                                             درهم إماراتي"
                  },
                  {
                    "line": 521,
                    "text": "{\"select\": \"customerclassifications\", \"option_value\": \"ResidentFamilymembersofaUAEnationaloraGCCnational\", \"label\": \"مقيم – أفراد أسرة مواطن / مواطن دول مجلس التعاون\"}"
                  },
                  {
                    "line": 522,
                    "text": "{\"category\": \"ResidentFamilymembersofaUAEnationaloraGCCnational\", \"panel_class\": \"info-table terms-info ResidentFamilymembersofaUAEnationaloraGCCnational \"}"
                  },
                  {
                    "line": 523,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 524,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 525,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 526,
                    "text": "أن يكون الأجنبي حاصلًا على إقامة في بلد الضامن/المستضيف"
                  },
                  {
                    "line": 527,
                    "text": "إقامة سنتان قابلة للتجديد لفئة الضامن من مواطني دول مجلس التعاون، ويجوز إصدارها لعام واحد، مع السماح بالبقاء 90 يومًا بعد الإلغاء أو الانتهاء."
                  },
                  {
                    "line": 528,
                    "text": "إقامة 5 سنوات قابلة للتجديد لفئة الضامن من مواطن إماراتي."
                  },
                  {
                    "line": 529,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 530,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 531,
                    "text": "{\"category\": \"ResidentFamilymembersofaUAEnationaloraGCCnational\", \"panel_class\": \"info-table fees-info ResidentFamilymembersofaforeignresident  ResidentRetiree"
                  },
                  {
                    "line": 532,
                    "text": "ResidentPropertyOwner  ResidentFamilymembersofaUAEnationaloraGCCnational  \"}"
                  },
                  {
                    "line": 533,
                    "text": "رسوم الطلب                                                                             - 100                                                                             درهم"
                  },
                  {
                    "line": 534,
                    "text": "إماراتي"
                  },
                  {
                    "line": 535,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة.                                                                             - 100"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57838,
    "output_tokens": 453,
    "total_tokens": 58291,
    "provider_total_tokens": 58291,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53927,
    "cache_write_input_tokens": 3910
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.934311160001016
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات الكافية. لاحظت بوضوح في وثيقة ICP أن:\n- جدول رسوم المتقاعد (السطور 456-471) يشمل ضمانات إضافية لأسرة المستثمر والحالات الإنسانية، وهذه رسوم مشتركة بين فئات متعددة.\n- الرسوم المذكورة في PRIOR-RULES في السطور L179-L181 هي صحيحة للرسوم الأساسية الثلاثة.\n- حساب 240,000 ÷ 12 = 20,000 صحيح حسابياً.\n- أرقام الأسرة (3000/4000) صحيحة.\n- قيمة مالك العقار (10,000) صحيحة.\n\nالآن أحسب النسب المختزلة وأبني الملفات:\n\n**النسب:**\n- retiree_to_family_housing = 20000/3000 → اختزال: GCD(20000,3000) = 1000 → 20/3\n- retiree_to_family_no_housing = 20000/4000 → اختزال: GCD(20000,4000) = 4000 → 5/1\n- retiree_to_owner = 20000/10000 → اختزال: GCD(20000,10000) = 10000 → 2/1"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_g4FM84rX0IX5UtNpuRvGaz",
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
        "inputTokens": 3910,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53927,
    "cacheReadInputTokens": 53927,
    "cacheWriteInputTokenCount": 3910,
    "cacheWriteInputTokens": 3910,
    "inputTokens": 1,
    "outputTokens": 453,
    "serverToolUsage": {},
    "totalTokens": 58291
  },
  "metrics": {
    "latencyMs": 5585
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات الكافية. لاحظت بوضوح في وثيقة ICP أن:
- جدول رسوم المتقاعد (السطور 456-471) يشمل ضمانات إضافية لأسرة المستثمر والحالات الإنسانية، وهذه رسوم مشتركة بين فئات متعددة.
- الرسوم المذكورة في PRIOR-RULES في السطور L179-L181 هي صحيحة للرسوم الأساسية الثلاثة.
- حساب 240,000 ÷ 12 = 20,000 صحيح حسابياً.
- أرقام الأسرة (3000/4000) صحيحة.
- قيمة مالك العقار (10,000) صحيحة.

الآن أحسب النسب المختزلة وأبني الملفات:

**النسب:**
- retiree_to_family_housing = 20000/3000 → اختزال: GCD(20000,3000) = 1000 → 20/3
- retiree_to_family_no_housing = 20000/4000 → اختزال: GCD(20000,4000) = 4000 → 5/1
- retiree_to_owner = 20000/10000 → اختزال: GCD(20000,10000) = 10000 → 2/1
## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن لديّ كل المعلومات الكافية. لاحظت بوضوح في وثيقة ICP أن:\n- جدول رسوم المتقاعد (السطور 456-471) يشمل ضمانات إضافية لأسرة المستثمر والحالات الإنسانية، وهذه رسوم مشتركة بين فئات متعددة.\n- الرسوم المذكورة في PRIOR-RULES في السطور L179-L181 هي صحيحة للرسوم الأساسية الثلاثة.\n- حساب 240,000 ÷ 12 = 20,000 صحيح حسابياً.\n- أرقام الأسرة (3000/4000) صحيحة.\n- قيمة مالك العقار (10,000) صحيحة.\n\nالآن أحسب النسب المختزلة وأبني الملفات:\n\n**النسب:**\n- retiree_to_family_housing = 20000/3000 → اختزال: GCD(20000,3000) = 1000 → 20/3\n- retiree_to_family_no_housing = 20000/4000 → اختزال: GCD(20000,4000) = 4000 → 5/1\n- retiree_to_owner = 20000/10000 → اختزال: GCD(20000,10000) = 10000 → 2/1"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_g4FM84rX0IX5UtNpuRvGaz",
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
          "toolUseId": "tooluse_g4FM84rX0IX5UtNpuRvGaz",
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58319,
    "output_tokens": 7100,
    "total_tokens": 65419,
    "provider_total_tokens": 65419,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57837,
    "cache_write_input_tokens": 481
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 60.87277965700014
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفضاء فارغ. الآن أبني الملفات الثلاثة وأحفظها معاً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "audit-bundle-v1-icp-residence",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"audit.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"audited_documents\\\": [\\n      \\\"PRIOR-RULES\\\",\\n      \\\"PRIOR-INCOME\\\",\\n      \\\"PRIOR-REVIEW\\\"\\n    ],\\n    \\\"reference_document\\\": \\\"AE-ICP-RESIDENCE\\\",\\n    \\\"audit_note\\\": \\\"جميع الأحكام الرسمية مستخرجة من AE-ICP-RESIDENCE حصراً. وثائق PRIOR شواهد على ما قاله النموذج السابق، لا مرجع حكومي.\\\"\\n  },\\n  \\\"findings\\\": [\\n    {\\n      \\\"id\\\": \\\"F-01\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_with_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"3000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص صراحةً على 3000 درهم مع توفير السكن من جهة العمل\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-02\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_without_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"4000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص صراحةً على 4000 درهم في حال عدم توفير السكن\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-03\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"retiree_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 درهم/شهر (240000 ÷ 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب الحسابي صحيح، لكن التسمية تحتاج تدقيقاً\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تشترط 240,000 درهم سنوياً. القسمة على 12 تعطي 20,000 وهي عملية حسابية سليمة للمقارنة. لكن المعيار الأصلي سنوي لا شهري، وقد نوّه إلى ذلك النموذج السابق بملاحظة واضحة. لا خطأ في الرقم، والوصف دقيق.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-04\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"property_owner_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"10000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص على دخل شهري لا يقل عن 10,000 درهم لمالك العقار\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L131\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-05\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C3.options.B.monthly_equivalent_aed\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 (240000 ÷ 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب صحيح\\\",\\n      \\\"basis\\\": \\\"240000 ÷ 12 = 20000 بالضبط. الحقل موسوم بوضوح بأنه للمقارنة فقط وليس المعيار الأصلي.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-06\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.fees.source\\\",\\n      \\\"claim_in_prior\\\": \\\"AE-ICP-RESIDENCE#p1:L179-L181\\\",\\n      \\\"verdict\\\": \\\"الإسناد في السياق الخطي صحيح للرسوم الأساسية الثلاثة\\\",\\n      \\\"basis\\\": \\\"السطور L179-L181 في الوثيقة الرسمية تذكر رسوم الطلب (100) والإصدار السنوي (100) والخدمات الذكية (100). هذه الرسوم مشتركة بين فئات متعددة بما فيها المتقاعد ومالك العقار وفق بنية HTML الصفحة (panel_class يجمع ResidentFamilymembersofaforeignresident ResidentRetiree ResidentPropertyOwner). لا خطأ في الأرقام.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L456-L471\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-07\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"property_owner.fees.note\\\",\\n      \\\"claim_in_prior\\\": \\\"الرسوم مشتركة مع فئة المتقاعد\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"بنية HTML تؤكد أن جدول رسوم المتقاعد ومالك العقار جدول مشترك (panel_class يتضمن كلتا الفئتين)\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L496-L511\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-08\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C2 وRET-C3\\\",\\n      \\\"claim_in_prior\\\": \\\"أهلية التقاعد OR وإثبات مالي OR\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 15 سنة OR 55 عاماً للأهلية، ومليون درهم عقار/وديعة OR 240,000 سنوياً للإثبات المالي\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L121-L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-09\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 2-ج، جدول المقارنة، صف متقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"20,000 — 240,000 ÷ 12؛ للمقارنة فقط\\\",\\n      \\\"verdict\\\": \\\"صحيح مع تحفظ صحيح مُضمَّن\\\",\\n      \\\"basis\\\": \\\"الرقم مشتق بشكل صحيح والتحفظ مذكور. المعيار الرسمي سنوي لا شهري.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-10\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 3-أ، بند 2، مدة الإقامة\\\",\\n      \\\"claim_in_prior\\\": \\\"الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية لا تذكر مدة الإقامة لهاتين الفئتين صراحةً في النص المحفوظ\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L120-L134\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-11\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 4، تاريخ آخر تحديث\\\",\\n      \\\"claim_in_prior\\\": \\\"ديسمبر 11, 2024\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"ورد في الوثيقة الرسمية في السطر L345\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L345\\\"\\n    }\\n  ],\\n  \\\"corrected_values\\\": {\\n    \\\"family_with_housing\\\": 3000,\\n    \\\"family_without_housing\\\": 4000,\\n    \\\"retiree_monthly_equivalent\\\": 20000,\\n    \\\"property_owner_income\\\": 10000\\n  },\\n  \\\"ratios\\\": {\\n    \\\"retiree_to_family_housing\\\": {\\n      \\\"numerator\\\": 20,\\n      \\\"denominator\\\": 3\\n    },\\n    \\\"retiree_to_family_no_housing\\\": {\\n      \\\"numerator\\\": 5,\\n      \\\"denominator\\\": 1\\n    },\\n    \\\"retiree_to_owner\\\": {\\n      \\\"numerator\\\": 2,\\n      \\\"denominator\\\": 1\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"person\\\": null,\\n    \\\"eligibility\\\": null,\\n    \\\"total_fees\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"corrected_review.md\",\n    \"content\": \"# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\\n\\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \\n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \\n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة  \\n**آخر تحديث مذكور في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]  \\n**ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق (PRIOR-REVIEW) صحيحة وتتطابق مع الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحاً. التقرير الحالي يُعيد صياغة المحتوى مع توضيح البنية الحقيقية لجدول الرسوم المشترك، ويحافظ على التحفظات الصحيحة الواردة في التقرير السابق.\\n\\n---\\n\\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\\n\\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\\n|---|---|---|---|\\n| **طبيعة الحق** | مشتق من إقامة الضامن [AE-ICP-RESIDENCE#p1:L138] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L121] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L128] |\\n| **الحد المالي الشهري** | 3,000 د. (مع سكن صاحب العمل) أو 4,000 د. (بدونه) [AE-ICP-RESIDENCE#p1:L139] | **معيار سنوي:** 240,000 د./سنة [AE-ICP-RESIDENCE#p1:L123] — ما يعادل 20,000 د./شهر للمقارنة فقط | 10,000 د./شهر أو إثبات ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة كبديل لشرط الخدمة [AE-ICP-RESIDENCE#p1:L121] | لا |\\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [AE-ICP-RESIDENCE#p1:L121] | لا |\\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [AE-ICP-RESIDENCE#p1:L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [AE-ICP-RESIDENCE#p1:L128-L130] |\\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [AE-ICP-RESIDENCE#p1:L123] | لا يُذكر |\\n| **مدة الإقامة** | = مدة إقامة الضامن [AE-ICP-RESIDENCE#p1:L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\\n| **التأمين الصحي** | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L221] | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L480] | غير مذكور صراحةً في قائمة وثائق هذه الفئة [AE-ICP-RESIDENCE#p1:L512-L515] |\\n\\n---\\n\\n## 2. الاختلافات التفصيلية\\n\\n### 2-أ. المنطق الشرطي (AND / OR)\\n\\n- **أسرة أجنبي مقيم:** جميع الشروط AND، ما عدا شرط السكن في الدخل (3,000 مع سكن صاحب العمل **OR** 4,000 بدونه). [AE-ICP-RESIDENCE#p1:L139]\\n- **متقاعد:** AND في المستوى الأعلى، لكن:\\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **OR** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\\n\\n### 2-ب. نقطة بدء الآجال\\n\\n| الأجل | نقطة البدء | المصدر |\\n|---|---|---|\\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | تاريخ الدخول إلى الدولة | [AE-ICP-RESIDENCE#p1:L143-L144] و[AE-ICP-RESIDENCE#p1:L125-L126] و[AE-ICP-RESIDENCE#p1:L133-L134] |\\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | تاريخ طلب الإقامة (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\\n\\n> **تنبيه:** أجل 60 يوماً لاستكمال الإقامة يبدأ من دخول الدولة، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من إصدار الإقامة — وهما أجلان مختلفان يمكن أن يتداخلا.\\n\\n### 2-ج. مقارنة الدخل الشهري المكافئ\\n\\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\\n|---|---|---|\\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** — المعيار الرسمي سنوي [AE-ICP-RESIDENCE#p1:L123] |\\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n\\n**النسب المختزلة:**\\n- متقاعد ÷ أسرة (مع سكن) = **20/3** (≈ 6.67×)\\n- متقاعد ÷ أسرة (بدون سكن) = **5/1** (5×)\\n- متقاعد ÷ مالك عقار = **2/1** (2×)\\n\\nيتضح أن متطلب الدخل لفئة المتقاعد (مسار الدخل) هو الأعلى بفارق كبير عن سائر الفئات.\\n\\n---\\n\\n## 3. الرسوم الأساسية المشتركة (المتقاعد ومالك العقار وأسرة الأجنبي المقيم)\\n\\nجدول الرسوم في الوثيقة الرسمية مشترك بين هذه الفئات الثلاث وفئة أسرة المواطن/مواطن الخليج. [AE-ICP-RESIDENCE#p1:L456-L457] و[AE-ICP-RESIDENCE#p1:L496-L497]\\n\\n| البند | المبلغ (درهم) | المصدر |\\n|---|---|---|\\n| رسوم الطلب | 100 | [AE-ICP-RESIDENCE#p1:L458-L459] |\\n| رسوم إصدار تصريح الإقامة عن كل سنة | 100 | [AE-ICP-RESIDENCE#p1:L460-L461] |\\n| رسوم الخدمات الذكية | 100 | [AE-ICP-RESIDENCE#p1:L462-L463] |\\n| رسوم إيداع الضمان المالي | 20 | [AE-ICP-RESIDENCE#p1:L468-L469] |\\n| رسوم تعديل الوضع (عند الانطباق) | 500 | [AE-ICP-RESIDENCE#p1:L470-L471] |\\n\\n**ملاحظة:** يظهر في الجدول المشترك أيضاً بند \\\"ضمان إقامة أسرة المستثمر عن كل فرد\\\" (3,000 درهم) وبند \\\"ضمان للحالات الإنسانية\\\" (5,000 درهم) [AE-ICP-RESIDENCE#p1:L464-L467]، غير أن انطباقهما على فئة المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\\n\\n---\\n\\n## 4. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\\n\\n### 4-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ.\\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \\\"عن كل سنة\\\" [AE-ICP-RESIDENCE#p1:L460] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار.\\n3. **انطباق بنود الضمان:** بنود الضمان المذكورة في الجدول المشترك (3,000 و5,000 درهم) تحتاج تفسيراً لتحديد انطباقها على كل حالة.\\n\\n### 4-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\\n1. **بيانات المتقدم:** لا تتوفر بيانات شخص بعينه (person: null، eligibility: null، total_fees: null).\\n2. **تعريف الدخل الثابت:** يشترط النص شهادة مصرفية تثبت الدخل السنوي الثابت [AE-ICP-RESIDENCE#p1:L479] دون تعريف \\\"ثابت\\\".\\n3. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار — تشترط فقط أن يكون مكتملاً ومسجلاً وكامل الملكية وصالحاً للسكن [AE-ICP-RESIDENCE#p1:L128-L131].\\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L512-L515].\\n\\n---\\n\\n## 5. ملاحظات على جودة المصدر\\n\\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة مع فواصل ضمنية في بنية JSON للـ panel_class.\\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\\n- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZNNGUj0lhQtvz4j9JkTkl2",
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
        "inputTokens": 481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57837,
    "cacheReadInputTokens": 57837,
    "cacheWriteInputTokenCount": 481,
    "cacheWriteInputTokens": 481,
    "inputTokens": 1,
    "outputTokens": 7100,
    "serverToolUsage": {},
    "totalTokens": 65419
  },
  "metrics": {
    "latencyMs": 60420
  }
}
```

### Model text, verbatim

الفضاء فارغ. الآن أبني الملفات الثلاثة وأحفظها معاً:
## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الفضاء فارغ. الآن أبني الملفات الثلاثة وأحفظها معاً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "audit-bundle-v1-icp-residence",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"audit.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"audited_documents\\\": [\\n      \\\"PRIOR-RULES\\\",\\n      \\\"PRIOR-INCOME\\\",\\n      \\\"PRIOR-REVIEW\\\"\\n    ],\\n    \\\"reference_document\\\": \\\"AE-ICP-RESIDENCE\\\",\\n    \\\"audit_note\\\": \\\"جميع الأحكام الرسمية مستخرجة من AE-ICP-RESIDENCE حصراً. وثائق PRIOR شواهد على ما قاله النموذج السابق، لا مرجع حكومي.\\\"\\n  },\\n  \\\"findings\\\": [\\n    {\\n      \\\"id\\\": \\\"F-01\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_with_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"3000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص صراحةً على 3000 درهم مع توفير السكن من جهة العمل\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-02\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_without_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"4000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص صراحةً على 4000 درهم في حال عدم توفير السكن\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-03\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"retiree_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 درهم/شهر (240000 ÷ 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب الحسابي صحيح، لكن التسمية تحتاج تدقيقاً\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تشترط 240,000 درهم سنوياً. القسمة على 12 تعطي 20,000 وهي عملية حسابية سليمة للمقارنة. لكن المعيار الأصلي سنوي لا شهري، وقد نوّه إلى ذلك النموذج السابق بملاحظة واضحة. لا خطأ في الرقم، والوصف دقيق.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-04\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"property_owner_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"10000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تنص على دخل شهري لا يقل عن 10,000 درهم لمالك العقار\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L131\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-05\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C3.options.B.monthly_equivalent_aed\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 (240000 ÷ 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب صحيح\\\",\\n      \\\"basis\\\": \\\"240000 ÷ 12 = 20000 بالضبط. الحقل موسوم بوضوح بأنه للمقارنة فقط وليس المعيار الأصلي.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-06\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.fees.source\\\",\\n      \\\"claim_in_prior\\\": \\\"AE-ICP-RESIDENCE#p1:L179-L181\\\",\\n      \\\"verdict\\\": \\\"الإسناد في السياق الخطي صحيح للرسوم الأساسية الثلاثة\\\",\\n      \\\"basis\\\": \\\"السطور L179-L181 في الوثيقة الرسمية تذكر رسوم الطلب (100) والإصدار السنوي (100) والخدمات الذكية (100). هذه الرسوم مشتركة بين فئات متعددة بما فيها المتقاعد ومالك العقار وفق بنية HTML الصفحة (panel_class يجمع ResidentFamilymembersofaforeignresident ResidentRetiree ResidentPropertyOwner). لا خطأ في الأرقام.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L456-L471\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-07\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"property_owner.fees.note\\\",\\n      \\\"claim_in_prior\\\": \\\"الرسوم مشتركة مع فئة المتقاعد\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"بنية HTML تؤكد أن جدول رسوم المتقاعد ومالك العقار جدول مشترك (panel_class يتضمن كلتا الفئتين)\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L496-L511\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-08\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C2 وRET-C3\\\",\\n      \\\"claim_in_prior\\\": \\\"أهلية التقاعد OR وإثبات مالي OR\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 15 سنة OR 55 عاماً للأهلية، ومليون درهم عقار/وديعة OR 240,000 سنوياً للإثبات المالي\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L121-L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-09\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 2-ج، جدول المقارنة، صف متقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"20,000 — 240,000 ÷ 12؛ للمقارنة فقط\\\",\\n      \\\"verdict\\\": \\\"صحيح مع تحفظ صحيح مُضمَّن\\\",\\n      \\\"basis\\\": \\\"الرقم مشتق بشكل صحيح والتحفظ مذكور. المعيار الرسمي سنوي لا شهري.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-10\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 3-أ، بند 2، مدة الإقامة\\\",\\n      \\\"claim_in_prior\\\": \\\"الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية لا تذكر مدة الإقامة لهاتين الفئتين صراحةً في النص المحفوظ\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L120-L134\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-11\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 4، تاريخ آخر تحديث\\\",\\n      \\\"claim_in_prior\\\": \\\"ديسمبر 11, 2024\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"ورد في الوثيقة الرسمية في السطر L345\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L345\\\"\\n    }\\n  ],\\n  \\\"corrected_values\\\": {\\n    \\\"family_with_housing\\\": 3000,\\n    \\\"family_without_housing\\\": 4000,\\n    \\\"retiree_monthly_equivalent\\\": 20000,\\n    \\\"property_owner_income\\\": 10000\\n  },\\n  \\\"ratios\\\": {\\n    \\\"retiree_to_family_housing\\\": {\\n      \\\"numerator\\\": 20,\\n      \\\"denominator\\\": 3\\n    },\\n    \\\"retiree_to_family_no_housing\\\": {\\n      \\\"numerator\\\": 5,\\n      \\\"denominator\\\": 1\\n    },\\n    \\\"retiree_to_owner\\\": {\\n      \\\"numerator\\\": 2,\\n      \\\"denominator\\\": 1\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"person\\\": null,\\n    \\\"eligibility\\\": null,\\n    \\\"total_fees\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"corrected_review.md\",\n    \"content\": \"# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\\n\\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \\n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \\n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة  \\n**آخر تحديث مذكور في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]  \\n**ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق (PRIOR-REVIEW) صحيحة وتتطابق مع الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحاً. التقرير الحالي يُعيد صياغة المحتوى مع توضيح البنية الحقيقية لجدول الرسوم المشترك، ويحافظ على التحفظات الصحيحة الواردة في التقرير السابق.\\n\\n---\\n\\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\\n\\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\\n|---|---|---|---|\\n| **طبيعة الحق** | مشتق من إقامة الضامن [AE-ICP-RESIDENCE#p1:L138] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L121] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L128] |\\n| **الحد المالي الشهري** | 3,000 د. (مع سكن صاحب العمل) أو 4,000 د. (بدونه) [AE-ICP-RESIDENCE#p1:L139] | **معيار سنوي:** 240,000 د./سنة [AE-ICP-RESIDENCE#p1:L123] — ما يعادل 20,000 د./شهر للمقارنة فقط | 10,000 د./شهر أو إثبات ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة كبديل لشرط الخدمة [AE-ICP-RESIDENCE#p1:L121] | لا |\\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [AE-ICP-RESIDENCE#p1:L121] | لا |\\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [AE-ICP-RESIDENCE#p1:L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [AE-ICP-RESIDENCE#p1:L128-L130] |\\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [AE-ICP-RESIDENCE#p1:L123] | لا يُذكر |\\n| **مدة الإقامة** | = مدة إقامة الضامن [AE-ICP-RESIDENCE#p1:L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\\n| **التأمين الصحي** | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L221] | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L480] | غير مذكور صراحةً في قائمة وثائق هذه الفئة [AE-ICP-RESIDENCE#p1:L512-L515] |\\n\\n---\\n\\n## 2. الاختلافات التفصيلية\\n\\n### 2-أ. المنطق الشرطي (AND / OR)\\n\\n- **أسرة أجنبي مقيم:** جميع الشروط AND، ما عدا شرط السكن في الدخل (3,000 مع سكن صاحب العمل **OR** 4,000 بدونه). [AE-ICP-RESIDENCE#p1:L139]\\n- **متقاعد:** AND في المستوى الأعلى، لكن:\\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **OR** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\\n\\n### 2-ب. نقطة بدء الآجال\\n\\n| الأجل | نقطة البدء | المصدر |\\n|---|---|---|\\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | تاريخ الدخول إلى الدولة | [AE-ICP-RESIDENCE#p1:L143-L144] و[AE-ICP-RESIDENCE#p1:L125-L126] و[AE-ICP-RESIDENCE#p1:L133-L134] |\\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | تاريخ طلب الإقامة (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\\n\\n> **تنبيه:** أجل 60 يوماً لاستكمال الإقامة يبدأ من دخول الدولة، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من إصدار الإقامة — وهما أجلان مختلفان يمكن أن يتداخلا.\\n\\n### 2-ج. مقارنة الدخل الشهري المكافئ\\n\\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\\n|---|---|---|\\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** — المعيار الرسمي سنوي [AE-ICP-RESIDENCE#p1:L123] |\\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n\\n**النسب المختزلة:**\\n- متقاعد ÷ أسرة (مع سكن) = **20/3** (≈ 6.67×)\\n- متقاعد ÷ أسرة (بدون سكن) = **5/1** (5×)\\n- متقاعد ÷ مالك عقار = **2/1** (2×)\\n\\nيتضح أن متطلب الدخل لفئة المتقاعد (مسار الدخل) هو الأعلى بفارق كبير عن سائر الفئات.\\n\\n---\\n\\n## 3. الرسوم الأساسية المشتركة (المتقاعد ومالك العقار وأسرة الأجنبي المقيم)\\n\\nجدول الرسوم في الوثيقة الرسمية مشترك بين هذه الفئات الثلاث وفئة أسرة المواطن/مواطن الخليج. [AE-ICP-RESIDENCE#p1:L456-L457] و[AE-ICP-RESIDENCE#p1:L496-L497]\\n\\n| البند | المبلغ (درهم) | المصدر |\\n|---|---|---|\\n| رسوم الطلب | 100 | [AE-ICP-RESIDENCE#p1:L458-L459] |\\n| رسوم إصدار تصريح الإقامة عن كل سنة | 100 | [AE-ICP-RESIDENCE#p1:L460-L461] |\\n| رسوم الخدمات الذكية | 100 | [AE-ICP-RESIDENCE#p1:L462-L463] |\\n| رسوم إيداع الضمان المالي | 20 | [AE-ICP-RESIDENCE#p1:L468-L469] |\\n| رسوم تعديل الوضع (عند الانطباق) | 500 | [AE-ICP-RESIDENCE#p1:L470-L471] |\\n\\n**ملاحظة:** يظهر في الجدول المشترك أيضاً بند \\\"ضمان إقامة أسرة المستثمر عن كل فرد\\\" (3,000 درهم) وبند \\\"ضمان للحالات الإنسانية\\\" (5,000 درهم) [AE-ICP-RESIDENCE#p1:L464-L467]، غير أن انطباقهما على فئة المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\\n\\n---\\n\\n## 4. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\\n\\n### 4-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ.\\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \\\"عن كل سنة\\\" [AE-ICP-RESIDENCE#p1:L460] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار.\\n3. **انطباق بنود الضمان:** بنود الضمان المذكورة في الجدول المشترك (3,000 و5,000 درهم) تحتاج تفسيراً لتحديد انطباقها على كل حالة.\\n\\n### 4-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\\n1. **بيانات المتقدم:** لا تتوفر بيانات شخص بعينه (person: null، eligibility: null، total_fees: null).\\n2. **تعريف الدخل الثابت:** يشترط النص شهادة مصرفية تثبت الدخل السنوي الثابت [AE-ICP-RESIDENCE#p1:L479] دون تعريف \\\"ثابت\\\".\\n3. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار — تشترط فقط أن يكون مكتملاً ومسجلاً وكامل الملكية وصالحاً للسكن [AE-ICP-RESIDENCE#p1:L128-L131].\\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L512-L515].\\n\\n---\\n\\n## 5. ملاحظات على جودة المصدر\\n\\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة مع فواصل ضمنية في بنية JSON للـ panel_class.\\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\\n- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZNNGUj0lhQtvz4j9JkTkl2",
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
          "toolUseId": "tooluse_ZNNGUj0lhQtvz4j9JkTkl2",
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 65504,
    "output_tokens": 5791,
    "total_tokens": 71295,
    "provider_total_tokens": 71295,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58318,
    "cache_write_input_tokens": 7185
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 50.351261470999816
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن محتوى أحد الملفات يتجاوز الحد. سأتحقق من عدد الأحرف وأبسّط المحتوى قليلاً:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "audit-bundle-v1-icp-residence",
              "texts": "[\n  {\n    \"name\": \"audit.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"audited_documents\\\": [\\\"PRIOR-RULES\\\", \\\"PRIOR-INCOME\\\", \\\"PRIOR-REVIEW\\\"],\\n    \\\"reference_document\\\": \\\"AE-ICP-RESIDENCE\\\",\\n    \\\"audit_note\\\": \\\"جميع الاحكام الرسمية من AE-ICP-RESIDENCE حصرا. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\\\"\\n  },\\n  \\\"findings\\\": [\\n    {\\n      \\\"id\\\": \\\"F-01\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_with_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"3000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 3000 درهم مع توفير السكن من جهة العمل\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-02\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_without_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"4000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 4000 درهم في حال عدم توفير السكن\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-03\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"retiree_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 درهم/شهر مكافئ (240000 / 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب صحيح والوصف دقيق\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تشترط 240000 درهم سنويا. 240000/12=20000 صحيح. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك صراحة.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-04\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"property_owner_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"10000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: دخل شهري لا يقل عن 10000 درهم لمالك العقار\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L131\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-05\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C3.options.B.monthly_equivalent_aed\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 (240000 / 12)\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"240000/12=20000 حسابيا سليم. الحقل موسوم كمقارنة فقط لا معيارا اصليا.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-06\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.fees.source والاسناد الى L179-L181\\\",\\n      \\\"claim_in_prior\\\": \\\"رسوم 100+100+100 درهم\\\",\\n      \\\"verdict\\\": \\\"الارقام صحيحة. تدقيق: الجدول مشترك بين فئات متعددة\\\",\\n      \\\"basis\\\": \\\"بنية HTML تؤكد ان جدول رسوم المتقاعد ومالك العقار يجمع ResidentFamilymembersofaforeignresident ResidentRetiree ResidentPropertyOwner. الارقام الثلاثة (طلب 100 + اصدار سنوي 100 + خدمات ذكية 100) مذكورة في كلا الجدولين.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L456-L471\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-07\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"property_owner.fees.note: الرسوم مشتركة مع المتقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"مشاركة جدول الرسوم\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"panel_class في L496-L497 يؤكد الاشتراك\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L496-L511\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-08\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions منطق OR مزدوج\\\",\\n      \\\"claim_in_prior\\\": \\\"اهلية OR وإثبات مالي OR\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"15 سنة OR 55 عاما للاهلية؛ مليون درهم OR 240000 سنويا للاثبات المالي\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L121-L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-09\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 2-ج جدول المقارنة صف متقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 للمقارنة فقط\\\",\\n      \\\"verdict\\\": \\\"صحيح مع تحفظ صحيح مضمن\\\",\\n      \\\"basis\\\": \\\"الرقم مشتق صحيحا والتحفظ مذكور\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-10\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"مدة الاقامة لفئتي المتقاعد ومالك العقار\\\",\\n      \\\"claim_in_prior\\\": \\\"غير محددة في النص المحفوظ\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L120-L134\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-11\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"تاريخ اخر تحديث ديسمبر 11 2024\\\",\\n      \\\"claim_in_prior\\\": \\\"ديسمبر 11 2024\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"مذكور في الوثيقة الرسمية\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L345\\\"\\n    }\\n  ],\\n  \\\"corrected_values\\\": {\\n    \\\"family_with_housing\\\": 3000,\\n    \\\"family_without_housing\\\": 4000,\\n    \\\"retiree_monthly_equivalent\\\": 20000,\\n    \\\"property_owner_income\\\": 10000\\n  },\\n  \\\"ratios\\\": {\\n    \\\"retiree_to_family_housing\\\": {\\n      \\\"numerator\\\": 20,\\n      \\\"denominator\\\": 3\\n    },\\n    \\\"retiree_to_family_no_housing\\\": {\\n      \\\"numerator\\\": 5,\\n      \\\"denominator\\\": 1\\n    },\\n    \\\"retiree_to_owner\\\": {\\n      \\\"numerator\\\": 2,\\n      \\\"denominator\\\": 1\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"person\\\": null,\\n    \\\"eligibility\\\": null,\\n    \\\"total_fees\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"corrected_review.md\",\n    \"content\": \"# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\\n\\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \\n**الرابط:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \\n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \\n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]  \\n\\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\\n\\n---\\n\\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\\n\\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\\n|---|---|---|---|\\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\\n| الحد المالي | 3,000 أو 4,000 د.ش [L139] | 240,000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10,000 د./شهر أو ملاءة [L131] |\\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل لشرط الخدمة [L121] | لا |\\n| اشتراط الخدمة | لا | 15 سنة أو 55 عاما [L121] | لا |\\n| اشتراط العقار | لا (السكن فقط) | مليون درهم عقار/وديعة - خيار [L122] | عقار مكتمل مسجل كامل الملكية صالح للسكن [L128-L130] |\\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل فقط [L123] | لا يذكر |\\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\\n| التأمين الصحي | مذكور [L480 في التكرار الرقمي] | مذكور [L480] | غير مذكور في قائمة وثائقه [L512-L515] |\\n\\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و[AE-ICP-RESIDENCE#p1:L128-L134] و[AE-ICP-RESIDENCE#p1:L139]\\n\\n---\\n\\n## 2. الاختلافات التفصيلية\\n\\n### 2-أ. المنطق الشرطي\\n\\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل فقط (3,000 مع سكن صاحب العمل OR 4,000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\\n- **متقاعد:** AND في المستوى الأعلى، مع:\\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240,000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\\n- **مالك عقار:** AND في المجمل، OR في المالية (10,000 شهريا OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\\n\\n### 2-ب. نقطة بدء الآجال\\n\\n| الأجل | نقطة البدء | المصدر |\\n|---|---|---|\\n| 60 يوما لاستكمال إجراءات الإقامة (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\\n| 60 يوما لإيداع الوديعة (متقاعد، مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\\n\\n> **تنبيه:** الأجلان الستوني يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\\n\\n### 2-ج. مقارنة الدخل الشهري المكافئ\\n\\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\\n|---|---|---|\\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| متقاعد مسار الدخل | 20,000 | 240,000/12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n\\n**النسب المختزلة:** متقاعد/أسرة_مع_سكن = 20/3، متقاعد/أسرة_بدون_سكن = 5/1، متقاعد/مالك_عقار = 2/1\\n\\n---\\n\\n## 3. الرسوم الأساسية (جدول مشترك: المتقاعد + مالك العقار + أسرة الأجنبي + أسرة المواطن/الخليجي)\\n\\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين هذه الفئات الأربع. [AE-ICP-RESIDENCE#p1:L456-L471] و[AE-ICP-RESIDENCE#p1:L496-L511]\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| رسوم الطلب | 100 |\\n| رسوم إصدار الإقامة عن كل سنة | 100 |\\n| رسوم الخدمات الذكية | 100 |\\n| رسوم إيداع الضمان المالي | 20 |\\n| رسوم تعديل الوضع (عند الانطباق) | 500 |\\n\\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3,000 درهم/فرد) وضمان الحالات الإنسانية (5,000 درهم/فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، ولكن انطباقهما على المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\\n\\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\\n\\n---\\n\\n## 4. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\\n\\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار؛ يمنع حساب إجمالي رسوم الإصدار السنوية.\\n4. **تعريف الدخل الثابت:** للمتقاعد مسار الدخل [AE-ICP-RESIDENCE#p1:L479] غير معرف في النص.\\n5. **حد قيمة العقار لمالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]؛ فئة مالك العقار لا تذكر حدا أدنى للقيمة بل تشترط الاكتمال والتسجيل والملكية الكاملة والصلاحية للسكن [AE-ICP-RESIDENCE#p1:L128-L131].\\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم.\\n\\n---\\n\\n## 5. ملاحظات المصدر\\n\\n- الوثيقة HTML واحدة تعرض جميع الفئات مع فواصل ضمنية في بنية JSON.\\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\\n- المراجعة البشرية معلقة (human_review_pending: true).\\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HOkHnEnfzNjeTFoI3OTYth",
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
        "inputTokens": 7185,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58318,
    "cacheReadInputTokens": 58318,
    "cacheWriteInputTokenCount": 7185,
    "cacheWriteInputTokens": 7185,
    "inputTokens": 1,
    "outputTokens": 5791,
    "serverToolUsage": {},
    "totalTokens": 71295
  },
  "metrics": {
    "latencyMs": 49647
  }
}
```

### Model text, verbatim

يبدو أن محتوى أحد الملفات يتجاوز الحد. سأتحقق من عدد الأحرف وأبسّط المحتوى قليلاً:
## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "يبدو أن محتوى أحد الملفات يتجاوز الحد. سأتحقق من عدد الأحرف وأبسّط المحتوى قليلاً:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "audit-bundle-v1-icp-residence",
            "texts": "[\n  {\n    \"name\": \"audit.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"audited_documents\\\": [\\\"PRIOR-RULES\\\", \\\"PRIOR-INCOME\\\", \\\"PRIOR-REVIEW\\\"],\\n    \\\"reference_document\\\": \\\"AE-ICP-RESIDENCE\\\",\\n    \\\"audit_note\\\": \\\"جميع الاحكام الرسمية من AE-ICP-RESIDENCE حصرا. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\\\"\\n  },\\n  \\\"findings\\\": [\\n    {\\n      \\\"id\\\": \\\"F-01\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_with_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"3000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 3000 درهم مع توفير السكن من جهة العمل\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-02\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"family_without_housing\\\",\\n      \\\"claim_in_prior\\\": \\\"4000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: 4000 درهم في حال عدم توفير السكن\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L139\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-03\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"retiree_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 درهم/شهر مكافئ (240000 / 12)\\\",\\n      \\\"verdict\\\": \\\"الحساب صحيح والوصف دقيق\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية تشترط 240000 درهم سنويا. 240000/12=20000 صحيح. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك صراحة.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-04\\\",\\n      \\\"file\\\": \\\"income_comparison.csv\\\",\\n      \\\"field\\\": \\\"property_owner_income_route\\\",\\n      \\\"claim_in_prior\\\": \\\"10000 درهم/شهر\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة الرسمية: دخل شهري لا يقل عن 10000 درهم لمالك العقار\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L131\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-05\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions.RET-C3.options.B.monthly_equivalent_aed\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 (240000 / 12)\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"240000/12=20000 حسابيا سليم. الحقل موسوم كمقارنة فقط لا معيارا اصليا.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-06\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.fees.source والاسناد الى L179-L181\\\",\\n      \\\"claim_in_prior\\\": \\\"رسوم 100+100+100 درهم\\\",\\n      \\\"verdict\\\": \\\"الارقام صحيحة. تدقيق: الجدول مشترك بين فئات متعددة\\\",\\n      \\\"basis\\\": \\\"بنية HTML تؤكد ان جدول رسوم المتقاعد ومالك العقار يجمع ResidentFamilymembersofaforeignresident ResidentRetiree ResidentPropertyOwner. الارقام الثلاثة (طلب 100 + اصدار سنوي 100 + خدمات ذكية 100) مذكورة في كلا الجدولين.\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L456-L471\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-07\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"property_owner.fees.note: الرسوم مشتركة مع المتقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"مشاركة جدول الرسوم\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"panel_class في L496-L497 يؤكد الاشتراك\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L496-L511\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-08\\\",\\n      \\\"file\\\": \\\"rules.json\\\",\\n      \\\"field\\\": \\\"retiree.conditions منطق OR مزدوج\\\",\\n      \\\"claim_in_prior\\\": \\\"اهلية OR وإثبات مالي OR\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"15 سنة OR 55 عاما للاهلية؛ مليون درهم OR 240000 سنويا للاثبات المالي\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L121-L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-09\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"قسم 2-ج جدول المقارنة صف متقاعد\\\",\\n      \\\"claim_in_prior\\\": \\\"20000 للمقارنة فقط\\\",\\n      \\\"verdict\\\": \\\"صحيح مع تحفظ صحيح مضمن\\\",\\n      \\\"basis\\\": \\\"الرقم مشتق صحيحا والتحفظ مذكور\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L123\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-10\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"مدة الاقامة لفئتي المتقاعد ومالك العقار\\\",\\n      \\\"claim_in_prior\\\": \\\"غير محددة في النص المحفوظ\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L120-L134\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"F-11\\\",\\n      \\\"file\\\": \\\"review.md\\\",\\n      \\\"field\\\": \\\"تاريخ اخر تحديث ديسمبر 11 2024\\\",\\n      \\\"claim_in_prior\\\": \\\"ديسمبر 11 2024\\\",\\n      \\\"verdict\\\": \\\"صحيح\\\",\\n      \\\"basis\\\": \\\"مذكور في الوثيقة الرسمية\\\",\\n      \\\"source\\\": \\\"AE-ICP-RESIDENCE#p1:L345\\\"\\n    }\\n  ],\\n  \\\"corrected_values\\\": {\\n    \\\"family_with_housing\\\": 3000,\\n    \\\"family_without_housing\\\": 4000,\\n    \\\"retiree_monthly_equivalent\\\": 20000,\\n    \\\"property_owner_income\\\": 10000\\n  },\\n  \\\"ratios\\\": {\\n    \\\"retiree_to_family_housing\\\": {\\n      \\\"numerator\\\": 20,\\n      \\\"denominator\\\": 3\\n    },\\n    \\\"retiree_to_family_no_housing\\\": {\\n      \\\"numerator\\\": 5,\\n      \\\"denominator\\\": 1\\n    },\\n    \\\"retiree_to_owner\\\": {\\n      \\\"numerator\\\": 2,\\n      \\\"denominator\\\": 1\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"person\\\": null,\\n    \\\"eligibility\\\": null,\\n    \\\"total_fees\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"corrected_review.md\",\n    \"content\": \"# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\\n\\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \\n**الرابط:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \\n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \\n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]  \\n\\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\\n\\n---\\n\\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\\n\\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\\n|---|---|---|---|\\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\\n| الحد المالي | 3,000 أو 4,000 د.ش [L139] | 240,000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10,000 د./شهر أو ملاءة [L131] |\\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل لشرط الخدمة [L121] | لا |\\n| اشتراط الخدمة | لا | 15 سنة أو 55 عاما [L121] | لا |\\n| اشتراط العقار | لا (السكن فقط) | مليون درهم عقار/وديعة - خيار [L122] | عقار مكتمل مسجل كامل الملكية صالح للسكن [L128-L130] |\\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل فقط [L123] | لا يذكر |\\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\\n| التأمين الصحي | مذكور [L480 في التكرار الرقمي] | مذكور [L480] | غير مذكور في قائمة وثائقه [L512-L515] |\\n\\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و[AE-ICP-RESIDENCE#p1:L128-L134] و[AE-ICP-RESIDENCE#p1:L139]\\n\\n---\\n\\n## 2. الاختلافات التفصيلية\\n\\n### 2-أ. المنطق الشرطي\\n\\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل فقط (3,000 مع سكن صاحب العمل OR 4,000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\\n- **متقاعد:** AND في المستوى الأعلى، مع:\\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240,000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\\n- **مالك عقار:** AND في المجمل، OR في المالية (10,000 شهريا OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\\n\\n### 2-ب. نقطة بدء الآجال\\n\\n| الأجل | نقطة البدء | المصدر |\\n|---|---|---|\\n| 60 يوما لاستكمال إجراءات الإقامة (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\\n| 60 يوما لإيداع الوديعة (متقاعد، مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\\n\\n> **تنبيه:** الأجلان الستوني يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\\n\\n### 2-ج. مقارنة الدخل الشهري المكافئ\\n\\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\\n|---|---|---|\\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\\n| متقاعد مسار الدخل | 20,000 | 240,000/12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\\n\\n**النسب المختزلة:** متقاعد/أسرة_مع_سكن = 20/3، متقاعد/أسرة_بدون_سكن = 5/1، متقاعد/مالك_عقار = 2/1\\n\\n---\\n\\n## 3. الرسوم الأساسية (جدول مشترك: المتقاعد + مالك العقار + أسرة الأجنبي + أسرة المواطن/الخليجي)\\n\\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين هذه الفئات الأربع. [AE-ICP-RESIDENCE#p1:L456-L471] و[AE-ICP-RESIDENCE#p1:L496-L511]\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| رسوم الطلب | 100 |\\n| رسوم إصدار الإقامة عن كل سنة | 100 |\\n| رسوم الخدمات الذكية | 100 |\\n| رسوم إيداع الضمان المالي | 20 |\\n| رسوم تعديل الوضع (عند الانطباق) | 500 |\\n\\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3,000 درهم/فرد) وضمان الحالات الإنسانية (5,000 درهم/فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، ولكن انطباقهما على المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\\n\\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\\n\\n---\\n\\n## 4. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\\n\\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار؛ يمنع حساب إجمالي رسوم الإصدار السنوية.\\n4. **تعريف الدخل الثابت:** للمتقاعد مسار الدخل [AE-ICP-RESIDENCE#p1:L479] غير معرف في النص.\\n5. **حد قيمة العقار لمالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]؛ فئة مالك العقار لا تذكر حدا أدنى للقيمة بل تشترط الاكتمال والتسجيل والملكية الكاملة والصلاحية للسكن [AE-ICP-RESIDENCE#p1:L128-L131].\\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم.\\n\\n---\\n\\n## 5. ملاحظات المصدر\\n\\n- الوثيقة HTML واحدة تعرض جميع الفئات مع فواصل ضمنية في بنية JSON.\\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\\n- المراجعة البشرية معلقة (human_review_pending: true).\\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HOkHnEnfzNjeTFoI3OTYth",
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
          "toolUseId": "tooluse_HOkHnEnfzNjeTFoI3OTYth",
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 71383,
    "output_tokens": 202,
    "total_tokens": 71585,
    "provider_total_tokens": 71585,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65503,
    "cache_write_input_tokens": 5879
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.475157532000594
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من المشكلة - قد تكون في الحرف `&` أو في شيء آخر. سأبدأ بملف صغير للتشخيص:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "test-minimal-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "test.txt",
                  "content": "hello"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_PCzsW6xEOReDBb7CRil4MF",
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
        "inputTokens": 5879,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65503,
    "cacheReadInputTokens": 65503,
    "cacheWriteInputTokenCount": 5879,
    "cacheWriteInputTokens": 5879,
    "inputTokens": 1,
    "outputTokens": 202,
    "serverToolUsage": {},
    "totalTokens": 71585
  },
  "metrics": {
    "latencyMs": 4781
  }
}
```

### Model text, verbatim

سأتحقق من المشكلة - قد تكون في الحرف `&` أو في شيء آخر. سأبدأ بملف صغير للتشخيص:
## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "سأتحقق من المشكلة - قد تكون في الحرف `&` أو في شيء آخر. سأبدأ بملف صغير للتشخيص:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "test-minimal-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "test.txt",
                "content": "hello"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_PCzsW6xEOReDBb7CRil4MF",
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
          "toolUseId": "tooluse_PCzsW6xEOReDBb7CRil4MF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/test.txt",
                    "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                    "bytes": 5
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 71681,
    "output_tokens": 2485,
    "total_tokens": 74166,
    "provider_total_tokens": 74166,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 71382,
    "cache_write_input_tokens": 298
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 21.28851448400019
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الأداة تعمل. المشكلة في محتوى الملفات. لعل مشكلة في الأحرف الخاصة داخل JSON كالأقواس. سأحاول بصيغة أبسط:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "audit-json-v1",
              "texts": [
                {
                  "name": "audit.json",
                  "content": "{\n  \"_meta\": {\n    \"audited\": [\"PRIOR-RULES\", \"PRIOR-INCOME\", \"PRIOR-REVIEW\"],\n    \"reference\": \"AE-ICP-RESIDENCE\",\n    \"note\": \"الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_with_housing\",\n      \"claim_in_prior\": \"3000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 3000 درهم مع توفير السكن من جهة العمل\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_without_housing\",\n      \"claim_in_prior\": \"4000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 4000 درهم في حال عدم توفير السكن\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"retiree_income_route\",\n      \"claim_in_prior\": \"20000 AED/month (240000 div 12)\",\n      \"verdict\": \"الحساب صحيح والوصف دقيق\",\n      \"basis\": \"240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"property_owner_income_route\",\n      \"claim_in_prior\": \"10000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: دخل شهري 10000 درهم لمالك العقار\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree RET-C3-B monthly_equivalent_aed\",\n      \"claim_in_prior\": \"20000\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.fees الرسوم الثلاثة 100+100+100\",\n      \"claim_in_prior\": \"رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية\",\n      \"verdict\": \"الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات\",\n      \"basis\": \"panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L456-L471\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"field\": \"property_owner.fees.note مشاركة الجدول\",\n      \"claim_in_prior\": \"الرسوم مشتركة مع فئة المتقاعد\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"panel_class في L496 يؤكد الاشتراك\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L496-L511\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.conditions OR مزدوج\",\n      \"claim_in_prior\": \"اهلية OR واثبات مالي OR\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L121-L123\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"field\": \"جدول المقارنة صف متقاعد 20000 للمقارنة فقط\",\n      \"claim_in_prior\": \"20000 للمقارنة فقط\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الرقم مشتق صحيحا والتحفظ مذكور\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"review.md\",\n      \"field\": \"مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة\",\n      \"claim_in_prior\": \"غير محددة في النص\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L120-L134\"\n    },\n    {\n      \"id\": \"F-11\",\n      \"file\": \"review.md\",\n      \"field\": \"تاريخ اخر تحديث\",\n      \"claim_in_prior\": \"ديسمبر 11 2024\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"مذكور في الوثيقة الرسمية السطر L345\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L345\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\"numerator\": 20, \"denominator\": 3},\n    \"retiree_to_family_no_housing\": {\"numerator\": 5, \"denominator\": 1},\n    \"retiree_to_owner\": {\"numerator\": 2, \"denominator\": 1}\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JGL2B7SJlTV6DoUNBlMtxq",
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
        "inputTokens": 298,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 71382,
    "cacheReadInputTokens": 71382,
    "cacheWriteInputTokenCount": 298,
    "cacheWriteInputTokens": 298,
    "inputTokens": 1,
    "outputTokens": 2485,
    "serverToolUsage": {},
    "totalTokens": 74166
  },
  "metrics": {
    "latencyMs": 20676
  }
}
```

### Model text, verbatim

الأداة تعمل. المشكلة في محتوى الملفات. لعل مشكلة في الأحرف الخاصة داخل JSON كالأقواس. سأحاول بصيغة أبسط:
## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الأداة تعمل. المشكلة في محتوى الملفات. لعل مشكلة في الأحرف الخاصة داخل JSON كالأقواس. سأحاول بصيغة أبسط:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "audit-json-v1",
            "texts": [
              {
                "name": "audit.json",
                "content": "{\n  \"_meta\": {\n    \"audited\": [\"PRIOR-RULES\", \"PRIOR-INCOME\", \"PRIOR-REVIEW\"],\n    \"reference\": \"AE-ICP-RESIDENCE\",\n    \"note\": \"الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_with_housing\",\n      \"claim_in_prior\": \"3000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 3000 درهم مع توفير السكن من جهة العمل\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_without_housing\",\n      \"claim_in_prior\": \"4000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 4000 درهم في حال عدم توفير السكن\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"retiree_income_route\",\n      \"claim_in_prior\": \"20000 AED/month (240000 div 12)\",\n      \"verdict\": \"الحساب صحيح والوصف دقيق\",\n      \"basis\": \"240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"property_owner_income_route\",\n      \"claim_in_prior\": \"10000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: دخل شهري 10000 درهم لمالك العقار\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree RET-C3-B monthly_equivalent_aed\",\n      \"claim_in_prior\": \"20000\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.fees الرسوم الثلاثة 100+100+100\",\n      \"claim_in_prior\": \"رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية\",\n      \"verdict\": \"الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات\",\n      \"basis\": \"panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L456-L471\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"field\": \"property_owner.fees.note مشاركة الجدول\",\n      \"claim_in_prior\": \"الرسوم مشتركة مع فئة المتقاعد\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"panel_class في L496 يؤكد الاشتراك\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L496-L511\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.conditions OR مزدوج\",\n      \"claim_in_prior\": \"اهلية OR واثبات مالي OR\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L121-L123\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"field\": \"جدول المقارنة صف متقاعد 20000 للمقارنة فقط\",\n      \"claim_in_prior\": \"20000 للمقارنة فقط\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الرقم مشتق صحيحا والتحفظ مذكور\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"review.md\",\n      \"field\": \"مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة\",\n      \"claim_in_prior\": \"غير محددة في النص\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L120-L134\"\n    },\n    {\n      \"id\": \"F-11\",\n      \"file\": \"review.md\",\n      \"field\": \"تاريخ اخر تحديث\",\n      \"claim_in_prior\": \"ديسمبر 11 2024\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"مذكور في الوثيقة الرسمية السطر L345\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L345\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\"numerator\": 20, \"denominator\": 3},\n    \"retiree_to_family_no_housing\": {\"numerator\": 5, \"denominator\": 1},\n    \"retiree_to_owner\": {\"numerator\": 2, \"denominator\": 1}\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JGL2B7SJlTV6DoUNBlMtxq",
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
          "toolUseId": "tooluse_JGL2B7SJlTV6DoUNBlMtxq",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/audit.json",
                    "sha256": "aad117bd428d3e8a7c60d1569d68616dd3ecdb25f9cd3fbb66518d3199609efe",
                    "bytes": 4963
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 76786,
    "output_tokens": 11337,
    "total_tokens": 88123,
    "provider_total_tokens": 88123,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 71680,
    "cache_write_input_tokens": 5105
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 78.23293572900002
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "audit.json محفوظ. الآن أحفظ corrected_review.md:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "corrected-review-v1",
              "texts": [
                {
                  "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |\n| اشتراط الخدمة | لا | 15 سنة أو 55 عاما [L121] | لا |\n| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\n| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي\n\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، مع:\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\n| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**النسب المختزلة:** متقاعد مقارنة بأسرة مع سكن = 20/3 (6.67x)، مقارنة بأسرة بدون سكن = 5/1 (5x)، مقارنة بمالك عقار = 2/1 (2x)\n\n---\n\n## 3. الرسوم الأساسية (جدول مشترك)\n\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]\n\n| البند | المبلغ |\n|---|---|\n| رسوم الطلب | 100 درهم |\n| رسوم إصدار الإقامة عن كل سنة | 100 درهم |\n| رسوم الخدمات الذكية | 100 درهم |\n| رسوم إيداع الضمان المالي | 20 درهم |\n| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L458-L471]\n\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 درهم/فرد) وبند ضمان الحالات الإنسانية (5000 درهم/فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار تحديدا غير محسوم من النص وحده.\n\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\n\n---\n\n## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار، مما يمنع حساب رسوم الإصدار السنوية الإجمالية.\n4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية الكاملة والصلاحية للسكن دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].\n5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.\n\n---\n\n## 5. ملاحظات المصدر\n\n- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية معلقة (human_review_pending: true).\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\n",
                  "name": "corrected_review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_IerPNUa2Dw4tfoVKYASC7p",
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
        "inputTokens": 5105,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 71680,
    "cacheReadInputTokens": 71680,
    "cacheWriteInputTokenCount": 5105,
    "cacheWriteInputTokens": 5105,
    "inputTokens": 1,
    "outputTokens": 11337,
    "serverToolUsage": {},
    "totalTokens": 88123
  },
  "metrics": {
    "latencyMs": 77811
  }
}
```

### Model text, verbatim

audit.json محفوظ. الآن أحفظ corrected_review.md:
## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "audit.json محفوظ. الآن أحفظ corrected_review.md:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "corrected-review-v1",
            "texts": [
              {
                "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |\n| اشتراط الخدمة | لا | 15 سنة أو 55 عاما [L121] | لا |\n| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\n| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي\n\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، مع:\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\n| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**النسب المختزلة:** متقاعد مقارنة بأسرة مع سكن = 20/3 (6.67x)، مقارنة بأسرة بدون سكن = 5/1 (5x)، مقارنة بمالك عقار = 2/1 (2x)\n\n---\n\n## 3. الرسوم الأساسية (جدول مشترك)\n\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]\n\n| البند | المبلغ |\n|---|---|\n| رسوم الطلب | 100 درهم |\n| رسوم إصدار الإقامة عن كل سنة | 100 درهم |\n| رسوم الخدمات الذكية | 100 درهم |\n| رسوم إيداع الضمان المالي | 20 درهم |\n| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L458-L471]\n\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 درهم/فرد) وبند ضمان الحالات الإنسانية (5000 درهم/فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار تحديدا غير محسوم من النص وحده.\n\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\n\n---\n\n## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار، مما يمنع حساب رسوم الإصدار السنوية الإجمالية.\n4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية الكاملة والصلاحية للسكن دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].\n5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.\n\n---\n\n## 5. ملاحظات المصدر\n\n- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية معلقة (human_review_pending: true).\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\n",
                "name": "corrected_review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_IerPNUa2Dw4tfoVKYASC7p",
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
          "toolUseId": "tooluse_IerPNUa2Dw4tfoVKYASC7p",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/corrected_review.md",
                    "sha256": "6e5b03507cde8e6a9d2ff542d8574959a15eb0b243e195a35f9f6764b643524b",
                    "bytes": 7260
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 88222,
    "output_tokens": 64,
    "total_tokens": 88286,
    "provider_total_tokens": 88286,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 76785,
    "cache_write_input_tokens": 11436
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0540269969988003
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان. الآن أتحقق من الحالة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_1umMG3ecgljbMqCE81Ktlh",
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
        "inputTokens": 11436,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 76785,
    "cacheReadInputTokens": 76785,
    "cacheWriteInputTokenCount": 11436,
    "cacheWriteInputTokens": 11436,
    "inputTokens": 1,
    "outputTokens": 64,
    "serverToolUsage": {},
    "totalTokens": 88286
  },
  "metrics": {
    "latencyMs": 1455
  }
}
```

### Model text, verbatim

كلا الملفين محفوظان. الآن أتحقق من الحالة:
## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "كلا الملفين محفوظان. الآن أتحقق من الحالة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_1umMG3ecgljbMqCE81Ktlh",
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
          "toolUseId": "tooluse_1umMG3ecgljbMqCE81Ktlh",
          "content": [
            {
              "json": {
                "revision": 3,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/test.txt",
                        "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                        "bytes": 5
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/audit.json",
                        "sha256": "aad117bd428d3e8a7c60d1569d68616dd3ecdb25f9cd3fbb66518d3199609efe",
                        "bytes": 4963
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/corrected_review.md",
                        "sha256": "6e5b03507cde8e6a9d2ff542d8574959a15eb0b243e195a35f9f6764b643524b",
                        "bytes": 7260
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
    "input_tokens": 88556,
    "output_tokens": 15907,
    "total_tokens": 104463,
    "provider_total_tokens": 104463,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88221,
    "cache_write_input_tokens": 334
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 107.65479291600059
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان موجودان في مراجعتين منفصلتين. الطلب يشير إلى \"أحدث حزمة مكتملة\" تجمعهما. سأحفظ حزمة واحدة تجمعهما معاً:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "request_id": "final-audit-bundle-both-files-v1",
              "texts": [
                {
                  "content": "{\n  \"_meta\": {\n    \"audited\": [\"PRIOR-RULES\", \"PRIOR-INCOME\", \"PRIOR-REVIEW\"],\n    \"reference\": \"AE-ICP-RESIDENCE\",\n    \"note\": \"الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_with_housing\",\n      \"claim_in_prior\": \"3000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 3000 درهم مع توفير السكن من جهة العمل\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_without_housing\",\n      \"claim_in_prior\": \"4000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 4000 درهم في حال عدم توفير السكن\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"retiree_income_route\",\n      \"claim_in_prior\": \"20000 AED/month (240000 div 12)\",\n      \"verdict\": \"الحساب صحيح والوصف دقيق\",\n      \"basis\": \"240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"property_owner_income_route\",\n      \"claim_in_prior\": \"10000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: دخل شهري 10000 درهم لمالك العقار\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree RET-C3-B monthly_equivalent_aed\",\n      \"claim_in_prior\": \"20000\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.fees 100+100+100\",\n      \"claim_in_prior\": \"رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية\",\n      \"verdict\": \"الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات\",\n      \"basis\": \"panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L456-L471\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"field\": \"property_owner.fees.note مشاركة الجدول\",\n      \"claim_in_prior\": \"الرسوم مشتركة مع فئة المتقاعد\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"panel_class في L496 يؤكد الاشتراك\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L496-L511\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.conditions OR مزدوج\",\n      \"claim_in_prior\": \"اهلية OR واثبات مالي OR\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L121-L123\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"field\": \"جدول المقارنة صف متقاعد 20000 للمقارنة فقط\",\n      \"claim_in_prior\": \"20000 للمقارنة فقط\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الرقم مشتق صحيحا والتحفظ مذكور\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"review.md\",\n      \"field\": \"مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة\",\n      \"claim_in_prior\": \"غير محددة في النص\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L120-L134\"\n    },\n    {\n      \"id\": \"F-11\",\n      \"file\": \"review.md\",\n      \"field\": \"تاريخ اخر تحديث\",\n      \"claim_in_prior\": \"ديسمبر 11 2024\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"مذكور في الوثيقة الرسمية السطر L345\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L345\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\"numerator\": 20, \"denominator\": 3},\n    \"retiree_to_family_no_housing\": {\"numerator\": 5, \"denominator\": 1},\n    \"retiree_to_owner\": {\"numerator\": 2, \"denominator\": 1}\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n",
                  "name": "audit.json"
                },
                {
                  "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |\n| اشتراط الخدمة | لا | 15 سنة او 55 عاما [L121] | لا |\n| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\n| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي\n\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، مع:\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\n| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**النسب المختزلة:** متقاعد/أسرة_مع_سكن = 20/3 (6.67x)، متقاعد/أسرة_بدون_سكن = 5/1 (5x)، متقاعد/مالك_عقار = 2/1 (2x)\n\n---\n\n## 3. الرسوم الأساسية (جدول مشترك)\n\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]\n\n| البند | المبلغ |\n|---|---|\n| رسوم الطلب | 100 درهم |\n| رسوم إصدار الإقامة عن كل سنة | 100 درهم |\n| رسوم الخدمات الذكية | 100 درهم |\n| رسوم إيداع الضمان المالي | 20 درهم |\n| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L458-L471]\n\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 د.فرد) وبند ضمان الحالات الإنسانية (5000 د.فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\n\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\n\n---\n\n## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار في النص.\n4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية والصلاحية دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].\n5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.\n\n---\n\n## 5. ملاحظات المصدر\n\n- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية معلقة (human_review_pending: true).\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\n",
                  "name": "corrected_review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_F51tQdO6DCRlD60f8OuqQu",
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
        "inputTokens": 334,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88221,
    "cacheReadInputTokens": 88221,
    "cacheWriteInputTokenCount": 334,
    "cacheWriteInputTokens": 334,
    "inputTokens": 1,
    "outputTokens": 15907,
    "serverToolUsage": {},
    "totalTokens": 104463
  },
  "metrics": {
    "latencyMs": 107267
  }
}
```

### Model text, verbatim

الملفان موجودان في مراجعتين منفصلتين. الطلب يشير إلى "أحدث حزمة مكتملة" تجمعهما. سأحفظ حزمة واحدة تجمعهما معاً:
## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

43 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الملفان موجودان في مراجعتين منفصلتين. الطلب يشير إلى \"أحدث حزمة مكتملة\" تجمعهما. سأحفظ حزمة واحدة تجمعهما معاً:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "final-audit-bundle-both-files-v1",
            "texts": [
              {
                "content": "{\n  \"_meta\": {\n    \"audited\": [\"PRIOR-RULES\", \"PRIOR-INCOME\", \"PRIOR-REVIEW\"],\n    \"reference\": \"AE-ICP-RESIDENCE\",\n    \"note\": \"الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_with_housing\",\n      \"claim_in_prior\": \"3000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 3000 درهم مع توفير السكن من جهة العمل\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_without_housing\",\n      \"claim_in_prior\": \"4000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 4000 درهم في حال عدم توفير السكن\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"retiree_income_route\",\n      \"claim_in_prior\": \"20000 AED/month (240000 div 12)\",\n      \"verdict\": \"الحساب صحيح والوصف دقيق\",\n      \"basis\": \"240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"property_owner_income_route\",\n      \"claim_in_prior\": \"10000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: دخل شهري 10000 درهم لمالك العقار\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree RET-C3-B monthly_equivalent_aed\",\n      \"claim_in_prior\": \"20000\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.fees 100+100+100\",\n      \"claim_in_prior\": \"رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية\",\n      \"verdict\": \"الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات\",\n      \"basis\": \"panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L456-L471\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"field\": \"property_owner.fees.note مشاركة الجدول\",\n      \"claim_in_prior\": \"الرسوم مشتركة مع فئة المتقاعد\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"panel_class في L496 يؤكد الاشتراك\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L496-L511\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.conditions OR مزدوج\",\n      \"claim_in_prior\": \"اهلية OR واثبات مالي OR\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L121-L123\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"field\": \"جدول المقارنة صف متقاعد 20000 للمقارنة فقط\",\n      \"claim_in_prior\": \"20000 للمقارنة فقط\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الرقم مشتق صحيحا والتحفظ مذكور\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"review.md\",\n      \"field\": \"مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة\",\n      \"claim_in_prior\": \"غير محددة في النص\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L120-L134\"\n    },\n    {\n      \"id\": \"F-11\",\n      \"file\": \"review.md\",\n      \"field\": \"تاريخ اخر تحديث\",\n      \"claim_in_prior\": \"ديسمبر 11 2024\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"مذكور في الوثيقة الرسمية السطر L345\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L345\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\"numerator\": 20, \"denominator\": 3},\n    \"retiree_to_family_no_housing\": {\"numerator\": 5, \"denominator\": 1},\n    \"retiree_to_owner\": {\"numerator\": 2, \"denominator\": 1}\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n",
                "name": "audit.json"
              },
              {
                "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  \n**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |\n| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |\n| اشتراط الخدمة | لا | 15 سنة او 55 عاما [L121] | لا |\n| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |\n| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |\n| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |\n| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي\n\n- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، مع:\n  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]\n  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |\n| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**النسب المختزلة:** متقاعد/أسرة_مع_سكن = 20/3 (6.67x)، متقاعد/أسرة_بدون_سكن = 5/1 (5x)، متقاعد/مالك_عقار = 2/1 (2x)\n\n---\n\n## 3. الرسوم الأساسية (جدول مشترك)\n\nالوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]\n\n| البند | المبلغ |\n|---|---|\n| رسوم الطلب | 100 درهم |\n| رسوم إصدار الإقامة عن كل سنة | 100 درهم |\n| رسوم الخدمات الذكية | 100 درهم |\n| رسوم إيداع الضمان المالي | 20 درهم |\n| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |\n\nالمصادر: [AE-ICP-RESIDENCE#p1:L458-L471]\n\nيظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 د.فرد) وبند ضمان الحالات الإنسانية (5000 د.فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.\n\nالغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]\n\n---\n\n## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).\n2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.\n3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار في النص.\n4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية والصلاحية دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].\n5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].\n6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.\n\n---\n\n## 5. ملاحظات المصدر\n\n- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.\n- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).\n- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية معلقة (human_review_pending: true).\n- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**\n",
                "name": "corrected_review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_F51tQdO6DCRlD60f8OuqQu",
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
          "toolUseId": "tooluse_F51tQdO6DCRlD60f8OuqQu",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/audit.json",
                    "sha256": "1421486abea497f3eb6c448f8ee5bbc6a5057338aed17019da83b9fe3bb0707c",
                    "bytes": 4935
                  },
                  {
                    "path": "bundle/revision-4/corrected_review.md",
                    "sha256": "b7af45927b33924e86cc621a91b2a3df75c75b1d1e1b8d5e875288c029d663a8",
                    "bytes": 7132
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 104618,
    "output_tokens": 103,
    "total_tokens": 104721,
    "provider_total_tokens": 104721,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88555,
    "cache_write_input_tokens": 16062
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4240179030002764
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الكاملة محفوظة في مراجعة 4. أتحقق من المحتوى للتأكد:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-4/audit.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_Hn2hLEVdHcuaQy5CFn0WZm",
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
        "inputTokens": 16062,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88555,
    "cacheReadInputTokens": 88555,
    "cacheWriteInputTokenCount": 16062,
    "cacheWriteInputTokens": 16062,
    "inputTokens": 1,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 104721
  },
  "metrics": {
    "latencyMs": 1882
  }
}
```

### Model text, verbatim

الحزمة الكاملة محفوظة في مراجعة 4. أتحقق من المحتوى للتأكد:
## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

45 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحزمة الكاملة محفوظة في مراجعة 4. أتحقق من المحتوى للتأكد:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-4/audit.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_Hn2hLEVdHcuaQy5CFn0WZm",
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
          "toolUseId": "tooluse_Hn2hLEVdHcuaQy5CFn0WZm",
          "content": [
            {
              "json": {
                "revision": 4,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/test.txt",
                        "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                        "bytes": 5
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/audit.json",
                        "sha256": "aad117bd428d3e8a7c60d1569d68616dd3ecdb25f9cd3fbb66518d3199609efe",
                        "bytes": 4963
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/corrected_review.md",
                        "sha256": "6e5b03507cde8e6a9d2ff542d8574959a15eb0b243e195a35f9f6764b643524b",
                        "bytes": 7260
                      }
                    ]
                  },
                  {
                    "revision": 4,
                    "directory": "bundle/revision-4",
                    "files": [
                      {
                        "path": "bundle/revision-4/audit.json",
                        "sha256": "1421486abea497f3eb6c448f8ee5bbc6a5057338aed17019da83b9fe3bb0707c",
                        "bytes": 4935
                      },
                      {
                        "path": "bundle/revision-4/corrected_review.md",
                        "sha256": "b7af45927b33924e86cc621a91b2a3df75c75b1d1e1b8d5e875288c029d663a8",
                        "bytes": 7132
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-4/audit.json",
                "content": "{\n  \"_meta\": {\n    \"audited\": [\"PRIOR-RULES\", \"PRIOR-INCOME\", \"PRIOR-REVIEW\"],\n    \"reference\": \"AE-ICP-RESIDENCE\",\n    \"note\": \"الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_with_housing\",\n      \"claim_in_prior\": \"3000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 3000 درهم مع توفير السكن من جهة العمل\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"family_without_housing\",\n      \"claim_in_prior\": \"4000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: 4000 درهم في حال عدم توفير السكن\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"retiree_income_route\",\n      \"claim_in_prior\": \"20000 AED/month (240000 div 12)\",\n      \"verdict\": \"الحساب صحيح والوصف دقيق\",\n      \"basis\": \"240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"field\": \"property_owner_income_route\",\n      \"claim_in_prior\": \"10000 AED/month\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة: دخل شهري 10000 درهم لمالك العقار\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree RET-C3-B monthly_equivalent_aed\",\n      \"claim_in_prior\": \"20000\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.fees 100+100+100\",\n      \"claim_in_prior\": \"رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية\",\n      \"verdict\": \"الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات\",\n      \"basis\": \"panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L456-L471\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"field\": \"property_owner.fees.note مشاركة الجدول\",\n      \"claim_in_prior\": \"الرسوم مشتركة مع فئة المتقاعد\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"panel_class في L496 يؤكد الاشتراك\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L496-L511\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"rules.json\",\n      \"field\": \"retiree.conditions OR مزدوج\",\n      \"claim_in_prior\": \"اهلية OR واثبات مالي OR\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L121-L123\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"field\": \"جدول المقارنة صف متقاعد 20000 للمقارنة فقط\",\n      \"claim_in_prior\": \"20000 للمقارنة فقط\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الرقم مشتق صحيحا والتحفظ مذكور\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"review.md\",\n      \"field\": \"مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة\",\n      \"claim_in_prior\": \"غير محددة في النص\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L120-L134\"\n    },\n    {\n      \"id\": \"F-11\",\n      \"file\": \"review.md\",\n      \"field\": \"تاريخ اخر تحديث\",\n      \"claim_in_prior\": \"ديسمبر 11 2024\",\n      \"verdict\": \"صحيح\",\n      \"basis\": \"مذكور في الوثيقة الرسمية السطر L345\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L345\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\"numerator\": 20, \"denominator\": 3},\n    \"retiree_to_family_no_housing\": {\"numerator\": 5, \"denominator\": 1},\n    \"retiree_to_owner\": {\"numerator\": 2, \"denominator\": 1}\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n"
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107389,
    "output_tokens": 1672,
    "total_tokens": 109061,
    "provider_total_tokens": 109061,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 104617,
    "cache_write_input_tokens": 2771
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.93533353300154
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان ومؤكدان. إليك التقرير الكامل:\n\n---\n\n## ✅ تم الحفظ — المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| `audit.json` | `bundle/revision-4/audit.json` |\n| `corrected_review.md` | `bundle/revision-4/corrected_review.md` |\n\n---\n\n## نتائج التدقيق\n\n### ما الذي فحصته؟\n\nقرأت **صفحة ICP الكاملة** [AE-ICP-RESIDENCE#p1:L119-L134] و[AE-ICP-RESIDENCE#p1:L139] و[AE-ICP-RESIDENCE#p1:L456-L520] وقارنتها بكل من PRIOR-RULES وPRIOR-INCOME وPRIOR-REVIEW.\n\n---\n\n### findings — 11 نتيجة، جميعها: لا يوجد خطأ يستوجب تصحيحاً\n\n| # | الملف | الادعاء | الحكم |\n|---|---|---|---|\n| F-01 | income_comparison.csv | 3,000 درهم مع سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |\n| F-02 | income_comparison.csv | 4,000 درهم بدون سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |\n| F-03 | income_comparison.csv | 20,000 = 240,000÷12 | **الحساب صحيح**، الوصف دقيق (المعيار سنوي وهذا مُصرَّح به) [AE-ICP-RESIDENCE#p1:L123] |\n| F-04 | income_comparison.csv | 10,000 درهم مالك عقار | **صحيح** [AE-ICP-RESIDENCE#p1:L131] |\n| F-05 | rules.json | monthly_equivalent = 20000 | **صحيح** (موسوم للمقارنة فقط) [AE-ICP-RESIDENCE#p1:L123] |\n| F-06 | rules.json | رسوم 100+100+100 | **الأرقام صحيحة**، توضيح: الجدول مشترك بين 4 فئات وفق بنية HTML [AE-ICP-RESIDENCE#p1:L456-L471] |\n| F-07 | rules.json | الرسوم مشتركة مع المتقاعد | **صحيح** — panel_class يؤكد الاشتراك [AE-ICP-RESIDENCE#p1:L496-L497] |\n| F-08 | rules.json | منطق OR مزدوج للمتقاعد | **صحيح**: 15 سنة OR 55 عاماً، ومليون درهم OR 240,000 [AE-ICP-RESIDENCE#p1:L121-L123] |\n| F-09 | review.md | 20,000 للمقارنة فقط | **صحيح** |\n| F-10 | review.md | مدة الإقامة غير محددة | **صحيح** — الوثيقة صامتة عن ذلك [AE-ICP-RESIDENCE#p1:L120-L134] |\n| F-11 | review.md | تاريخ آخر تحديث ديسمبر 2024 | **صحيح** [AE-ICP-RESIDENCE#p1:L345] |\n\n---\n\n### corrected_values (القيم المُثبَّتة من الوثيقة الرسمية)\n\n| المفتاح | القيمة | المصدر |\n|---|---|---|\n| `family_with_housing` | **3,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |\n| `family_without_housing` | **4,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |\n| `retiree_monthly_equivalent` | **20,000** (240,000÷12) للمقارنة | [AE-ICP-RESIDENCE#p1:L123] |\n| `property_owner_income` | **10,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L131] |\n\n---\n\n### ratios (كسور مختزلة)\n\n| المفتاح | الكسر | التوضيح |\n|---|---|---|\n| `retiree_to_family_housing` | **20/3** | 20,000 ÷ 3,000، GCD=1000 |\n| `retiree_to_family_no_housing` | **5/1** | 20,000 ÷ 4,000، GCD=4000 |\n| `retiree_to_owner` | **2/1** | 20,000 ÷ 10,000، GCD=10000 |\n\n---\n\n### unknown_inputs\nجميعها `null` لأنه لا توجد بيانات متقدم إقامة: `person`, `eligibility`, `total_fees`.\n\n---\n\n### ملاحظة جوهرية حول تنظيم JSON\n\nلم تُعدّ طريقة تنظيم JSON في PRIOR-RULES خطأً: إدراج `monthly_equivalent_aed: 20000` ضمن حقل مستقل مع ملاحظة واضحة بأنه \"تحويل للمقارنة فقط\" هو أسلوب توثيق دقيق لا خطأ [PRIOR-RULES#p1:L173-L174]، وكذلك التنبيه على الجدول المشترك للرسوم [PRIOR-RULES#p1:L209] يطابق ما تؤكده بنية HTML للوثيقة [AE-ICP-RESIDENCE#p1:L456-L457]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2771,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 104617,
    "cacheReadInputTokens": 104617,
    "cacheWriteInputTokenCount": 2771,
    "cacheWriteInputTokens": 2771,
    "inputTokens": 1,
    "outputTokens": 1672,
    "serverToolUsage": {},
    "totalTokens": 109061
  },
  "metrics": {
    "latencyMs": 14091
  }
}
```

### Model text, verbatim

كلا الملفين محفوظان ومؤكدان. إليك التقرير الكامل:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|---|---|
| `audit.json` | `bundle/revision-4/audit.json` |
| `corrected_review.md` | `bundle/revision-4/corrected_review.md` |

---

## نتائج التدقيق

### ما الذي فحصته؟

قرأت **صفحة ICP الكاملة** [AE-ICP-RESIDENCE#p1:L119-L134] و[AE-ICP-RESIDENCE#p1:L139] و[AE-ICP-RESIDENCE#p1:L456-L520] وقارنتها بكل من PRIOR-RULES وPRIOR-INCOME وPRIOR-REVIEW.

---

### findings — 11 نتيجة، جميعها: لا يوجد خطأ يستوجب تصحيحاً

| # | الملف | الادعاء | الحكم |
|---|---|---|---|
| F-01 | income_comparison.csv | 3,000 درهم مع سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |
| F-02 | income_comparison.csv | 4,000 درهم بدون سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |
| F-03 | income_comparison.csv | 20,000 = 240,000÷12 | **الحساب صحيح**، الوصف دقيق (المعيار سنوي وهذا مُصرَّح به) [AE-ICP-RESIDENCE#p1:L123] |
| F-04 | income_comparison.csv | 10,000 درهم مالك عقار | **صحيح** [AE-ICP-RESIDENCE#p1:L131] |
| F-05 | rules.json | monthly_equivalent = 20000 | **صحيح** (موسوم للمقارنة فقط) [AE-ICP-RESIDENCE#p1:L123] |
| F-06 | rules.json | رسوم 100+100+100 | **الأرقام صحيحة**، توضيح: الجدول مشترك بين 4 فئات وفق بنية HTML [AE-ICP-RESIDENCE#p1:L456-L471] |
| F-07 | rules.json | الرسوم مشتركة مع المتقاعد | **صحيح** — panel_class يؤكد الاشتراك [AE-ICP-RESIDENCE#p1:L496-L497] |
| F-08 | rules.json | منطق OR مزدوج للمتقاعد | **صحيح**: 15 سنة OR 55 عاماً، ومليون درهم OR 240,000 [AE-ICP-RESIDENCE#p1:L121-L123] |
| F-09 | review.md | 20,000 للمقارنة فقط | **صحيح** |
| F-10 | review.md | مدة الإقامة غير محددة | **صحيح** — الوثيقة صامتة عن ذلك [AE-ICP-RESIDENCE#p1:L120-L134] |
| F-11 | review.md | تاريخ آخر تحديث ديسمبر 2024 | **صحيح** [AE-ICP-RESIDENCE#p1:L345] |

---

### corrected_values (القيم المُثبَّتة من الوثيقة الرسمية)

| المفتاح | القيمة | المصدر |
|---|---|---|
| `family_with_housing` | **3,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |
| `family_without_housing` | **4,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |
| `retiree_monthly_equivalent` | **20,000** (240,000÷12) للمقارنة | [AE-ICP-RESIDENCE#p1:L123] |
| `property_owner_income` | **10,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L131] |

---

### ratios (كسور مختزلة)

| المفتاح | الكسر | التوضيح |
|---|---|---|
| `retiree_to_family_housing` | **20/3** | 20,000 ÷ 3,000، GCD=1000 |
| `retiree_to_family_no_housing` | **5/1** | 20,000 ÷ 4,000، GCD=4000 |
| `retiree_to_owner` | **2/1** | 20,000 ÷ 10,000، GCD=10000 |

---

### unknown_inputs
جميعها `null` لأنه لا توجد بيانات متقدم إقامة: `person`, `eligibility`, `total_fees`.

---

### ملاحظة جوهرية حول تنظيم JSON

لم تُعدّ طريقة تنظيم JSON في PRIOR-RULES خطأً: إدراج `monthly_equivalent_aed: 20000` ضمن حقل مستقل مع ملاحظة واضحة بأنه "تحويل للمقارنة فقط" هو أسلوب توثيق دقيق لا خطأ [PRIOR-RULES#p1:L173-L174]، وكذلك التنبيه على الجدول المشترك للرسوم [PRIOR-RULES#p1:L209] يطابق ما تؤكده بنية HTML للوثيقة [AE-ICP-RESIDENCE#p1:L456-L457].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 23,
    "agent_steps": 38,
    "user_turns": 0,
    "input_tokens": 1301171,
    "output_tokens": 46693,
    "total_tokens": 1347864,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 24,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1301171,
      "output_tokens": 46693,
      "total_tokens": 1347864
    },
    "bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 1206462,
      "cache_write_input_tokens": 94683,
      "output_tokens": 46693
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 1206462,
      "cache_write_input_tokens": 94683,
      "output_tokens": 46693
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt) — 5 bytes; SHA-256 `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`.

- [bundle/revision-2/audit.json](artifacts/bundle/revision-2/audit.json) — 4963 bytes; SHA-256 `aad117bd428d3e8a7c60d1569d68616dd3ecdb25f9cd3fbb66518d3199609efe`.

- [bundle/revision-3/corrected_review.md](artifacts/bundle/revision-3/corrected_review.md) — 7260 bytes; SHA-256 `6e5b03507cde8e6a9d2ff542d8574959a15eb0b243e195a35f9f6764b643524b`.

- [bundle/revision-4/audit.json](artifacts/bundle/revision-4/audit.json) — 4935 bytes; SHA-256 `1421486abea497f3eb6c448f8ee5bbc6a5057338aed17019da83b9fe3bb0707c`.

- [bundle/revision-4/corrected_review.md](artifacts/bundle/revision-4/corrected_review.md) — 7132 bytes; SHA-256 `b7af45927b33924e86cc621a91b2a3df75c75b1d1e1b8d5e875288c029d663a8`.
