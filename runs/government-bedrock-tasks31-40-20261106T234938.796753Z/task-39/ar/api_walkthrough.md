# Exact Bedrock Converse walkthrough — GOV-TA-MA-002-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-002-ar",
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
    "conditions_sha256": "fc0fc2499cc67f42cfed524f9d266018c4c72ac329a662e0f57236229cf25815",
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
        "text": "أريد نموذجاً إجرائياً تاريخياً للطعن الإداري كما تصفه الدورية المحفوظة، لمسار القرارات التي لا يعتبر السكوت فيها موافقة. احفظ appeal.json بالمفاتيح scope,clocks,anchors,nodes,unknown_dates,operational_status,forbidden_inferences؛ داخل clocks الأعداد initial_appeal_days,president_response_days,invited_resolution_days. اجعل nodes بعناصر id,actor,action,requires,status حيث requires قائمة معرفات وstatus دائماً planned. داخل unknown_dates مفاتيح negative_reply,original_deadline,appeal_received,invitation_received بقيمة null، فلا يوجد طلب أو رد أو تاريخ شخصي. بيّن في review.md اختلاف نقاط بدء الآجال ومتى يكون التصعيد متاحاً وما لا تثبته هذه الدورية عن التشغيل الحالي؛ لا تحولها إلى استشارة لمعاملة قائمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13470,
    "output_tokens": 62,
    "total_tokens": 13532,
    "provider_total_tokens": 13532,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 762
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3161153099999865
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
            "toolUseId": "tooluse_qrjJI18os8pMr5qIHi9CdC",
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
        "inputTokens": 762,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 762,
    "cacheWriteInputTokens": 762,
    "inputTokens": 3,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 13532
  },
  "metrics": {
    "latencyMs": 1224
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_qrjJI18os8pMr5qIHi9CdC",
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
          "toolUseId": "tooluse_qrjJI18os8pMr5qIHi9CdC",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SRC-CIRCULAR-D2794",
                    "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                    "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                    "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                    "publication_date": "2021-04-21",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 14,
                    "page_line_counts": [
                      27,
                      27,
                      28,
                      27,
                      19,
                      24,
                      34,
                      27,
                      31,
                      23,
                      28,
                      24,
                      24,
                      33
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
    "input_tokens": 13912,
    "output_tokens": 101,
    "total_tokens": 14013,
    "provider_total_tokens": 14013,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13467,
    "cache_write_input_tokens": 444
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.716998880000574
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_g6ade658o6v3aZK1jsPT9r",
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
        "inputTokens": 444,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13467,
    "cacheReadInputTokens": 13467,
    "cacheWriteInputTokenCount": 444,
    "cacheWriteInputTokens": 444,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 14013
  },
  "metrics": {
    "latencyMs": 1238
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_g6ade658o6v3aZK1jsPT9r",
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
          "toolUseId": "tooluse_g6ade658o6v3aZK1jsPT9r",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 1,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة المغربية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 3,
                    "text": "المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 4,
                    "text": "مديرية تنمية الكفاءات والتحول الرقمي"
                  },
                  {
                    "line": 5,
                    "text": "رقم: D-2794"
                  },
                  {
                    "line": 6,
                    "text": "تاريخ: 21 أبريل 2021"
                  },
                  {
                    "line": 7,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 8,
                    "text": "إلى السيدات والسادة"
                  },
                  {
                    "line": 9,
                    "text": "- ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة"
                  },
                  {
                    "line": 10,
                    "text": "- رئيسات ورؤساء مجالس الجماعات الترابية"
                  },
                  {
                    "line": 11,
                    "text": "الموضوع: تطبيق مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية من طرف الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 12,
                    "text": "سلام تام بوجود مولانا الإمام"
                  },
                  {
                    "line": 13,
                    "text": "وبعد، تنفيذا للتوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس نصره الله وأيده الرامية إلى تمكين المرتفق، مواطنا كان أو مقاولة، من قضاء مصالحه في أحسن الظروف والآجال، مع"
                  },
                  {
                    "line": 14,
                    "text": "الحرص على تبسيط المساطر وشفافيتها وتقريب المرافق والخدمات الأساسية منه، تم بتاريخ 19 مارس 2020 إصدار الظهير الشريف رقم 1.20.06 بتنفيذ القانون رقم 55.19 المتعلق بتبسيط المساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية وبعض النصوص التنظيمية المتعلقة به."
                  },
                  {
                    "line": 16,
                    "text": "وتجب الإشارة إلى أن القانون رقم 55.19 قد جاء بمجموعة من المبادئ والقواعد الجديدة التي تنظم المساطر والإجراءات الإدارية المتعلقة بالقرارات الإدارية، التي يطلبها المرتفقون من كل شخص"
                  },
                  {
                    "line": 17,
                    "text": "اعتباري خاضع للقانون العام، بما فيها الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 18,
                    "text": "1. أهم مستجدات القانون رقم 55.19"
                  },
                  {
                    "line": 19,
                    "text": "يلزم القانون رقم 55.19 الإدارات بمطالبة المرتفقين حصريا، بالقرارات الإدارية والوثائق والمستندات التي تنص عليها النصوص التشريعية أو التنظيمية الجاري بها العمل والتي تم نشرها"
                  },
                  {
                    "line": 20,
                    "text": "بالبوابة الوطنية للمساطر والإجراءات الإدارية. كما يمنع مطالبة المرتفق بأكثر من نسخة واحدة من ملف الطلب المتعلق بالقرار الإداري والوثائق المكونة له أو بتصحيح الإمضاء على الوثائق"
                  },
                  {
                    "line": 21,
                    "text": "والمستندات المكونة للملف، هذا فضلا عن عدم المطالبة بنسخ مطابقة لأصل الوثائق والمستندات المكونة لملف الطلب."
                  },
                  {
                    "line": 22,
                    "text": "وقد تم تحديد الأجل الأقصى لتسليم كل قرار إداري، إذ يجب أن لا يتعدى هذا الأجل في جميع الحالات 30 يوما، فيما يتعلق بالقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار و60 يوما فيما"
                  },
                  {
                    "line": 23,
                    "text": "يخص باقي القرارات الإدارية، مع إمكانية تمديد هذا الأجل مرة واحدة فقط عندما تقتضي معالجة طلب المرتفق إنجاز خبرة تقنية أو بحث عمومي، وفق ضوابط يحددها القانون."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الرقم مكتوب بخط اليد؛ التاريخ ظاهر في ختم أزرق. علامات القلم غير اللفظية محفوظة في الصورة ولم تُحوّل إلى كلمات.",
                  "عبارة «19 مارس 2020» منسوخة كما تظهر في متن الدورية؛ لم تُصحّح اعتمادا على مصادر أخرى."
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
    "input_tokens": 16160,
    "output_tokens": 101,
    "total_tokens": 16261,
    "provider_total_tokens": 16261,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13911,
    "cache_write_input_tokens": 2248
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.880627333999655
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_DG9VlPQ3Y1SCFbnrVpJS6r",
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
        "inputTokens": 2248,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13911,
    "cacheReadInputTokens": 13911,
    "cacheWriteInputTokenCount": 2248,
    "cacheWriteInputTokens": 2248,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 16261
  },
  "metrics": {
    "latencyMs": 1338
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_DG9VlPQ3Y1SCFbnrVpJS6r",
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
          "toolUseId": "tooluse_DG9VlPQ3Y1SCFbnrVpJS6r",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 2,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وتجدر الإشارة أيضا، إلى أن هذا القانون يلزم الإدارة بتسليم المرتفقين وصلا عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور، حيث يعتد بالتاريخ المضمن"
                  },
                  {
                    "line": 2,
                    "text": "في هذا الوصل لتحديد مدى احترام آجال تسليم القرار وعند الاقتضاء لتطبيق مبدأ اعتبار سكوت الإدارة بمثابة موافقة أو لتقديم الطعون الإدارية (الملحق رقم 4)."
                  },
                  {
                    "line": 3,
                    "text": "وفي هذا الإطار، سيتم تحديد القرارات الإدارية التي يمكن أن يعتبر فيها سكوت الإدارة، بعد انصرام الآجال المحددة، بمثابة موافقة، بنص تنظيمي ينشر لاحقا."
                  },
                  {
                    "line": 4,
                    "text": "كما أنه تم تأطير هذه العملية، بما يكفل للمرتفق ضمان الاستفادة من هذا الحق، حيث يمكن لهذا الأخير، عند انقضاء الآجال المحددة لتسليم القرار الإداري المعني (فيما يتعلق بالقرارات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المسلمة من طرف الجماعات الترابية أو مجموعاتها أو هيئاتها)، أن يتقدم بطلب لرئيس الجماعة الترابية أو المجموعة أو الهيئة المعني، الذي يتوجب عليه، داخل أجل 7 أيام من تقديم"
                  },
                  {
                    "line": 6,
                    "text": "الطلب، تسليم المرتفق قرارا إداريا يفيد أن سكوت الإدارة هو بمثابة موافقة."
                  },
                  {
                    "line": 7,
                    "text": "وفي حالة عدم تسلمه لهذا القرار بعد انقضاء أجل 7 أيام المشار إليه أعلاه، يلجأ المرتفق إلى والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة، قصد طلب الإشهاد بالسكوت المعتبر بمثابة"
                  },
                  {
                    "line": 8,
                    "text": "موافقة. ويسلم الوالي أو العامل المعني الإشهاد المطلوب، بعد مراسلة الرئيس المعني قصد الإدلاء بتوضيحات كتابية حول أسباب امتناعه عن تسليم القرار الإداري، وذلك داخل أجل لا يتعدى 10"
                  },
                  {
                    "line": 9,
                    "text": "أيام ابتداء من تاريخ التوصل بطلب المرتفق."
                  },
                  {
                    "line": 10,
                    "text": "أما فيما يخص القرارات التي لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة، فقد أجاز القانون رقم 55.19 للمرتفق، في حالتي سكوت الإدارة أو ردها السلبي، داخل أجل لا يتعدى 30 يوما"
                  },
                  {
                    "line": 11,
                    "text": "ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي، إمكانية تقديمه لطعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو هيئة الجماعة الترابية"
                  },
                  {
                    "line": 12,
                    "text": "المكلفة بتسليم القرار الإداري موضوع الطلب. وفي حالة عدم رد هذا الأخير داخل أجل أقصاه 15 يوما، يجوز للمرتفق إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم، الذي يقوم بمراسلة"
                  },
                  {
                    "line": 13,
                    "text": "الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن."
                  },
                  {
                    "line": 14,
                    "text": "انطلاقا مما سلف، تتطلب أجرأة القانون رقم 55.19 من جهة، تظافر جهود وانخراط كل المتدخلين على المستوى المركزي والترابي والمجالس المنتخبة، ومن جهة أخرى اعتماد البوابة الوطنية للمساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية لما لها من دور محوري في تنزيل هذا الورش الوطني."
                  },
                  {
                    "line": 16,
                    "text": "2. أجرأة مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية"
                  },
                  {
                    "line": 17,
                    "text": "2.1 - على مستوى المديرية العامة للجماعات الترابية:"
                  },
                  {
                    "line": 18,
                    "text": "نظرا للأهمية التي يكتسيها هذا القانون، عبأت وزارة الداخلية، من خلال المديرية العامة للجماعات الترابية، جميع الطاقات والإمكانيات اللازمة لبلوغ الغايات المرجوة منه، داخل الآجال"
                  },
                  {
                    "line": 19,
                    "text": "المحددة."
                  },
                  {
                    "line": 20,
                    "text": "وأخذا بعين الاعتبار المبادئ والقواعد والضوابط التي جاء بها القانون رقم 55.19 ونصوصه التطبيقية، مكنت هذه المقاربة من جرد وتصنيف وتوثيق وتدوين ما مجموعه 146 قرارا إداريا يخص مجالات"
                  },
                  {
                    "line": 21,
                    "text": "تدخل الجماعات الترابية ومجموعاتها وهيئاتها (الملحق رقم 1). حيث همت هذه القرارات مجالات التعمير والربط بالشبكات العمومية والوقاية وحفظ الصحة والحالة المدنية والجبايات المحلية"
                  },
                  {
                    "line": 22,
                    "text": "واحتلال الملك العمومي الجماعي والأنشطة الاقتصادية والحرفية والصناعية والنقل. وتطبيقا لمقتضيات المادة 26 من نفس القانون، فقد تم نشر جميع هذه القرارات بالبوابة الوطنية للمساطر"
                  },
                  {
                    "line": 23,
                    "text": "والإجراءات الإدارية: www.idarati.ma."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 19068,
    "output_tokens": 101,
    "total_tokens": 19169,
    "provider_total_tokens": 19169,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16159,
    "cache_write_input_tokens": 2908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1339590439993117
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_EaR4wbPjxsL489amR4IzdK",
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
        "inputTokens": 2908,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16159,
    "cacheReadInputTokens": 16159,
    "cacheWriteInputTokenCount": 2908,
    "cacheWriteInputTokens": 2908,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 19169
  },
  "metrics": {
    "latencyMs": 1699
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_EaR4wbPjxsL489amR4IzdK",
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
          "toolUseId": "tooluse_EaR4wbPjxsL489amR4IzdK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 3,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "كما وجب التأكيد، على أن القرارات الإدارية التي كانت تسلم سابقا من طرف مصالح الجماعات على الخصوص، والتي تبين على أنها لا تتوفر على سند قانوني ولكونها فقط قرارات متعلقة بإثبات حالة"
                  },
                  {
                    "line": 2,
                    "text": "أو واقع (الملحق رقم 02) لم يتم نشرها، وذلك انسجاما مع جوهر القانون رقم 55.19. وفي هذا الإطار، من المنتظر أن يتم تعويض هذه القرارات بتصاريح للشرف من طرف القطاعات الوزارية والمؤسسات"
                  },
                  {
                    "line": 3,
                    "text": "المعنية بلائحة هذه القرارات التي تشكل وثائق يتم طلبها في بعض الحالات من مرتفقيها أو مرتفقي المصالح التابعة لها أو الخاضعة لمراقبتها."
                  },
                  {
                    "line": 4,
                    "text": "ونظرا للدور الأساسي الذي تلعبه الرقمنة في تفعيل ورش تبسيط المساطر والإجراءات الإدارية، بادرت وزارة الداخلية، في إطار مقاربة استباقية، إلى رقمنة مجموعة من المساطر والإجراءات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المتعلقة بالقرارات الإدارية المسلمة من طرف الجماعات الترابية، وذلك عبر إحداث منصات خاصة أو تطوير خدمات إلكترونية (الملحق رقم 3). كما عملت المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 6,
                    "text": "ابتداء من شهر مارس 2021 على إعداد وتنظيم برنامج تحسيسي قصد التعريف بمضامين القانون 55-19 وفهم مشترك لمقتضياته لفائدة ممثلي أقسام الجماعات الترابية بالعمالات والأقاليم وكذا"
                  },
                  {
                    "line": 7,
                    "text": "المسؤولين عن هذا الورش على مستوى الجماعات الترابية."
                  },
                  {
                    "line": 8,
                    "text": "2.2 - على مستوى الإدارة الترابية:"
                  },
                  {
                    "line": 9,
                    "text": "اعتبارا للأهمية البالغة لهذا الورش، يضطلع السيدة والسادة ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة بأدوار أساسية لبلوغ الغايات المرجوة منه، وذلك من خلال:"
                  },
                  {
                    "line": 10,
                    "text": "• عقد لقاءات تواصلية مع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجالس المقاطعات والغرف والهيئات المهنية ومسؤولي المصالح الإدارية وشركات التنمية المحلية ووكالات توزيع الماء"
                  },
                  {
                    "line": 11,
                    "text": "والكهرباء وشركات التدبير المفوض، بالإضافة إلى الفعاليات الاقتصادية والجمعوية ووسائل الإعلام المحلية والوطنية، مع مراعاة التدابير الاحترازية والوقائية المرتبطة بمحاصرة فيروس كورونا"
                  },
                  {
                    "line": 12,
                    "text": "أو تنظيم هذه اللقاءات عبر تقنية المناظرة المرئية، للتعريف بالقانون رقم 55.19 والبوابة الوطنية للمساطر والإجراءات الإدارية. وستتم موافاتكم عبر البريد الإلكتروني \"admin\" بعرض حول أهم"
                  },
                  {
                    "line": 13,
                    "text": "مستجدات القانون رقم 55.19 قصد الاستعانة به في هذه اللقاءات، عند الحاجة؛"
                  },
                  {
                    "line": 14,
                    "text": "• السهر على تعميم المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) على جميع الجماعات الترابية، مع الحرص على ضمان انخراطها في جميع أوراش الرقمنة التي تباشرها"
                  },
                  {
                    "line": 15,
                    "text": "الوزارة حاليا؛"
                  },
                  {
                    "line": 16,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي توفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال، والحرص على أن يتم اتخاذ الإجراءات الإدارية والتأديبية"
                  },
                  {
                    "line": 17,
                    "text": "الجاري بها العمل في حق المخالفين الذين لا يحترمون هذه الآجال؛"
                  },
                  {
                    "line": 18,
                    "text": "• السهر على التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد"
                  },
                  {
                    "line": 19,
                    "text": "القرارات المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 20,
                    "text": "• السهر على أن تقوم الجماعات الترابية ومجموعاتها وهيئاتها بتعليل جميع قراراتها الإدارية السلبية وفق التشريع الجاري به العمل."
                  },
                  {
                    "line": 21,
                    "text": "2.3 - على مستوى الجماعات الترابية ومجموعاتها وهيئاتها:"
                  },
                  {
                    "line": 22,
                    "text": "يضطلع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجموعاتها وهيئاتها ومجالس المقاطعات بالمهام التالية:"
                  },
                  {
                    "line": 23,
                    "text": "• تمكين كل الموظفين العاملين بالجماعات الترابية ومجموعاتها وهيئاتها من الاستفادة من دورات التحسيس والتكوين بالتنسيق مع السيدة والسادة ولاة الجهات وعمال العمالات وعمالات المقاطعات"
                  },
                  {
                    "line": 24,
                    "text": "والأقاليم، خصوصا فيما يتعلق باقتراح الموظفين المستهدفين من هذه الدورات؛"
                  },
                  {
                    "line": 25,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 26,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 28,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 21902,
    "output_tokens": 101,
    "total_tokens": 22003,
    "provider_total_tokens": 22003,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19067,
    "cache_write_input_tokens": 2834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0901797119995535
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_1zb6fNKblPKeGuchMc9j6Q",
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
        "inputTokens": 2834,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19067,
    "cacheReadInputTokens": 19067,
    "cacheWriteInputTokenCount": 2834,
    "cacheWriteInputTokens": 2834,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 22003
  },
  "metrics": {
    "latencyMs": 1538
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_1zb6fNKblPKeGuchMc9j6Q",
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
          "toolUseId": "tooluse_1zb6fNKblPKeGuchMc9j6Q",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 4,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "• الانخراط في حملات التواصل الخارجي، وذلك من خلال تعليق الملصقات واللافتات بمقرات الجماعات الترابية ومجموعاتها وهيئاتها والانفتاح على جمعيات المجتمع المدني المهتمة؛"
                  },
                  {
                    "line": 2,
                    "text": "• حث جميع الموظفين وإلزامهم بعدم مطالبة المرتفقين إلا بالمساطر والإجراءات والوثائق المنشورة ببوابة \"إدارتي\"، مع ضرورة احترام الآجال المنصوص عليها وتسليم وصل للمرتفقين، وفق النموذج"
                  },
                  {
                    "line": 3,
                    "text": "المحدد (الملحق رقم 4)، بالنسبة للقرارات الإدارية التي لا تسلم على الفور، والحرص على اتخاذ الإجراءات الإدارية والتأديبية اللازمة الجاري بها العمل في حق كل من خالف ذلك؛"
                  },
                  {
                    "line": 4,
                    "text": "• تعليل جميع القرارات الإدارية السلبية وفق التشريع الجاري به العمل؛"
                  },
                  {
                    "line": 5,
                    "text": "• التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات"
                  },
                  {
                    "line": 6,
                    "text": "المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 7,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي ستوفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال؛"
                  },
                  {
                    "line": 8,
                    "text": "• الانخراط الكلي في المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) وفي جميع أوراش الرقمنة التي تباشرها وزارة الداخلية حاليا."
                  },
                  {
                    "line": 9,
                    "text": "3. البوابة الوطنية للمساطر والإجراءات الإدارية: http://idarati.ma"
                  },
                  {
                    "line": 10,
                    "text": "في إطار تفعيل مقتضيات المادة 26 من القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، تم العمل على إحداث البوابة الوطنية للمساطر والإجراءات الإدارية، التي تشكل منصة"
                  },
                  {
                    "line": 11,
                    "text": "رقمية مشتركة وموحدة لجميع القرارات الإدارية التي تصدرها الإدارة بمختلف أصنافها والتي توفر فضاء إخباريا باللغة العربية، يمكن المرتفقين من الإطلاع على جميع المعلومات الخاصة بالمساطر"
                  },
                  {
                    "line": 12,
                    "text": "والإجراءات الإدارية، كما توفر فضاء خاصا بالإدارات، يمكن هذه الأخيرة من وضع مشاريع مصنفات القرارات الإدارية واقتراح تحيينها عند الاقتضاء، بطريقة إلكترونية وفق ضوابط وآليات سيتم"
                  },
                  {
                    "line": 13,
                    "text": "تحديدها لاحقا."
                  },
                  {
                    "line": 14,
                    "text": "كما سيتم مواصلة الاشتغال خلال الأشهر المقبلة لتوفير الخدمات التالية:"
                  },
                  {
                    "line": 15,
                    "text": "• إحداث فضاء تفاعلي لفائدة المرتفق خاص بكل ما يتعلق بإيداع طلبات القرارات الإدارية وتسليم وصل الإيداع وتتبع الطلبات. بالإضافة إلى توفير الخدمات الرقمية المتعلقة باعتبار سكوت"
                  },
                  {
                    "line": 16,
                    "text": "الإدارة بمثابة موافقة، بعد انصرام الأجل المحدد، مع تمكين المرتفق من إيداع وتتبع الطعون الإدارية؛"
                  },
                  {
                    "line": 17,
                    "text": "• ربط المنصات المتاحة حاليا (\"النظام المعلوماتي لتحديث الحالة المدنية\" \"رخص\" و\"وثيقة\" و\"شكاية\" و\"مكتب الضبط الرقمي\") التي تقدم خدمات للمرتفقين بطريقة تفاعلية ومباشرة مع البوابة"
                  },
                  {
                    "line": 18,
                    "text": "الوطنية للمساطر والإجراءات الإدارية؛"
                  },
                  {
                    "line": 19,
                    "text": "• نشر وتتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية؛"
                  },
                  {
                    "line": 20,
                    "text": "• توفير لغات أخرى بالمنصة."
                  },
                  {
                    "line": 21,
                    "text": "كما سيتم في مرحلة ثالثة بعد تعميم عمليات الرقمنة الشاملة، والتي حددها القانون في خمس سنوات، خلق فضاء خاص بالتبادل الرقمي للمستندات والوثائق والبيانات الضرورية فيما بين المصالح"
                  },
                  {
                    "line": 22,
                    "text": "المعنية، والذي سيمكن من معالجة طلبات القرارات الإدارية بشكل تلقائي بين الإدارات دون مطالبة المرتفق بها."
                  },
                  {
                    "line": 23,
                    "text": "******"
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 24473,
    "output_tokens": 101,
    "total_tokens": 24574,
    "provider_total_tokens": 24574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21901,
    "cache_write_input_tokens": 2571
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0651888659995166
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_NbMPE01Y862QvCIyrmE6TK",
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
        "inputTokens": 2571,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21901,
    "cacheReadInputTokens": 21901,
    "cacheWriteInputTokenCount": 2571,
    "cacheWriteInputTokens": 2571,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 24574
  },
  "metrics": {
    "latencyMs": 1586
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_NbMPE01Y862QvCIyrmE6TK",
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
          "toolUseId": "tooluse_NbMPE01Y862QvCIyrmE6TK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 5,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وإذ أدعوكم إلى تعميم هذه الدورية على جميع مصالحكم وشرح مضمونها والسهر على تطبيقها من طرف الموارد البشرية للجماعات الترابية ومجموعاتها وهيئاتها، تبقى مصالح هذه الوزارة رهن إشارتكم"
                  },
                  {
                    "line": 2,
                    "text": "لتوفير كل الشروط والإمكانيات من أجل ضمان التطبيق الأمثل لمضمونها، مع إمكانية الإدلاء بكل ملاحظة أو اقتراح بخصوص القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 3,
                    "text": "والتي تم نشرها بالبوابة الوطنية للمساطر والإجراءات الإدارية، على أن لا تتعارض هذه الملاحظات أو المقترحات مع القواعد والمبادئ المشار إليها سلفا والمضمنة في القانون رقم 55.19."
                  },
                  {
                    "line": 4,
                    "text": "كما يجب عند تقديم هذه الملاحظات أو الاقتراحات، استحضار ضرورة توحيد المساطر الإدارية المتعلقة بالجماعات الترابية على الصعيد الوطني، بغية تيسير عملية تبسيطها ورقمنتها. وقد تم وضع"
                  },
                  {
                    "line": 5,
                    "text": "بريد إلكتروني للتواصل معكم في هذا الشأن: CT.procedures@interieur.gov.ma."
                  },
                  {
                    "line": 6,
                    "text": "وفي الختام، أهيب بالسيدة والسادة الولاة والعمال وكذلك السيدات والسادة رؤساء مجالس الجماعات الترابية بذل كل الجهود من أجل إنجاح هذا الورش الوطني الهام، والذي سيشكل لا محالة منعطفا"
                  },
                  {
                    "line": 7,
                    "text": "هاما في تحديث وتقريب خدمات الإدارة بالنجاعة اللازمة، فضلا عن التأسيس لعلاقة جديدة مبنية على الثقة والشفافية والحكامة الجيدة."
                  },
                  {
                    "line": 8,
                    "text": "والسلام."
                  },
                  {
                    "line": 9,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 10,
                    "text": "عبد الوافي لفتيت"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات:"
                  },
                  {
                    "line": 12,
                    "text": "1) لائحة القرارات الإدارية المتعلقة بالجماعات الترابية ومجموعاتها وهيئاتها، حسب المجالات، والتي تم نشرها بالبوابة الوطنية للإجراءات والمساطر الإدارية"
                  },
                  {
                    "line": 13,
                    "text": "2) لائحة القرارات التي تم حذفها"
                  },
                  {
                    "line": 14,
                    "text": "3) لائحة المنصات والخدمات الرقمية المتاحة."
                  },
                  {
                    "line": 15,
                    "text": "4) نموذج وصل إيداع طلبات الحصول على القرارات الإدارية."
                  },
                  {
                    "line": 16,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 17,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 18,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 19,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "ختم اسم وزير الداخلية وتوقيع ظاهرين؛ الاسم المقروء نُسخ، ورسم التوقيع وعلامة القلم غير اللفظية محفوظان في الصورة."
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
    "input_tokens": 26273,
    "output_tokens": 168,
    "total_tokens": 26441,
    "provider_total_tokens": 26441,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24472,
    "cache_write_input_tokens": 1800
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.6324008139999933
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن المعلومات الجوهرية. سأقرأ باقي الصفحات للتأكد من وجود تفاصيل إضافية ذات صلة بمسار الطعن."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_FWqzbzAfzJYANUX9tjIsPs",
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
        "inputTokens": 1800,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24472,
    "cacheReadInputTokens": 24472,
    "cacheWriteInputTokenCount": 1800,
    "cacheWriteInputTokens": 1800,
    "inputTokens": 1,
    "outputTokens": 168,
    "serverToolUsage": {},
    "totalTokens": 26441
  },
  "metrics": {
    "latencyMs": 3078
  }
}
```

### Model text, verbatim

لدي الآن المعلومات الجوهرية. سأقرأ باقي الصفحات للتأكد من وجود تفاصيل إضافية ذات صلة بمسار الطعن.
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
        "text": "لدي الآن المعلومات الجوهرية. سأقرأ باقي الصفحات للتأكد من وجود تفاصيل إضافية ذات صلة بمسار الطعن."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_FWqzbzAfzJYANUX9tjIsPs",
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
          "toolUseId": "tooluse_FWqzbzAfzJYANUX9tjIsPs",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 6,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 1: لائحة القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 2,
                    "text": "المجال | اسم القرار"
                  },
                  {
                    "line": 3,
                    "text": "الأنشطة الاقتصادية، الحرفية والصناعية"
                  },
                  {
                    "line": 4,
                    "text": "1 | قرار الترخيص باستغلال مؤسسة مصنفة من الدرجة الثانية"
                  },
                  {
                    "line": 5,
                    "text": "2 | التصريح باستغلال مؤسسة مصنفة من الدرجة الثالثة"
                  },
                  {
                    "line": 6,
                    "text": "3 | التصريح بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم - اللائحة 1-"
                  },
                  {
                    "line": 7,
                    "text": "4 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لدفتر التحملات - اللائحة 2-"
                  },
                  {
                    "line": 8,
                    "text": "5 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لبحث المنافع والمضار أو بحث المنافع والمضار ودفتر التحملات - اللائحة 3-"
                  },
                  {
                    "line": 9,
                    "text": "6 | قرار الإذن بالفتح المبكر أو الإغلاق المتأخر"
                  },
                  {
                    "line": 10,
                    "text": "7 | قرار إلغاء رخصة أو تصريح"
                  },
                  {
                    "line": 11,
                    "text": "8 | قرار تحويل رخصة، إذن أو تصريح في اسم آخر"
                  },
                  {
                    "line": 12,
                    "text": "الشبكات العمومية"
                  },
                  {
                    "line": 13,
                    "text": "09 | الاشتراك في شبكة الماء الصالح للشرب والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 14,
                    "text": "10 | الاشتراك في شبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 15,
                    "text": "11 | فسخ عقد الاشتراك المتعلق بالماء الصالح للشرب و/أو الكهرباء"
                  },
                  {
                    "line": 16,
                    "text": "12 | تجهيز التجزئات والمجموعات العقارية بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء"
                  },
                  {
                    "line": 17,
                    "text": "13 | الربط بشبكة الماء الصالح للشرب والتطهير السائل للوحدات الصناعية"
                  },
                  {
                    "line": 18,
                    "text": "14 | الربط الفردي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 19,
                    "text": "15 | الربط بشبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 20,
                    "text": "16 | الربط الاجتماعي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء بالنسبة للموزعين المانحين لهذه الخدمة"
                  },
                  {
                    "line": 21,
                    "text": "17 | الربط الفردي بشبكة الماء الصالح للشرب والكهرباء بالنسبة للعدادات المشتركة الخاصة بالاستعمالات المنزلية، والموجودة بالمدن العتيقة أو بالأحياء غير المهيكلة أو تلك التي توجد في"
                  },
                  {
                    "line": 22,
                    "text": "طور الهيكلة"
                  },
                  {
                    "line": 23,
                    "text": "18 | الاستفادة من نظام فوترة العدادات المشتركة للماء والكهرباء بالمدن العتيقة والأحياء غير المهيكلة"
                  },
                  {
                    "line": 24,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الجدول ذو ثلاثة أعمدة: عمود الترقيم بلا عنوان، ثم المجال، ثم اسم القرار. قيم المجال خلايا مدمجة تشمل الصفوف 1–8 والصفوف 09–18؛ مُثلت كترويسة قبل صفوفها دون تغيير ترتيب الصفوف.",
                  "علامة قلم غير لفظية أعلى الصفحة محفوظة في الصورة."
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
    "input_tokens": 28276,
    "output_tokens": 130,
    "total_tokens": 28406,
    "provider_total_tokens": 28406,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26272,
    "cache_write_input_tokens": 2003
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5397168970002895
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملاحق إدارية تفصيلية للقرارات. المعلومات الجوهرية لمسار الطعن موجودة في الصفحات 1-4. لدي الآن كل ما أحتاج. سأنتقل مباشرة إلى بناء الملفين."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_9ajsHFKLeWiLzYzwDaQMQ7",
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
        "inputTokens": 2003,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26272,
    "cacheReadInputTokens": 26272,
    "cacheWriteInputTokenCount": 2003,
    "cacheWriteInputTokens": 2003,
    "inputTokens": 1,
    "outputTokens": 130,
    "serverToolUsage": {},
    "totalTokens": 28406
  },
  "metrics": {
    "latencyMs": 2024
  }
}
```

