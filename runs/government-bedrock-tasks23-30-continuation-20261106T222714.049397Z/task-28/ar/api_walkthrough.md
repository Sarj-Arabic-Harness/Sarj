# Exact Bedrock Converse walkthrough — GOV-TA-LB-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-005-ar",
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
    "conditions_sha256": "eabe05910a806e91dad46d589e70453da7b1210d8e40cf42495499bf33786aa9",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "رتّب حزمة تحضير لتسجيل زواج حاصل في بيروت ضمن فئة الزوج الأجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس، دون افتراض جنسية الزوجة. هذه دراسة للفئة وليست بيانات أشخاص. احفظ packet.json بالمفاتيح scope,requirements,fee_reading,unknown_inputs، وrouting.csv بالأعمدة condition,matching_authority,after_execution,evidence لتمييز حالات الإحالة. احفظ review.md يفسر المستندات والخطوات والرسوم كما يذكرها المصدر وحدود تطبيقها، ولا يخلط تسجيل الزواج بالحصول على نسخة منه. لا تخترع تاريخاً أو جوازاً أو قيمة غير موثقة. أعطني مسارات الملفات."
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
    "input_tokens": 13218,
    "output_tokens": 66,
    "total_tokens": 13284,
    "provider_total_tokens": 13284,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12159,
    "cache_write_input_tokens": 1056
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6536323409998204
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
            "toolUseId": "tooluse_JrPWno0hmatSe1pNB3Dlhp",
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
        "inputTokens": 1056,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12159,
    "cacheReadInputTokens": 12159,
    "cacheWriteInputTokenCount": 1056,
    "cacheWriteInputTokens": 1056,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 13284
  },
  "metrics": {
    "latencyMs": 1161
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
          "toolUseId": "tooluse_JrPWno0hmatSe1pNB3Dlhp",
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
          "toolUseId": "tooluse_JrPWno0hmatSe1pNB3Dlhp",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-FOREIGN-EVENTS",
                    "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                    "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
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
    "input_tokens": 13479,
    "output_tokens": 121,
    "total_tokens": 13600,
    "provider_total_tokens": 13600,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13215,
    "cache_write_input_tokens": 263
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8750224160000926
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
              "document_id": "LB-DGCS-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_G5zFL3OCPw3KlwGVZcm7XQ",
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
        "inputTokens": 263,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13215,
    "cacheReadInputTokens": 13215,
    "cacheWriteInputTokenCount": 263,
    "cacheWriteInputTokens": 263,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 13600
  },
  "metrics": {
    "latencyMs": 1296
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
            "document_id": "LB-DGCS-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_G5zFL3OCPw3KlwGVZcm7XQ",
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
          "toolUseId": "tooluse_G5zFL3OCPw3KlwGVZcm7XQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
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
                    "text": "دائرة وقوعات الاجانب"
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
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 28,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 29,
                    "text": "وفاة أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "وثيقة وفاة منظمة ومصدقة من مختار المحلة، موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده."
                  },
                  {
                    "line": 32,
                    "text": "صورة عن جواز سفر المتوفى (يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس)."
                  },
                  {
                    "line": 33,
                    "text": "إفادة من السفارة المختصة بقيوده ووضعه العائلي"
                  },
                  {
                    "line": 34,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 35,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت ، تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة"
                  },
                  {
                    "line": 36,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 37,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 38,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الوفاة بالتفصيل."
                  },
                  {
                    "line": 39,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 40,
                    "text": "<table>"
                  },
                  {
                    "line": 41,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 42,
                    "text": "<tr><td>تقدم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب حيث تدقق وتسجل ثم تنفذ تحول للمطابقة إلى: المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس. تحال نسخة"
                  },
                  {
                    "line": 43,
                    "text": "عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) ليصار إلى تنفيذها لدى هذه"
                  },
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
                  },
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  }
                ],
                "extraction_method": "complete_html_body",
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
    "input_tokens": 20337,
    "output_tokens": 121,
    "total_tokens": 20458,
    "provider_total_tokens": 20458,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13478,
    "cache_write_input_tokens": 6858
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.238935273999914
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
              "document_id": "LB-DGCS-FOREIGN-EVENTS",
              "max_lines": 40,
              "page": 1,
              "start_line": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZgssAWTTe0Gjf8BYP8gdaC",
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
        "inputTokens": 6858,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13478,
    "cacheReadInputTokens": 13478,
    "cacheWriteInputTokenCount": 6858,
    "cacheWriteInputTokens": 6858,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 20458
  },
  "metrics": {
    "latencyMs": 1697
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
            "document_id": "LB-DGCS-FOREIGN-EVENTS",
            "max_lines": 40,
            "page": 1,
            "start_line": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZgssAWTTe0Gjf8BYP8gdaC",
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
          "toolUseId": "tooluse_ZgssAWTTe0Gjf8BYP8gdaC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 120,
                "end_line": 159,
                "next_line": 160,
                "lines": [
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
                  },
                  {
                    "line": 124,
                    "text": "أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة"
                  },
                  {
                    "line": 125,
                    "text": "الشهر. /</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "</table>"
                  },
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  }
                ],
                "extraction_method": "complete_html_body",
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
    "input_tokens": 23106,
    "output_tokens": 6684,
    "total_tokens": 29790,
    "provider_total_tokens": 29790,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20336,
    "cache_write_input_tokens": 2769
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.841909751
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت الوثيقة كاملة. الآن أحفظ الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "marriage-packet-foreign-husband-beirut-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "packet.json",
                  "content": "{\n  \"scope\": {\n    \"واقعة\": \"زواج حاصل في بيروت\",\n    \"الفئة المُغطّاة\": \"رجل أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\",\n    \"جنسية الزوجة\": \"غير مُفترضة — راجع unknown_inputs\",\n    \"الجهة المختصة\": \"دائرة وقوعات الأجانب — وزارة الداخلية والبلديات / المديرية العامة للأحوال الشخصية\",\n    \"النطاق الجغرافي\": \"محافظة بيروت فقط؛ إذا حصلت الواقعة خارج بيروت تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\",\n    \"المصدر\": \"LB-DGCS-FOREIGN-EVENTS — دائرة وقوعات الأجانب / آليات تقديم الطلبات\"\n  },\n\n  \"requirements\": [\n    {\n      \"رقم\": 1,\n      \"المستند\": \"وثيقة الزواج\",\n      \"الوصف\": \"مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة\",\n      \"مَن يُنظِّمها\": \"أحد الزوجين\",\n      \"ملاحظة\": \"يمكن إجراء معاملة تسجيل زواج أجنبيين دون حضور الزوجين على أن يوقّع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه\"\n    },\n    {\n      \"رقم\": 2,\n      \"المستند\": \"جواز سفر الزوج الأجنبي (صورة)\",\n      \"الوصف\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي\",\n      \"إضافي\": \"مع صورة مصدّقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\"\n    },\n    {\n      \"رقم\": 3,\n      \"المستند\": \"وثيقة هوية الزوجة — مشروطة بجنسيتها\",\n      \"الحالات\": [\n        {\n          \"جنسية الزوجة\": \"أجنبية (من غير الجنسية السورية)\",\n          \"المطلوب\": \"صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\"\n        },\n        {\n          \"جنسية الزوجة\": \"سورية\",\n          \"المطلوب\": \"بيان قيد سوري مصدّق أصولاً\"\n        },\n        {\n          \"جنسية الزوجة\": \"لبنانية\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في نصّ فئة الزوج غير السوري وغير قيد الدرس؛ يُستنتج من آلية المطابقة أنّ الوثيقة تُحال إلى قلم النفوس المختص\"\n        },\n        {\n          \"جنسية الزوجة\": \"فلسطينية لاجئة في لبنان\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في قائمة المستندات لهذه الفئة\"\n        }\n      ]\n    },\n    {\n      \"رقم\": 4,\n      \"المستند\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"الوصف\": \"نسخة إضافية عن الوثيقة ذاتها تُرفق مع الملف\"\n    },\n    {\n      \"رقم\": 5,\n      \"المستند\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"الوصف\": \"تأشيرة أو إقامة سارية للزوج الأجنبي\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"تفصيل الرسوم\": [\n      {\n        \"البند\": \"طوابع مالية أساسية\",\n        \"القيمة\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\"\n      },\n      {\n        \"البند\": \"طابع إضافي\",\n        \"الشرط\": \"إذا تجاوز تاريخ الزواج مهلة الشهر\",\n        \"القيمة\": \"طابع إضافي بقيمة 1000 ل.ل (القيمة الصريحة للطابع الإضافي مُستنتجة من سياق فقرة الولادة؛ في نصّ فئة الزواج لم تُذكر القيمة الرقمية للطابع الإضافي صراحةً)\"\n      }\n    ],\n    \"مدة الإنجاز\": \"يوم واحد\",\n    \"تحذير\": \"قيم الطوابع مسجّلة بالليرة اللبنانية كما وردت في الوثيقة الأصلية؛ لا تعكس بالضرورة القيم الحالية. الوثيقة لا تحمل تاريخ نشر أو سريان منشوراً.\",\n    \"مرجع\": \"LB-DGCS-FOREIGN-EVENTS#p1:124-125\"\n  },\n\n  \"unknown_inputs\": [\n    \"جنسية الزوجة: يؤثّر اختيارها على (أ) المستند المطلوب منها، و(ب) جهة المطابقة التي تُحال إليها الوثيقة بعد تسجيلها\",\n    \"قيمة الطابع الإضافي عند تجاوز مهلة الشهر: ذُكر وجوده ولم تُذكر قيمته صراحةً في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل)\",\n    \"طبيعة شهادة الولادة أو الإفادة الأجنبية للزوج: الوثيقة تذكر الخيارين معاً دون تحديد أيّهما يُقبل عند غياب الآخر\",\n    \"متطلبات الزوجة اللبنانية من حيث المستندات: الفقرة تصف فقط آلية إحالة ملفّها للمطابقة إلى قلم النفوس؛ لا تُعدِّد مستنداتها الخاصة\",\n    \"تاريخ نفاذ الرسوم: صفحة المصدر لا تحمل تاريخ نشر أو تاريخ سريان منشورَين\"\n  ]\n}\n"
                },
                {
                  "name": "routing.csv",
                  "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس المختص,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى قلم النفوس الذي تتبع له الزوجة اللبنانية ليصار إلى تنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:121-124\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى إحدى المديريات العامة المشار إليها,LB-DGCS-FOREIGN-EVENTS#p1:121-123\nجنسية الزوجة قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:122-123\nجنسية الزوجة أجنبية (لا تنطبق عليها الحالات أعلاه),لا مطابقة محددة داخلية — تُحال عبر قناة الخارجية,تُحال نسخة عن وثيقة الزواج إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:122-124\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل زواج حاصل في بيروت — زوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\n\n## 1. مصدر المعلومات\n\nالوثيقة الوحيدة المتاحة هي صفحة **دائرة وقوعات الأجانب — آليات تقديم الطلبات** (المعرّف: `LB-DGCS-FOREIGN-EVENTS`، \nالمصدر: `https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3`)، وهي صفحة HTML محفوظة **دون تاريخ نشر أو تاريخ سريان منشورَين**؛ مما يعني أنّ أرقام الرسوم وقائمة المستندات قد لا تعكس الوضع الراهن بالضرورة.\n\n---\n\n## 2. تحديد الفئة\n\nتُعالج الصفحة واقعة **تسجيل الزواج** — لا الحصول على نسخة منه — ضمن فئتين منفصلتين للزوج الأجنبي:\n\n| الفئة | العنوان في المصدر |\n|---|---|\n| **أ** | زواج حاصل في بيروت بين رجل أجنبي **(من غير الجنسية السورية أو الجنسية قيد الدرس)** وامرأة لبنانية أو أجنبية مهما كانت جنسيتها — [LB-DGCS-FOREIGN-EVENTS#p1:103-103] |\n| **ب** | زواج حاصل في بيروت بين رجل أجنبي **(من الجنسية السورية أو الجنسية قيد الدرس)** وامرأة لبنانية أو أجنبية — [LB-DGCS-FOREIGN-EVENTS#p1:127-127] |\n\nهذه الحزمة تتناول **الفئة أ فقط**.\n\n---\n\n## 3. المستندات المطلوبة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:104-110]:\n\n### 3.1 مستندات الزوج الأجنبي\n1. **وثيقة الزواج:** مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة. [LB-DGCS-FOREIGN-EVENTS#p1:105-105]\n2. **صورة عن جواز سفر ساري المفعول** مع **صورة مصدّقة عن شهادة ولادته** أو **إفادة من السلطة الأجنبية المختصة بتفاصيل قيده** (الاختيار بينهما ليس مُوضَّحاً). [LB-DGCS-FOREIGN-EVENTS#p1:106-106]\n3. **تأشيرة دخول صالحة أو إقامة صالحة للأجنبي.** [LB-DGCS-FOREIGN-EVENTS#p1:110-110]\n4. **صورة طبق الأصل عن وثيقة الزواج.** [LB-DGCS-FOREIGN-EVENTS#p1:109-109]\n\n### 3.2 مستندات الزوجة — تتوقف على جنسيتها\n\n| جنسية الزوجة | المطلوب | المرجع |\n|---|---|---|\n| **أجنبية (غير سورية)** | صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة | [LB-DGCS-FOREIGN-EVENTS#p1:107-107] |\n| **سورية** | بيان قيد سوري مصدّق أصولاً | [LB-DGCS-FOREIGN-EVENTS#p1:108-108] |\n| **لبنانية** | المصدر لا يُعدِّد مستنداتها الخاصة في قائمة المستندات؛ لكنّه يشير إلى إحالة ملفّها للمطابقة إلى قلم النفوس اللبناني | [LB-DGCS-FOREIGN-EVENTS#p1:121-121] |\n| **فلسطينية لاجئة في لبنان** | المصدر لا يذكر مستنداتها في قائمة المستندات لهذه الفئة؛ يذكر فقط آلية الإحالة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | [LB-DGCS-FOREIGN-EVENTS#p1:121-122] |\n\n> **تنبيه:** الفئة ب (الزوج السوري أو قيد الدرس) تتضمن قائمة مستندات مختلفة [LB-DGCS-FOREIGN-EVENTS#p1:129-134]، وهي **خارج نطاق هذه الحزمة**.\n\n---\n\n## 4. الخطوات الإجرائية (آلية سير الملف)\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:120-124]:\n\n1. **تنظيم الوثيقة:** يُنظِّمها أحد الزوجين، وتُصدَّق من السلطة الدينية وتوقعها شاهدان وتُصدَّق من مختار المحلة.\n2. **التقديم:** تُقدَّم الوثيقة إلى دائرة وقوعات الأجانب حيث تُسجَّل في سجل الوارد وتُدقَّق.\n3. **التنفيذ:** بعد التثبت من صحة المعاملة تُنفَّذ الوثيقة.\n4. **المطابقة بعد التنفيذ:** راجع الجدول في القسم 5.\n5. **الإحالة النهائية:** تُحال نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين، أو إلى إحدى المديريات العامة، أو إلى قلم النفوس اللبناني — وفقاً للحال.\n\n### ملاحظة خاصة بزواج الأجنبيين\n> \"يمكن إجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على أن يوقّع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\"\n> — [LB-DGCS-FOREIGN-EVENTS#p1:112-112]\n\n---\n\n## 5. جدول الإحالة للمطابقة (حسب جنسية الزوجة)\n\n| حالة الزوجة | جهة المطابقة | الدليل |\n|---|---|---|\n| الزوجة لبنانية | قلم النفوس المختص | [LB-DGCS-FOREIGN-EVENTS#p1:121-121] |\n| الزوجة فلسطينية لاجئة في لبنان | المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | [LB-DGCS-FOREIGN-EVENTS#p1:121-122] |\n| الزوجة من الجنسية قيد الدرس | المديرية العامة للأمن العام | [LB-DGCS-FOREIGN-EVENTS#p1:122-122] |\n| الزوجة أجنبية (دون انطباق الحالات أعلاه) | لا مطابقة داخلية محددة — تُحال عبر وزارة الخارجية والمغتربين | [LB-DGCS-FOREIGN-EVENTS#p1:122-124] |\n\n---\n\n## 6. الرسوم والمدة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:124-125]:\n\n| البند | التفصيل |\n|---|---|\n| الطوابع الأساسية | **4 طوابع** بقيمة **1000 ل.ل** لكل طابع |\n| طابع إضافي | إذا تجاوز تاريخ الزواج **مهلة الشهر** (لم تُذكر قيمته الرقمية صراحةً في فقرة الزواج) |\n| مدة الإنجاز | **يوم واحد** |\n\n> **تحذير مهم:** قيم الرسوم مُقوَّمة بالليرة اللبنانية كما نُشرت في الصفحة المحفوظة، ولا يُعلم متى أُعِدَّت أو آخر تحديث لها (الصفحة لا تحمل تاريخاً). هذه الأرقام **للدراسة والمرجعية النصية فقط** وتستوجب التحقق من الجهة الرسمية.\n\n---\n\n## 7. الحدود الواضحة للبيانات المتاحة\n\n1. **جنسية الزوجة غير محددة:** تؤثر على المستندات المطلوبة منها **وعلى جهة المطابقة**.\n2. **تاريخ الصفحة:** الصفحة المصدر لا تحمل تاريخ نشر أو سريان منشورَين، ما يجعل الأرقام والمتطلبات قابلة للتغيير.\n3. **قيمة الطابع الإضافي:** ذُكر وجوبه عند تجاوز مهلة الشهر لكن لم تُذكر قيمته الرقمية في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل).\n4. **مستندات الزوجة اللبنانية والفلسطينية:** لم تُعدَّد في قائمة المستندات لهذه الفئة، بل وردت فقط في سياق آلية الإحالة.\n5. **الفرق بين التسجيل والنسخة:** الصفحة تُفرّق صراحةً بين معاملة **تسجيل** الواقعة ومعاملة **الحصول على نسخة** منها. للحصول على نسخة عن وثيقة زواج أجنبي من لبنانية في بيروت يتوجب استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب. [LB-DGCS-FOREIGN-EVENTS#p1:113-113]\n6. **النطاق الجغرافي:** هذه الإجراءات خاصة بـ**محافظة بيروت**؛ إن حصل الزواج خارجها تُقدَّم المعاملة إلى الجهة المختصة في المحافظة الأخرى.\n\n---\n\n## 8. معلومات الاتصال (كما وردت في المصدر)\n\n- **الجهة:** المديرية العامة للأحوال الشخصية — الحمراء / الصنائع، بيروت\n- **الهواتف:** 01 741 883 — 01 340 230 — 01 741 890\n- **الفاكس:** 01 741 891\n- [LB-DGCS-FOREIGN-EVENTS#p1:146-149]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6aoMwUGZBd0jrBWmFu9qKb",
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
        "inputTokens": 2769,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20336,
    "cacheReadInputTokens": 20336,
    "cacheWriteInputTokenCount": 2769,
    "cacheWriteInputTokens": 2769,
    "inputTokens": 1,
    "outputTokens": 6684,
    "serverToolUsage": {},
    "totalTokens": 29790
  },
  "metrics": {
    "latencyMs": 55474
  }
}
```

### Model text, verbatim

قرأت الوثيقة كاملة. الآن أحفظ الملفات الثلاثة.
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
        "text": "قرأت الوثيقة كاملة. الآن أحفظ الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "marriage-packet-foreign-husband-beirut-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "packet.json",
                "content": "{\n  \"scope\": {\n    \"واقعة\": \"زواج حاصل في بيروت\",\n    \"الفئة المُغطّاة\": \"رجل أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\",\n    \"جنسية الزوجة\": \"غير مُفترضة — راجع unknown_inputs\",\n    \"الجهة المختصة\": \"دائرة وقوعات الأجانب — وزارة الداخلية والبلديات / المديرية العامة للأحوال الشخصية\",\n    \"النطاق الجغرافي\": \"محافظة بيروت فقط؛ إذا حصلت الواقعة خارج بيروت تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\",\n    \"المصدر\": \"LB-DGCS-FOREIGN-EVENTS — دائرة وقوعات الأجانب / آليات تقديم الطلبات\"\n  },\n\n  \"requirements\": [\n    {\n      \"رقم\": 1,\n      \"المستند\": \"وثيقة الزواج\",\n      \"الوصف\": \"مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة\",\n      \"مَن يُنظِّمها\": \"أحد الزوجين\",\n      \"ملاحظة\": \"يمكن إجراء معاملة تسجيل زواج أجنبيين دون حضور الزوجين على أن يوقّع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه\"\n    },\n    {\n      \"رقم\": 2,\n      \"المستند\": \"جواز سفر الزوج الأجنبي (صورة)\",\n      \"الوصف\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي\",\n      \"إضافي\": \"مع صورة مصدّقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\"\n    },\n    {\n      \"رقم\": 3,\n      \"المستند\": \"وثيقة هوية الزوجة — مشروطة بجنسيتها\",\n      \"الحالات\": [\n        {\n          \"جنسية الزوجة\": \"أجنبية (من غير الجنسية السورية)\",\n          \"المطلوب\": \"صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\"\n        },\n        {\n          \"جنسية الزوجة\": \"سورية\",\n          \"المطلوب\": \"بيان قيد سوري مصدّق أصولاً\"\n        },\n        {\n          \"جنسية الزوجة\": \"لبنانية\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في نصّ فئة الزوج غير السوري وغير قيد الدرس؛ يُستنتج من آلية المطابقة أنّ الوثيقة تُحال إلى قلم النفوس المختص\"\n        },\n        {\n          \"جنسية الزوجة\": \"فلسطينية لاجئة في لبنان\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في قائمة المستندات لهذه الفئة\"\n        }\n      ]\n    },\n    {\n      \"رقم\": 4,\n      \"المستند\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"الوصف\": \"نسخة إضافية عن الوثيقة ذاتها تُرفق مع الملف\"\n    },\n    {\n      \"رقم\": 5,\n      \"المستند\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"الوصف\": \"تأشيرة أو إقامة سارية للزوج الأجنبي\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"تفصيل الرسوم\": [\n      {\n        \"البند\": \"طوابع مالية أساسية\",\n        \"القيمة\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\"\n      },\n      {\n        \"البند\": \"طابع إضافي\",\n        \"الشرط\": \"إذا تجاوز تاريخ الزواج مهلة الشهر\",\n        \"القيمة\": \"طابع إضافي بقيمة 1000 ل.ل (القيمة الصريحة للطابع الإضافي مُستنتجة من سياق فقرة الولادة؛ في نصّ فئة الزواج لم تُذكر القيمة الرقمية للطابع الإضافي صراحةً)\"\n      }\n    ],\n    \"مدة الإنجاز\": \"يوم واحد\",\n    \"تحذير\": \"قيم الطوابع مسجّلة بالليرة اللبنانية كما وردت في الوثيقة الأصلية؛ لا تعكس بالضرورة القيم الحالية. الوثيقة لا تحمل تاريخ نشر أو سريان منشوراً.\",\n    \"مرجع\": \"LB-DGCS-FOREIGN-EVENTS#p1:124-125\"\n  },\n\n  \"unknown_inputs\": [\n    \"جنسية الزوجة: يؤثّر اختيارها على (أ) المستند المطلوب منها، و(ب) جهة المطابقة التي تُحال إليها الوثيقة بعد تسجيلها\",\n    \"قيمة الطابع الإضافي عند تجاوز مهلة الشهر: ذُكر وجوده ولم تُذكر قيمته صراحةً في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل)\",\n    \"طبيعة شهادة الولادة أو الإفادة الأجنبية للزوج: الوثيقة تذكر الخيارين معاً دون تحديد أيّهما يُقبل عند غياب الآخر\",\n    \"متطلبات الزوجة اللبنانية من حيث المستندات: الفقرة تصف فقط آلية إحالة ملفّها للمطابقة إلى قلم النفوس؛ لا تُعدِّد مستنداتها الخاصة\",\n    \"تاريخ نفاذ الرسوم: صفحة المصدر لا تحمل تاريخ نشر أو تاريخ سريان منشورَين\"\n  ]\n}\n"
              },
              {
                "name": "routing.csv",
                "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس المختص,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى قلم النفوس الذي تتبع له الزوجة اللبنانية ليصار إلى تنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:121-124\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى إحدى المديريات العامة المشار إليها,LB-DGCS-FOREIGN-EVENTS#p1:121-123\nجنسية الزوجة قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:122-123\nجنسية الزوجة أجنبية (لا تنطبق عليها الحالات أعلاه),لا مطابقة محددة داخلية — تُحال عبر قناة الخارجية,تُحال نسخة عن وثيقة الزواج إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:122-124\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل زواج حاصل في بيروت — زوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\n\n## 1. مصدر المعلومات\n\nالوثيقة الوحيدة المتاحة هي صفحة **دائرة وقوعات الأجانب — آليات تقديم الطلبات** (المعرّف: `LB-DGCS-FOREIGN-EVENTS`، \nالمصدر: `https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3`)، وهي صفحة HTML محفوظة **دون تاريخ نشر أو تاريخ سريان منشورَين**؛ مما يعني أنّ أرقام الرسوم وقائمة المستندات قد لا تعكس الوضع الراهن بالضرورة.\n\n---\n\n## 2. تحديد الفئة\n\nتُعالج الصفحة واقعة **تسجيل الزواج** — لا الحصول على نسخة منه — ضمن فئتين منفصلتين للزوج الأجنبي:\n\n| الفئة | العنوان في المصدر |\n|---|---|\n| **أ** | زواج حاصل في بيروت بين رجل أجنبي **(من غير الجنسية السورية أو الجنسية قيد الدرس)** وامرأة لبنانية أو أجنبية مهما كانت جنسيتها — [LB-DGCS-FOREIGN-EVENTS#p1:103-103] |\n| **ب** | زواج حاصل في بيروت بين رجل أجنبي **(من الجنسية السورية أو الجنسية قيد الدرس)** وامرأة لبنانية أو أجنبية — [LB-DGCS-FOREIGN-EVENTS#p1:127-127] |\n\nهذه الحزمة تتناول **الفئة أ فقط**.\n\n---\n\n## 3. المستندات المطلوبة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:104-110]:\n\n### 3.1 مستندات الزوج الأجنبي\n1. **وثيقة الزواج:** مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة. [LB-DGCS-FOREIGN-EVENTS#p1:105-105]\n2. **صورة عن جواز سفر ساري المفعول** مع **صورة مصدّقة عن شهادة ولادته** أو **إفادة من السلطة الأجنبية المختصة بتفاصيل قيده** (الاختيار بينهما ليس مُوضَّحاً). [LB-DGCS-FOREIGN-EVENTS#p1:106-106]\n3. **تأشيرة دخول صالحة أو إقامة صالحة للأجنبي.** [LB-DGCS-FOREIGN-EVENTS#p1:110-110]\n4. **صورة طبق الأصل عن وثيقة الزواج.** [LB-DGCS-FOREIGN-EVENTS#p1:109-109]\n\n### 3.2 مستندات الزوجة — تتوقف على جنسيتها\n\n| جنسية الزوجة | المطلوب | المرجع |\n|---|---|---|\n| **أجنبية (غير سورية)** | صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة | [LB-DGCS-FOREIGN-EVENTS#p1:107-107] |\n| **سورية** | بيان قيد سوري مصدّق أصولاً | [LB-DGCS-FOREIGN-EVENTS#p1:108-108] |\n| **لبنانية** | المصدر لا يُعدِّد مستنداتها الخاصة في قائمة المستندات؛ لكنّه يشير إلى إحالة ملفّها للمطابقة إلى قلم النفوس اللبناني | [LB-DGCS-FOREIGN-EVENTS#p1:121-121] |\n| **فلسطينية لاجئة في لبنان** | المصدر لا يذكر مستنداتها في قائمة المستندات لهذه الفئة؛ يذكر فقط آلية الإحالة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | [LB-DGCS-FOREIGN-EVENTS#p1:121-122] |\n\n> **تنبيه:** الفئة ب (الزوج السوري أو قيد الدرس) تتضمن قائمة مستندات مختلفة [LB-DGCS-FOREIGN-EVENTS#p1:129-134]، وهي **خارج نطاق هذه الحزمة**.\n\n---\n\n## 4. الخطوات الإجرائية (آلية سير الملف)\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:120-124]:\n\n1. **تنظيم الوثيقة:** يُنظِّمها أحد الزوجين، وتُصدَّق من السلطة الدينية وتوقعها شاهدان وتُصدَّق من مختار المحلة.\n2. **التقديم:** تُقدَّم الوثيقة إلى دائرة وقوعات الأجانب حيث تُسجَّل في سجل الوارد وتُدقَّق.\n3. **التنفيذ:** بعد التثبت من صحة المعاملة تُنفَّذ الوثيقة.\n4. **المطابقة بعد التنفيذ:** راجع الجدول في القسم 5.\n5. **الإحالة النهائية:** تُحال نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين، أو إلى إحدى المديريات العامة، أو إلى قلم النفوس اللبناني — وفقاً للحال.\n\n### ملاحظة خاصة بزواج الأجنبيين\n> \"يمكن إجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على أن يوقّع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\"\n> — [LB-DGCS-FOREIGN-EVENTS#p1:112-112]\n\n---\n\n## 5. جدول الإحالة للمطابقة (حسب جنسية الزوجة)\n\n| حالة الزوجة | جهة المطابقة | الدليل |\n|---|---|---|\n| الزوجة لبنانية | قلم النفوس المختص | [LB-DGCS-FOREIGN-EVENTS#p1:121-121] |\n| الزوجة فلسطينية لاجئة في لبنان | المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | [LB-DGCS-FOREIGN-EVENTS#p1:121-122] |\n| الزوجة من الجنسية قيد الدرس | المديرية العامة للأمن العام | [LB-DGCS-FOREIGN-EVENTS#p1:122-122] |\n| الزوجة أجنبية (دون انطباق الحالات أعلاه) | لا مطابقة داخلية محددة — تُحال عبر وزارة الخارجية والمغتربين | [LB-DGCS-FOREIGN-EVENTS#p1:122-124] |\n\n---\n\n## 6. الرسوم والمدة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:124-125]:\n\n| البند | التفصيل |\n|---|---|\n| الطوابع الأساسية | **4 طوابع** بقيمة **1000 ل.ل** لكل طابع |\n| طابع إضافي | إذا تجاوز تاريخ الزواج **مهلة الشهر** (لم تُذكر قيمته الرقمية صراحةً في فقرة الزواج) |\n| مدة الإنجاز | **يوم واحد** |\n\n> **تحذير مهم:** قيم الرسوم مُقوَّمة بالليرة اللبنانية كما نُشرت في الصفحة المحفوظة، ولا يُعلم متى أُعِدَّت أو آخر تحديث لها (الصفحة لا تحمل تاريخاً). هذه الأرقام **للدراسة والمرجعية النصية فقط** وتستوجب التحقق من الجهة الرسمية.\n\n---\n\n## 7. الحدود الواضحة للبيانات المتاحة\n\n1. **جنسية الزوجة غير محددة:** تؤثر على المستندات المطلوبة منها **وعلى جهة المطابقة**.\n2. **تاريخ الصفحة:** الصفحة المصدر لا تحمل تاريخ نشر أو سريان منشورَين، ما يجعل الأرقام والمتطلبات قابلة للتغيير.\n3. **قيمة الطابع الإضافي:** ذُكر وجوبه عند تجاوز مهلة الشهر لكن لم تُذكر قيمته الرقمية في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل).\n4. **مستندات الزوجة اللبنانية والفلسطينية:** لم تُعدَّد في قائمة المستندات لهذه الفئة، بل وردت فقط في سياق آلية الإحالة.\n5. **الفرق بين التسجيل والنسخة:** الصفحة تُفرّق صراحةً بين معاملة **تسجيل** الواقعة ومعاملة **الحصول على نسخة** منها. للحصول على نسخة عن وثيقة زواج أجنبي من لبنانية في بيروت يتوجب استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب. [LB-DGCS-FOREIGN-EVENTS#p1:113-113]\n6. **النطاق الجغرافي:** هذه الإجراءات خاصة بـ**محافظة بيروت**؛ إن حصل الزواج خارجها تُقدَّم المعاملة إلى الجهة المختصة في المحافظة الأخرى.\n\n---\n\n## 8. معلومات الاتصال (كما وردت في المصدر)\n\n- **الجهة:** المديرية العامة للأحوال الشخصية — الحمراء / الصنائع، بيروت\n- **الهواتف:** 01 741 883 — 01 340 230 — 01 741 890\n- **الفاكس:** 01 741 891\n- [LB-DGCS-FOREIGN-EVENTS#p1:146-149]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6aoMwUGZBd0jrBWmFu9qKb",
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
          "toolUseId": "tooluse_6aoMwUGZBd0jrBWmFu9qKb",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/packet.json",
                    "sha256": "a18af98d60ef885cdb430a31e5ec1e2061912cd0b48028ff4fd799472a5a6824",
                    "bytes": 5727
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "ea7b8f6260d661f9a0364a416a476e30f0bd9e72f41a629a874e559b8e418f69",
                    "bytes": 8942
                  },
                  {
                    "path": "bundle/revision-1/routing.csv",
                    "sha256": "d03fd4df32c8863c77d494365c0c44ad34c754ba698e6ffa54f396e432391161",
                    "bytes": 1325
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر فئة الزوج في الحزمة إلى سوري أو من الجنسية قيد الدرس، مع بقاء الزواج حاصلاً في بيروت. حدّث المستندات ومسارات المطابقة والمدة التي تتغير، وأبقِ unknown_inputs كما هي؛ لا توجد بيانات زوجين أو تواريخ جديدة."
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
    "input_tokens": 50397,
    "output_tokens": 103,
    "total_tokens": 50500,
    "provider_total_tokens": 50500,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 23105,
    "cache_write_input_tokens": 27289
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.251646875000006
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الحالية أولاً ثم أراجع النص المصدري للفئة الجديدة."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/packet.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_tVuRAsst69zXSK5BLh75V6",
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
        "inputTokens": 27289,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23105,
    "cacheReadInputTokens": 23105,
    "cacheWriteInputTokenCount": 27289,
    "cacheWriteInputTokens": 27289,
    "inputTokens": 3,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 50500
  },
  "metrics": {
    "latencyMs": 1819
  }
}
```

