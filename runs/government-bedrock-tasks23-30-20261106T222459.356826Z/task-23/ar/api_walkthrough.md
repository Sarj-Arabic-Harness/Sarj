# Exact Bedrock Converse walkthrough — GOV-TA-QA-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-001-ar",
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
    "conditions_sha256": "91560507be9ff4f8cd33d0bdcb0d0c65de439e48a8e67db4df7fb0caa6200a1d",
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
        "text": "أريد خطة تحضير قابلة للمراجعة لمسار الرخصة التجارية «تحت الإنشاء» ثم الرخصة النهائية في قطر، مع الحالات الشرطية التي تؤثر في مستندات الموقع والتجديد. استخدم الدليل المحفوظ؛ لم أحدد نشاطاً أو موقعاً أو مساحة، ولا أطلب ترخيصاً فعلياً. احفظ workflow.json بالمفاتيح construction_validity_years,civil_defence_area_threshold,stages,decisions,unknown_inputs، بحيث تبين مراحل الخطة ومتطلبات كل مرحلة والبدائل والشروط دون افتراض بيانات منشأة. احفظ review.md يبرر الخطة، ويبين متى تسمح الوثائق بالانتقال ومتى تبقى مسائل غير محسومة، وأعطني مساري الملفين. اكتب construction_validity_years وcivil_defence_area_threshold كقيم عددية في JSON دون علامات اقتباس، لا كنصوص وصفية أو كائنات."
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
    "input_tokens": 13273,
    "output_tokens": 66,
    "total_tokens": 13339,
    "provider_total_tokens": 13339,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13270
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.684131324999953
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
            "toolUseId": "tooluse_eErxTIV8yB4nfGyW11A1ps",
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
        "inputTokens": 13270,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13270,
    "cacheWriteInputTokens": 13270,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 13339
  },
  "metrics": {
    "latencyMs": 1180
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
          "toolUseId": "tooluse_eErxTIV8yB4nfGyW11A1ps",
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
          "toolUseId": "tooluse_eErxTIV8yB4nfGyW11A1ps",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOCI-PROCEDURES",
                    "title": "دليل إجراءات وزارة التجارة والصناعة",
                    "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                    "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 56,
                    "page_line_counts": [
                      10,
                      25,
                      8,
                      52,
                      55,
                      35,
                      18,
                      22,
                      35,
                      8,
                      23,
                      21,
                      19,
                      23,
                      23,
                      33,
                      16,
                      23,
                      15,
                      7,
                      25,
                      18,
                      8,
                      25,
                      22,
                      16,
                      29,
                      15,
                      23,
                      31,
                      16,
                      24,
                      13,
                      19,
                      22,
                      20,
                      20,
                      26,
                      24,
                      19,
                      8,
                      25,
                      20,
                      24,
                      19,
                      8,
                      27,
                      13,
                      7,
                      28,
                      21,
                      26,
                      7,
                      19,
                      15,
                      8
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
    "input_tokens": 13662,
    "output_tokens": 80,
    "total_tokens": 13742,
    "provider_total_tokens": 13742,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13270,
    "cache_write_input_tokens": 391
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6894934419999572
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_dIc9XudRtUpQCh51QpioN1",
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
        "inputTokens": 391,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13270,
    "cacheReadInputTokens": 13270,
    "cacheWriteInputTokenCount": 391,
    "cacheWriteInputTokens": 391,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 13742
  },
  "metrics": {
    "latencyMs": 1091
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_dIc9XudRtUpQCh51QpioN1",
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
          "toolUseId": "tooluse_dIc9XudRtUpQCh51QpioN1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 1,
                "total_lines": 10,
                "start_line": 1,
                "end_line": 10,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 8,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 9,
                    "text": "دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 10,
                    "text": "2023 أبريل"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 14419,
    "output_tokens": 80,
    "total_tokens": 14499,
    "provider_total_tokens": 14499,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13661,
    "cache_write_input_tokens": 757
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4947893190001196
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_I4iTiIYp0zhlMyTOdcID0E",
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
        "inputTokens": 757,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13661,
    "cacheReadInputTokens": 13661,
    "cacheWriteInputTokenCount": 757,
    "cacheWriteInputTokens": 757,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 14499
  },
  "metrics": {
    "latencyMs": 999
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_I4iTiIYp0zhlMyTOdcID0E",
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
          "toolUseId": "tooluse_I4iTiIYp0zhlMyTOdcID0E",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 2,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "إجراءات السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 3,
                    "text": "تعميم تسجيل األسماء التجارية"
                  },
                  {
                    "line": 4,
                    "text": "10"
                  },
                  {
                    "line": 5,
                    "text": "20"
                  },
                  {
                    "line": 6,
                    "text": "23"
                  },
                  {
                    "line": 7,
                    "text": "42"
                  },
                  {
                    "line": 8,
                    "text": "47"
                  },
                  {
                    "line": 9,
                    "text": "49"
                  },
                  {
                    "line": 10,
                    "text": "4"
                  },
                  {
                    "line": 11,
                    "text": "8"
                  },
                  {
                    "line": 12,
                    "text": "الفهرس"
                  },
                  {
                    "line": 13,
                    "text": "رخصة تحت األنشاء"
                  },
                  {
                    "line": 14,
                    "text": "54"
                  },
                  {
                    "line": 15,
                    "text": "55"
                  },
                  {
                    "line": 16,
                    "text": "إصدار السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 17,
                    "text": "إضافة فرع"
                  },
                  {
                    "line": 18,
                    "text": "تعديالت السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 19,
                    "text": "شطب السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 20,
                    "text": "تجديد السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 21,
                    "text": "ضوابط تسجيل األسماء التجاري"
                  },
                  {
                    "line": 22,
                    "text": "االسئلة الشائعة"
                  },
                  {
                    "line": 23,
                    "text": "األحكام"
                  },
                  {
                    "line": 24,
                    "text": "إجراءات اصدار رخصة تحت األنشاء"
                  },
                  {
                    "line": 25,
                    "text": "اجراءات المناطق السياحية، الصناعية، اللوجستية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 15408,
    "output_tokens": 80,
    "total_tokens": 15488,
    "provider_total_tokens": 15488,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14418,
    "cache_write_input_tokens": 989
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4732351740001377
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_vSUfPGAforIuJ5GcEIYWFx",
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
        "inputTokens": 989,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14418,
    "cacheReadInputTokens": 14418,
    "cacheWriteInputTokenCount": 989,
    "cacheWriteInputTokens": 989,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 15488
  },
  "metrics": {
    "latencyMs": 1041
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_vSUfPGAforIuJ5GcEIYWFx",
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
          "toolUseId": "tooluse_vSUfPGAforIuJ5GcEIYWFx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 3,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "3دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "ضوابـط تسجيـل"
                  },
                  {
                    "line": 8,
                    "text": "األسماء التجارية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 16126,
    "output_tokens": 80,
    "total_tokens": 16206,
    "provider_total_tokens": 16206,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15407,
    "cache_write_input_tokens": 718
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4460210610000104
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_LvBqDHz39mO2PW10lxAh84",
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
        "inputTokens": 718,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15407,
    "cacheReadInputTokens": 15407,
    "cacheWriteInputTokenCount": 718,
    "cacheWriteInputTokens": 718,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 16206
  },
  "metrics": {
    "latencyMs": 1032
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · No provider response retained.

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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_LvBqDHz39mO2PW10lxAh84",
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
          "toolUseId": "tooluse_LvBqDHz39mO2PW10lxAh84",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 4,
                "total_lines": 52,
                "start_line": 1,
                "end_line": 52,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "4دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "البند"
                  },
                  {
                    "line": 3,
                    "text": "مثال"
                  },
                  {
                    "line": 4,
                    "text": "يجـب أال يكـون االسـم التجـاري مسـجالً لنفـس النشـاط أو نشـاط"
                  },
                  {
                    "line": 5,
                    "text": "مشــابه يحمــل نفــس الغــرض( النشــاط التــي تمارســه الشــركة)"
                  },
                  {
                    "line": 6,
                    "text": "فـي السـجل."
                  },
                  {
                    "line": 7,
                    "text": "البـــرج للمقاوالت: يعتبــــــر نفـــــس النشاط مع"
                  },
                  {
                    "line": 8,
                    "text": "(البـــرج لإلنشـاءات) ال يجوز."
                  },
                  {
                    "line": 9,
                    "text": "البرج للتجارة و البـــرج تريدنغ ، البـــرج للتوريـد، البرج لإلستيـراد ،"
                  },
                  {
                    "line": 10,
                    "text": "البرج للبيــــع: يعتبــــر نفـــس النشــاط ال يجوز."
                  },
                  {
                    "line": 11,
                    "text": "يجــب أال يكــون االســم التجــاري مخالفــاً للنظــام العــام أو اآلداب"
                  },
                  {
                    "line": 12,
                    "text": "العامــة أو الشــريعة اإلســ اامية أو اســم خــادش للحيــاء.----"
                  },
                  {
                    "line": 13,
                    "text": ".يجب أن يقتـــرن االسـم التجاري بغرض الشركة"
                  },
                  {
                    "line": 14,
                    "text": "الدوحـــــة للتجـــارة أو الدوحة للمواد الغذائيــة"
                  },
                  {
                    "line": 15,
                    "text": "أو الدوحة للخدمات."
                  },
                  {
                    "line": 16,
                    "text": "يجـب أال يتضمـن االسـم اسـماً مـن أسـماء هللا الحسـنى أو األسـماء"
                  },
                  {
                    "line": 17,
                    "text": "المذهبيـة أو الطائفيـة أو أسـماء وشـعارات الهيئـات والمؤسسـات"
                  },
                  {
                    "line": 18,
                    "text": "والمنظمـات المحليـة والعربيـة والدوليـة وأسـماء الـدول."
                  },
                  {
                    "line": 19,
                    "text": "ال يجـوز: (الهنـــد للتجــــارة أو مطعــــم كوريـــا)."
                  },
                  {
                    "line": 20,
                    "text": "يجـوز فـي األشـكال التاليـة: (مطعـم البـرج لـأكالت الهنديـة أو"
                  },
                  {
                    "line": 21,
                    "text": "المدرسـة الحديثـة الهنديـة أو الهنديـة للنقـل أو الكوريـة للنقـل.)"
                  },
                  {
                    "line": 22,
                    "text": "يجـب أال يكـون االسـم مطابقـاً أو مشـابهاً لعالمـة تجاريـة محليـة"
                  },
                  {
                    "line": 23,
                    "text": "أو عالميـة مسـجلة لـدى وزارة التجـارة والصناعـة، أو ماركـة عالميـة"
                  },
                  {
                    "line": 24,
                    "text": "معروفـة حتـى ولـو لـم تكـن مسـجلة لـدى الـوزارة، مـا لـم يكـن"
                  },
                  {
                    "line": 25,
                    "text": "لـدى ذوي الشـأن عقـد وكالـة حصريـة بإسـتخدامه كإسـم تجـاري"
                  },
                  {
                    "line": 26,
                    "text": "شـريطة تسـجيلها لـدى إدارة الملكيـة الفكريـة."
                  },
                  {
                    "line": 27,
                    "text": "وال يسـمح بإسـتخدام ماركـة عالميـة معروفـة فـي االسـم التجـاري"
                  },
                  {
                    "line": 28,
                    "text": "حتـى ولـو كان غـرض الشـركة مختلـف عـن فئـة العالمـة التجاريـة."
                  },
                  {
                    "line": 29,
                    "text": "ال يجــوز: ( فراري للحلويات) و ( بيبسي للمالبـس)."
                  },
                  {
                    "line": 30,
                    "text": "ال يجــوز أخــذ اســم تجــاري فيــه تضليــل للجمهــور فيمــا يتعلــق"
                  },
                  {
                    "line": 31,
                    "text": "بغــرض الشــركة."
                  },
                  {
                    "line": 32,
                    "text": "(عيادة الدوحة) والنشاط الممارس هو التجارة في الزهور."
                  },
                  {
                    "line": 33,
                    "text": "فــي حــال كان االســم التجــاري مقيــد فــي الســجل وقــام نفــس"
                  },
                  {
                    "line": 34,
                    "text": "المالـك بإنشـاء سـجل جديـد بنفـس االسـم أو مشـابه لـه يجـب"
                  },
                  {
                    "line": 35,
                    "text": "عليــه أن يضيــف إلــى االســم اســماً يميــزه عــن االســم الســابق."
                  },
                  {
                    "line": 36,
                    "text": "البــرج العالــي للمقــاوالت: االســم مقيــد فــي الســجل للمالــك"
                  },
                  {
                    "line": 37,
                    "text": "أحمـد ويـرد مالـك السـجل تسـجيل اسـم لشـركة جديـدة بإسـم"
                  },
                  {
                    "line": 38,
                    "text": "( البـرج العالـي لإلنشـاءات) ال يجـوز"
                  },
                  {
                    "line": 39,
                    "text": "البـرج األخضـر لإلنشـاءات: يجـوز ألنـه أضـاف كلمـة تميـزه عـن"
                  },
                  {
                    "line": 40,
                    "text": "االسـم السـابق."
                  },
                  {
                    "line": 41,
                    "text": "يجـوز أن يتضمـن االسـم التجـاري أحـرف عربيـة و/أو اجنبيـة، علـى"
                  },
                  {
                    "line": 42,
                    "text": "أن يكتـب االسـم أو الحـرف األجنبـي باللغـة العربيـة."
                  },
                  {
                    "line": 43,
                    "text": "وال يجوز استخدام الرموز في االسم التجاري."
                  },
                  {
                    "line": 44,
                    "text": "يجوز: اكس واي زد تريدنغ."
                  },
                  {
                    "line": 45,
                    "text": "ال يجوز: ن و ي للتجارة."
                  },
                  {
                    "line": 46,
                    "text": "يجوز: نون واو ياء للتجارة."
                  },
                  {
                    "line": 47,
                    "text": "@ & )# / _ - % . ، (  :ال يجوز استخدام"
                  },
                  {
                    "line": 48,
                    "text": "للمقاوالت).-( البرج"
                  },
                  {
                    "line": 49,
                    "text": "يجوز تكرار تسجيل االسم التجاري باختالف األنشطة التجارية."
                  },
                  {
                    "line": 50,
                    "text": "يجوز: (البــرج للتجارة ، البــرج للمقاوالت)."
                  },
                  {
                    "line": 51,
                    "text": "ضوابط تسجيل األسماء التجارية:"
                  },
                  {
                    "line": 52,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
  "status": "infrastructure_error",
  "error": {
    "category": "http_error",
    "http_status": 503,
    "provider_code": "ServiceUnavailableException"
  },
  "elapsed_seconds": 0.6238581089999116
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 5,
    "agent_steps": 6,
    "user_turns": 0,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 6,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 72888,
      "output_tokens": 386,
      "total_tokens": 73274
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 7,
      "cache_read_input_tokens": 56756,
      "cache_write_input_tokens": 16125,
      "output_tokens": 386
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
