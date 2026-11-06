# Exact Bedrock Converse walkthrough — GOV-TA-MA-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-001-ar",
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
    "tools_sha256": "6425d779d17d45c284e2b070cbf87f3a5c31d15d4a650089a84bd2a9a40e6bdc",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "1352ef05c4b79cadce47e96563cf76ceba635c1c27bcd856774f2df4c4998098",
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
    "text": "أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات في الإجابة وفي الملفات النصية المحفوظة إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، بما في ذلك الأقواس المربعة. للإحالة إلى سطر واحد، استخدم رقمه للبداية والنهاية معاً. وضّح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "رقمن نموذج وصل إيداع طلبات الحصول على القرارات الإدارية في الدورية المغربية D-2794 المؤرخة 21 أبريل 2021، للاحتفاظ بمخطط تحضيري تاريخي قابل للتدقيق. لا يوجد ملف طلب أو شخص أو قرار إداري محدد. احفظ receipt_draft.json بالمفاتيح header,document_rows,administrative,issued؛ مثّل حقول رأس الوصل والحقول الإدارية الحقيقية بقيم null، واجعل document_rows فارغة وissued=false. وانقل أمثلة جدول الوثائق المطبوعة في printed_examples.csv، منفصلة عن المسودة، بالأعمدة row,document_label,deposited,external_with_permission,missing_from_applicant؛ رقم الصفوف بدءاً من 1، وانقل X والفراغات كما وردت. احفظ review.md يشرح معاني الخانات والحواشي وتبعيات استكمال الملف والجهات والآجال دون اختلاق بيانات أو افتراض أن كل حكم ما زال سارياً. أرفق الدورية الأصلية كاملة باسم circular.pdf وأعطني مسارات الملفات."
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
    "input_tokens": 13327,
    "output_tokens": 37,
    "total_tokens": 13364,
    "provider_total_tokens": 13364,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13324
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4450496120007301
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
            "toolUseId": "tooluse_dImeXxAiVfRlr05YoQWP8b",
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
        "inputTokens": 13324,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13324,
    "cacheWriteInputTokens": 13324,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 13364
  },
  "metrics": {
    "latencyMs": 943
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
          "toolUseId": "tooluse_dImeXxAiVfRlr05YoQWP8b",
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
          "toolUseId": "tooluse_dImeXxAiVfRlr05YoQWP8b",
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
    "input_tokens": 13744,
    "output_tokens": 101,
    "total_tokens": 13845,
    "provider_total_tokens": 13845,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13324,
    "cache_write_input_tokens": 419
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6010292000000845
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
            "toolUseId": "tooluse_eAOhGncWJ4Xkuv1ixfLo0u",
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
        "inputTokens": 419,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13324,
    "cacheReadInputTokens": 13324,
    "cacheWriteInputTokenCount": 419,
    "cacheWriteInputTokens": 419,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 13845
  },
  "metrics": {
    "latencyMs": 1226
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
          "toolUseId": "tooluse_eAOhGncWJ4Xkuv1ixfLo0u",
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
          "toolUseId": "tooluse_eAOhGncWJ4Xkuv1ixfLo0u",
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
    "input_tokens": 15992,
    "output_tokens": 101,
    "total_tokens": 16093,
    "provider_total_tokens": 16093,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13743,
    "cache_write_input_tokens": 2248
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6745199260003574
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
            "toolUseId": "tooluse_aUmZpdFE5B12CbPM5KWKCi",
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
    "cacheReadInputTokenCount": 13743,
    "cacheReadInputTokens": 13743,
    "cacheWriteInputTokenCount": 2248,
    "cacheWriteInputTokens": 2248,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 16093
  },
  "metrics": {
    "latencyMs": 1264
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
          "toolUseId": "tooluse_aUmZpdFE5B12CbPM5KWKCi",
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
          "toolUseId": "tooluse_aUmZpdFE5B12CbPM5KWKCi",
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
    "input_tokens": 18900,
    "output_tokens": 101,
    "total_tokens": 19001,
    "provider_total_tokens": 19001,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15991,
    "cache_write_input_tokens": 2908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9173323530003472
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
            "toolUseId": "tooluse_E4UrNSsREfajdv46XDjkpf",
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
    "cacheReadInputTokenCount": 15991,
    "cacheReadInputTokens": 15991,
    "cacheWriteInputTokenCount": 2908,
    "cacheWriteInputTokens": 2908,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 19001
  },
  "metrics": {
    "latencyMs": 1563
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
          "toolUseId": "tooluse_E4UrNSsREfajdv46XDjkpf",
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
          "toolUseId": "tooluse_E4UrNSsREfajdv46XDjkpf",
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
    "input_tokens": 21734,
    "output_tokens": 101,
    "total_tokens": 21835,
    "provider_total_tokens": 21835,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18899,
    "cache_write_input_tokens": 2834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.19105828299962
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
            "toolUseId": "tooluse_fGzmEe2NI6J95XkECg6VXb",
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
    "cacheReadInputTokenCount": 18899,
    "cacheReadInputTokens": 18899,
    "cacheWriteInputTokenCount": 2834,
    "cacheWriteInputTokens": 2834,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 21835
  },
  "metrics": {
    "latencyMs": 1635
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
          "toolUseId": "tooluse_fGzmEe2NI6J95XkECg6VXb",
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
          "toolUseId": "tooluse_fGzmEe2NI6J95XkECg6VXb",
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
    "input_tokens": 24305,
    "output_tokens": 101,
    "total_tokens": 24406,
    "provider_total_tokens": 24406,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21733,
    "cache_write_input_tokens": 2571
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0138055239995083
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
            "toolUseId": "tooluse_2sJKWaxH6p649tPMl7wtwc",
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
    "cacheReadInputTokenCount": 21733,
    "cacheReadInputTokens": 21733,
    "cacheWriteInputTokenCount": 2571,
    "cacheWriteInputTokens": 2571,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 24406
  },
  "metrics": {
    "latencyMs": 1533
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
          "toolUseId": "tooluse_2sJKWaxH6p649tPMl7wtwc",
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
          "toolUseId": "tooluse_2sJKWaxH6p649tPMl7wtwc",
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
    "input_tokens": 26105,
    "output_tokens": 101,
    "total_tokens": 26206,
    "provider_total_tokens": 26206,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24304,
    "cache_write_input_tokens": 1800
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7496639740002138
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
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_nEmWbuLpFwLiLAl5ZWBCfc",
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
    "cacheReadInputTokenCount": 24304,
    "cacheReadInputTokens": 24304,
    "cacheWriteInputTokenCount": 1800,
    "cacheWriteInputTokens": 1800,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 26206
  },
  "metrics": {
    "latencyMs": 1142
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_nEmWbuLpFwLiLAl5ZWBCfc",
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
          "toolUseId": "tooluse_nEmWbuLpFwLiLAl5ZWBCfc",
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
    "input_tokens": 28041,
    "output_tokens": 101,
    "total_tokens": 28142,
    "provider_total_tokens": 28142,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26104,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4956079940002383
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
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_F1AfAjvwwHejn5KZJMUjsL",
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
        "inputTokens": 1936,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26104,
    "cacheReadInputTokens": 26104,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 28142
  },
  "metrics": {
    "latencyMs": 1128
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_F1AfAjvwwHejn5KZJMUjsL",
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
          "toolUseId": "tooluse_F1AfAjvwwHejn5KZJMUjsL",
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
                "page": 7,
                "total_lines": 34,
                "start_line": 1,
                "end_line": 34,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الوقاية وحفظ الصحة"
                  },
                  {
                    "line": 2,
                    "text": "19 | شهادة معاينة الوفاة"
                  },
                  {
                    "line": 3,
                    "text": "20 | رخصة دفن جثة متوفاة داخل المنزل أو بإحدى المؤسسات الصحية"
                  },
                  {
                    "line": 4,
                    "text": "21 | رخصة دفن جثة منقولة من خارج الوطن"
                  },
                  {
                    "line": 5,
                    "text": "22 | رخصة نقل الجثة من جماعة إلى أخرى داخل نفس العمالة أو الإقليم"
                  },
                  {
                    "line": 6,
                    "text": "23 | رخصة نقل الجثة من عمالة أو إقليم إلى آخر"
                  },
                  {
                    "line": 7,
                    "text": "24 | رخصة نقل الجثة خارج التراب الوطني (من المغرب إلى بلد آخر)"
                  },
                  {
                    "line": 8,
                    "text": "25 | قرار استخراج الجثة / الرفات من القبر"
                  },
                  {
                    "line": 9,
                    "text": "26 | شهادة إتلاف المواد غير الصالحة للاستهلاك"
                  },
                  {
                    "line": 10,
                    "text": "27 | شهادة المطابقة للمعايير الصحية للمؤسسات السياحية قصد استكمال ملف طلب رخصة بيع الكحول"
                  },
                  {
                    "line": 11,
                    "text": "28 | شهادة المطابقة للمعايير الصحية"
                  },
                  {
                    "line": 12,
                    "text": "29 | البطاقة الصحية لمستخدمي المؤسسات والمقاولات في القطاع الغذائي"
                  },
                  {
                    "line": 13,
                    "text": "30 | شهادة معاينة الضرر الصحي"
                  },
                  {
                    "line": 14,
                    "text": "31 | شهادة صحية لوسائل النقل (باستثناء وسائل نقل المواد السريعة التلف ونقل الحيوانات الحية)"
                  },
                  {
                    "line": 15,
                    "text": "32 | شهادة التعقيم أو محاربة الحشرات أو القوارض"
                  },
                  {
                    "line": 16,
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 17,
                    "text": "33 | الحصول على الدفتر العائلي"
                  },
                  {
                    "line": 18,
                    "text": "34 | استبدال كناش التعريف والحالة المدنية بالدفتر العائلي في حالة ضياعه أو تلاشيه"
                  },
                  {
                    "line": 19,
                    "text": "35 | التصريح بولادة الطفل المتخلى عنه بعد الوضع"
                  },
                  {
                    "line": 20,
                    "text": "36 | تحيين الوضعية المدنية أو العائلية بالدفتر العائلي وفق ما هو مضمن بالسجلات"
                  },
                  {
                    "line": 21,
                    "text": "37 | طلب الحصول على نسخة من الدفتر العائلي في حالة ضياعه أو تلاشيه"
                  },
                  {
                    "line": 22,
                    "text": "38 | التصريح بالولادة في الحالات العادية"
                  },
                  {
                    "line": 23,
                    "text": "39 | التصريح بولادة الطفل مجهول الأب"
                  },
                  {
                    "line": 24,
                    "text": "40 | إدخال أو إصلاح الأسماء الشخصية والعائلية بالأحرف اللاتينية والبيانات الأخرى"
                  },
                  {
                    "line": 25,
                    "text": "41 | طلب تغيير الإسم الشخصي ذي الطابع الأجنبي الذي يحمله مغربي"
                  },
                  {
                    "line": 26,
                    "text": "42 | طلب تغيير الإسم العائلي"
                  },
                  {
                    "line": 27,
                    "text": "43 | الحصول على نسخة من رسم الولادة (إما كاملة أو موجزة)"
                  },
                  {
                    "line": 28,
                    "text": "44 | الحصول على البطاقة الشخصية للحالة المدنية"
                  },
                  {
                    "line": 29,
                    "text": "45 | نقل ولادة المغاربة المولودين بالخارج والمسجلين بسجلات الحالة المدنية الأجنبي"
                  },
                  {
                    "line": 30,
                    "text": "46 | نقل ولادة الأشخاص المسندة لهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم والمسجلين بسجلات الحالة المدنية الأجنبية"
                  },
                  {
                    "line": 31,
                    "text": "47 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية للأجانب بمقتضى ظهير 4 شتنبر 1915)"
                  },
                  {
                    "line": 32,
                    "text": "48 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية المحدثة بمقتضى القانون رقم 37.99 المتعلق"
                  },
                  {
                    "line": 33,
                    "text": "بالحالة المدنية)"
                  },
                  {
                    "line": 34,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.",
                  "الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."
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
    "input_tokens": 30316,
    "output_tokens": 101,
    "total_tokens": 30417,
    "provider_total_tokens": 30417,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28040,
    "cache_write_input_tokens": 2275
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8483148729992536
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
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_gyog47Y0gXGnp19VV6i5hf",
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
        "inputTokens": 2275,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28040,
    "cacheReadInputTokens": 28040,
    "cacheWriteInputTokenCount": 2275,
    "cacheWriteInputTokens": 2275,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 30417
  },
  "metrics": {
    "latencyMs": 1407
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_gyog47Y0gXGnp19VV6i5hf",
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
          "toolUseId": "tooluse_gyog47Y0gXGnp19VV6i5hf",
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
                "page": 8,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 2,
                    "text": "49 | تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (جميع الولادات الحديثة الواقعة بالمغرب وخارجه)"
                  },
                  {
                    "line": 3,
                    "text": "50 | شهادة الخطوبة"
                  },
                  {
                    "line": 4,
                    "text": "51 | طلب الحصول على شهادة المطابقة (Attestation de concordance) من طرف المغاربة القاطنين بفرنسا في حالة عدم مطابقة البيانات التي تحملها الوثائق المدلى بها لدى السلطات الفرنسية قبل"
                  },
                  {
                    "line": 5,
                    "text": "التسجيل في الحالة المدنية"
                  },
                  {
                    "line": 6,
                    "text": "52 | التصريح بالوفاة"
                  },
                  {
                    "line": 7,
                    "text": "53 | التصريح بالوفاة غير العادية (كالجريمة أو الحادثة...)"
                  },
                  {
                    "line": 8,
                    "text": "54 | التصريح بالوفاة في حالة العثور على جثمان"
                  },
                  {
                    "line": 9,
                    "text": "55 | التصريح بالوفاة الواقعة بالمستشفيات أو المؤسسات الصحية المدنية أو العسكرية أو المؤسسات السجنية أو الإصلاحيات أو غيرها من المؤسسات"
                  },
                  {
                    "line": 10,
                    "text": "56 | التصريح بوفاة الجنود المستشهدين في عمليات الدفاع عن المملكة"
                  },
                  {
                    "line": 11,
                    "text": "57 | التصريح بوفاة المفقود"
                  },
                  {
                    "line": 12,
                    "text": "58 | الحصول على نسخة من رسم الوفاة (إما كاملة أو موجزة)"
                  },
                  {
                    "line": 13,
                    "text": "59 | الحصول على شهادة إدارية للوفاة"
                  },
                  {
                    "line": 14,
                    "text": "60 | تنقيح بيانات الرسوم باللغة العربية: الأخطاء المادية (إذن وكيل الملك أو حكم في حالة الرفض)"
                  },
                  {
                    "line": 15,
                    "text": "61 | تنقيح بيانات الرسوم باللغة العربية: الأخطاء الجوهرية حكم صادر عن المحكمة المختصة"
                  },
                  {
                    "line": 16,
                    "text": "62 | تنقيح بيانات رسوم وفاة الجنود الهالكين أثناء الدفاع عن المملكة (إدارة الدفاع الوطني)"
                  },
                  {
                    "line": 17,
                    "text": "63 | إلغاء رسوم وفيات الجنود إن تبين أنهم لازالوا اعلى قيد الحياة (إدارة الدفاع الوطني)"
                  },
                  {
                    "line": 18,
                    "text": "الجبايات المحلية"
                  },
                  {
                    "line": 19,
                    "text": "64 | تسلم الإقرار بالأراضي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 20,
                    "text": "65 | تسلم الإقرار بتغيير المالك أو بتخصيص الأراضي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 21,
                    "text": "66 | تسلم الإقرار بالتكلفة التقديرية لإنجاز الأشغال المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 22,
                    "text": "67 | تسلم الإقرار بالتكلفة الحقيقية لإنجاز الأشغال المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 23,
                    "text": "68 | تسلم التصريح بتأسيس المؤسسة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 24,
                    "text": "69 | تسلم الإقرار بمداخيل السنة المنصرمة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 25,
                    "text": "70 | تسلم الإقرار بتفويت النشاط أو توقيفه أو نقله أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 26,
                    "text": "71 | تسلم الإقرار بالعطالة الكلية أو الجزئية المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 27,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 8 bears printed annex page number 3. Merged category cells are transcribed once before their associated rows; the table continues from the preceding page. Row 63 retains the printed typo «اعلى» without correction."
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
    "input_tokens": 32359,
    "output_tokens": 101,
    "total_tokens": 32460,
    "provider_total_tokens": 32460,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30315,
    "cache_write_input_tokens": 2043
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4849355970000033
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
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_Sn6cwmbdqDoUdOi8HqZ1yZ",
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
        "inputTokens": 2043,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30315,
    "cacheReadInputTokens": 30315,
    "cacheWriteInputTokenCount": 2043,
    "cacheWriteInputTokens": 2043,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 32460
  },
  "metrics": {
    "latencyMs": 1139
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_Sn6cwmbdqDoUdOi8HqZ1yZ",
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
          "toolUseId": "tooluse_Sn6cwmbdqDoUdOi8HqZ1yZ",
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
                "page": 9,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "72 | تسلم الإقرار بعدد الزبناء وعدد الليالي المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 2,
                    "text": "73 | تسلم الإقرار بتفويت النشاط أو توقيفه أو نقله أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 3,
                    "text": "74 | تسلم الإقرار المتعلق بالرسم على المياه المعدنية ومياه المائدة"
                  },
                  {
                    "line": 4,
                    "text": "75 | تسلم التصريح بالتأسيس المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 5,
                    "text": "76 | تسلم الإقرار بتوقف النشاط أو تغيير طبيعة النشاط أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 6,
                    "text": "77 | تسلم الإقرار المتعلق بالرسم على استخراج مواد المقالع"
                  },
                  {
                    "line": 7,
                    "text": "78 | تسلم الإقرار المتعلق بالرسم على المركبات الخاضعة للمراقبة التقنية"
                  },
                  {
                    "line": 8,
                    "text": "79 | تسلم الإقرار المتعلق بالرسم على استغلال المناجم"
                  },
                  {
                    "line": 9,
                    "text": "80 | تسلم الإقرار المتعلق بالرسم على الخدمات المقدمة بالموانئ"
                  },
                  {
                    "line": 10,
                    "text": "81 | تسلم الأداء التلقائي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 11,
                    "text": "82 | تسلم الأداء التلقائي المتعلق بالرسم على عمليات البناء"
                  },
                  {
                    "line": 12,
                    "text": "83 | تسلم الأداء التلقائي المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 13,
                    "text": "84 | تسلم الأداء التلقائي المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 14,
                    "text": "85 | تسلم الأداء التلقائي المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 15,
                    "text": "86 | تسلم الأداء التلقائي المتعلق بالرسم على المياه المعدنية ومياه المائدة"
                  },
                  {
                    "line": 16,
                    "text": "87 | تسلم الأداء التلقائي المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 17,
                    "text": "88 | تسلم الأداء التلقائي المتعلق بالرسم على استخراج مواد المقالع"
                  },
                  {
                    "line": 18,
                    "text": "89 | تسلم الأداء التلقائي المتعلق بالرسم على رخصة السياقة"
                  },
                  {
                    "line": 19,
                    "text": "90 | تسلم الأداء التلقائي المتعلق بالرسم على المركبات الخاضعة للمراقبة التقنية"
                  },
                  {
                    "line": 20,
                    "text": "91 | تسلم الأداء التلقائي المتعلق بالرسم على الحاصلات الغابوية"
                  },
                  {
                    "line": 21,
                    "text": "92 | تسلم الأداء التلقائي المتعلق بالرسم على رخصة الصيد البري"
                  },
                  {
                    "line": 22,
                    "text": "93 | تسلم الأداء التلقائي المتعلق بالرسم على استغلال المناجم"
                  },
                  {
                    "line": 23,
                    "text": "94 | تسلم الأداء التلقائي المتعلق بالرسم على الخدمات المقدمة بالموانئ"
                  },
                  {
                    "line": 24,
                    "text": "95 | تسلم الأداء المتعلق بالرسم المترتب على إتلاف الطرق"
                  },
                  {
                    "line": 25,
                    "text": "96 | وضع الطابع الخاص لإثبات أداء رسم تصديق الإمضاء أو الإشهاد بالتطابق"
                  },
                  {
                    "line": 26,
                    "text": "97 | تسلم الأداء المتعلق بالرسوم المفروضة على الذبح في المجازر"
                  },
                  {
                    "line": 27,
                    "text": "98 | تسلم الأداء المتعلق بالرسم الإضافي المفروض على الذبح في المجازر"
                  },
                  {
                    "line": 28,
                    "text": "99 | تسلم الأداء المتعلق بالرسوم المقبوضة في الأسواق وأماكن البيع العامة"
                  },
                  {
                    "line": 29,
                    "text": "100 | تسلم الأداء المتعلق برسم المحجز"
                  },
                  {
                    "line": 30,
                    "text": "101 | تسلم الأداء المتعلق بالرسم المفروض على وقوف العربات المعدة للنقل العام للمسافرين"
                  },
                  {
                    "line": 31,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 9 bears printed annex page number 4. The blue category cell continues from the preceding page and contains no repeated category text."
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
    "input_tokens": 34586,
    "output_tokens": 101,
    "total_tokens": 34687,
    "provider_total_tokens": 34687,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32358,
    "cache_write_input_tokens": 2227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7909697900004176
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
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_6pCYRcTIkcG7RGSyl30HPE",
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
        "inputTokens": 2227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32358,
    "cacheReadInputTokens": 32358,
    "cacheWriteInputTokenCount": 2227,
    "cacheWriteInputTokens": 2227,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 34687
  },
  "metrics": {
    "latencyMs": 1295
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_6pCYRcTIkcG7RGSyl30HPE",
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
          "toolUseId": "tooluse_6pCYRcTIkcG7RGSyl30HPE",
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
                "page": 10,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "102 | وضع الطابع الخاص لإثبات أداء رسوم الحالة المدنية"
                  },
                  {
                    "line": 2,
                    "text": "103 | تسلم الأداء المتعلق بمساهمة أرباب العقارات المجاورة للطرق العامة في نفقات تجهيزها وتهيئتها"
                  },
                  {
                    "line": 3,
                    "text": "104 | تسلم الأداء المتعلق بالرسم المفروض على البيع في أسواق البيع بالجملة (الفواكه والخضروات) وأسواق السمك"
                  },
                  {
                    "line": 4,
                    "text": "105 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية مؤقتا لأغراض البناء"
                  },
                  {
                    "line": 5,
                    "text": "106 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية العامة مؤقتا لأغراض تتعلق بمزاولة نشاط تجاري أو صناعي أو مهني"
                  },
                  {
                    "line": 6,
                    "text": "107 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية العامة مؤقتا بمنقولات وعقارات ترتبط بممارسة أعمال تجارية أو صناعية أو مهنية"
                  },
                  {
                    "line": 7,
                    "text": "108 | الإسقاط الكلي أو الجزئي للرسوم المحلية التي تقوم بتدبيرها الجماعات الترابية"
                  },
                  {
                    "line": 8,
                    "text": "109 | شهادة الوضعية الجبائية بالنسبة للرسوم المحلية التي تقوم بتدبيرها الجماعات الترابية"
                  },
                  {
                    "line": 9,
                    "text": "الممتلكات العمومية الجماعية"
                  },
                  {
                    "line": 10,
                    "text": "110 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: الإشهار المتنقل (الإشهار التجاري أو الإشهار المرتبط بالنشاط)"
                  },
                  {
                    "line": 11,
                    "text": "111 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: العلامة الإشهارية الملصقة بواجهة المحل"
                  },
                  {
                    "line": 12,
                    "text": "112 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: اللوحة الإشهارية التوجيهية"
                  },
                  {
                    "line": 13,
                    "text": "113 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية \"طوطيم\""
                  },
                  {
                    "line": 14,
                    "text": "114 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال لوحة إشهارية بالواجهة الحائطية"
                  },
                  {
                    "line": 15,
                    "text": "115 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية جدارية متحركة"
                  },
                  {
                    "line": 16,
                    "text": "116 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال اللافتات"
                  },
                  {
                    "line": 17,
                    "text": "117 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال شاشات إشهارية مرتبطة بالنشاط التجاري"
                  },
                  {
                    "line": 18,
                    "text": "118 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال شاشات إشهارية ذات طابع تجاري ترويجي"
                  },
                  {
                    "line": 19,
                    "text": "119 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية خاصة بالتجزئات العقارية"
                  },
                  {
                    "line": 20,
                    "text": "120 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية بحواجز الأوراش"
                  },
                  {
                    "line": 21,
                    "text": "121 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة واقيات شمسية"
                  },
                  {
                    "line": 22,
                    "text": "122 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: السطحية"
                  },
                  {
                    "line": 23,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 10 bears printed annex page number 5. The category cell for rows102–109 continues from the preceding page without repeated text. The newly printed merged category for rows110 onward is retained once before those rows."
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
    "input_tokens": 36934,
    "output_tokens": 101,
    "total_tokens": 37035,
    "provider_total_tokens": 37035,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34585,
    "cache_write_input_tokens": 2348
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1358230859996183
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
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_KacVMKcbgFV4SV4BgbkBcN",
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
        "inputTokens": 2348,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34585,
    "cacheReadInputTokens": 34585,
    "cacheWriteInputTokenCount": 2348,
    "cacheWriteInputTokens": 2348,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 37035
  },
  "metrics": {
    "latencyMs": 1613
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_KacVMKcbgFV4SV4BgbkBcN",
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
          "toolUseId": "tooluse_KacVMKcbgFV4SV4BgbkBcN",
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
                "page": 11,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الممتلكات العمومية الجماعية"
                  },
                  {
                    "line": 2,
                    "text": "123 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة تظاهرات (فنية، ثقافية، رياضية، تجارية ترويجية)"
                  },
                  {
                    "line": 3,
                    "text": "124 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: السيرك"
                  },
                  {
                    "line": 4,
                    "text": "125 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة فضاء للألعاب"
                  },
                  {
                    "line": 5,
                    "text": "126 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: التصوير"
                  },
                  {
                    "line": 6,
                    "text": "127 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة كشك"
                  },
                  {
                    "line": 7,
                    "text": "128 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية - تغيير مكان إقامة كشك"
                  },
                  {
                    "line": 8,
                    "text": "129 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي مؤقتا لإقامة أجهزة المراقبة والمعاينة الآلية لمخالفات قانون السير (RADARS)"
                  },
                  {
                    "line": 9,
                    "text": "130 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لتمرير خطوط الاتصالات والمنشآت المرتبطة بها"
                  },
                  {
                    "line": 10,
                    "text": "131 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 11,
                    "text": "132 | قرار تغيير مكان الاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 12,
                    "text": "133 | قرار إلغاء جزئي أو كلي للاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 13,
                    "text": "134 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لأغراض البناء"
                  },
                  {
                    "line": 14,
                    "text": "135 | قرار تمديد الترخيص (بالنسبة لجميع أنواع الرخص)"
                  },
                  {
                    "line": 15,
                    "text": "136 | قرار إلغاء الترخيص بالاحتلال المؤقت للملك العام الجماعي بناء على طلب المستفيد (بالنسبة لجميع أنواع الرخص)."
                  },
                  {
                    "line": 16,
                    "text": "التعمير"
                  },
                  {
                    "line": 17,
                    "text": "137 | رخصة البناء"
                  },
                  {
                    "line": 18,
                    "text": "138 | الإذن بإحداث تجزئة عقارية"
                  },
                  {
                    "line": 19,
                    "text": "139 | الإذن بإحداث مجموعة سكنية"
                  },
                  {
                    "line": 20,
                    "text": "140 | الإذن بالتقسيم"
                  },
                  {
                    "line": 21,
                    "text": "141 | رخصة تسوية البنايات غير القانونية"
                  },
                  {
                    "line": 22,
                    "text": "142 | رخصة الهدم"
                  },
                  {
                    "line": 23,
                    "text": "143 | رخصة الإصلاح"
                  },
                  {
                    "line": 24,
                    "text": "144 | رخصة السكن وشهادة المطابقة"
                  },
                  {
                    "line": 25,
                    "text": "145 | محضر التسلم المؤقت لأشغال التجزئة - شهادة التسلم النهائي"
                  },
                  {
                    "line": 26,
                    "text": "النقل"
                  },
                  {
                    "line": 27,
                    "text": "146 | سحب مركبة من المحجز"
                  },
                  {
                    "line": 28,
                    "text": "6"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 11 bears printed annex page number 6. Merged category cells are transcribed once before their associated rows. Source repetition «بالاحتلال المؤقت ... مؤقتا» in row129 is retained."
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
    "input_tokens": 39052,
    "output_tokens": 101,
    "total_tokens": 39153,
    "provider_total_tokens": 39153,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36933,
    "cache_write_input_tokens": 2118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7239777489994594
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
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_V1ANbwzgjaaynd11XMJD9u",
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
        "inputTokens": 2118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36933,
    "cacheReadInputTokens": 36933,
    "cacheWriteInputTokenCount": 2118,
    "cacheWriteInputTokens": 2118,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 39153
  },
  "metrics": {
    "latencyMs": 1373
  }
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · No provider response retained.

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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_V1ANbwzgjaaynd11XMJD9u",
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
          "toolUseId": "tooluse_V1ANbwzgjaaynd11XMJD9u",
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
                "page": 12,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 2 : لائحة الشواهد الإدارية التي تم حذفها"
                  },
                  {
                    "line": 2,
                    "text": "شواهد إدارية | Attestations Administratives"
                  },
                  {
                    "line": 3,
                    "text": "شهادة العزوبة | Attestation de célibat;"
                  },
                  {
                    "line": 4,
                    "text": "شهادة الزواج | Attestation de mariage;"
                  },
                  {
                    "line": 5,
                    "text": "شهادة الحياة الفردية | Certificat d’individualité de vie"
                  },
                  {
                    "line": 6,
                    "text": "شهادة الحياة الجماعية | Certificat de vie collective;"
                  },
                  {
                    "line": 7,
                    "text": "شهادة التحمل العائلي | Certificat de prise en charge familiale"
                  },
                  {
                    "line": 8,
                    "text": "شهادة تأكيد الزواج | Attestation de confirmation de mariage"
                  },
                  {
                    "line": 9,
                    "text": "شهادة القرابة العائلية | Attestation de parenté familiale"
                  },
                  {
                    "line": 10,
                    "text": "شهادة الزواج الوحيد | Attestation de monogamie"
                  },
                  {
                    "line": 11,
                    "text": "شهادة تعدد الزوجات | Attestation de bigamie"
                  },
                  {
                    "line": 12,
                    "text": "شهادة المطابقة لإثبات الهوية الموحدة | Attestation de concordance délivrée pour les non MRE."
                  },
                  {
                    "line": 13,
                    "text": "شهادة تعدد الزوجات | Attestation de polygamie;"
                  },
                  {
                    "line": 14,
                    "text": "شهادة عدم الطلاق | Attestation de non divorce;"
                  },
                  {
                    "line": 15,
                    "text": "شهادة استمرارية الحياة الزوجية | Attestation de continuité de vie conjugale;"
                  },
                  {
                    "line": 16,
                    "text": "شهادة الترمل | Attestation de veuvage;"
                  },
                  {
                    "line": 17,
                    "text": "شهادة العرف | Certificat de coutume;"
                  },
                  {
                    "line": 18,
                    "text": "شهادة اختيار الاسم العائلي | Attestation du choix du nom de famille;"
                  },
                  {
                    "line": 19,
                    "text": "شهادة اختيار الأسماء الشخصية لأبوي الأطفال المتخلى عنهم أو الأطفال مجهولي الأب | Attestation du choix des prénoms des parents pour les enfants abandonnés ou de parents inconnus;"
                  },
                  {
                    "line": 20,
                    "text": "شهادة اختيار الاسم الشخصي لأب الطفل مجهول الأب | Attestation du choix du prénom du père pour les enfants de père inconnu;"
                  },
                  {
                    "line": 21,
                    "text": "شهادة إثبات الخطأ المادي أو الجوهري | Attestation d’erreur matérielle ou substantielle;"
                  },
                  {
                    "line": 22,
                    "text": "شهادة الإراثة | Attestation d’hérédité;"
                  },
                  {
                    "line": 23,
                    "text": "شهادة الزوجة الوحيدة | Attestation de l’épouse unique;"
                  },
                  {
                    "line": 24,
                    "text": "شهادة مطابقة الهوية للمتوفى | Attestation de concordance de nom pour le défunt;"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "The table's Arabic and French columns are retained row by row without translating or reconciling their wording. A blue handwritten initial/flourish beside the heading has no reliably readable lexical text; it is not guessed. No printed page numeral is visible."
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
  "status": "infrastructure_error",
  "error": {
    "category": "http_error",
    "http_status": 503,
    "provider_code": "ServiceUnavailableException"
  },
  "elapsed_seconds": 0.47728584299966315
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 13,
    "user_turns": 0,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 335395,
      "output_tokens": 1249,
      "total_tokens": 336644
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 296329,
      "cache_write_input_tokens": 39051,
      "output_tokens": 1249
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

No workspace files were created in this episode.