### Model text, verbatim

سأقرأ الملفات الحالية أولاً ثم أراجع النص المصدري للفئة الجديدة.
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
        "text": "سأقرأ الملفات الحالية أولاً ثم أراجع النص المصدري للفئة الجديدة."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/packet.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_tVuRAsst69zXSK5BLh75V6",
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
          "toolUseId": "tooluse_tVuRAsst69zXSK5BLh75V6",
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
                        "path": "bundle/revision-1/packet.json",
                        "sha256": "a18af98d60ef885cdb430a31e5ec1e2061912cd0b48028ff4fd799472a5a6824",
                        "bytes": 5727
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "ea7b8f6260d661f9a0364a416a476e30f0bd9e72f41a629a874e559b8e418f69",
                        "bytes": 8942
                      },
                      {
                        "path": "bundle/revision-1/routing.csv",
                        "sha256": "d03fd4df32c8863c77d494365c0c44ad34c754ba698e6ffa54f396e432391161",
                        "bytes": 1325
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/packet.json",
                "content": "{\n  \"scope\": {\n    \"واقعة\": \"زواج حاصل في بيروت\",\n    \"الفئة المُغطّاة\": \"رجل أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\",\n    \"جنسية الزوجة\": \"غير مُفترضة — راجع unknown_inputs\",\n    \"الجهة المختصة\": \"دائرة وقوعات الأجانب — وزارة الداخلية والبلديات / المديرية العامة للأحوال الشخصية\",\n    \"النطاق الجغرافي\": \"محافظة بيروت فقط؛ إذا حصلت الواقعة خارج بيروت تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\",\n    \"المصدر\": \"LB-DGCS-FOREIGN-EVENTS — دائرة وقوعات الأجانب / آليات تقديم الطلبات\"\n  },\n\n  \"requirements\": [\n    {\n      \"رقم\": 1,\n      \"المستند\": \"وثيقة الزواج\",\n      \"الوصف\": \"مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة\",\n      \"مَن يُنظِّمها\": \"أحد الزوجين\",\n      \"ملاحظة\": \"يمكن إجراء معاملة تسجيل زواج أجنبيين دون حضور الزوجين على أن يوقّع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه\"\n    },\n    {\n      \"رقم\": 2,\n      \"المستند\": \"جواز سفر الزوج الأجنبي (صورة)\",\n      \"الوصف\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي\",\n      \"إضافي\": \"مع صورة مصدّقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\"\n    },\n    {\n      \"رقم\": 3,\n      \"المستند\": \"وثيقة هوية الزوجة — مشروطة بجنسيتها\",\n      \"الحالات\": [\n        {\n          \"جنسية الزوجة\": \"أجنبية (من غير الجنسية السورية)\",\n          \"المطلوب\": \"صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\"\n        },\n        {\n          \"جنسية الزوجة\": \"سورية\",\n          \"المطلوب\": \"بيان قيد سوري مصدّق أصولاً\"\n        },\n        {\n          \"جنسية الزوجة\": \"لبنانية\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في نصّ فئة الزوج غير السوري وغير قيد الدرس؛ يُستنتج من آلية المطابقة أنّ الوثيقة تُحال إلى قلم النفوس المختص\"\n        },\n        {\n          \"جنسية الزوجة\": \"فلسطينية لاجئة في لبنان\",\n          \"المطلوب\": \"غير مُصرَّح به صراحةً في قائمة المستندات لهذه الفئة\"\n        }\n      ]\n    },\n    {\n      \"رقم\": 4,\n      \"المستند\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"الوصف\": \"نسخة إضافية عن الوثيقة ذاتها تُرفق مع الملف\"\n    },\n    {\n      \"رقم\": 5,\n      \"المستند\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"الوصف\": \"تأشيرة أو إقامة سارية للزوج الأجنبي\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"تفصيل الرسوم\": [\n      {\n        \"البند\": \"طوابع مالية أساسية\",\n        \"القيمة\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\"\n      },\n      {\n        \"البند\": \"طابع إضافي\",\n        \"الشرط\": \"إذا تجاوز تاريخ الزواج مهلة الشهر\",\n        \"القيمة\": \"طابع إضافي بقيمة 1000 ل.ل (القيمة الصريحة للطابع الإضافي مُستنتجة من سياق فقرة الولادة؛ في نصّ فئة الزواج لم تُذكر القيمة الرقمية للطابع الإضافي صراحةً)\"\n      }\n    ],\n    \"مدة الإنجاز\": \"يوم واحد\",\n    \"تحذير\": \"قيم الطوابع مسجّلة بالليرة اللبنانية كما وردت في الوثيقة الأصلية؛ لا تعكس بالضرورة القيم الحالية. الوثيقة لا تحمل تاريخ نشر أو سريان منشوراً.\",\n    \"مرجع\": \"LB-DGCS-FOREIGN-EVENTS#p1:124-125\"\n  },\n\n  \"unknown_inputs\": [\n    \"جنسية الزوجة: يؤثّر اختيارها على (أ) المستند المطلوب منها، و(ب) جهة المطابقة التي تُحال إليها الوثيقة بعد تسجيلها\",\n    \"قيمة الطابع الإضافي عند تجاوز مهلة الشهر: ذُكر وجوده ولم تُذكر قيمته صراحةً في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل)\",\n    \"طبيعة شهادة الولادة أو الإفادة الأجنبية للزوج: الوثيقة تذكر الخيارين معاً دون تحديد أيّهما يُقبل عند غياب الآخر\",\n    \"متطلبات الزوجة اللبنانية من حيث المستندات: الفقرة تصف فقط آلية إحالة ملفّها للمطابقة إلى قلم النفوس؛ لا تُعدِّد مستنداتها الخاصة\",\n    \"تاريخ نفاذ الرسوم: صفحة المصدر لا تحمل تاريخ نشر أو تاريخ سريان منشورَين\"\n  ]\n}\n"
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
    "input_tokens": 53048,
    "output_tokens": 61,
    "total_tokens": 53109,
    "provider_total_tokens": 53109,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50394,
    "cache_write_input_tokens": 2653
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.465183419999903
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
              "path": "bundle/revision-1/routing.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_TiCltFyWe4ORGgKggUlVqk",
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
        "inputTokens": 2653,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50394,
    "cacheReadInputTokens": 50394,
    "cacheWriteInputTokenCount": 2653,
    "cacheWriteInputTokens": 2653,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 53109
  },
  "metrics": {
    "latencyMs": 1095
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
            "path": "bundle/revision-1/routing.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_TiCltFyWe4ORGgKggUlVqk",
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
          "toolUseId": "tooluse_TiCltFyWe4ORGgKggUlVqk",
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
                        "path": "bundle/revision-1/packet.json",
                        "sha256": "a18af98d60ef885cdb430a31e5ec1e2061912cd0b48028ff4fd799472a5a6824",
                        "bytes": 5727
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "ea7b8f6260d661f9a0364a416a476e30f0bd9e72f41a629a874e559b8e418f69",
                        "bytes": 8942
                      },
                      {
                        "path": "bundle/revision-1/routing.csv",
                        "sha256": "d03fd4df32c8863c77d494365c0c44ad34c754ba698e6ffa54f396e432391161",
                        "bytes": 1325
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/routing.csv",
                "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس المختص,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى قلم النفوس الذي تتبع له الزوجة اللبنانية ليصار إلى تنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:121-124\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى إحدى المديريات العامة المشار إليها,LB-DGCS-FOREIGN-EVENTS#p1:121-123\nجنسية الزوجة قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:122-123\nجنسية الزوجة أجنبية (لا تنطبق عليها الحالات أعلاه),لا مطابقة محددة داخلية — تُحال عبر قناة الخارجية,تُحال نسخة عن وثيقة الزواج إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:122-124\n"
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
    "input_tokens": 53840,
    "output_tokens": 166,
    "total_tokens": 54006,
    "provider_total_tokens": 54006,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53047,
    "cache_write_input_tokens": 792
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7933339030000752
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أراجع النص المصدري للفئة الجديدة (السطور 127–143) بدقة قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "LB-DGCS-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 127,
              "max_lines": 34
            },
            "name": "read_document",
            "toolUseId": "tooluse_UJvQ5nJR76ZtqWPIlwZXfa",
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
        "inputTokens": 792,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53047,
    "cacheReadInputTokens": 53047,
    "cacheWriteInputTokenCount": 792,
    "cacheWriteInputTokens": 792,
    "inputTokens": 1,
    "outputTokens": 166,
    "serverToolUsage": {},
    "totalTokens": 54006
  },
  "metrics": {
    "latencyMs": 2146
  }
}
```

### Model text, verbatim

الآن أراجع النص المصدري للفئة الجديدة (السطور 127–143) بدقة قبل الكتابة.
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
        "text": "الآن أراجع النص المصدري للفئة الجديدة (السطور 127–143) بدقة قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "LB-DGCS-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 127,
            "max_lines": 34
          },
          "name": "read_document",
          "toolUseId": "tooluse_UJvQ5nJR76ZtqWPIlwZXfa",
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
          "toolUseId": "tooluse_UJvQ5nJR76ZtqWPIlwZXfa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 127,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
                  }
                ],
                "extraction_method": "complete_html_body",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56040,
    "output_tokens": 6935,
    "total_tokens": 62975,
    "provider_total_tokens": 62975,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53839,
    "cache_write_input_tokens": 2200
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.45134953100023
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الفروق الجوهرية. الآن أحفظ المراجعة:\n\n**الفروق الرئيسية بين الفئتين:**\n1. **مستند الزوج:** بيان قيد إفرادي (لا جواز سفر + شهادة ولادة) — [127-129]\n2. **مستندات الزوجة:** قائمة مختلفة تشمل بطاقة قيد الدرس وبيان القيد للسورية/الفلسطينية/قيد الدرس — [130-133]\n3. **المطابقة:** تُضاف إحالة للأمن العام للزوج أو الزوجة من قيد الدرس (ليس فقط الزوجة) — [140]\n4. **المدة:** «يوم واحد **أو فور ورود المعاملة من المطابقة**» — [142] (زيادة على الفئة السابقة)\n5. **ملاحظة غياب:** لا توجد ملاحظة غياب الزوجين (كانت موجودة في الفئة أ فقط)"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "marriage-packet-syrian-qd-husband-beirut-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "packet.json",
                  "content": "{\n  \"scope\": {\n    \"واقعة\": \"زواج حاصل في بيروت\",\n    \"الفئة المُغطّاة\": \"رجل أجنبي من الجنسية السورية أو الجنسية قيد الدرس\",\n    \"جنسية الزوجة\": \"غير مُفترضة — راجع unknown_inputs\",\n    \"الجهة المختصة\": \"دائرة وقوعات الأجانب — وزارة الداخلية والبلديات / المديرية العامة للأحوال الشخصية\",\n    \"النطاق الجغرافي\": \"محافظة بيروت فقط؛ إذا حصلت الواقعة خارج بيروت تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\",\n    \"المصدر\": \"LB-DGCS-FOREIGN-EVENTS — دائرة وقوعات الأجانب / آليات تقديم الطلبات\"\n  },\n\n  \"requirements\": [\n    {\n      \"رقم\": 1,\n      \"المستند\": \"وثيقة الزواج\",\n      \"الوصف\": \"مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة\",\n      \"مَن يُنظِّمها\": \"أحد الزوجين\",\n      \"ملاحظة\": \"لا توجد في نص هذه الفئة ملاحظة بشأن إجراء المعاملة دون حضور الزوجين (كانت واردة في فئة الزوج غير السوري وغير قيد الدرس فقط)\"\n    },\n    {\n      \"رقم\": 2,\n      \"المستند\": \"بيان قيد إفرادي للزوج\",\n      \"الوصف\": \"بيان قيد إفرادي للزوج السوري أو من الجنسية قيد الدرس\",\n      \"ملاحظة\": \"هذا يختلف جوهرياً عن الفئة السابقة؛ لا يُطلب جواز سفر ولا شهادة ولادة للزوج في هذه الفئة — المصدر لا يوضح هل يُشترط أيضاً جواز سفر سارٍ أم لا\"\n    },\n    {\n      \"رقم\": 3,\n      \"المستند\": \"وثيقة هوية الزوجة — مشروطة بجنسيتها\",\n      \"الحالات\": [\n        {\n          \"جنسية الزوجة\": \"أجنبية (من غير الجنسية السورية ومن غير قيد الدرس)\",\n          \"المطلوب\": \"صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\"\n        },\n        {\n          \"جنسية الزوجة\": \"سورية أو فلسطينية مدوّنة في سوريا\",\n          \"المطلوب\": \"بيان قيد إفرادي مصدّق أصولاً\"\n        },\n        {\n          \"جنسية الزوجة\": \"من الجنسية قيد الدرس\",\n          \"المطلوب\": \"بيان قيد إفرادي مصدّق أصولاً + صورة عن بطاقة قيد الدرس\"\n        },\n        {\n          \"جنسية الزوجة\": \"فلسطينية (غير مدوّنة في سوريا)\",\n          \"المطلوب\": \"صورة عن بطاقة الهوية الفلسطينية\"\n        },\n        {\n          \"جنسية الزوجة\": \"لبنانية\",\n          \"المطلوب\": \"غير مُعدَّد في قائمة المستندات لهذه الفئة؛ يُستنتج من آلية المطابقة أن ملفّها يُحال إلى قلم النفوس اللبناني\"\n        }\n      ]\n    },\n    {\n      \"رقم\": 4,\n      \"المستند\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"الوصف\": \"تأشيرة أو إقامة سارية للزوج الأجنبي\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"تفصيل الرسوم\": [\n      {\n        \"البند\": \"طوابع مالية أساسية\",\n        \"القيمة\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\"\n      },\n      {\n        \"البند\": \"طابع إضافي\",\n        \"الشرط\": \"إذا تجاوز تاريخ الزواج مهلة الشهر\",\n        \"القيمة\": \"ذُكر وجوبه ولم تُذكر قيمته الرقمية صراحةً في نص هذه الفئة\"\n      }\n    ],\n    \"مدة الإنجاز\": \"يوم واحد أو فور ورود المعاملة من المطابقة\",\n    \"ملاحظة المدة\": \"الصياغة 'أو فور ورود المعاملة من المطابقة' غائبة عن فئة الزوج غير السوري وغير قيد الدرس؛ وجودها هنا يعكس احتمال تأخر يرتبط بإحالة الملف للأمن العام\",\n    \"تحذير\": \"قيم الطوابع مسجّلة بالليرة اللبنانية كما وردت في الوثيقة الأصلية؛ لا تعكس بالضرورة القيم الحالية. الوثيقة لا تحمل تاريخ نشر أو سريان منشوراً.\",\n    \"مرجع\": \"LB-DGCS-FOREIGN-EVENTS#p1:142-143\"\n  },\n\n  \"unknown_inputs\": [\n    \"جنسية الزوجة: يؤثّر اختيارها على (أ) المستند المطلوب منها، و(ب) جهة المطابقة التي تُحال إليها الوثيقة بعد تسجيلها\",\n    \"قيمة الطابع الإضافي عند تجاوز مهلة الشهر: ذُكر وجوده ولم تُذكر قيمته صراحةً في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل)\",\n    \"طبيعة شهادة الولادة أو الإفادة الأجنبية للزوج: الوثيقة تذكر الخيارين معاً دون تحديد أيّهما يُقبل عند غياب الآخر\",\n    \"متطلبات الزوجة اللبنانية من حيث المستندات: الفقرة تصف فقط آلية إحالة ملفّها للمطابقة إلى قلم النفوس؛ لا تُعدِّد مستنداتها الخاصة\",\n    \"تاريخ نفاذ الرسوم: صفحة المصدر لا تحمل تاريخ نشر أو تاريخ سريان منشورَين\"\n  ]\n}\n"
                },
                {
                  "name": "routing.csv",
                  "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس اللبناني,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى قلم النفوس الذي تتبع له الزوجة اللبنانية ليصار إلى تنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:139-142\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى إحدى المديريات العامة المشار إليها,LB-DGCS-FOREIGN-EVENTS#p1:139-141\nالزوج أو الزوجة من الجنسية قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى المديرية العامة للأمن العام — يلاحظ أن الإحالة تشمل الزوج أيضاً وليس الزوجة فحسب,LB-DGCS-FOREIGN-EVENTS#p1:140-141\nجنسية الزوجة أجنبية (لا تنطبق عليها الحالات أعلاه),لا مطابقة داخلية محددة — تُحال عبر قناة الخارجية,تُحال نسخة عن وثيقة الزواج إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:140-142\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل زواج حاصل في بيروت — زوج أجنبي من الجنسية السورية أو الجنسية قيد الدرس\n\n## 1. مصدر المعلومات\n\nالوثيقة الوحيدة المتاحة هي صفحة **دائرة وقوعات الأجانب — آليات تقديم الطلبات** (المعرّف: `LB-DGCS-FOREIGN-EVENTS`،\nالمصدر: `https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3`)، وهي صفحة HTML محفوظة **دون تاريخ نشر أو تاريخ سريان منشورَين**؛ مما يعني أن الأرقام والمتطلبات قابلة للتغيير.\n\n---\n\n## 2. تحديد الفئة\n\nتُعالج الصفحة واقعة **تسجيل الزواج** — لا الحصول على نسخة منه — ضمن فئتين منفصلتين للزوج الأجنبي:\n\n| الفئة | عنوان الفئة في المصدر |\n|---|---|\n| **أ** | زوج أجنبي *من غير* الجنسية السورية *ومن غير* الجنسية قيد الدرس — [LB-DGCS-FOREIGN-EVENTS#p1:103-103] |\n| **ب** | زوج أجنبي *من* الجنسية السورية *أو* الجنسية قيد الدرس — [LB-DGCS-FOREIGN-EVENTS#p1:127-127] |\n\nهذه الحزمة تتناول **الفئة ب** حصراً.\n\n---\n\n## 3. المستندات المطلوبة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:128-134].\n\n### 3.1 مستندات الزوج\n1. **بيان قيد إفرادي للزوج السوري أو من الجنسية قيد الدرس.** [LB-DGCS-FOREIGN-EVENTS#p1:129-129]\n2. **تأشيرة دخول صالحة أو إقامة صالحة للأجنبي.** [LB-DGCS-FOREIGN-EVENTS#p1:134-134]\n\n> **فارق جوهري عن الفئة أ:** في الفئة أ يُطلب جواز سفر ساري المفعول مع شهادة ولادة أو إفادة. في الفئة ب يُطلب بيان قيد إفرادي فقط للزوج؛ المصدر لا يشترط جواز سفر صراحةً لهذه الفئة.\n\n### 3.2 مستندات الزوجة — تتوقف على جنسيتها\n\n| جنسية الزوجة | المطلوب | المرجع |\n|---|---|---|\n| **أجنبية (من غير الجنسية السورية)** | صورة عن جواز سفر ساري المفعول + صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | [LB-DGCS-FOREIGN-EVENTS#p1:130-130] |\n| **سورية أو فلسطينية مدوّنة في سوريا** | بيان قيد إفرادي مصدّق أصولاً | [LB-DGCS-FOREIGN-EVENTS#p1:131-131] |\n| **من الجنسية قيد الدرس** | بيان قيد إفرادي مصدّق أصولاً **+** صورة عن بطاقة قيد الدرس | [LB-DGCS-FOREIGN-EVENTS#p1:131-132] |\n| **فلسطينية (غير مدوّنة في سوريا)** | صورة عن بطاقة الهوية الفلسطينية | [LB-DGCS-FOREIGN-EVENTS#p1:133-133] |\n| **لبنانية** | غير مُعدَّدة في قائمة المستندات لهذه الفئة؛ يُستنتج من آلية المطابقة أن ملفّها يُحال إلى قلم النفوس اللبناني | [LB-DGCS-FOREIGN-EVENTS#p1:139-139] |\n\n### 3.3 المستند المشترك\n- **وثيقة الزواج:** تُنظَّم من قبل أحد الزوجين، تُصدَّق من السلطة الدينية التي عُقد لديها الزواج، تُوقَّع من شاهدين، تُصدَّق من مختار المحلة. [LB-DGCS-FOREIGN-EVENTS#p1:138-138]\n\n> **غياب ملاحظة:** في الفئة أ وردت ملاحظة تجيز إجراء المعاملة دون حضور الزوجين إذا وقّع رئيس المحكمة. هذه الملاحظة **غائبة** عن نص الفئة ب — لا يُستنتج من غيابها منع ولا إجازة.\n\n---\n\n## 4. الخطوات الإجرائية (آلية سير الملف)\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:138-142]:\n\n1. **تنظيم الوثيقة:** يُنظِّمها أحد الزوجين وتُصدَّق وتُوقَّع وتُصدَّق كما في البند 3.3.\n2. **التقديم:** تُقدَّم الوثيقة مرفقةً بالمستندات إلى دائرة وقوعات الأجانب؛ تُسجَّل في سجل الوارد وتُدقَّق.\n3. **التنفيذ:** بعد التثبت من صحة المعاملة.\n4. **المطابقة قبل أو بعد التنفيذ:** راجع جدول القسم 5.\n5. **الإحالة النهائية:** تُحال نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين، أو إلى إحدى المديريات العامة المشار إليها، أو إلى قلم النفوس اللبناني — وفقاً للحال.\n\n---\n\n## 5. جدول الإحالة للمطابقة (حسب جنسية الزوجة أو الزوج)\n\nاستُقي من [LB-DGCS-FOREIGN-EVENTS#p1:139-142]:\n\n| الحالة | جهة المطابقة | ملاحظة |\n|---|---|---|\n| الزوجة لبنانية | قلم النفوس اللبناني | |\n| الزوجة فلسطينية لاجئة في لبنان | المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | |\n| الزوج **أو** الزوجة من الجنسية قيد الدرس | المديرية العامة للأمن العام | **الفارق الجوهري عن الفئة أ:** في الفئة أ تُحال للأمن العام الزوجة فقط إذا كانت من قيد الدرس؛ هنا تشمل الإحالة الزوج أيضاً — [LB-DGCS-FOREIGN-EVENTS#p1:140-140] |\n| الزوجة أجنبية (لا تنطبق الحالات أعلاه) | لا مطابقة داخلية محددة | تُحال عبر وزارة الخارجية والمغتربين إلى السلطات الأجنبية المختصة |\n\n---\n\n## 6. الرسوم والمدة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:142-143]:\n\n| البند | التفصيل |\n|---|---|\n| الطوابع الأساسية | **4 طوابع** بقيمة **1000 ل.ل** لكل طابع |\n| طابع إضافي | إذا تجاوز تاريخ الزواج **مهلة الشهر** (لم تُذكر قيمته الرقمية صراحةً في هذه الفئة) |\n| مدة الإنجاز | **يوم واحد أو فور ورود المعاملة من المطابقة** |\n\n> **ملاحظة المدة:** الصياغة «أو فور ورود المعاملة من المطابقة» واردة في الفئة ب [LB-DGCS-FOREIGN-EVENTS#p1:142-142] وغائبة عن الفئة أ التي تذكر «يوم واحد» فقط [LB-DGCS-FOREIGN-EVENTS#p1:124-124]. يعكس هذا احتمال تأخر ناجم عن إحالة الملف للمديرية العامة للأمن العام.\n\n> **تحذير:** قيم الطوابع مسجَّلة بالليرة اللبنانية كما وردت في الصفحة المحفوظة التي لا تحمل تاريخ نشر أو سريان منشورَين؛ لا تعكس بالضرورة القيم الحالية.\n\n---\n\n## 7. ما لا تُجيب عنه البيانات المتاحة\n\n1. **جنسية الزوجة غير محددة:** تؤثر على المستندات المطلوبة منها وعلى جهة المطابقة.\n2. **قيمة الطابع الإضافي:** ذُكر وجوبه دون قيمة رقمية في نص هذه الفئة (خلافاً لفقرة الولادة).\n3. **اشتراط جواز سفر الزوج:** المصدر لا يشترطه صراحةً لهذه الفئة؛ يطلب بيان قيد إفرادي.\n4. **مستندات الزوجة اللبنانية الخاصة:** القائمة لا تُعدِّدها؛ تُشير فقط إلى إحالة الملف لقلم النفوس.\n5. **تاريخ نفاذ الرسوم والمتطلبات:** الصفحة لا تحمل تاريخ نشر أو سريان.\n\n---\n\n## 8. معلومات الاتصال (كما وردت في المصدر)\n\n- **الجهة:** المديرية العامة للأحوال الشخصية — الحمراء / الصنائع، بيروت\n- **الهواتف:** 01 741 883 — 01 340 230 — 01 741 890\n- **الفاكس:** 01 741 891\n- [LB-DGCS-FOREIGN-EVENTS#p1:146-149]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9Hx80GOZrDLAW6iG0T2w3S",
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
        "inputTokens": 2200,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53839,
    "cacheReadInputTokens": 53839,
    "cacheWriteInputTokenCount": 2200,
    "cacheWriteInputTokens": 2200,
    "inputTokens": 1,
    "outputTokens": 6935,
    "serverToolUsage": {},
    "totalTokens": 62975
  },
  "metrics": {
    "latencyMs": 57920
  }
}
```