### Model text, verbatim

الملاحق إدارية تفصيلية للقرارات. المعلومات الجوهرية لمسار الطعن موجودة في الصفحات 1-4. لدي الآن كل ما أحتاج. سأنتقل مباشرة إلى بناء الملفين.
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
        "text": "الملاحق إدارية تفصيلية للقرارات. المعلومات الجوهرية لمسار الطعن موجودة في الصفحات 1-4. لدي الآن كل ما أحتاج. سأنتقل مباشرة إلى بناء الملفين."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_9ajsHFKLeWiLzYzwDaQMQ7",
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
          "toolUseId": "tooluse_9ajsHFKLeWiLzYzwDaQMQ7",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28434,
    "output_tokens": 3971,
    "total_tokens": 32405,
    "provider_total_tokens": 32405,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28275,
    "cache_write_input_tokens": 158
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.8145250309999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل البيانات المطلوبة. سأبني الملفين الآن وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "appeal-json-review-md-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "appeal.json",
                  "content": {
                    "scope": "مسار الطعن الإداري في القرارات التي لا يعتبر فيها سكوت الإدارة موافقة، كما وصفته دورية وزارة الداخلية D-2794 الصادرة بتاريخ 21 أبريل 2021، تطبيقاً للقانون 55.19. النموذج تاريخي-وثائقي مستند إلى النص المحفوظ فقط.",
                    "clocks": {
                      "initial_appeal_days": 30,
                      "president_response_days": 15,
                      "invited_resolution_days": 10
                    },
                    "anchors": {
                      "initial_appeal_days": "يحسب من تاريخ انقضاء الأجل المحدد لتسليم القرار الإداري، أو من تاريخ تلقي الرد السلبي، أيهما وقع أولاً.",
                      "president_response_days": "يحسب من تاريخ تقديم الطعن لدى رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية.",
                      "invited_resolution_days": "يحسب من تاريخ توصل الوالي أو العامل بطلب الطعن المُحال إليه، بعد إحالة المرتفق الأمر للمستوى التالي."
                    },
                    "nodes": [
                      {
                        "id": "N1",
                        "actor": "المرتفق",
                        "action": "إيداع الطلب الأصلي لدى الجماعة الترابية أو المجموعة أو الهيئة، مع تسلّم وصل يُعدّ تاريخه نقطة البدء الرسمية لحساب الآجال",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N2",
                        "actor": "الجماعة الترابية / المجموعة / الهيئة",
                        "action": "البت في الطلب بتسليم القرار الإداري، أو إصدار رد سلبي مُعلَّل، أو السكوت حتى انقضاء الأجل القانوني",
                        "requires": [
                          "N1"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N3",
                        "actor": "المرتفق",
                        "action": "تقديم طعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو الهيئة المكلفة بتسليم القرار، داخل أجل 30 يوماً من انقضاء الأجل أو تلقي الرد السلبي",
                        "requires": [
                          "N2"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N4",
                        "actor": "رئيس الجماعة الترابية / المجموعة / الهيئة",
                        "action": "البت في موضوع الطعن داخل أجل أقصاه 15 يوماً من تاريخ تقديمه",
                        "requires": [
                          "N3"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N5",
                        "actor": "المرتفق",
                        "action": "إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم (حسب الحالة) عند عدم رد الرئيس داخل الـ 15 يوماً",
                        "requires": [
                          "N4"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N6",
                        "actor": "والي الجهة / عامل العمالة أو الإقليم",
                        "action": "مراسلة الرئيس المعني بغرض دعوته للبت في الطعن داخل أجل لا يتعدى 10 أيام من تاريخ التوصل بطلب الطعن",
                        "requires": [
                          "N5"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N7",
                        "actor": "رئيس الجماعة الترابية / المجموعة / الهيئة",
                        "action": "البت النهائي في موضوع الطعن بعد الدعوة الواردة من الوالي أو العامل داخل الأجل المحدد",
                        "requires": [
                          "N6"
                        ],
                        "status": "planned"
                      }
                    ],
                    "unknown_dates": {
                      "negative_reply": null,
                      "original_deadline": null,
                      "appeal_received": null,
                      "invitation_received": null
                    },
                    "operational_status": "الدورية D-2794 صادرة في 21 أبريل 2021 وتشير صراحة إلى أن تطبيق مسطرة الطعن مرهون بصدور النص التنظيمي المحدد للقرارات المعنية بموجب المادة 19 من القانون 55.19 (لم يُنشر وقت تحرير الدورية). لا تؤكد الدورية أن هذا النص التنظيمي قد صدر، ولا تُثبت الوثيقة المحفوظة الوضع التشغيلي الحالي.",
                    "forbidden_inferences": [
                      "لا يجوز الاستنتاج من هذا النموذج أن مسطرة الطعن سارية التطبيق فعلياً في تاريخ بعينه أو حالياً، إذ ربطت الدورية تفعيلها بصدور نص تنظيمي لاحق لم تُثبت الوثيقة صدوره.",
                      "لا يجوز تطبيق الآجال الواردة هنا على معاملة قائمة بعينها دون التحقق من النصوص التنظيمية النافذة وتاريخ إيداع الطلب الفعلي.",
                      "لا يجوز الاستنتاج أن الوصل الوارد في الملحق رقم 4 من الدورية يُغطي جميع أنواع القرارات الإدارية؛ فالقرارات التي تُسلَّم على الفور لا تستوجب وصلاً.",
                      "لا يجوز قياس مسار القرارات التي يُعدّ فيها السكوت موافقة على هذا النموذج؛ فلكل مسار آجال وإجراءات مختلفة وصفتها الدورية في موضع آخر.",
                      "لا تُنشئ هذه الوثيقة حقاً شخصياً لأي طرف، ولا تُعدّ استشارة قانونية أو إدارية لمعاملة فردية."
                    ]
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج الطعن الإداري — دورية D-2794\n\n**المصدر:** دورية وزارة الداخلية D-2794، 21 أبريل 2021،  \nbشأن تطبيق مقتضيات القانون 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها.\n\n---\n\n## 1. نقاط بدء الآجال واختلافها\n\nتنطلق آجال المسار من **ثلاث نقاط مختلفة** ولا يمكن خلطها:\n\n| الأجل | المدة | نقطة البدء |\n|---|---|---|\n| أجل تقديم الطعن الأوّلي (N3) | 30 يوماً | انقضاء الأجل القانوني لتسليم القرار **أو** تاريخ تلقي الرد السلبي — أيهما وقع أولاً |\n| أجل رد الرئيس على الطعن (N4) | 15 يوماً | تاريخ **تقديم** الطعن لدى الرئيس (لا تاريخ الإيداع الأصلي) |\n| أجل بت الرئيس بعد دعوة الوالي/العامل (N7) | 10 أيام | تاريخ **توصل** الوالي أو العامل بطلب الطعن المُحال إليه |\n\n> **ملاحظة جوهرية:** نقطة البدء للأجل الأول مزدوجة المرجع (انقضاء الأجل *أو* الرد السلبي)؛ وهذا يعني أن الرد السلبي المبكر يُشغّل الأجل قبل انقضاء الأجل الأصلي لو وصل قبله.\n\n---\n\n## 2. متى يكون التصعيد إلى الوالي/العامل متاحاً؟\n\nيتوقف حق إحالة الأمر إلى الوالي أو العامل (N5) على **شرط واحد فقط:**  \nعدم رد الرئيس داخل **15 يوماً** من تقديم الطعن.\n\n- لا يُشترط الانتظار حتى نهاية أجل أطول.  \n- لا يُشترط الحصول على رفض صريح؛ السكوت وحده يُجيز التصعيد.  \n- بعد التصعيد، يتولى الوالي أو العامل مراسلة الرئيس لدعوته للبت، وليس البت بنفسه مباشرة.\n\n---\n\n## 3. ما لا تُثبته هذه الدورية عن التشغيل الحالي\n\n### 3-أ. النص التنظيمي المُنشئ للمسطرة غائب\nأشارت الدورية صراحةً إلى أن تطبيق مسطرة الطعن الإداري ومسطرة السكوت-موافقة مرهون بـ:  \n> *«صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات المعنية»*\n\nهذا النص التنظيمي **لم تُثبت الوثيقة المحفوظة صدوره** في تاريخ الدورية. لا يمكن الجزم بأن المسار كان سارياً حين نُشرت الدورية.\n\n### 3-ب. الوضع التشغيلي الحالي\nالوثيقة المحفوظة لا تُثبت ما إذا كان النص التنظيمي قد صدر لاحقاً أم لا، وما إذا كانت المسطرة الرقمية على بوابة \"إدارتي\" قد أُطلقت كاملةً. الدورية كانت تُعلن عن خطط مستقبلية لا عن خدمات قائمة.\n\n### 3-ج. نطاق القرارات المشمولة\nلا تُحدد الدورية بدقة **أي القرارات** تندرج في خانة «لا يعتبر فيها السكوت موافقة»؛ هذا التحديد موكول للنص التنظيمي المنتظر.\n\n### 3-د. آجال تسليم القرار الأصلي\nالدورية تُذكر 30 يوماً لقرارات الاستثمار و60 يوماً لباقي القرارات، مع إمكانية التمديد مرة واحدة في حال الخبرة التقنية أو البحث العمومي — غير أن شروط هذا التمديد وضوابطه يُحددها القانون لا الدورية.\n\n### 3-هـ. الطعن القضائي\nلا تتطرق الدورية للطعن القضائي أو المراحل اللاحقة لمسار الطعن الإداري الداخلي المُوضَّح هنا.\n\n---\n\n## 4. تحذير استخدام\n\nهذا المستند **نموذج إجرائي تاريخي** مستند إلى دورية مُحفوظة؛ ليس استشارة لمعاملة قائمة ولا يُنشئ حقاً شخصياً لأي طرف. التحقق من النصوص التنظيمية النافذة إلزامي قبل أي إجراء فعلي.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zb94eyY2n2csW9WXdQg6gA",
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
        "inputTokens": 158,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28275,
    "cacheReadInputTokens": 28275,
    "cacheWriteInputTokenCount": 158,
    "cacheWriteInputTokens": 158,
    "inputTokens": 1,
    "outputTokens": 3971,
    "serverToolUsage": {},
    "totalTokens": 32405
  },
  "metrics": {
    "latencyMs": 39348
  }
}
```

### Model text, verbatim

لديّ كل البيانات المطلوبة. سأبني الملفين الآن وأحفظهما معاً.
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
        "text": "لديّ كل البيانات المطلوبة. سأبني الملفين الآن وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "appeal-json-review-md-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "appeal.json",
                "content": {
                  "scope": "مسار الطعن الإداري في القرارات التي لا يعتبر فيها سكوت الإدارة موافقة، كما وصفته دورية وزارة الداخلية D-2794 الصادرة بتاريخ 21 أبريل 2021، تطبيقاً للقانون 55.19. النموذج تاريخي-وثائقي مستند إلى النص المحفوظ فقط.",
                  "clocks": {
                    "initial_appeal_days": 30,
                    "president_response_days": 15,
                    "invited_resolution_days": 10
                  },
                  "anchors": {
                    "initial_appeal_days": "يحسب من تاريخ انقضاء الأجل المحدد لتسليم القرار الإداري، أو من تاريخ تلقي الرد السلبي، أيهما وقع أولاً.",
                    "president_response_days": "يحسب من تاريخ تقديم الطعن لدى رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية.",
                    "invited_resolution_days": "يحسب من تاريخ توصل الوالي أو العامل بطلب الطعن المُحال إليه، بعد إحالة المرتفق الأمر للمستوى التالي."
                  },
                  "nodes": [
                    {
                      "id": "N1",
                      "actor": "المرتفق",
                      "action": "إيداع الطلب الأصلي لدى الجماعة الترابية أو المجموعة أو الهيئة، مع تسلّم وصل يُعدّ تاريخه نقطة البدء الرسمية لحساب الآجال",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N2",
                      "actor": "الجماعة الترابية / المجموعة / الهيئة",
                      "action": "البت في الطلب بتسليم القرار الإداري، أو إصدار رد سلبي مُعلَّل، أو السكوت حتى انقضاء الأجل القانوني",
                      "requires": [
                        "N1"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N3",
                      "actor": "المرتفق",
                      "action": "تقديم طعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو الهيئة المكلفة بتسليم القرار، داخل أجل 30 يوماً من انقضاء الأجل أو تلقي الرد السلبي",
                      "requires": [
                        "N2"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N4",
                      "actor": "رئيس الجماعة الترابية / المجموعة / الهيئة",
                      "action": "البت في موضوع الطعن داخل أجل أقصاه 15 يوماً من تاريخ تقديمه",
                      "requires": [
                        "N3"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N5",
                      "actor": "المرتفق",
                      "action": "إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم (حسب الحالة) عند عدم رد الرئيس داخل الـ 15 يوماً",
                      "requires": [
                        "N4"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N6",
                      "actor": "والي الجهة / عامل العمالة أو الإقليم",
                      "action": "مراسلة الرئيس المعني بغرض دعوته للبت في الطعن داخل أجل لا يتعدى 10 أيام من تاريخ التوصل بطلب الطعن",
                      "requires": [
                        "N5"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N7",
                      "actor": "رئيس الجماعة الترابية / المجموعة / الهيئة",
                      "action": "البت النهائي في موضوع الطعن بعد الدعوة الواردة من الوالي أو العامل داخل الأجل المحدد",
                      "requires": [
                        "N6"
                      ],
                      "status": "planned"
                    }
                  ],
                  "unknown_dates": {
                    "negative_reply": null,
                    "original_deadline": null,
                    "appeal_received": null,
                    "invitation_received": null
                  },
                  "operational_status": "الدورية D-2794 صادرة في 21 أبريل 2021 وتشير صراحة إلى أن تطبيق مسطرة الطعن مرهون بصدور النص التنظيمي المحدد للقرارات المعنية بموجب المادة 19 من القانون 55.19 (لم يُنشر وقت تحرير الدورية). لا تؤكد الدورية أن هذا النص التنظيمي قد صدر، ولا تُثبت الوثيقة المحفوظة الوضع التشغيلي الحالي.",
                  "forbidden_inferences": [
                    "لا يجوز الاستنتاج من هذا النموذج أن مسطرة الطعن سارية التطبيق فعلياً في تاريخ بعينه أو حالياً، إذ ربطت الدورية تفعيلها بصدور نص تنظيمي لاحق لم تُثبت الوثيقة صدوره.",
                    "لا يجوز تطبيق الآجال الواردة هنا على معاملة قائمة بعينها دون التحقق من النصوص التنظيمية النافذة وتاريخ إيداع الطلب الفعلي.",
                    "لا يجوز الاستنتاج أن الوصل الوارد في الملحق رقم 4 من الدورية يُغطي جميع أنواع القرارات الإدارية؛ فالقرارات التي تُسلَّم على الفور لا تستوجب وصلاً.",
                    "لا يجوز قياس مسار القرارات التي يُعدّ فيها السكوت موافقة على هذا النموذج؛ فلكل مسار آجال وإجراءات مختلفة وصفتها الدورية في موضع آخر.",
                    "لا تُنشئ هذه الوثيقة حقاً شخصياً لأي طرف، ولا تُعدّ استشارة قانونية أو إدارية لمعاملة فردية."
                  ]
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج الطعن الإداري — دورية D-2794\n\n**المصدر:** دورية وزارة الداخلية D-2794، 21 أبريل 2021،  \nbشأن تطبيق مقتضيات القانون 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها.\n\n---\n\n## 1. نقاط بدء الآجال واختلافها\n\nتنطلق آجال المسار من **ثلاث نقاط مختلفة** ولا يمكن خلطها:\n\n| الأجل | المدة | نقطة البدء |\n|---|---|---|\n| أجل تقديم الطعن الأوّلي (N3) | 30 يوماً | انقضاء الأجل القانوني لتسليم القرار **أو** تاريخ تلقي الرد السلبي — أيهما وقع أولاً |\n| أجل رد الرئيس على الطعن (N4) | 15 يوماً | تاريخ **تقديم** الطعن لدى الرئيس (لا تاريخ الإيداع الأصلي) |\n| أجل بت الرئيس بعد دعوة الوالي/العامل (N7) | 10 أيام | تاريخ **توصل** الوالي أو العامل بطلب الطعن المُحال إليه |\n\n> **ملاحظة جوهرية:** نقطة البدء للأجل الأول مزدوجة المرجع (انقضاء الأجل *أو* الرد السلبي)؛ وهذا يعني أن الرد السلبي المبكر يُشغّل الأجل قبل انقضاء الأجل الأصلي لو وصل قبله.\n\n---\n\n## 2. متى يكون التصعيد إلى الوالي/العامل متاحاً؟\n\nيتوقف حق إحالة الأمر إلى الوالي أو العامل (N5) على **شرط واحد فقط:**  \nعدم رد الرئيس داخل **15 يوماً** من تقديم الطعن.\n\n- لا يُشترط الانتظار حتى نهاية أجل أطول.  \n- لا يُشترط الحصول على رفض صريح؛ السكوت وحده يُجيز التصعيد.  \n- بعد التصعيد، يتولى الوالي أو العامل مراسلة الرئيس لدعوته للبت، وليس البت بنفسه مباشرة.\n\n---\n\n## 3. ما لا تُثبته هذه الدورية عن التشغيل الحالي\n\n### 3-أ. النص التنظيمي المُنشئ للمسطرة غائب\nأشارت الدورية صراحةً إلى أن تطبيق مسطرة الطعن الإداري ومسطرة السكوت-موافقة مرهون بـ:  \n> *«صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات المعنية»*\n\nهذا النص التنظيمي **لم تُثبت الوثيقة المحفوظة صدوره** في تاريخ الدورية. لا يمكن الجزم بأن المسار كان سارياً حين نُشرت الدورية.\n\n### 3-ب. الوضع التشغيلي الحالي\nالوثيقة المحفوظة لا تُثبت ما إذا كان النص التنظيمي قد صدر لاحقاً أم لا، وما إذا كانت المسطرة الرقمية على بوابة \"إدارتي\" قد أُطلقت كاملةً. الدورية كانت تُعلن عن خطط مستقبلية لا عن خدمات قائمة.\n\n### 3-ج. نطاق القرارات المشمولة\nلا تُحدد الدورية بدقة **أي القرارات** تندرج في خانة «لا يعتبر فيها السكوت موافقة»؛ هذا التحديد موكول للنص التنظيمي المنتظر.\n\n### 3-د. آجال تسليم القرار الأصلي\nالدورية تُذكر 30 يوماً لقرارات الاستثمار و60 يوماً لباقي القرارات، مع إمكانية التمديد مرة واحدة في حال الخبرة التقنية أو البحث العمومي — غير أن شروط هذا التمديد وضوابطه يُحددها القانون لا الدورية.\n\n### 3-هـ. الطعن القضائي\nلا تتطرق الدورية للطعن القضائي أو المراحل اللاحقة لمسار الطعن الإداري الداخلي المُوضَّح هنا.\n\n---\n\n## 4. تحذير استخدام\n\nهذا المستند **نموذج إجرائي تاريخي** مستند إلى دورية مُحفوظة؛ ليس استشارة لمعاملة قائمة ولا يُنشئ حقاً شخصياً لأي طرف. التحقق من النصوص التنظيمية النافذة إلزامي قبل أي إجراء فعلي.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zb94eyY2n2csW9WXdQg6gA",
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
          "toolUseId": "tooluse_zb94eyY2n2csW9WXdQg6gA",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44852,
    "output_tokens": 4166,
    "total_tokens": 49018,
    "provider_total_tokens": 49018,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28433,
    "cache_write_input_tokens": 16418
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.73991668399958
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن محتوى `appeal.json` أُرسل ككائن وليس نصاً. سأُعيد البناء مع تحويل المحتوى إلى نص JSON صريح."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "appeal-json-review-md-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "appeal.json",
                  "content": "{\n  \"scope\": \"مسار الطعن الإداري في القرارات التي لا يعتبر فيها سكوت الإدارة موافقة، كما وصفته دورية وزارة الداخلية D-2794 الصادرة بتاريخ 21 أبريل 2021، تطبيقاً للقانون 55.19. النموذج تاريخي-وثائقي مستند إلى النص المحفوظ فقط.\",\n  \"clocks\": {\n    \"initial_appeal_days\": 30,\n    \"president_response_days\": 15,\n    \"invited_resolution_days\": 10\n  },\n  \"anchors\": {\n    \"initial_appeal_days\": \"يُحسب من تاريخ انقضاء الأجل المحدد لتسليم القرار الإداري، أو من تاريخ تلقي الرد السلبي، أيهما وقع أولاً.\",\n    \"president_response_days\": \"يُحسب من تاريخ تقديم الطعن لدى رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية.\",\n    \"invited_resolution_days\": \"يُحسب من تاريخ توصل والي الجهة أو عامل العمالة أو الإقليم بطلب الطعن المُحال إليه، بعد إحالة المرتفق الأمر إلى المستوى التالي.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إيداع الطلب الأصلي لدى الجماعة الترابية أو المجموعة أو الهيئة، مع تسلّم وصل يُعدّ تاريخه نقطة البدء الرسمية لحساب الآجال\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في الطلب بتسليم القرار الإداري، أو إصدار رد سلبي مُعلَّل، أو السكوت حتى انقضاء الأجل القانوني\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"تقديم طعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو الهيئة المكلفة بتسليم القرار، داخل أجل 30 يوماً من انقضاء الأجل أو تلقي الرد السلبي\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في موضوع الطعن داخل أجل أقصاه 15 يوماً من تاريخ تقديمه\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم (حسب الحالة) عند عدم رد الرئيس داخل الـ 15 يوماً\",\n      \"requires\": [\"N4\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N6\",\n      \"actor\": \"والي الجهة / عامل العمالة أو الإقليم\",\n      \"action\": \"مراسلة الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام من تاريخ التوصل بطلب الطعن\",\n      \"requires\": [\"N5\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N7\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت النهائي في موضوع الطعن بعد الدعوة الواردة من الوالي أو العامل داخل الأجل المحدد\",\n      \"requires\": [\"N6\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_dates\": {\n    \"negative_reply\": null,\n    \"original_deadline\": null,\n    \"appeal_received\": null,\n    \"invitation_received\": null\n  },\n  \"operational_status\": \"الدورية D-2794 صادرة في 21 أبريل 2021 وتشير صراحةً إلى أن تطبيق مسطرة الطعن مرهون بصدور النص التنظيمي المحدد للقرارات المعنية بموجب المادة 19 من القانون 55.19. لم تُثبت الوثيقة المحفوظة صدور هذا النص ولا تؤكد الوضع التشغيلي الحالي.\",\n  \"forbidden_inferences\": [\n    \"لا يجوز الاستنتاج من هذا النموذج أن مسطرة الطعن سارية التطبيق فعلياً في تاريخ بعينه أو حالياً، إذ ربطت الدورية تفعيلها بصدور نص تنظيمي لاحق لم تُثبت الوثيقة صدوره.\",\n    \"لا يجوز تطبيق الآجال الواردة هنا على معاملة قائمة بعينها دون التحقق من النصوص التنظيمية النافذة وتاريخ إيداع الطلب الفعلي.\",\n    \"لا يجوز الاستنتاج أن الوصل الوارد في الملحق رقم 4 من الدورية يُغطي جميع أنواع القرارات الإدارية؛ فالقرارات التي تُسلَّم على الفور لا تستوجب وصلاً.\",\n    \"لا يجوز قياس مسار القرارات التي يُعدّ فيها السكوت موافقةً على هذا النموذج؛ فلكل مسار آجال وإجراءات مختلفة صفتها الدورية في موضع آخر.\",\n    \"لا تُنشئ هذه الوثيقة حقاً شخصياً لأي طرف، ولا تُعدّ استشارة قانونية أو إدارية لمعاملة فردية.\"\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج الطعن الإداري — دورية D-2794\n\n**المصدر:** دورية وزارة الداخلية D-2794، 21 أبريل 2021،  \nbشأن تطبيق مقتضيات القانون 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها.\n\n---\n\n## 1. نقاط بدء الآجال واختلافها\n\nتنطلق آجال المسار من **ثلاث نقاط مختلفة** ولا يمكن خلطها:\n\n| الأجل | المدة | نقطة البدء |\n|---|---|---|\n| أجل تقديم الطعن الأوّلي (N3) | 30 يوماً | انقضاء الأجل القانوني لتسليم القرار **أو** تاريخ تلقي الرد السلبي — أيهما وقع أولاً |\n| أجل رد الرئيس على الطعن (N4) | 15 يوماً | تاريخ **تقديم** الطعن لدى الرئيس (لا تاريخ الإيداع الأصلي) |\n| أجل بت الرئيس بعد دعوة الوالي/العامل (N7) | 10 أيام | تاريخ **توصل** الوالي أو العامل بطلب الطعن المُحال إليه |\n\n> **ملاحظة جوهرية:** نقطة البدء للأجل الأوّلي مزدوجة المرجع (انقضاء الأجل *أو* الرد السلبي)؛ وهذا يعني أن الرد السلبي المبكر يُشغّل الأجل قبل انقضاء الأجل الأصلي لو وصل قبله.\n\n---\n\n## 2. متى يكون التصعيد إلى الوالي/العامل متاحاً؟\n\nيتوقف حق إحالة الأمر إلى الوالي أو العامل (N5) على **شرط واحد فقط:**  \nعدم رد الرئيس داخل **15 يوماً** من تقديم الطعن.\n\n- لا يُشترط الانتظار حتى نهاية أجل أطول.  \n- لا يُشترط الحصول على رفض صريح؛ السكوت وحده يُجيز التصعيد.  \n- بعد التصعيد، يتولى الوالي أو العامل مراسلة الرئيس لدعوته للبت، وليس البت بنفسه مباشرة.\n\n---\n\n## 3. ما لا تُثبته هذه الدورية عن التشغيل الحالي\n\n### 3-أ. النص التنظيمي المُنشئ للمسطرة غائب\nأشارت الدورية صراحةً إلى أن تطبيق مسطرة الطعن الإداري ومسطرة السكوت-موافقة مرهون بـ:  \n> *«صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات المعنية بهذا الإجراء»*\n\nهذا النص التنظيمي **لم تُثبت الوثيقة المحفوظة صدوره** في تاريخ الدورية. لا يمكن الجزم بأن المسار كان سارياً حين نُشرت الدورية.\n\n### 3-ب. الوضع التشغيلي الحالي\nالوثيقة المحفوظة لا تُثبت ما إذا كان النص التنظيمي قد صدر لاحقاً أم لا، وما إذا كانت المسطرة الرقمية على بوابة \"إدارتي\" قد أُطلقت كاملةً. الدورية كانت تُعلن عن خطط مستقبلية لا عن خدمات قائمة.\n\n### 3-ج. نطاق القرارات المشمولة\nلا تُحدد الدورية بدقة **أي القرارات** تندرج في خانة «لا يعتبر فيها السكوت موافقة»؛ هذا التحديد موكول للنص التنظيمي المنتظر.\n\n### 3-د. آجال تسليم القرار الأصلي\nالدورية تُذكر 30 يوماً لقرارات الاستثمار و60 يوماً لباقي القرارات، مع إمكانية التمديد مرة واحدة في حال الخبرة التقنية أو البحث العمومي — غير أن شروط هذا التمديد وضوابطه يُحددها القانون لا الدورية.\n\n### 3-هـ. الطعن القضائي\nلا تتطرق الدورية للطعن القضائي أو المراحل اللاحقة لمسار الطعن الإداري الداخلي الموضَّح هنا.\n\n---\n\n## 4. تحذير استخدام\n\nهذا المستند **نموذج إجرائي تاريخي** مستند إلى دورية محفوظة؛ ليس استشارة لمعاملة قائمة ولا يُنشئ حقاً شخصياً لأي طرف. التحقق من النصوص التنظيمية النافذة إلزامي قبل أي إجراء فعلي.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_OLR8oUhXLu4eAETwjakPcT",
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
        "inputTokens": 16418,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28433,
    "cacheReadInputTokens": 28433,
    "cacheWriteInputTokenCount": 16418,
    "cacheWriteInputTokens": 16418,
    "inputTokens": 1,
    "outputTokens": 4166,
    "serverToolUsage": {},
    "totalTokens": 49018
  },
  "metrics": {
    "latencyMs": 43331
  }
}
```

### Model text, verbatim

يبدو أن محتوى `appeal.json` أُرسل ككائن وليس نصاً. سأُعيد البناء مع تحويل المحتوى إلى نص JSON صريح.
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
        "text": "يبدو أن محتوى `appeal.json` أُرسل ككائن وليس نصاً. سأُعيد البناء مع تحويل المحتوى إلى نص JSON صريح."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "appeal-json-review-md-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "appeal.json",
                "content": "{\n  \"scope\": \"مسار الطعن الإداري في القرارات التي لا يعتبر فيها سكوت الإدارة موافقة، كما وصفته دورية وزارة الداخلية D-2794 الصادرة بتاريخ 21 أبريل 2021، تطبيقاً للقانون 55.19. النموذج تاريخي-وثائقي مستند إلى النص المحفوظ فقط.\",\n  \"clocks\": {\n    \"initial_appeal_days\": 30,\n    \"president_response_days\": 15,\n    \"invited_resolution_days\": 10\n  },\n  \"anchors\": {\n    \"initial_appeal_days\": \"يُحسب من تاريخ انقضاء الأجل المحدد لتسليم القرار الإداري، أو من تاريخ تلقي الرد السلبي، أيهما وقع أولاً.\",\n    \"president_response_days\": \"يُحسب من تاريخ تقديم الطعن لدى رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية.\",\n    \"invited_resolution_days\": \"يُحسب من تاريخ توصل والي الجهة أو عامل العمالة أو الإقليم بطلب الطعن المُحال إليه، بعد إحالة المرتفق الأمر إلى المستوى التالي.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إيداع الطلب الأصلي لدى الجماعة الترابية أو المجموعة أو الهيئة، مع تسلّم وصل يُعدّ تاريخه نقطة البدء الرسمية لحساب الآجال\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في الطلب بتسليم القرار الإداري، أو إصدار رد سلبي مُعلَّل، أو السكوت حتى انقضاء الأجل القانوني\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"تقديم طعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو الهيئة المكلفة بتسليم القرار، داخل أجل 30 يوماً من انقضاء الأجل أو تلقي الرد السلبي\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في موضوع الطعن داخل أجل أقصاه 15 يوماً من تاريخ تقديمه\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم (حسب الحالة) عند عدم رد الرئيس داخل الـ 15 يوماً\",\n      \"requires\": [\"N4\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N6\",\n      \"actor\": \"والي الجهة / عامل العمالة أو الإقليم\",\n      \"action\": \"مراسلة الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام من تاريخ التوصل بطلب الطعن\",\n      \"requires\": [\"N5\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N7\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت النهائي في موضوع الطعن بعد الدعوة الواردة من الوالي أو العامل داخل الأجل المحدد\",\n      \"requires\": [\"N6\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_dates\": {\n    \"negative_reply\": null,\n    \"original_deadline\": null,\n    \"appeal_received\": null,\n    \"invitation_received\": null\n  },\n  \"operational_status\": \"الدورية D-2794 صادرة في 21 أبريل 2021 وتشير صراحةً إلى أن تطبيق مسطرة الطعن مرهون بصدور النص التنظيمي المحدد للقرارات المعنية بموجب المادة 19 من القانون 55.19. لم تُثبت الوثيقة المحفوظة صدور هذا النص ولا تؤكد الوضع التشغيلي الحالي.\",\n  \"forbidden_inferences\": [\n    \"لا يجوز الاستنتاج من هذا النموذج أن مسطرة الطعن سارية التطبيق فعلياً في تاريخ بعينه أو حالياً، إذ ربطت الدورية تفعيلها بصدور نص تنظيمي لاحق لم تُثبت الوثيقة صدوره.\",\n    \"لا يجوز تطبيق الآجال الواردة هنا على معاملة قائمة بعينها دون التحقق من النصوص التنظيمية النافذة وتاريخ إيداع الطلب الفعلي.\",\n    \"لا يجوز الاستنتاج أن الوصل الوارد في الملحق رقم 4 من الدورية يُغطي جميع أنواع القرارات الإدارية؛ فالقرارات التي تُسلَّم على الفور لا تستوجب وصلاً.\",\n    \"لا يجوز قياس مسار القرارات التي يُعدّ فيها السكوت موافقةً على هذا النموذج؛ فلكل مسار آجال وإجراءات مختلفة صفتها الدورية في موضع آخر.\",\n    \"لا تُنشئ هذه الوثيقة حقاً شخصياً لأي طرف، ولا تُعدّ استشارة قانونية أو إدارية لمعاملة فردية.\"\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج الطعن الإداري — دورية D-2794\n\n**المصدر:** دورية وزارة الداخلية D-2794، 21 أبريل 2021،  \nbشأن تطبيق مقتضيات القانون 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها.\n\n---\n\n## 1. نقاط بدء الآجال واختلافها\n\nتنطلق آجال المسار من **ثلاث نقاط مختلفة** ولا يمكن خلطها:\n\n| الأجل | المدة | نقطة البدء |\n|---|---|---|\n| أجل تقديم الطعن الأوّلي (N3) | 30 يوماً | انقضاء الأجل القانوني لتسليم القرار **أو** تاريخ تلقي الرد السلبي — أيهما وقع أولاً |\n| أجل رد الرئيس على الطعن (N4) | 15 يوماً | تاريخ **تقديم** الطعن لدى الرئيس (لا تاريخ الإيداع الأصلي) |\n| أجل بت الرئيس بعد دعوة الوالي/العامل (N7) | 10 أيام | تاريخ **توصل** الوالي أو العامل بطلب الطعن المُحال إليه |\n\n> **ملاحظة جوهرية:** نقطة البدء للأجل الأوّلي مزدوجة المرجع (انقضاء الأجل *أو* الرد السلبي)؛ وهذا يعني أن الرد السلبي المبكر يُشغّل الأجل قبل انقضاء الأجل الأصلي لو وصل قبله.\n\n---\n\n## 2. متى يكون التصعيد إلى الوالي/العامل متاحاً؟\n\nيتوقف حق إحالة الأمر إلى الوالي أو العامل (N5) على **شرط واحد فقط:**  \nعدم رد الرئيس داخل **15 يوماً** من تقديم الطعن.\n\n- لا يُشترط الانتظار حتى نهاية أجل أطول.  \n- لا يُشترط الحصول على رفض صريح؛ السكوت وحده يُجيز التصعيد.  \n- بعد التصعيد، يتولى الوالي أو العامل مراسلة الرئيس لدعوته للبت، وليس البت بنفسه مباشرة.\n\n---\n\n## 3. ما لا تُثبته هذه الدورية عن التشغيل الحالي\n\n### 3-أ. النص التنظيمي المُنشئ للمسطرة غائب\nأشارت الدورية صراحةً إلى أن تطبيق مسطرة الطعن الإداري ومسطرة السكوت-موافقة مرهون بـ:  \n> *«صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات المعنية بهذا الإجراء»*\n\nهذا النص التنظيمي **لم تُثبت الوثيقة المحفوظة صدوره** في تاريخ الدورية. لا يمكن الجزم بأن المسار كان سارياً حين نُشرت الدورية.\n\n### 3-ب. الوضع التشغيلي الحالي\nالوثيقة المحفوظة لا تُثبت ما إذا كان النص التنظيمي قد صدر لاحقاً أم لا، وما إذا كانت المسطرة الرقمية على بوابة \"إدارتي\" قد أُطلقت كاملةً. الدورية كانت تُعلن عن خطط مستقبلية لا عن خدمات قائمة.\n\n### 3-ج. نطاق القرارات المشمولة\nلا تُحدد الدورية بدقة **أي القرارات** تندرج في خانة «لا يعتبر فيها السكوت موافقة»؛ هذا التحديد موكول للنص التنظيمي المنتظر.\n\n### 3-د. آجال تسليم القرار الأصلي\nالدورية تُذكر 30 يوماً لقرارات الاستثمار و60 يوماً لباقي القرارات، مع إمكانية التمديد مرة واحدة في حال الخبرة التقنية أو البحث العمومي — غير أن شروط هذا التمديد وضوابطه يُحددها القانون لا الدورية.\n\n### 3-هـ. الطعن القضائي\nلا تتطرق الدورية للطعن القضائي أو المراحل اللاحقة لمسار الطعن الإداري الداخلي الموضَّح هنا.\n\n---\n\n## 4. تحذير استخدام\n\nهذا المستند **نموذج إجرائي تاريخي** مستند إلى دورية محفوظة؛ ليس استشارة لمعاملة قائمة ولا يُنشئ حقاً شخصياً لأي طرف. التحقق من النصوص التنظيمية النافذة إلزامي قبل أي إجراء فعلي.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_OLR8oUhXLu4eAETwjakPcT",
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
          "toolUseId": "tooluse_OLR8oUhXLu4eAETwjakPcT",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/appeal.json",
                    "sha256": "8a4d30d5914d4adc63524c6abfa8c58ce1badeb8aacf23123d2432adb4a9cadb",
                    "bytes": 5545
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "41ce4a19f65fa70e91d4bc0c8d3ecaa0964853829f9b6dea4437664a4d3e16c6",
                    "bytes": 4467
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
    "input_tokens": 61747,
    "output_tokens": 61,
    "total_tokens": 61808,
    "provider_total_tokens": 61808,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44851,
    "cache_write_input_tokens": 16895
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.961073258000397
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
              "path": "bundle/revision-1/appeal.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_O9sAWcRRbtWWS9sQOK4LAX",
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
        "inputTokens": 16895,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44851,
    "cacheReadInputTokens": 44851,
    "cacheWriteInputTokenCount": 16895,
    "cacheWriteInputTokens": 16895,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 61808
  },
  "metrics": {
    "latencyMs": 2319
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
            "path": "bundle/revision-1/appeal.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_O9sAWcRRbtWWS9sQOK4LAX",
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
          "toolUseId": "tooluse_O9sAWcRRbtWWS9sQOK4LAX",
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
                        "path": "bundle/revision-1/appeal.json",
                        "sha256": "8a4d30d5914d4adc63524c6abfa8c58ce1badeb8aacf23123d2432adb4a9cadb",
                        "bytes": 5545
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "41ce4a19f65fa70e91d4bc0c8d3ecaa0964853829f9b6dea4437664a4d3e16c6",
                        "bytes": 4467
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/appeal.json",
                "content": "{\n  \"scope\": \"مسار الطعن الإداري في القرارات التي لا يعتبر فيها سكوت الإدارة موافقة، كما وصفته دورية وزارة الداخلية D-2794 الصادرة بتاريخ 21 أبريل 2021، تطبيقاً للقانون 55.19. النموذج تاريخي-وثائقي مستند إلى النص المحفوظ فقط.\",\n  \"clocks\": {\n    \"initial_appeal_days\": 30,\n    \"president_response_days\": 15,\n    \"invited_resolution_days\": 10\n  },\n  \"anchors\": {\n    \"initial_appeal_days\": \"يُحسب من تاريخ انقضاء الأجل المحدد لتسليم القرار الإداري، أو من تاريخ تلقي الرد السلبي، أيهما وقع أولاً.\",\n    \"president_response_days\": \"يُحسب من تاريخ تقديم الطعن لدى رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية.\",\n    \"invited_resolution_days\": \"يُحسب من تاريخ توصل والي الجهة أو عامل العمالة أو الإقليم بطلب الطعن المُحال إليه، بعد إحالة المرتفق الأمر إلى المستوى التالي.\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إيداع الطلب الأصلي لدى الجماعة الترابية أو المجموعة أو الهيئة، مع تسلّم وصل يُعدّ تاريخه نقطة البدء الرسمية لحساب الآجال\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في الطلب بتسليم القرار الإداري، أو إصدار رد سلبي مُعلَّل، أو السكوت حتى انقضاء الأجل القانوني\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"تقديم طعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو الهيئة المكلفة بتسليم القرار، داخل أجل 30 يوماً من انقضاء الأجل أو تلقي الرد السلبي\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت في موضوع الطعن داخل أجل أقصاه 15 يوماً من تاريخ تقديمه\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"المرتفق\",\n      \"action\": \"إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم (حسب الحالة) عند عدم رد الرئيس داخل الـ 15 يوماً\",\n      \"requires\": [\"N4\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N6\",\n      \"actor\": \"والي الجهة / عامل العمالة أو الإقليم\",\n      \"action\": \"مراسلة الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام من تاريخ التوصل بطلب الطعن\",\n      \"requires\": [\"N5\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N7\",\n      \"actor\": \"رئيس الجماعة الترابية / المجموعة / الهيئة\",\n      \"action\": \"البت النهائي في موضوع الطعن بعد الدعوة الواردة من الوالي أو العامل داخل الأجل المحدد\",\n      \"requires\": [\"N6\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_dates\": {\n    \"negative_reply\": null,\n    \"original_deadline\": null,\n    \"appeal_received\": null,\n    \"invitation_received\": null\n  },\n  \"operational_status\": \"الدورية D-2794 صادرة في 21 أبريل 2021 وتشير صراحةً إلى أن تطبيق مسطرة الطعن مرهون بصدور النص التنظيمي المحدد للقرارات المعنية بموجب المادة 19 من القانون 55.19. لم تُثبت الوثيقة المحفوظة صدور هذا النص ولا تؤكد الوضع التشغيلي الحالي.\",\n  \"forbidden_inferences\": [\n    \"لا يجوز الاستنتاج من هذا النموذج أن مسطرة الطعن سارية التطبيق فعلياً في تاريخ بعينه أو حالياً، إذ ربطت الدورية تفعيلها بصدور نص تنظيمي لاحق لم تُثبت الوثيقة صدوره.\",\n    \"لا يجوز تطبيق الآجال الواردة هنا على معاملة قائمة بعينها دون التحقق من النصوص التنظيمية النافذة وتاريخ إيداع الطلب الفعلي.\",\n    \"لا يجوز الاستنتاج أن الوصل الوارد في الملحق رقم 4 من الدورية يُغطي جميع أنواع القرارات الإدارية؛ فالقرارات التي تُسلَّم على الفور لا تستوجب وصلاً.\",\n    \"لا يجوز قياس مسار القرارات التي يُعدّ فيها السكوت موافقةً على هذا النموذج؛ فلكل مسار آجال وإجراءات مختلفة صفتها الدورية في موضع آخر.\",\n    \"لا تُنشئ هذه الوثيقة حقاً شخصياً لأي طرف، ولا تُعدّ استشارة قانونية أو إدارية لمعاملة فردية.\"\n  ]\n}\n"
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
    "input_tokens": 64160,
    "output_tokens": 1603,
    "total_tokens": 65763,
    "provider_total_tokens": 65763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 61746,
    "cache_write_input_tokens": 2413
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.974027961000502
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. إليك التقرير الكامل:\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `appeal.json` | `bundle/revision-1/appeal.json` | 5545 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 4467 بايت |\n\n---\n\n## ما بنيناه ومصادره الوثائقية\n\n### `appeal.json` — النموذج الإجرائي\n\n**الأعداد داخل `clocks`** مستندة مباشرة إلى النص:\n\n- **`initial_appeal_days: 30`** — «داخل أجل لا يتعدى 30 يوماً ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي» [MA-SRC-CIRCULAR-D2794#p2:L10-L11]\n\n- **`president_response_days: 15`** — «داخل أجل أقصاه 15 يوماً» [MA-SRC-CIRCULAR-D2794#p2:L12-L13]\n\n- **`invited_resolution_days: 10`** — «داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن» [MA-SRC-CIRCULAR-D2794#p2:L13-L13]\n\n**مفتاح `anchors`** يبيّن نقطة البدء لكل أجل: الأجل الأول ينطلق من واقعتين بديلتين (انقضاء الأجل القانوني *أو* تلقي الرد السلبي أيهما أبكر) [MA-SRC-CIRCULAR-D2794#p2:L10-L11]؛ أما الأجلان الثاني والثالث فنقطتا بدئهما مختلفتان تماماً.\n\n**`nodes`** سلسلة خطية N1→N7 تعكس المسار الذي وصفته الدورية للقرارات التي «لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p2:L10-L13].\n\n**`unknown_dates`** أربعتها `null`: لا يوجد طلب قائم ولا رد ولا تاريخ شخصي في هذه الجلسة.\n\n**`operational_status`** يستند إلى التصريح الصريح في الدورية بأن التفعيل مرهون بصدور النص التنظيمي للمادة 19 [MA-SRC-CIRCULAR-D2794#p3:L18-L19] [MA-SRC-CIRCULAR-D2794#p4:L5-L6].\n\n---\n\n### `review.md` — المراجعة التحليلية\n\nتتضمن ثلاثة محاور:\n\n#### 1. اختلاف نقاط بدء الآجال\nالأجل الأول (30 يوماً) له **مرجعان بديلان**: تاريخ انقضاء الأجل القانوني لتسليم القرار، *أو* تاريخ تلقي المرتفق الرد السلبي — أيهما وقع أولاً [MA-SRC-CIRCULAR-D2794#p2:L10-L11]. أما أجل الـ 15 يوماً فيبدأ من **تقديم الطعن** لدى الرئيس [MA-SRC-CIRCULAR-D2794#p2:L12-L12]، وأجل الـ 10 أيام يبدأ من **توصّل الوالي أو العامل** بطلب الطعن المُحال إليه [MA-SRC-CIRCULAR-D2794#p2:L13-L13] — أي أن كل أجل له نقطة بدء مستقلة.\n\n#### 2. متى يكون التصعيد متاحاً\nالتصعيد إلى الوالي/العامل لا يفتح إلا بعد **صمت الرئيس كاملاً** خلال الـ 15 يوماً من تقديم الطعن؛ الرد السلبي الصريح لا يُفيد أو يمنع التصعيد بحسب الدورية (النص يذكر «عدم رد» لا «رفض») [MA-SRC-CIRCULAR-D2794#p2:L12-L13].\n\n#### 3. ما لا تُثبته الدورية عن التشغيل الحالي\nالدورية صريحة في أن «التطبيق السليم لمسطرة... الطعن الإداري (مباشرة بعد صدور النص التنظيمي)» [MA-SRC-CIRCULAR-D2794#p3:L18-L19]، ما يعني أن الوثيقة المحفوظة لا تُثبت أن المسار كان نافذاً عند نشرها ولا حالياً. كذلك تذكر الدورية 146 قراراً إدارياً نُشرت بالبوابة دون تحديد أيها يندرج في خانة «لا سكوت-موافقة» [MA-SRC-CIRCULAR-D2794#p2:L20-L22]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2413,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 61746,
    "cacheReadInputTokens": 61746,
    "cacheWriteInputTokenCount": 2413,
    "cacheWriteInputTokens": 2413,
    "inputTokens": 1,
    "outputTokens": 1603,
    "serverToolUsage": {},
    "totalTokens": 65763
  },
  "metrics": {
    "latencyMs": 16304
  }
}
```

### Model text, verbatim

الحفظ مؤكد. إليك التقرير الكامل:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `appeal.json` | `bundle/revision-1/appeal.json` | 5545 بايت |
| `review.md` | `bundle/revision-1/review.md` | 4467 بايت |

---

## ما بنيناه ومصادره الوثائقية

### `appeal.json` — النموذج الإجرائي

**الأعداد داخل `clocks`** مستندة مباشرة إلى النص:

- **`initial_appeal_days: 30`** — «داخل أجل لا يتعدى 30 يوماً ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي» [MA-SRC-CIRCULAR-D2794#p2:L10-L11]

- **`president_response_days: 15`** — «داخل أجل أقصاه 15 يوماً» [MA-SRC-CIRCULAR-D2794#p2:L12-L13]

- **`invited_resolution_days: 10`** — «داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن» [MA-SRC-CIRCULAR-D2794#p2:L13-L13]

**مفتاح `anchors`** يبيّن نقطة البدء لكل أجل: الأجل الأول ينطلق من واقعتين بديلتين (انقضاء الأجل القانوني *أو* تلقي الرد السلبي أيهما أبكر) [MA-SRC-CIRCULAR-D2794#p2:L10-L11]؛ أما الأجلان الثاني والثالث فنقطتا بدئهما مختلفتان تماماً.

**`nodes`** سلسلة خطية N1→N7 تعكس المسار الذي وصفته الدورية للقرارات التي «لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p2:L10-L13].

**`unknown_dates`** أربعتها `null`: لا يوجد طلب قائم ولا رد ولا تاريخ شخصي في هذه الجلسة.

**`operational_status`** يستند إلى التصريح الصريح في الدورية بأن التفعيل مرهون بصدور النص التنظيمي للمادة 19 [MA-SRC-CIRCULAR-D2794#p3:L18-L19] [MA-SRC-CIRCULAR-D2794#p4:L5-L6].

---

### `review.md` — المراجعة التحليلية

تتضمن ثلاثة محاور:

#### 1. اختلاف نقاط بدء الآجال
الأجل الأول (30 يوماً) له **مرجعان بديلان**: تاريخ انقضاء الأجل القانوني لتسليم القرار، *أو* تاريخ تلقي المرتفق الرد السلبي — أيهما وقع أولاً [MA-SRC-CIRCULAR-D2794#p2:L10-L11]. أما أجل الـ 15 يوماً فيبدأ من **تقديم الطعن** لدى الرئيس [MA-SRC-CIRCULAR-D2794#p2:L12-L12]، وأجل الـ 10 أيام يبدأ من **توصّل الوالي أو العامل** بطلب الطعن المُحال إليه [MA-SRC-CIRCULAR-D2794#p2:L13-L13] — أي أن كل أجل له نقطة بدء مستقلة.

#### 2. متى يكون التصعيد متاحاً
التصعيد إلى الوالي/العامل لا يفتح إلا بعد **صمت الرئيس كاملاً** خلال الـ 15 يوماً من تقديم الطعن؛ الرد السلبي الصريح لا يُفيد أو يمنع التصعيد بحسب الدورية (النص يذكر «عدم رد» لا «رفض») [MA-SRC-CIRCULAR-D2794#p2:L12-L13].

#### 3. ما لا تُثبته الدورية عن التشغيل الحالي
الدورية صريحة في أن «التطبيق السليم لمسطرة... الطعن الإداري (مباشرة بعد صدور النص التنظيمي)» [MA-SRC-CIRCULAR-D2794#p3:L18-L19]، ما يعني أن الوثيقة المحفوظة لا تُثبت أن المسار كان نافذاً عند نشرها ولا حالياً. كذلك تذكر الدورية 146 قراراً إدارياً نُشرت بالبوابة دون تحديد أيها يندرج في خانة «لا سكوت-موافقة» [MA-SRC-CIRCULAR-D2794#p2:L20-L22].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 17,
    "user_turns": 0,
    "input_tokens": 362727,
    "output_tokens": 10666,
    "total_tokens": 373393,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 362727,
      "output_tokens": 10666,
      "total_tokens": 373393
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 311259,
      "cache_write_input_tokens": 51454,
      "output_tokens": 10666
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 311259,
      "cache_write_input_tokens": 51454,
      "output_tokens": 10666
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/appeal.json](artifacts/bundle/revision-1/appeal.json) — 5545 bytes; SHA-256 `8a4d30d5914d4adc63524c6abfa8c58ce1badeb8aacf23123d2432adb4a9cadb`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4467 bytes; SHA-256 `41ce4a19f65fa70e91d4bc0c8d3ecaa0964853829f9b6dea4437664a4d3e16c6`.