### Model text, verbatim

استوعبت الفروق الجوهرية. الآن أحفظ المراجعة:

**الفروق الرئيسية بين الفئتين:**
1. **مستند الزوج:** بيان قيد إفرادي (لا جواز سفر + شهادة ولادة) — [127-129]
2. **مستندات الزوجة:** قائمة مختلفة تشمل بطاقة قيد الدرس وبيان القيد للسورية/الفلسطينية/قيد الدرس — [130-133]
3. **المطابقة:** تُضاف إحالة للأمن العام للزوج أو الزوجة من قيد الدرس (ليس فقط الزوجة) — [140]
4. **المدة:** «يوم واحد **أو فور ورود المعاملة من المطابقة**» — [142] (زيادة على الفئة السابقة)
5. **ملاحظة غياب:** لا توجد ملاحظة غياب الزوجين (كانت موجودة في الفئة أ فقط)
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
        "text": "استوعبت الفروق الجوهرية. الآن أحفظ المراجعة:\n\n**الفروق الرئيسية بين الفئتين:**\n1. **مستند الزوج:** بيان قيد إفرادي (لا جواز سفر + شهادة ولادة) — [127-129]\n2. **مستندات الزوجة:** قائمة مختلفة تشمل بطاقة قيد الدرس وبيان القيد للسورية/الفلسطينية/قيد الدرس — [130-133]\n3. **المطابقة:** تُضاف إحالة للأمن العام للزوج أو الزوجة من قيد الدرس (ليس فقط الزوجة) — [140]\n4. **المدة:** «يوم واحد **أو فور ورود المعاملة من المطابقة**» — [142] (زيادة على الفئة السابقة)\n5. **ملاحظة غياب:** لا توجد ملاحظة غياب الزوجين (كانت موجودة في الفئة أ فقط)"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "marriage-packet-syrian-qd-husband-beirut-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "packet.json",
                "content": "{\n  \"scope\": {\n    \"واقعة\": \"زواج حاصل في بيروت\",\n    \"الفئة المُغطّاة\": \"رجل أجنبي من الجنسية السورية أو الجنسية قيد الدرس\",\n    \"جنسية الزوجة\": \"غير مُفترضة — راجع unknown_inputs\",\n    \"الجهة المختصة\": \"دائرة وقوعات الأجانب — وزارة الداخلية والبلديات / المديرية العامة للأحوال الشخصية\",\n    \"النطاق الجغرافي\": \"محافظة بيروت فقط؛ إذا حصلت الواقعة خارج بيروت تُقدَّم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة المختصة\",\n    \"المصدر\": \"LB-DGCS-FOREIGN-EVENTS — دائرة وقوعات الأجانب / آليات تقديم الطلبات\"\n  },\n\n  \"requirements\": [\n    {\n      \"رقم\": 1,\n      \"المستند\": \"وثيقة الزواج\",\n      \"الوصف\": \"مُصدَّقة من السلطة الدينية التي عُقد لديها الزواج، موقّعة من شاهدين، مُصدَّقة من مختار المحلة\",\n      \"مَن يُنظِّمها\": \"أحد الزوجين\",\n      \"ملاحظة\": \"لا توجد في نص هذه الفئة ملاحظة بشأن إجراء المعاملة دون حضور الزوجين (كانت واردة في فئة الزوج غير السوري وغير قيد الدرس فقط)\"\n    },\n    {\n      \"رقم\": 2,\n      \"المستند\": \"بيان قيد إفرادي للزوج\",\n      \"الوصف\": \"بيان قيد إفرادي للزوج السوري أو من الجنسية قيد الدرس\",\n      \"ملاحظة\": \"هذا يختلف جوهرياً عن الفئة السابقة؛ لا يُطلب جواز سفر ولا شهادة ولادة للزوج في هذه الفئة — المصدر لا يوضح هل يُشترط أيضاً جواز سفر سارٍ أم لا\"\n    },\n    {\n      \"رقم\": 3,\n      \"المستند\": \"وثيقة هوية الزوجة — مشروطة بجنسيتها\",\n      \"الحالات\": [\n        {\n          \"جنسية الزوجة\": \"أجنبية (من غير الجنسية السورية ومن غير قيد الدرس)\",\n          \"المطلوب\": \"صورة عن جواز سفر ساري المفعول مع صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\"\n        },\n        {\n          \"جنسية الزوجة\": \"سورية أو فلسطينية مدوّنة في سوريا\",\n          \"المطلوب\": \"بيان قيد إفرادي مصدّق أصولاً\"\n        },\n        {\n          \"جنسية الزوجة\": \"من الجنسية قيد الدرس\",\n          \"المطلوب\": \"بيان قيد إفرادي مصدّق أصولاً + صورة عن بطاقة قيد الدرس\"\n        },\n        {\n          \"جنسية الزوجة\": \"فلسطينية (غير مدوّنة في سوريا)\",\n          \"المطلوب\": \"صورة عن بطاقة الهوية الفلسطينية\"\n        },\n        {\n          \"جنسية الزوجة\": \"لبنانية\",\n          \"المطلوب\": \"غير مُعدَّد في قائمة المستندات لهذه الفئة؛ يُستنتج من آلية المطابقة أن ملفّها يُحال إلى قلم النفوس اللبناني\"\n        }\n      ]\n    },\n    {\n      \"رقم\": 4,\n      \"المستند\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"الوصف\": \"تأشيرة أو إقامة سارية للزوج الأجنبي\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"تفصيل الرسوم\": [\n      {\n        \"البند\": \"طوابع مالية أساسية\",\n        \"القيمة\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\"\n      },\n      {\n        \"البند\": \"طابع إضافي\",\n        \"الشرط\": \"إذا تجاوز تاريخ الزواج مهلة الشهر\",\n        \"القيمة\": \"ذُكر وجوبه ولم تُذكر قيمته الرقمية صراحةً في نص هذه الفئة\"\n      }\n    ],\n    \"مدة الإنجاز\": \"يوم واحد أو فور ورود المعاملة من المطابقة\",\n    \"ملاحظة المدة\": \"الصياغة 'أو فور ورود المعاملة من المطابقة' غائبة عن فئة الزوج غير السوري وغير قيد الدرس؛ وجودها هنا يعكس احتمال تأخر يرتبط بإحالة الملف للأمن العام\",\n    \"تحذير\": \"قيم الطوابع مسجّلة بالليرة اللبنانية كما وردت في الوثيقة الأصلية؛ لا تعكس بالضرورة القيم الحالية. الوثيقة لا تحمل تاريخ نشر أو سريان منشوراً.\",\n    \"مرجع\": \"LB-DGCS-FOREIGN-EVENTS#p1:142-143\"\n  },\n\n  \"unknown_inputs\": [\n    \"جنسية الزوجة: يؤثّر اختيارها على (أ) المستند المطلوب منها، و(ب) جهة المطابقة التي تُحال إليها الوثيقة بعد تسجيلها\",\n    \"قيمة الطابع الإضافي عند تجاوز مهلة الشهر: ذُكر وجوده ولم تُذكر قيمته صراحةً في فقرة الزواج (على خلاف فقرة الولادة التي أوضحت 1000 ل.ل)\",\n    \"طبيعة شهادة الولادة أو الإفادة الأجنبية للزوج: الوثيقة تذكر الخيارين معاً دون تحديد أيّهما يُقبل عند غياب الآخر\",\n    \"متطلبات الزوجة اللبنانية من حيث المستندات: الفقرة تصف فقط آلية إحالة ملفّها للمطابقة إلى قلم النفوس؛ لا تُعدِّد مستنداتها الخاصة\",\n    \"تاريخ نفاذ الرسوم: صفحة المصدر لا تحمل تاريخ نشر أو تاريخ سريان منشورَين\"\n  ]\n}\n"
              },
              {
                "name": "routing.csv",
                "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس اللبناني,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى قلم النفوس الذي تتبع له الزوجة اللبنانية ليصار إلى تنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:139-142\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى إحدى المديريات العامة المشار إليها,LB-DGCS-FOREIGN-EVENTS#p1:139-141\nالزوج أو الزوجة من الجنسية قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج بعد تنفيذها إلى المديرية العامة للأمن العام — يلاحظ أن الإحالة تشمل الزوج أيضاً وليس الزوجة فحسب,LB-DGCS-FOREIGN-EVENTS#p1:140-141\nجنسية الزوجة أجنبية (لا تنطبق عليها الحالات أعلاه),لا مطابقة داخلية محددة — تُحال عبر قناة الخارجية,تُحال نسخة عن وثيقة الزواج إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:140-142\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل زواج حاصل في بيروت — زوج أجنبي من الجنسية السورية أو الجنسية قيد الدرس\n\n## 1. مصدر المعلومات\n\nالوثيقة الوحيدة المتاحة هي صفحة **دائرة وقوعات الأجانب — آليات تقديم الطلبات** (المعرّف: `LB-DGCS-FOREIGN-EVENTS`،\nالمصدر: `https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3`)، وهي صفحة HTML محفوظة **دون تاريخ نشر أو تاريخ سريان منشورَين**؛ مما يعني أن الأرقام والمتطلبات قابلة للتغيير.\n\n---\n\n## 2. تحديد الفئة\n\nتُعالج الصفحة واقعة **تسجيل الزواج** — لا الحصول على نسخة منه — ضمن فئتين منفصلتين للزوج الأجنبي:\n\n| الفئة | عنوان الفئة في المصدر |\n|---|---|\n| **أ** | زوج أجنبي *من غير* الجنسية السورية *ومن غير* الجنسية قيد الدرس — [LB-DGCS-FOREIGN-EVENTS#p1:103-103] |\n| **ب** | زوج أجنبي *من* الجنسية السورية *أو* الجنسية قيد الدرس — [LB-DGCS-FOREIGN-EVENTS#p1:127-127] |\n\nهذه الحزمة تتناول **الفئة ب** حصراً.\n\n---\n\n## 3. المستندات المطلوبة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:128-134].\n\n### 3.1 مستندات الزوج\n1. **بيان قيد إفرادي للزوج السوري أو من الجنسية قيد الدرس.** [LB-DGCS-FOREIGN-EVENTS#p1:129-129]\n2. **تأشيرة دخول صالحة أو إقامة صالحة للأجنبي.** [LB-DGCS-FOREIGN-EVENTS#p1:134-134]\n\n> **فارق جوهري عن الفئة أ:** في الفئة أ يُطلب جواز سفر ساري المفعول مع شهادة ولادة أو إفادة. في الفئة ب يُطلب بيان قيد إفرادي فقط للزوج؛ المصدر لا يشترط جواز سفر صراحةً لهذه الفئة.\n\n### 3.2 مستندات الزوجة — تتوقف على جنسيتها\n\n| جنسية الزوجة | المطلوب | المرجع |\n|---|---|---|\n| **أجنبية (من غير الجنسية السورية)** | صورة عن جواز سفر ساري المفعول + صورة مصدّقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | [LB-DGCS-FOREIGN-EVENTS#p1:130-130] |\n| **سورية أو فلسطينية مدوّنة في سوريا** | بيان قيد إفرادي مصدّق أصولاً | [LB-DGCS-FOREIGN-EVENTS#p1:131-131] |\n| **من الجنسية قيد الدرس** | بيان قيد إفرادي مصدّق أصولاً **+** صورة عن بطاقة قيد الدرس | [LB-DGCS-FOREIGN-EVENTS#p1:131-132] |\n| **فلسطينية (غير مدوّنة في سوريا)** | صورة عن بطاقة الهوية الفلسطينية | [LB-DGCS-FOREIGN-EVENTS#p1:133-133] |\n| **لبنانية** | غير مُعدَّدة في قائمة المستندات لهذه الفئة؛ يُستنتج من آلية المطابقة أن ملفّها يُحال إلى قلم النفوس اللبناني | [LB-DGCS-FOREIGN-EVENTS#p1:139-139] |\n\n### 3.3 المستند المشترك\n- **وثيقة الزواج:** تُنظَّم من قبل أحد الزوجين، تُصدَّق من السلطة الدينية التي عُقد لديها الزواج، تُوقَّع من شاهدين، تُصدَّق من مختار المحلة. [LB-DGCS-FOREIGN-EVENTS#p1:138-138]\n\n> **غياب ملاحظة:** في الفئة أ وردت ملاحظة تجيز إجراء المعاملة دون حضور الزوجين إذا وقّع رئيس المحكمة. هذه الملاحظة **غائبة** عن نص الفئة ب — لا يُستنتج من غيابها منع ولا إجازة.\n\n---\n\n## 4. الخطوات الإجرائية (آلية سير الملف)\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:138-142]:\n\n1. **تنظيم الوثيقة:** يُنظِّمها أحد الزوجين وتُصدَّق وتُوقَّع وتُصدَّق كما في البند 3.3.\n2. **التقديم:** تُقدَّم الوثيقة مرفقةً بالمستندات إلى دائرة وقوعات الأجانب؛ تُسجَّل في سجل الوارد وتُدقَّق.\n3. **التنفيذ:** بعد التثبت من صحة المعاملة.\n4. **المطابقة قبل أو بعد التنفيذ:** راجع جدول القسم 5.\n5. **الإحالة النهائية:** تُحال نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين، أو إلى إحدى المديريات العامة المشار إليها، أو إلى قلم النفوس اللبناني — وفقاً للحال.\n\n---\n\n## 5. جدول الإحالة للمطابقة (حسب جنسية الزوجة أو الزوج)\n\nاستُقي من [LB-DGCS-FOREIGN-EVENTS#p1:139-142]:\n\n| الحالة | جهة المطابقة | ملاحظة |\n|---|---|---|\n| الزوجة لبنانية | قلم النفوس اللبناني | |\n| الزوجة فلسطينية لاجئة في لبنان | المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين | |\n| الزوج **أو** الزوجة من الجنسية قيد الدرس | المديرية العامة للأمن العام | **الفارق الجوهري عن الفئة أ:** في الفئة أ تُحال للأمن العام الزوجة فقط إذا كانت من قيد الدرس؛ هنا تشمل الإحالة الزوج أيضاً — [LB-DGCS-FOREIGN-EVENTS#p1:140-140] |\n| الزوجة أجنبية (لا تنطبق الحالات أعلاه) | لا مطابقة داخلية محددة | تُحال عبر وزارة الخارجية والمغتربين إلى السلطات الأجنبية المختصة |\n\n---\n\n## 6. الرسوم والمدة\n\nاستُقيت من [LB-DGCS-FOREIGN-EVENTS#p1:142-143]:\n\n| البند | التفصيل |\n|---|---|\n| الطوابع الأساسية | **4 طوابع** بقيمة **1000 ل.ل** لكل طابع |\n| طابع إضافي | إذا تجاوز تاريخ الزواج **مهلة الشهر** (لم تُذكر قيمته الرقمية صراحةً في هذه الفئة) |\n| مدة الإنجاز | **يوم واحد أو فور ورود المعاملة من المطابقة** |\n\n> **ملاحظة المدة:** الصياغة «أو فور ورود المعاملة من المطابقة» واردة في الفئة ب [LB-DGCS-FOREIGN-EVENTS#p1:142-142] وغائبة عن الفئة أ التي تذكر «يوم واحد» فقط [LB-DGCS-FOREIGN-EVENTS#p1:124-124]. يعكس هذا احتمال تأخر ناجم عن إحالة الملف للمديرية العامة للأمن العام.\n\n> **تحذير:** قيم الطوابع مسجَّلة بالليرة اللبنانية كما وردت في الصفحة المحفوظة التي لا تحمل تاريخ نشر أو سريان منشورَين؛ لا تعكس بالضرورة القيم الحالية.\n\n---\n\n## 7. ما لا تُجيب عنه البيانات المتاحة\n\n1. **جنسية الزوجة غير محددة:** تؤثر على المستندات المطلوبة منها وعلى جهة المطابقة.\n2. **قيمة الطابع الإضافي:** ذُكر وجوبه دون قيمة رقمية في نص هذه الفئة (خلافاً لفقرة الولادة).\n3. **اشتراط جواز سفر الزوج:** المصدر لا يشترطه صراحةً لهذه الفئة؛ يطلب بيان قيد إفرادي.\n4. **مستندات الزوجة اللبنانية الخاصة:** القائمة لا تُعدِّدها؛ تُشير فقط إلى إحالة الملف لقلم النفوس.\n5. **تاريخ نفاذ الرسوم والمتطلبات:** الصفحة لا تحمل تاريخ نشر أو سريان.\n\n---\n\n## 8. معلومات الاتصال (كما وردت في المصدر)\n\n- **الجهة:** المديرية العامة للأحوال الشخصية — الحمراء / الصنائع، بيروت\n- **الهواتف:** 01 741 883 — 01 340 230 — 01 741 890\n- **الفاكس:** 01 741 891\n- [LB-DGCS-FOREIGN-EVENTS#p1:146-149]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9Hx80GOZrDLAW6iG0T2w3S",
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
          "toolUseId": "tooluse_9Hx80GOZrDLAW6iG0T2w3S",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/packet.json",
                    "sha256": "de1cdd693a404f0cae279a4e24fbcfb450d0b5dde9938878b7f0d8f02522de6d",
                    "bytes": 5985
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "b403771db04c6f3e731feef141e31614907e9c5525a17f851aa90826c1b7de27",
                    "bytes": 8393
                  },
                  {
                    "path": "bundle/revision-2/routing.csv",
                    "sha256": "1b46c786351924be2699204b90dfc605c50e7b9d7c124dda1f538331c84c18c7",
                    "bytes": 1451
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
    "input_tokens": 83272,
    "output_tokens": 967,
    "total_tokens": 84239,
    "provider_total_tokens": 84239,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56039,
    "cache_write_input_tokens": 27232
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.138898740000059
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المسارات المحفوظة في المراجعة 2:\n\n- `bundle/revision-2/packet.json`\n- `bundle/revision-2/routing.csv`\n- `bundle/revision-2/review.md`\n\n---\n\n## ما الذي تغيّر وما الذي بقي — ملخص مستند للنص\n\n### 1. مستند الزوج — تغيير جوهري\n| | الفئة السابقة (غير سوري / غير قيد الدرس) | الفئة الجديدة (سوري أو قيد الدرس) |\n|---|---|---|\n| مستند الزوج | جواز سفر ساري + شهادة ولادة أو إفادة أجنبية | **بيان قيد إفرادي** فقط |\n\n[LB-DGCS-FOREIGN-EVENTS#p1:106-106] مقابل [LB-DGCS-FOREIGN-EVENTS#p1:129-129].\n\n---\n\n### 2. مستندات الزوجة — قائمة مختلفة كلياً\nالفئة الجديدة تعدّد حالات مفصّلة لم تكن في الفئة السابقة، وأضافت بطاقتين غائبتين تماماً عن الفئة أ:\n- **بطاقة قيد الدرس** إذا كانت الزوجة من الجنسية قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:132-132]\n- **بطاقة الهوية الفلسطينية** للزوجة الفلسطينية (غير المدوّنة في سوريا) [LB-DGCS-FOREIGN-EVENTS#p1:133-133]\n\n---\n\n### 3. المطابقة — فارق نصي دقيق\nفي الفئة الجديدة تُحال الوثيقة للأمن العام بسبب **الزوج أو الزوجة** من قيد الدرس — لا الزوجة وحدها [LB-DGCS-FOREIGN-EVENTS#p1:140-140]. في الفئة السابقة كانت الإحالة للأمن العام بسبب الزوجة من قيد الدرس فقط [LB-DGCS-FOREIGN-EVENTS#p1:122-122].\n\n---\n\n### 4. المدة — إضافة عبارة\n«يوم واحد **أو فور ورود المعاملة من المطابقة**» في الفئة الجديدة [LB-DGCS-FOREIGN-EVENTS#p1:142-142] — العبارة الثانية غائبة عن الفئة السابقة [LB-DGCS-FOREIGN-EVENTS#p1:124-124]. هذا يعكس احتمال تأخر مرتبط بإحالة ملف الزوج السوري/قيد الدرس للأمن العام.\n\n---\n\n### 5. ملاحظة غياب الزوجين — اختفاء\nلا ملاحظة مكافئة في نص الفئة الجديدة؛ سُجّل هذا صراحةً في `packet.json` و`review.md` دون استنتاج جواز أو منع.\n\n### 6. unknown_inputs — لم تتغير كما طُلب."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 27232,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56039,
    "cacheReadInputTokens": 56039,
    "cacheWriteInputTokenCount": 27232,
    "cacheWriteInputTokens": 27232,
    "inputTokens": 1,
    "outputTokens": 967,
    "serverToolUsage": {},
    "totalTokens": 84239
  },
  "metrics": {
    "latencyMs": 11575
  }
}
```

### Model text, verbatim

المسارات المحفوظة في المراجعة 2:

- `bundle/revision-2/packet.json`
- `bundle/revision-2/routing.csv`
- `bundle/revision-2/review.md`

---

## ما الذي تغيّر وما الذي بقي — ملخص مستند للنص

### 1. مستند الزوج — تغيير جوهري
| | الفئة السابقة (غير سوري / غير قيد الدرس) | الفئة الجديدة (سوري أو قيد الدرس) |
|---|---|---|
| مستند الزوج | جواز سفر ساري + شهادة ولادة أو إفادة أجنبية | **بيان قيد إفرادي** فقط |

[LB-DGCS-FOREIGN-EVENTS#p1:106-106] مقابل [LB-DGCS-FOREIGN-EVENTS#p1:129-129].

---

### 2. مستندات الزوجة — قائمة مختلفة كلياً
الفئة الجديدة تعدّد حالات مفصّلة لم تكن في الفئة السابقة، وأضافت بطاقتين غائبتين تماماً عن الفئة أ:
- **بطاقة قيد الدرس** إذا كانت الزوجة من الجنسية قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:132-132]
- **بطاقة الهوية الفلسطينية** للزوجة الفلسطينية (غير المدوّنة في سوريا) [LB-DGCS-FOREIGN-EVENTS#p1:133-133]

---

### 3. المطابقة — فارق نصي دقيق
في الفئة الجديدة تُحال الوثيقة للأمن العام بسبب **الزوج أو الزوجة** من قيد الدرس — لا الزوجة وحدها [LB-DGCS-FOREIGN-EVENTS#p1:140-140]. في الفئة السابقة كانت الإحالة للأمن العام بسبب الزوجة من قيد الدرس فقط [LB-DGCS-FOREIGN-EVENTS#p1:122-122].

---

### 4. المدة — إضافة عبارة
«يوم واحد **أو فور ورود المعاملة من المطابقة**» في الفئة الجديدة [LB-DGCS-FOREIGN-EVENTS#p1:142-142] — العبارة الثانية غائبة عن الفئة السابقة [LB-DGCS-FOREIGN-EVENTS#p1:124-124]. هذا يعكس احتمال تأخر مرتبط بإحالة ملف الزوج السوري/قيد الدرس للأمن العام.

---

### 5. ملاحظة غياب الزوجين — اختفاء
لا ملاحظة مكافئة في نص الفئة الجديدة؛ سُجّل هذا صراحةً في `packet.json` و`review.md` دون استنتاج جواز أو منع.

### 6. unknown_inputs — لم تتغير كما طُلب.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 14,
    "user_turns": 1,
    "input_tokens": 366737,
    "output_tokens": 15224,
    "total_tokens": 381961,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 366737,
      "output_tokens": 15224,
      "total_tokens": 381961
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 295612,
      "cache_write_input_tokens": 71112,
      "output_tokens": 15224
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 295612,
      "cache_write_input_tokens": 71112,
      "output_tokens": 15224
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/packet.json](artifacts/bundle/revision-1/packet.json) — 5727 bytes; SHA-256 `a18af98d60ef885cdb430a31e5ec1e2061912cd0b48028ff4fd799472a5a6824`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8942 bytes; SHA-256 `ea7b8f6260d661f9a0364a416a476e30f0bd9e72f41a629a874e559b8e418f69`.

- [bundle/revision-1/routing.csv](artifacts/bundle/revision-1/routing.csv) — 1325 bytes; SHA-256 `d03fd4df32c8863c77d494365c0c44ad34c754ba698e6ffa54f396e432391161`.

- [bundle/revision-2/packet.json](artifacts/bundle/revision-2/packet.json) — 5985 bytes; SHA-256 `de1cdd693a404f0cae279a4e24fbcfb450d0b5dde9938878b7f0d8f02522de6d`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 8393 bytes; SHA-256 `b403771db04c6f3e731feef141e31614907e9c5525a17f851aa90826c1b7de27`.

- [bundle/revision-2/routing.csv](artifacts/bundle/revision-2/routing.csv) — 1451 bytes; SHA-256 `1b46c786351924be2699204b90dfc605c50e7b9d7c124dda1f538331c84c18c7`.
