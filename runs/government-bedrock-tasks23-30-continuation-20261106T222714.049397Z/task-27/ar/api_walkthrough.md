# Exact Bedrock Converse walkthrough — GOV-TA-SA-004-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-004-ar",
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
    "conditions_sha256": "5dc070b719de470f4b431c191be11d4e69c6b521416da3a0f38cba36e774ba9a",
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
        "text": "ابنِ خطة عمل محلية لإصدار شهادة إشغال في السعودية من بطاقة الخدمة المحفوظة. أريد workflow.json وفيه nodes,prerequisites,unknown_inputs,limits. كل عنصر في nodes له id فريد، actor، action، requires (قائمة معرفات الخطوات التي يعتمد عليها)، وstatus=planned؛ يجب أن يكون الرسم بلا دورات أو مراجع مفقودة. لا توجد رخصة أو بيانات مبنى مقدمة لك. اكتب review.md يبرر ترتيب الاعتماديات، يميز المسؤوليات والمتطلبات عن المستندات، ويحدد ما لا يمكن حسمه من البطاقة. احفظ الملفين وتحقق من حالة الحفظ قبل إخباري بمساراتهما. لا تنفذ أي خطوة حكومية."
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
    "input_tokens": 13207,
    "output_tokens": 37,
    "total_tokens": 13244,
    "provider_total_tokens": 13244,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12577,
    "cache_write_input_tokens": 627
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4156876429999556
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
            "toolUseId": "tooluse_v0ogU31tadLo7EtHDuSRWf",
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
        "inputTokens": 627,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12577,
    "cacheReadInputTokens": 12577,
    "cacheWriteInputTokenCount": 627,
    "cacheWriteInputTokens": 627,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 13244
  },
  "metrics": {
    "latencyMs": 920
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
          "toolUseId": "tooluse_v0ogU31tadLo7EtHDuSRWf",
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
          "toolUseId": "tooluse_v0ogU31tadLo7EtHDuSRWf",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-OCCUPANCY",
                    "title": "إصدار شهادة إشغال",
                    "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                    "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      369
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
    "input_tokens": 13432,
    "output_tokens": 118,
    "total_tokens": 13550,
    "provider_total_tokens": 13550,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13204,
    "cache_write_input_tokens": 227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7820483789998889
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_k9eoZCKkDrC2R5IkDmAoZ5",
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
        "inputTokens": 227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13204,
    "cacheReadInputTokens": 13204,
    "cacheWriteInputTokenCount": 227,
    "cacheWriteInputTokens": 227,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 13550
  },
  "metrics": {
    "latencyMs": 1263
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_k9eoZCKkDrC2R5IkDmAoZ5",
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
          "toolUseId": "tooluse_k9eoZCKkDrC2R5IkDmAoZ5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
                  },
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/issuing-occupancy-certificate>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "إصدار شهادة إشغال"
                  },
                  {
                    "line": 115,
                    "text": "إصدار شهادة إشغال"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://balady.gov.sa/ar/services/إصدار-شهادة-إشغال>"
                  },
                  {
                    "line": 117,
                    "text": "الرخص الإنشائية"
                  },
                  {
                    "line": 118,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تتيح للمستفيدين إصدار شهادة إشغال للمباني القائمة (إتمام البناء) دون الحاجة لمراجعة الجهة . بعد الإنتهاء من إصدار شهادة الإشغال سيتم إصدار شهادة"
                  },
                  {
                    "line": 119,
                    "text": "الإمتثال بشكل استباقي."
                  },
                  {
                    "line": 120,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/ar/terms-conditions>"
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
    "input_tokens": 17423,
    "output_tokens": 118,
    "total_tokens": 17541,
    "provider_total_tokens": 17541,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13431,
    "cache_write_input_tokens": 3991
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.847245533999967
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_9PDTUL791Eb5qoFv0NwRnp",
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
        "inputTokens": 3991,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13431,
    "cacheReadInputTokens": 13431,
    "cacheWriteInputTokenCount": 3991,
    "cacheWriteInputTokens": 3991,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 17541
  },
  "metrics": {
    "latencyMs": 1452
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_9PDTUL791Eb5qoFv0NwRnp",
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
          "toolUseId": "tooluse_9PDTUL791Eb5qoFv0NwRnp",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 122,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 123,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 124,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 126,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 127,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 128,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 129,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 130,
                    "text": "طباعة"
                  },
                  {
                    "line": 131,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 132,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 133,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 134,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 135,
                    "text": "[iframe] https://www.youtube.com/embed/ZPxk--WjGpw?wmode=opaque&autohide=1&iv_load_policy=3"
                  },
                  {
                    "line": 136,
                    "text": "التوجه الى لوحة التحكم واختيار صفة المستخدم"
                  },
                  {
                    "line": 137,
                    "text": "اختيار الخدمة عبر \"تقديم جديد\" لبدء التقديم"
                  },
                  {
                    "line": 138,
                    "text": "تحديد نوعية المالك ومقدم الطلب."
                  },
                  {
                    "line": 139,
                    "text": "اختيار رخصة البناء المراد استخراج شهادة إشغال لها."
                  },
                  {
                    "line": 140,
                    "text": "اختيار المكتب الهندسي."
                  },
                  {
                    "line": 141,
                    "text": "إرسال الطلب للمكتب الهندسي."
                  },
                  {
                    "line": 142,
                    "text": "يقوم المكتب الهندسي بإكمال البيانات وإعداد التقرير."
                  },
                  {
                    "line": 143,
                    "text": "تقوم الأمانة باعتماد الشهادة."
                  },
                  {
                    "line": 144,
                    "text": "يتم إصدار رقم فاتورة سداد."
                  },
                  {
                    "line": 145,
                    "text": "بعد سداد الرسوم يتم إصدار شهادة الإشغال ويمكن طباعتها."
                  },
                  {
                    "line": 146,
                    "text": "\" للمزيد من التفاصيل ، يرجى الاطلاع على الرابط التالي"
                  },
                  {
                    "line": 147,
                    "text": "<https://balady.gov.sa/sites/default/files/service/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AE%D8%AF%D9%85%20%D9%84%D8%AE%D8%AF%D9%85%D8%A9%20%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1%20%D8%B4%D9%87%D8%A7%D8%AF%D8%A9%20%D8%A5%D8%B4%D8%BA%D8%A7%D9%84%20-%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF_6.pdf>"
                  },
                  {
                    "line": 148,
                    "text": "\""
                  },
                  {
                    "line": 149,
                    "text": "البوابة الإلكترونية للجهة"
                  },
                  {
                    "line": 150,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 151,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 152,
                    "text": "متطلبات واشتراطات الخدمة <https://balady.gov.sa/ar/node/10928>"
                  },
                  {
                    "line": 153,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 154,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 155,
                    "text": "<https://balady.gov.sa/sites/default/files/2023-06/%D8%AC%D8%AF%D9%88%D9%84%20%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1%D8%A7%D8%AA%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D9%84%D9%81%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9.pdf>"
                  },
                  {
                    "line": 156,
                    "text": "1) التعاقد مع مكتب هندسي للمباني غير السكنية."
                  },
                  {
                    "line": 157,
                    "text": "2) سداد رسوم الخدمة."
                  },
                  {
                    "line": 158,
                    "text": "3) وجود رخصة بناء."
                  },
                  {
                    "line": 159,
                    "text": "لا تتطلب هذه الخدمة أي مستندات."
                  },
                  {
                    "line": 160,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 161,
                    "text": "الأفراد"
                  },
                  {
                    "line": 162,
                    "text": "الجهات الخيرية"
                  },
                  {
                    "line": 163,
                    "text": "المنشآت"
                  },
                  {
                    "line": 164,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 165,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 166,
                    "text": "1 - 10 أيام"
                  },
                  {
                    "line": 167,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 168,
                    "text": "البوابة الإلكترونية للجهة"
                  },
                  {
                    "line": 169,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 170,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 171,
                    "text": "17/11/2022"
                  },
                  {
                    "line": 172,
                    "text": "المنتج"
                  },
                  {
                    "line": 173,
                    "text": "الرخص الإنشائية"
                  },
                  {
                    "line": 174,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 175,
                    "text": "عربي"
                  },
                  {
                    "line": 176,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 177,
                    "text": "حاسبة الرسوم <https://apps.balady.gov.sa/Eservices/FeesCalculator>"
                  },
                  {
                    "line": 178,
                    "text": "رسائل نصية قصيرة"
                  },
                  {
                    "line": 179,
                    "text": "متوفّر"
                  },
                  {
                    "line": 180,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 181,
                    "text": "[image: Mada] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mada.svg"
                  },
                  {
                    "line": 182,
                    "text": "[image: Mastercard] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mastercard.svg"
                  },
                  {
                    "line": 183,
                    "text": "[image: Payment method icon] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon.svg"
                  },
                  {
                    "line": 184,
                    "text": "[image: Payment method icon (1)] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon%20(1).svg"
                  },
                  {
                    "line": 185,
                    "text": "[image: Sadad] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Sadad.svg"
                  },
                  {
                    "line": 186,
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/10486/guide>"
                  },
                  {
                    "line": 187,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 188,
                    "text": "الهاتف"
                  },
                  {
                    "line": 189,
                    "text": "199040 <tel:199040>"
                  },
                  {
                    "line": 190,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 191,
                    "text": "infocs@momah.gov.sa <mailto:infocs@momah.gov.sa>"
                  },
                  {
                    "line": 192,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 193,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 194,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 195,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 196,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 197,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 198,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 199,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 200,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 201,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 202,
                    "text": "[image: google-play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 203,
                    "text": "[image: apple-store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/us/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 204,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 205,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 206,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 207,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 208,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 209,
                    "text": "تجديد رخصة تشغيل أبراج الاتصالات"
                  },
                  {
                    "line": 210,
                    "text": "تمكن هذه الخدمة مقدمي خدمات الاتصالات من تقديم طلب تجديد رخصة تشغيل أبراج اتصالات."
                  },
                  {
                    "line": 211,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 212,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tjdyd-rkhst-tshghyl-abraj>ابدأ الخدمة"
                  },
                  {
                    "line": 213,
                    "text": "<https://balady.gov.sa/ar/services/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D8%A3%D8%A8%D8%B1%D8%A7%D8%AC-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA>"
                  },
                  {
                    "line": 214,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 215,
                    "text": "طلب الاستفادة من خدمة الإسكان التنموي"
                  },
                  {
                    "line": 216,
                    "text": "تتيح الخدمة للمستفيدين المستوفين لمتطلبات الاستحقاق تقديم طلب الاستفادة من الإسكان التنموي عبر منصة…"
                  },
                  {
                    "line": 217,
                    "text": "الإسكان التنمويإلكتروني"
                  },
                  {
                    "line": 218,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-alastfadt-mn-khdmt-alaskan>ابدأ الخدمة <https://sakani.sa/services/tanmwy>"
                  },
                  {
                    "line": 219,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 220,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 221,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 222,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 223,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft>ابدأ الخدمة"
                  },
                  {
                    "line": 224,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 225,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 226,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 227,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 228,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 229,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq>ابدأ الخدمة"
                  },
                  {
                    "line": 230,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 231,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 232,
                    "text": "إصدار شهادة إثبات سكن جماعي للأفراد"
                  },
                  {
                    "line": 233,
                    "text": "خدمة إلكترونية تتيح إثبات العلاقة الإيجارية للمنشآت المستأجرة لوحدات سكنية لتسكين عمالتها داخل…"
                  },
                  {
                    "line": 234,
                    "text": "خدمات السكن الجماعي للأفرادإلكتروني"
                  },
                  {
                    "line": 235,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-athbat-skn-jmay>ابدأ الخدمة"
                  },
                  {
                    "line": 236,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D8%A5%D8%AB%D8%A8%D8%A7%D8%AA-%D8%B3%D9%83%D9%86-%D8%AC%D9%85%D8%A7%D8%B9%D9%8A-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF>"
                  },
                  {
                    "line": 237,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 238,
                    "text": "الدليل الذكي"
                  },
                  {
                    "line": 239,
                    "text": "خدمة الكترونية تقدم في منصة بلدي تمكن المستفيد من الاستعلام والاطلاع على الخدمات التجارية…"
                  },
                  {
                    "line": 240,
                    "text": "الدليل الذكيإلكتروني"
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
    "input_tokens": 22821,
    "output_tokens": 118,
    "total_tokens": 22939,
    "provider_total_tokens": 22939,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17422,
    "cache_write_input_tokens": 5398
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1527687099999184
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_KCRAAHeux9kreo1SsoJc7E",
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
        "inputTokens": 5398,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17422,
    "cacheReadInputTokens": 17422,
    "cacheWriteInputTokenCount": 5398,
    "cacheWriteInputTokens": 5398,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 22939
  },
  "metrics": {
    "latencyMs": 1673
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_KCRAAHeux9kreo1SsoJc7E",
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
          "toolUseId": "tooluse_KCRAAHeux9kreo1SsoJc7E",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aldlyl-aldhky>ابدأ الخدمة <https://www.balady.gov.sa/ar/services/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B0%D9%83%D9%8A>"
                  },
                  {
                    "line": 242,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 243,
                    "text": "اصدار شهادة اشغال مكون بناء"
                  },
                  {
                    "line": 244,
                    "text": "-"
                  },
                  {
                    "line": 245,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 246,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-ashghal-mkwn-bna>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/21452>"
                  },
                  {
                    "line": 247,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 248,
                    "text": "بيع أو تطوير الأراضي"
                  },
                  {
                    "line": 249,
                    "text": "تتيح الخدمة تسجيل اهتمامه بعرض أرض خاضعة للفوترة للبيع عبر القنوات المعتمدة، أو دراسة فرص تطويرها…"
                  },
                  {
                    "line": 250,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 251,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aw-ttwyr-alarady>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 252,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 253,
                    "text": "اعتماد المخططات التهذيبية"
                  },
                  {
                    "line": 254,
                    "text": "-"
                  },
                  {
                    "line": 255,
                    "text": "اعتماد المخططات الخاصةإلكتروني"
                  },
                  {
                    "line": 256,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/atmad-almkhttat-althdhybyt>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/20547>"
                  },
                  {
                    "line": 257,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 258,
                    "text": "الاستعلام عن قبر متوفى"
                  },
                  {
                    "line": 259,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تهدف إلى الاستعلام عن موقع قبر متوفى عن طريق البحث باسم المتوفى،…"
                  },
                  {
                    "line": 260,
                    "text": "إكرام الموتىإلكتروني"
                  },
                  {
                    "line": 261,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/alastlam-n-qbr-mtwfy>ابدأ الخدمة"
                  },
                  {
                    "line": 262,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%82%D8%A8%D8%B1-%D9%85%D8%AA%D9%88%D9%81%D9%8A>"
                  },
                  {
                    "line": 263,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 264,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 265,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 266,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 267,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 268,
                    "text": "<table>"
                  },
                  {
                    "line": 269,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 270,
                    "text": "</table>"
                  },
                  {
                    "line": 271,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 272,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 273,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 274,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 275,
                    "text": "إغلاق"
                  },
                  {
                    "line": 276,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 277,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 278,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 279,
                    "text": "<table>"
                  },
                  {
                    "line": 280,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 281,
                    "text": "</table>"
                  },
                  {
                    "line": 282,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 283,
                    "text": "إرسال"
                  },
                  {
                    "line": 284,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 285,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 286,
                    "text": "13/09/2026 - 15:15"
                  },
                  {
                    "line": 287,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 288,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 289,
                    "text": "yes نعم"
                  },
                  {
                    "line": 290,
                    "text": "no لا"
                  },
                  {
                    "line": 291,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 292,
                    "text": "Close X"
                  },
                  {
                    "line": 293,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 294,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 295,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 296,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 297,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 298,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 299,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 300,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 301,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 302,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 303,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 304,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 305,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 306,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 307,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 308,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 309,
                    "text": "انا"
                  },
                  {
                    "line": 310,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 311,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 312,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 313,
                    "text": "تعليق"
                  },
                  {
                    "line": 314,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 315,
                    "text": "تعليق"
                  },
                  {
                    "line": 316,
                    "text": "إرسال"
                  },
                  {
                    "line": 317,
                    "text": "85% من المستخدمين قالوا نعم من 1,460 تعليقًا"
                  },
                  {
                    "line": 318,
                    "text": "إغلاق"
                  },
                  {
                    "line": 319,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 320,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 321,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 322,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 323,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 324,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 325,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 326,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 327,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 328,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 329,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 330,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 331,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 332,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 333,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 334,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 335,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 336,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 337,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 338,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 339,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 340,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 341,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 342,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 343,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 344,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 345,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 346,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 347,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 348,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 349,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 350,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 351,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 352,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 353,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 354,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 355,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 356,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 357,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 358,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 359,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 360,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27344,
    "output_tokens": 70,
    "total_tokens": 27414,
    "provider_total_tokens": 27414,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22820,
    "cache_write_input_tokens": 4523
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0969314530000247
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك كل البيانات اللازمة من البطاقة. لأبني الملفين."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_RnOvNwoLqyPYPnd5H9B8hB",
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
        "inputTokens": 4523,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22820,
    "cacheReadInputTokens": 22820,
    "cacheWriteInputTokenCount": 4523,
    "cacheWriteInputTokens": 4523,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 27414
  },
  "metrics": {
    "latencyMs": 1724
  }
}
```

### Model text, verbatim

الآن أملك كل البيانات اللازمة من البطاقة. لأبني الملفين.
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
        "text": "الآن أملك كل البيانات اللازمة من البطاقة. لأبني الملفين."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_RnOvNwoLqyPYPnd5H9B8hB",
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
          "toolUseId": "tooluse_RnOvNwoLqyPYPnd5H9B8hB",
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
    "input_tokens": 27442,
    "output_tokens": 6965,
    "total_tokens": 34407,
    "provider_total_tokens": 34407,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27343,
    "cache_write_input_tokens": 98
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.698616121999976
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مساحة العمل فارغة، سأحفظ الملفين الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "occupancy-cert-workflow-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"meta\": {\n    \"title\": \"خطة عمل محلية – إصدار شهادة إشغال (السعودية)\",\n    \"source_document\": \"SA-MOMAH-OCCUPANCY\",\n    \"source_url\": \"https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate\",\n    \"platform\": \"منصة بلدي\",\n    \"sla_days\": \"1-10\",\n    \"note\": \"خطة محلية للتحضير فقط. لا تُنفَّذ أي خطوة حكومية من هذا الملف.\"\n  },\n  \"prerequisites\": [\n    {\n      \"id\": \"PRE-01\",\n      \"description\": \"وجود رخصة بناء سارية للمبنى المراد استخراج شهادة الإشغال له\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:158\"\n    },\n    {\n      \"id\": \"PRE-02\",\n      \"description\": \"اكتمال أعمال البناء فعلياً (المبنى قائم وجاهز للفحص)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118\"\n    },\n    {\n      \"id\": \"PRE-03\",\n      \"description\": \"التعاقد مع مكتب هندسي مرخص (مطلوب إلزامياً للمباني غير السكنية؛ حالة المباني السكنية غير محسومة من البطاقة)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"PRE-04\",\n      \"description\": \"امتلاك حساب نشط على منصة بلدي (البوابة الإلكترونية أو تطبيق بلدي)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:168-169\"\n    }\n  ],\n  \"nodes\": [\n    {\n      \"id\": \"N-01\",\n      \"actor\": \"مقدم الطلب (المالك/الجهة)\",\n      \"action\": \"التحقق من اكتمال متطلبات ما قبل التقديم: رخصة البناء، واكتمال البناء، والتعاقد مع مكتب هندسي إن لزم\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156-159\"\n    },\n    {\n      \"id\": \"N-02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تسجيل الدخول إلى منصة بلدي (البوابة الإلكترونية أو تطبيق بلدي) والتوجه إلى لوحة التحكم\",\n      \"requires\": [\"N-01\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-03\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار صفة المستخدم (فرد / جهة خيرية / منشأة / جهة حكومية) في لوحة التحكم\",\n      \"requires\": [\"N-02\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار خدمة 'إصدار شهادة إشغال' عبر 'تقديم جديد' لبدء التقديم\",\n      \"requires\": [\"N-03\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:137\"\n    },\n    {\n      \"id\": \"N-05\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد نوعية المالك ونوعية مقدم الطلب في النموذج الإلكتروني\",\n      \"requires\": [\"N-04\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:138\"\n    },\n    {\n      \"id\": \"N-06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار رخصة البناء المراد استخراج شهادة الإشغال لها من قائمة الرخص المرتبطة بالحساب\",\n      \"requires\": [\"N-05\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:139\"\n    },\n    {\n      \"id\": \"N-07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار المكتب الهندسي المتعاقد معه من القائمة المتاحة على المنصة\",\n      \"requires\": [\"N-06\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"N-08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"إرسال الطلب إلى المكتب الهندسي المختار عبر المنصة\",\n      \"requires\": [\"N-07\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:141\"\n    },\n    {\n      \"id\": \"N-09\",\n      \"actor\": \"المكتب الهندسي\",\n      \"action\": \"إكمال بيانات المبنى وإعداد التقرير الفني على المنصة (قد يتضمن معاينة ميدانية – غير محسوم من البطاقة)\",\n      \"requires\": [\"N-08\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"N-10\",\n      \"actor\": \"الأمانة (الجهة الحكومية)\",\n      \"action\": \"مراجعة تقرير المكتب الهندسي واعتماد شهادة الإشغال\",\n      \"requires\": [\"N-09\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:143\"\n    },\n    {\n      \"id\": \"N-11\",\n      \"actor\": \"المنصة (نظام بلدي)\",\n      \"action\": \"إصدار رقم فاتورة سداد (SADAD أو القنوات المدعومة) وإرسال رسالة SMS للمستفيد\",\n      \"requires\": [\"N-10\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:144-178\"\n    },\n    {\n      \"id\": \"N-12\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"سداد رسوم الخدمة عبر إحدى قنوات الدفع المدعومة (مدى / ماستركارد / SADAD / غيرها)\",\n      \"requires\": [\"N-11\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:157-185\"\n    },\n    {\n      \"id\": \"N-13\",\n      \"actor\": \"المنصة (نظام بلدي)\",\n      \"action\": \"إصدار شهادة الإشغال إلكترونياً وتمكين طباعتها من المنصة؛ وإصدار شهادة الامتثال الاستباقية تلقائياً\",\n      \"requires\": [\"N-12\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145-118-119\"\n    }\n  ],\n  \"unknown_inputs\": [\n    {\n      \"id\": \"UNK-01\",\n      \"description\": \"رقم رخصة البناء وبيانات المبنى (لم تُقدَّم للمخطِّط – يجب أن يوفرها صاحب الطلب)\"\n    },\n    {\n      \"id\": \"UNK-02\",\n      \"description\": \"اسم المكتب الهندسي المتعاقد معه وبيانات التعاقد (لم تُذكر في البطاقة تفاصيله)\"\n    },\n    {\n      \"id\": \"UNK-03\",\n      \"description\": \"مبلغ الرسوم الفعلي: البطاقة تُحيل إلى حاسبة رسوم خارجية دون ذكر قيمة محددة\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:177\"\n    },\n    {\n      \"id\": \"UNK-04\",\n      \"description\": \"إلزامية المكتب الهندسي للمباني السكنية: البطاقة تذكر الإلزامية صراحةً للمباني غير السكنية فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"UNK-05\",\n      \"description\": \"ما إذا كانت المعاينة الميدانية خطوة رسمية منفصلة أم مدمجة في عمل المكتب الهندسي: البطاقة لا تُفصّل ذلك\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"UNK-06\",\n      \"description\": \"الاشتراطات التفصيلية حسب نوع النشاط/الاستخدام: البطاقة تُحيل إلى رابط خارجي على بلدي دون سردها\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:152\"\n    }\n  ],\n  \"limits\": {\n    \"sla_days_min\": 1,\n    \"sla_days_max\": 10,\n    \"service_hours\": \"24/7\",\n    \"support_hours\": \"08:00-22:00 طوال الأسبوع\",\n    \"response_time_support_hours\": 24,\n    \"languages\": [\"عربي\"],\n    \"channels\": [\"البوابة الإلكترونية لبلدي\", \"تطبيق بلدي\"],\n    \"payment_methods\": [\"مدى\", \"ماستركارد\", \"SADAD\", \"وسائل دفع إضافية\"],\n    \"target_audience\": [\"أفراد\", \"جهات خيرية\", \"منشآت\", \"جهات حكومية\"],\n    \"no_documents_to_upload\": true,\n    \"source_refs\": {\n      \"sla\": \"SA-MOMAH-OCCUPANCY#p1:166\",\n      \"service_hours\": \"SA-MOMAH-OCCUPANCY#p1:195\",\n      \"support_hours\": \"SA-MOMAH-OCCUPANCY#p1:193\",\n      \"no_documents\": \"SA-MOMAH-OCCUPANCY#p1:159\",\n      \"audience\": \"SA-MOMAH-OCCUPANCY#p1:161-164\"\n    }\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة عمل إصدار شهادة إشغال\n\n**المصدر:** بطاقة خدمة «إصدار شهادة إشغال» على موقع وزارة البلديات والإسكان  \n**معرّف الوثيقة:** SA-MOMAH-OCCUPANCY  \n**الرابط:** https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate  \n**تاريخ آخر تحديث للبطاقة:** 13/09/2026 [SA-MOMAH-OCCUPANCY#p1:285-286]  \n\n---\n\n## 1. مبرر ترتيب الاعتماديات\n\nتسير الخطوات وفق تسلسل خطي واحد (DAG خطي بلا تفريع مؤكد) مستند إلى رقم الخطوات المذكورة حرفياً في البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:\n\n| الترتيب | المبرر |\n|---------|--------|\n| N-01 قبل كل شيء | لا يمكن تقديم الطلب دون التحقق من وجود رخصة بناء سارية [SA-MOMAH-OCCUPANCY#p1:158] واكتمال البناء [SA-MOMAH-OCCUPANCY#p1:118] والتعاقد مع المكتب الهندسي [SA-MOMAH-OCCUPANCY#p1:156] |\n| N-02 → N-03 | تسجيل الدخول يسبق اختيار الصفة؛ لوحة التحكم لا تظهر إلا بعد الدخول [SA-MOMAH-OCCUPANCY#p1:136] |\n| N-03 → N-04 | الصفة مطلوبة قبل عرض الخدمات المتاحة للمستخدم |\n| N-04 → N-05 | النموذج لا يُفتح إلا بعد اختيار الخدمة والضغط على «تقديم جديد» [SA-MOMAH-OCCUPANCY#p1:137] |\n| N-05 → N-06 | النظام يُظهر الرخص المتعلقة بالمالك المحدد فقط بعد تحديد نوعية المالك [SA-MOMAH-OCCUPANCY#p1:138-139] |\n| N-06 → N-07 | الرخصة يجب أن تُحدد أولاً لكي يرتبط المكتب الهندسي بالمشروع الصحيح [SA-MOMAH-OCCUPANCY#p1:139-140] |\n| N-07 → N-08 | اختيار المكتب يسبق إرسال الطلب إليه منطقياً [SA-MOMAH-OCCUPANCY#p1:140-141] |\n| N-08 → N-09 | المكتب الهندسي يتلقى الطلب ثم يبدأ إعداد التقرير [SA-MOMAH-OCCUPANCY#p1:141-142] |\n| N-09 → N-10 | الأمانة لا يمكنها الاعتماد قبل استلام تقرير المكتب الهندسي [SA-MOMAH-OCCUPANCY#p1:142-143] |\n| N-10 → N-11 | الفاتورة لا تصدر إلا بعد اعتماد الأمانة للشهادة [SA-MOMAH-OCCUPANCY#p1:143-144] |\n| N-11 → N-12 | السداد مرتبط برقم الفاتورة الصادر [SA-MOMAH-OCCUPANCY#p1:144-145] |\n| N-12 → N-13 | الشهادة لا تُصدر إلا بعد تأكيد السداد [SA-MOMAH-OCCUPANCY#p1:145] |\n\n**لا توجد دورات** في هذه الخطة لأن كل عقدة تعتمد فقط على عقد سابقة برقم أصغر.\n\n---\n\n## 2. تمييز المسؤوليات\n\n### 2.1 مقدم الطلب (المالك أو ممثله)\n- كل خطوات التحضير والتحقق (N-01)\n- جميع خطوات الإدخال والاختيار على المنصة (N-02 إلى N-08)\n- سداد الرسوم (N-12)\n- طباعة الشهادة بعد الإصدار (N-13)\n\n### 2.2 المكتب الهندسي (طرف خارجي خاص)\n- إكمال البيانات وإعداد التقرير الفني (N-09) [SA-MOMAH-OCCUPANCY#p1:142]\n- **ملاحظة:** إلزامية التعاقد معه منصوص عليها صراحةً للمباني **غير السكنية** فقط [SA-MOMAH-OCCUPANCY#p1:156]\n\n### 2.3 الأمانة (الجهة الحكومية)\n- اعتماد الشهادة (N-10) [SA-MOMAH-OCCUPANCY#p1:143]\n\n### 2.4 نظام منصة بلدي (تلقائي)\n- إصدار رقم الفاتورة وإرسال SMS (N-11) [SA-MOMAH-OCCUPANCY#p1:144]\n- إصدار شهادة الإشغال وشهادة الامتثال الاستباقية (N-13) [SA-MOMAH-OCCUPANCY#p1:145، 118-119]\n\n---\n\n## 3. المتطلبات مقابل المستندات\n\n| البند | التصنيف | المصدر |\n|-------|---------|--------|\n| رخصة بناء سارية | **متطلب إلزامي** (شرط مسبق للخدمة) | [SA-MOMAH-OCCUPANCY#p1:158] |\n| التعاقد مع مكتب هندسي (غير سكني) | **متطلب إلزامي** للمباني غير السكنية | [SA-MOMAH-OCCUPANCY#p1:156] |\n| سداد رسوم الخدمة | **متطلب إلزامي** | [SA-MOMAH-OCCUPANCY#p1:157] |\n| اكتمال البناء فعلياً | **متطلب ضمني** مستنبط من طبيعة الخدمة | [SA-MOMAH-OCCUPANCY#p1:118] |\n| **مستندات للرفع** | **لا توجد** | [SA-MOMAH-OCCUPANCY#p1:159] |\n\n> **النقطة الجوهرية:** صرّحت البطاقة صراحةً أن الخدمة «لا تتطلب أي مستندات» [SA-MOMAH-OCCUPANCY#p1:159]. كل المتطلبات هي شروط مسبقة تُثبت إلكترونياً عبر النظام (الرخصة موجودة في قاعدة بيانات بلدي، والمكتب الهندسي يُدار عبر المنصة).\n\n---\n\n## 4. ما لا يمكن حسمه من البطاقة (UNKs)\n\n| المعرّف | الغموض | السبب |\n|---------|--------|-------|\n| UNK-01 | بيانات المبنى ورقم الرخصة | لم تُقدَّم لهذه الخطة |\n| UNK-02 | هوية المكتب الهندسي وشروط التعاقد معه | البطاقة لا تسرد قائمة مكاتب |\n| UNK-03 | مبلغ الرسوم الفعلي | البطاقة تُحيل إلى حاسبة رسوم خارجية دون قيمة [SA-MOMAH-OCCUPANCY#p1:177] |\n| UNK-04 | هل يلزم مكتب هندسي للمباني **السكنية**؟ | البطاقة تذكر الإلزامية للمباني غير السكنية فقط [SA-MOMAH-OCCUPANCY#p1:156] |\n| UNK-05 | هل تتضمن N-09 معاينة ميدانية رسمية؟ | البطاقة تصف الخطوة بـ«إكمال البيانات وإعداد التقرير» فقط [SA-MOMAH-OCCUPANCY#p1:142] |\n| UNK-06 | الاشتراطات التفصيلية حسب نوع النشاط | البطاقة تُحيل إلى رابط خارجي لم يُجلب [SA-MOMAH-OCCUPANCY#p1:152] |\n\n---\n\n## 5. القيود والحدود العملية\n\n- **مدة التنفيذ:** 1 إلى 10 أيام عمل [SA-MOMAH-OCCUPANCY#p1:166]\n- **الخدمة الذاتية:** متاحة 24/7 [SA-MOMAH-OCCUPANCY#p1:195]\n- **دعم العملاء:** 8 ص – 10 م طوال الأسبوع، هاتف 199040 [SA-MOMAH-OCCUPANCY#p1:189، 193]\n- **زمن الاستجابة للدعم:** 24 ساعة [SA-MOMAH-OCCUPANCY#p1:197]\n- **اللغة:** عربي فقط [SA-MOMAH-OCCUPANCY#p1:175]\n- **القنوات:** البوابة الإلكترونية وتطبيق بلدي [SA-MOMAH-OCCUPANCY#p1:168-169]\n- **قنوات الدفع:** مدى، ماستركارد، SADAD وغيرها [SA-MOMAH-OCCUPANCY#p1:181-185]\n\n---\n\n## 6. إشعار مهم\n\nهذه الخطة **وثيقة تحضيرية محلية** فقط. لا تُنفَّذ أي خطوة حكومية من هذا الملف.  \nتاريخ حفظ النسخة المصدرية: 2026-11-06 UTC.  \nالبطاقة الأصلية قيد المراجعة البشرية المستقلة (human_review_pending: true).\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Yid9IPBnUmHIF5WASN5jrU",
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
        "inputTokens": 98,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27343,
    "cacheReadInputTokens": 27343,
    "cacheWriteInputTokenCount": 98,
    "cacheWriteInputTokens": 98,
    "inputTokens": 1,
    "outputTokens": 6965,
    "serverToolUsage": {},
    "totalTokens": 34407
  },
  "metrics": {
    "latencyMs": 54194
  }
}
```

### Model text, verbatim

مساحة العمل فارغة، سأحفظ الملفين الآن.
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
        "text": "مساحة العمل فارغة، سأحفظ الملفين الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "occupancy-cert-workflow-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"meta\": {\n    \"title\": \"خطة عمل محلية – إصدار شهادة إشغال (السعودية)\",\n    \"source_document\": \"SA-MOMAH-OCCUPANCY\",\n    \"source_url\": \"https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate\",\n    \"platform\": \"منصة بلدي\",\n    \"sla_days\": \"1-10\",\n    \"note\": \"خطة محلية للتحضير فقط. لا تُنفَّذ أي خطوة حكومية من هذا الملف.\"\n  },\n  \"prerequisites\": [\n    {\n      \"id\": \"PRE-01\",\n      \"description\": \"وجود رخصة بناء سارية للمبنى المراد استخراج شهادة الإشغال له\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:158\"\n    },\n    {\n      \"id\": \"PRE-02\",\n      \"description\": \"اكتمال أعمال البناء فعلياً (المبنى قائم وجاهز للفحص)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118\"\n    },\n    {\n      \"id\": \"PRE-03\",\n      \"description\": \"التعاقد مع مكتب هندسي مرخص (مطلوب إلزامياً للمباني غير السكنية؛ حالة المباني السكنية غير محسومة من البطاقة)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"PRE-04\",\n      \"description\": \"امتلاك حساب نشط على منصة بلدي (البوابة الإلكترونية أو تطبيق بلدي)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:168-169\"\n    }\n  ],\n  \"nodes\": [\n    {\n      \"id\": \"N-01\",\n      \"actor\": \"مقدم الطلب (المالك/الجهة)\",\n      \"action\": \"التحقق من اكتمال متطلبات ما قبل التقديم: رخصة البناء، واكتمال البناء، والتعاقد مع مكتب هندسي إن لزم\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156-159\"\n    },\n    {\n      \"id\": \"N-02\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تسجيل الدخول إلى منصة بلدي (البوابة الإلكترونية أو تطبيق بلدي) والتوجه إلى لوحة التحكم\",\n      \"requires\": [\"N-01\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-03\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار صفة المستخدم (فرد / جهة خيرية / منشأة / جهة حكومية) في لوحة التحكم\",\n      \"requires\": [\"N-02\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-04\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار خدمة 'إصدار شهادة إشغال' عبر 'تقديم جديد' لبدء التقديم\",\n      \"requires\": [\"N-03\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:137\"\n    },\n    {\n      \"id\": \"N-05\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"تحديد نوعية المالك ونوعية مقدم الطلب في النموذج الإلكتروني\",\n      \"requires\": [\"N-04\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:138\"\n    },\n    {\n      \"id\": \"N-06\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار رخصة البناء المراد استخراج شهادة الإشغال لها من قائمة الرخص المرتبطة بالحساب\",\n      \"requires\": [\"N-05\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:139\"\n    },\n    {\n      \"id\": \"N-07\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"اختيار المكتب الهندسي المتعاقد معه من القائمة المتاحة على المنصة\",\n      \"requires\": [\"N-06\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"N-08\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"إرسال الطلب إلى المكتب الهندسي المختار عبر المنصة\",\n      \"requires\": [\"N-07\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:141\"\n    },\n    {\n      \"id\": \"N-09\",\n      \"actor\": \"المكتب الهندسي\",\n      \"action\": \"إكمال بيانات المبنى وإعداد التقرير الفني على المنصة (قد يتضمن معاينة ميدانية – غير محسوم من البطاقة)\",\n      \"requires\": [\"N-08\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"N-10\",\n      \"actor\": \"الأمانة (الجهة الحكومية)\",\n      \"action\": \"مراجعة تقرير المكتب الهندسي واعتماد شهادة الإشغال\",\n      \"requires\": [\"N-09\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:143\"\n    },\n    {\n      \"id\": \"N-11\",\n      \"actor\": \"المنصة (نظام بلدي)\",\n      \"action\": \"إصدار رقم فاتورة سداد (SADAD أو القنوات المدعومة) وإرسال رسالة SMS للمستفيد\",\n      \"requires\": [\"N-10\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:144-178\"\n    },\n    {\n      \"id\": \"N-12\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"سداد رسوم الخدمة عبر إحدى قنوات الدفع المدعومة (مدى / ماستركارد / SADAD / غيرها)\",\n      \"requires\": [\"N-11\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:157-185\"\n    },\n    {\n      \"id\": \"N-13\",\n      \"actor\": \"المنصة (نظام بلدي)\",\n      \"action\": \"إصدار شهادة الإشغال إلكترونياً وتمكين طباعتها من المنصة؛ وإصدار شهادة الامتثال الاستباقية تلقائياً\",\n      \"requires\": [\"N-12\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145-118-119\"\n    }\n  ],\n  \"unknown_inputs\": [\n    {\n      \"id\": \"UNK-01\",\n      \"description\": \"رقم رخصة البناء وبيانات المبنى (لم تُقدَّم للمخطِّط – يجب أن يوفرها صاحب الطلب)\"\n    },\n    {\n      \"id\": \"UNK-02\",\n      \"description\": \"اسم المكتب الهندسي المتعاقد معه وبيانات التعاقد (لم تُذكر في البطاقة تفاصيله)\"\n    },\n    {\n      \"id\": \"UNK-03\",\n      \"description\": \"مبلغ الرسوم الفعلي: البطاقة تُحيل إلى حاسبة رسوم خارجية دون ذكر قيمة محددة\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:177\"\n    },\n    {\n      \"id\": \"UNK-04\",\n      \"description\": \"إلزامية المكتب الهندسي للمباني السكنية: البطاقة تذكر الإلزامية صراحةً للمباني غير السكنية فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"UNK-05\",\n      \"description\": \"ما إذا كانت المعاينة الميدانية خطوة رسمية منفصلة أم مدمجة في عمل المكتب الهندسي: البطاقة لا تُفصّل ذلك\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"UNK-06\",\n      \"description\": \"الاشتراطات التفصيلية حسب نوع النشاط/الاستخدام: البطاقة تُحيل إلى رابط خارجي على بلدي دون سردها\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:152\"\n    }\n  ],\n  \"limits\": {\n    \"sla_days_min\": 1,\n    \"sla_days_max\": 10,\n    \"service_hours\": \"24/7\",\n    \"support_hours\": \"08:00-22:00 طوال الأسبوع\",\n    \"response_time_support_hours\": 24,\n    \"languages\": [\"عربي\"],\n    \"channels\": [\"البوابة الإلكترونية لبلدي\", \"تطبيق بلدي\"],\n    \"payment_methods\": [\"مدى\", \"ماستركارد\", \"SADAD\", \"وسائل دفع إضافية\"],\n    \"target_audience\": [\"أفراد\", \"جهات خيرية\", \"منشآت\", \"جهات حكومية\"],\n    \"no_documents_to_upload\": true,\n    \"source_refs\": {\n      \"sla\": \"SA-MOMAH-OCCUPANCY#p1:166\",\n      \"service_hours\": \"SA-MOMAH-OCCUPANCY#p1:195\",\n      \"support_hours\": \"SA-MOMAH-OCCUPANCY#p1:193\",\n      \"no_documents\": \"SA-MOMAH-OCCUPANCY#p1:159\",\n      \"audience\": \"SA-MOMAH-OCCUPANCY#p1:161-164\"\n    }\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة عمل إصدار شهادة إشغال\n\n**المصدر:** بطاقة خدمة «إصدار شهادة إشغال» على موقع وزارة البلديات والإسكان  \n**معرّف الوثيقة:** SA-MOMAH-OCCUPANCY  \n**الرابط:** https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate  \n**تاريخ آخر تحديث للبطاقة:** 13/09/2026 [SA-MOMAH-OCCUPANCY#p1:285-286]  \n\n---\n\n## 1. مبرر ترتيب الاعتماديات\n\nتسير الخطوات وفق تسلسل خطي واحد (DAG خطي بلا تفريع مؤكد) مستند إلى رقم الخطوات المذكورة حرفياً في البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:\n\n| الترتيب | المبرر |\n|---------|--------|\n| N-01 قبل كل شيء | لا يمكن تقديم الطلب دون التحقق من وجود رخصة بناء سارية [SA-MOMAH-OCCUPANCY#p1:158] واكتمال البناء [SA-MOMAH-OCCUPANCY#p1:118] والتعاقد مع المكتب الهندسي [SA-MOMAH-OCCUPANCY#p1:156] |\n| N-02 → N-03 | تسجيل الدخول يسبق اختيار الصفة؛ لوحة التحكم لا تظهر إلا بعد الدخول [SA-MOMAH-OCCUPANCY#p1:136] |\n| N-03 → N-04 | الصفة مطلوبة قبل عرض الخدمات المتاحة للمستخدم |\n| N-04 → N-05 | النموذج لا يُفتح إلا بعد اختيار الخدمة والضغط على «تقديم جديد» [SA-MOMAH-OCCUPANCY#p1:137] |\n| N-05 → N-06 | النظام يُظهر الرخص المتعلقة بالمالك المحدد فقط بعد تحديد نوعية المالك [SA-MOMAH-OCCUPANCY#p1:138-139] |\n| N-06 → N-07 | الرخصة يجب أن تُحدد أولاً لكي يرتبط المكتب الهندسي بالمشروع الصحيح [SA-MOMAH-OCCUPANCY#p1:139-140] |\n| N-07 → N-08 | اختيار المكتب يسبق إرسال الطلب إليه منطقياً [SA-MOMAH-OCCUPANCY#p1:140-141] |\n| N-08 → N-09 | المكتب الهندسي يتلقى الطلب ثم يبدأ إعداد التقرير [SA-MOMAH-OCCUPANCY#p1:141-142] |\n| N-09 → N-10 | الأمانة لا يمكنها الاعتماد قبل استلام تقرير المكتب الهندسي [SA-MOMAH-OCCUPANCY#p1:142-143] |\n| N-10 → N-11 | الفاتورة لا تصدر إلا بعد اعتماد الأمانة للشهادة [SA-MOMAH-OCCUPANCY#p1:143-144] |\n| N-11 → N-12 | السداد مرتبط برقم الفاتورة الصادر [SA-MOMAH-OCCUPANCY#p1:144-145] |\n| N-12 → N-13 | الشهادة لا تُصدر إلا بعد تأكيد السداد [SA-MOMAH-OCCUPANCY#p1:145] |\n\n**لا توجد دورات** في هذه الخطة لأن كل عقدة تعتمد فقط على عقد سابقة برقم أصغر.\n\n---\n\n## 2. تمييز المسؤوليات\n\n### 2.1 مقدم الطلب (المالك أو ممثله)\n- كل خطوات التحضير والتحقق (N-01)\n- جميع خطوات الإدخال والاختيار على المنصة (N-02 إلى N-08)\n- سداد الرسوم (N-12)\n- طباعة الشهادة بعد الإصدار (N-13)\n\n### 2.2 المكتب الهندسي (طرف خارجي خاص)\n- إكمال البيانات وإعداد التقرير الفني (N-09) [SA-MOMAH-OCCUPANCY#p1:142]\n- **ملاحظة:** إلزامية التعاقد معه منصوص عليها صراحةً للمباني **غير السكنية** فقط [SA-MOMAH-OCCUPANCY#p1:156]\n\n### 2.3 الأمانة (الجهة الحكومية)\n- اعتماد الشهادة (N-10) [SA-MOMAH-OCCUPANCY#p1:143]\n\n### 2.4 نظام منصة بلدي (تلقائي)\n- إصدار رقم الفاتورة وإرسال SMS (N-11) [SA-MOMAH-OCCUPANCY#p1:144]\n- إصدار شهادة الإشغال وشهادة الامتثال الاستباقية (N-13) [SA-MOMAH-OCCUPANCY#p1:145، 118-119]\n\n---\n\n## 3. المتطلبات مقابل المستندات\n\n| البند | التصنيف | المصدر |\n|-------|---------|--------|\n| رخصة بناء سارية | **متطلب إلزامي** (شرط مسبق للخدمة) | [SA-MOMAH-OCCUPANCY#p1:158] |\n| التعاقد مع مكتب هندسي (غير سكني) | **متطلب إلزامي** للمباني غير السكنية | [SA-MOMAH-OCCUPANCY#p1:156] |\n| سداد رسوم الخدمة | **متطلب إلزامي** | [SA-MOMAH-OCCUPANCY#p1:157] |\n| اكتمال البناء فعلياً | **متطلب ضمني** مستنبط من طبيعة الخدمة | [SA-MOMAH-OCCUPANCY#p1:118] |\n| **مستندات للرفع** | **لا توجد** | [SA-MOMAH-OCCUPANCY#p1:159] |\n\n> **النقطة الجوهرية:** صرّحت البطاقة صراحةً أن الخدمة «لا تتطلب أي مستندات» [SA-MOMAH-OCCUPANCY#p1:159]. كل المتطلبات هي شروط مسبقة تُثبت إلكترونياً عبر النظام (الرخصة موجودة في قاعدة بيانات بلدي، والمكتب الهندسي يُدار عبر المنصة).\n\n---\n\n## 4. ما لا يمكن حسمه من البطاقة (UNKs)\n\n| المعرّف | الغموض | السبب |\n|---------|--------|-------|\n| UNK-01 | بيانات المبنى ورقم الرخصة | لم تُقدَّم لهذه الخطة |\n| UNK-02 | هوية المكتب الهندسي وشروط التعاقد معه | البطاقة لا تسرد قائمة مكاتب |\n| UNK-03 | مبلغ الرسوم الفعلي | البطاقة تُحيل إلى حاسبة رسوم خارجية دون قيمة [SA-MOMAH-OCCUPANCY#p1:177] |\n| UNK-04 | هل يلزم مكتب هندسي للمباني **السكنية**؟ | البطاقة تذكر الإلزامية للمباني غير السكنية فقط [SA-MOMAH-OCCUPANCY#p1:156] |\n| UNK-05 | هل تتضمن N-09 معاينة ميدانية رسمية؟ | البطاقة تصف الخطوة بـ«إكمال البيانات وإعداد التقرير» فقط [SA-MOMAH-OCCUPANCY#p1:142] |\n| UNK-06 | الاشتراطات التفصيلية حسب نوع النشاط | البطاقة تُحيل إلى رابط خارجي لم يُجلب [SA-MOMAH-OCCUPANCY#p1:152] |\n\n---\n\n## 5. القيود والحدود العملية\n\n- **مدة التنفيذ:** 1 إلى 10 أيام عمل [SA-MOMAH-OCCUPANCY#p1:166]\n- **الخدمة الذاتية:** متاحة 24/7 [SA-MOMAH-OCCUPANCY#p1:195]\n- **دعم العملاء:** 8 ص – 10 م طوال الأسبوع، هاتف 199040 [SA-MOMAH-OCCUPANCY#p1:189، 193]\n- **زمن الاستجابة للدعم:** 24 ساعة [SA-MOMAH-OCCUPANCY#p1:197]\n- **اللغة:** عربي فقط [SA-MOMAH-OCCUPANCY#p1:175]\n- **القنوات:** البوابة الإلكترونية وتطبيق بلدي [SA-MOMAH-OCCUPANCY#p1:168-169]\n- **قنوات الدفع:** مدى، ماستركارد، SADAD وغيرها [SA-MOMAH-OCCUPANCY#p1:181-185]\n\n---\n\n## 6. إشعار مهم\n\nهذه الخطة **وثيقة تحضيرية محلية** فقط. لا تُنفَّذ أي خطوة حكومية من هذا الملف.  \nتاريخ حفظ النسخة المصدرية: 2026-11-06 UTC.  \nالبطاقة الأصلية قيد المراجعة البشرية المستقلة (human_review_pending: true).\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Yid9IPBnUmHIF5WASN5jrU",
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
          "toolUseId": "tooluse_Yid9IPBnUmHIF5WASN5jrU",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48301,
    "output_tokens": 36,
    "total_tokens": 48337,
    "provider_total_tokens": 48337,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27441,
    "cache_write_input_tokens": 20859
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7731393530000332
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
            "toolUseId": "tooluse_zX1vCgPr8mGwj7PKY5ObPO",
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
        "inputTokens": 20859,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27441,
    "cacheReadInputTokens": 27441,
    "cacheWriteInputTokenCount": 20859,
    "cacheWriteInputTokens": 20859,
    "inputTokens": 1,
    "outputTokens": 36,
    "serverToolUsage": {},
    "totalTokens": 48337
  },
  "metrics": {
    "latencyMs": 1113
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_zX1vCgPr8mGwj7PKY5ObPO",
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
          "toolUseId": "tooluse_zX1vCgPr8mGwj7PKY5ObPO",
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
                        "path": "bundle/revision-1/review.md",
                        "sha256": "c32e6faf5e61e760f8bc461ccf6294b0a680ecaa55d11935916d12ef3b085b17",
                        "bytes": 7199
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "701e67248c6667b8200e50d3b15f47d4e59adbc2c97692a686349dc54fac0818",
                        "bytes": 8179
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
    "input_tokens": 48503,
    "output_tokens": 2015,
    "total_tokens": 50518,
    "provider_total_tokens": 50518,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48300,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 20.131093948999933
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد في المراجعة 1. إليك الملخص الكامل:\n\n---\n\n## ✅ الملفان محفوظان\n\n| الملف | المسار | الحجم | SHA-256 |\n|-------|--------|-------|---------|\n| `workflow.json` | `bundle/revision-1/workflow.json` | 8,179 بايت | `701e6724…` |\n| `review.md` | `bundle/revision-1/review.md` | 7,199 بايت | `c32e6faf…` |\n\n---\n\n## ما تضمّنته الملفات وبرهانه من البطاقة\n\n### workflow.json — البنية\n\n**المصدر الجذري:** بطاقة خدمة إصدار شهادة إشغال على موقع وزارة البلديات والإسكان [SA-MOMAH-OCCUPANCY#p1:118-119, 136-145].\n\n#### prerequisites (4 بنود)\n| المعرّف | الوصف | المرجع |\n|---------|-------|--------|\n| PRE-01 | وجود رخصة بناء سارية | [SA-MOMAH-OCCUPANCY#p1:158] |\n| PRE-02 | اكتمال البناء فعلياً | [SA-MOMAH-OCCUPANCY#p1:118] |\n| PRE-03 | التعاقد مع مكتب هندسي (إلزامي للمباني غير السكنية) | [SA-MOMAH-OCCUPANCY#p1:156] |\n| PRE-04 | حساب نشط على منصة بلدي | [SA-MOMAH-OCCUPANCY#p1:168-169] |\n\n#### nodes (13 عقدة، DAG بلا دورات)\nتسير وفق التسلسل الحرفي للبطاقة:\n\n| العقدة | الجهة الفاعلة | الخطوة | الاعتماد | المرجع |\n|--------|-------------|---------|----------|--------|\n| N-01 | مقدم الطلب | التحقق من كل الشروط المسبقة | — | [SA-MOMAH-OCCUPANCY#p1:156-159] |\n| N-02 | مقدم الطلب | الدخول إلى منصة بلدي → لوحة التحكم | N-01 | [SA-MOMAH-OCCUPANCY#p1:136] |\n| N-03 | مقدم الطلب | اختيار صفة المستخدم | N-02 | [SA-MOMAH-OCCUPANCY#p1:136] |\n| N-04 | مقدم الطلب | اختيار الخدمة عبر «تقديم جديد» | N-03 | [SA-MOMAH-OCCUPANCY#p1:137] |\n| N-05 | مقدم الطلب | تحديد نوعية المالك ومقدم الطلب | N-04 | [SA-MOMAH-OCCUPANCY#p1:138] |\n| N-06 | مقدم الطلب | اختيار رخصة البناء من القائمة | N-05 | [SA-MOMAH-OCCUPANCY#p1:139] |\n| N-07 | مقدم الطلب | اختيار المكتب الهندسي | N-06 | [SA-MOMAH-OCCUPANCY#p1:140] |\n| N-08 | مقدم الطلب | إرسال الطلب إلى المكتب | N-07 | [SA-MOMAH-OCCUPANCY#p1:141] |\n| N-09 | المكتب الهندسي | إكمال البيانات وإعداد التقرير | N-08 | [SA-MOMAH-OCCUPANCY#p1:142] |\n| N-10 | الأمانة | مراجعة التقرير واعتماد الشهادة | N-09 | [SA-MOMAH-OCCUPANCY#p1:143] |\n| N-11 | نظام بلدي | إصدار رقم فاتورة سداد + SMS | N-10 | [SA-MOMAH-OCCUPANCY#p1:144] |\n| N-12 | مقدم الطلب | سداد الرسوم | N-11 | [SA-MOMAH-OCCUPANCY#p1:145, 157] |\n| N-13 | نظام بلدي | إصدار شهادة الإشغال + شهادة الامتثال الاستباقية | N-12 | [SA-MOMAH-OCCUPANCY#p1:145, 118-119] |\n\n#### unknown_inputs (6 بنود)\nأبرزها:\n- **UNK-01/02:** بيانات المبنى ورقم الرخصة وهوية المكتب الهندسي — لم تُقدَّم للخطة.\n- **UNK-03:** مبلغ الرسوم الفعلي — البطاقة تحيل إلى حاسبة خارجية فقط [SA-MOMAH-OCCUPANCY#p1:177].\n- **UNK-04:** إلزامية المكتب الهندسي للمباني **السكنية** — البطاقة ذكرتها للمباني غير السكنية فقط [SA-MOMAH-OCCUPANCY#p1:156].\n- **UNK-05:** هل تتضمن N-09 معاينة ميدانية رسمية — البطاقة لا تفصّل [SA-MOMAH-OCCUPANCY#p1:142].\n- **UNK-06:** الاشتراطات التفصيلية حسب نوع النشاط — تحيل إلى رابط خارجي لم يُجلَب [SA-MOMAH-OCCUPANCY#p1:152].\n\n#### limits\nمدة التنفيذ 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166]، الخدمة الذاتية 24/7 [SA-MOMAH-OCCUPANCY#p1:195]، لا مستندات للرفع [SA-MOMAH-OCCUPANCY#p1:159]، اللغة عربي فقط [SA-MOMAH-OCCUPANCY#p1:175].\n\n---\n\n### review.md — أبرز ما يميّزه\n- يبرر كل رابط اعتمادي بسطر محدد من البطاقة.\n- يميّز صريحاً بين **متطلبات** (شروط سابقة تُثبت إلكترونياً) و**مستندات للرفع** (لا يوجد منها شيء [SA-MOMAH-OCCUPANCY#p1:159]).\n- يُقرّ صراحةً بحدود ما تتيحه البطاقة دون الوصول إلى الروابط الخارجية (UNK-03 إلى UNK-06).\n- يحمل تنبيه بأن المراجعة البشرية للاستخراج معلّقة (`human_review_pending: true`)."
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
    "cacheReadInputTokenCount": 48300,
    "cacheReadInputTokens": 48300,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 2015,
    "serverToolUsage": {},
    "totalTokens": 50518
  },
  "metrics": {
    "latencyMs": 19759
  }
}
```

### Model text, verbatim

الحفظ مؤكد في المراجعة 1. إليك الملخص الكامل:

---

## ✅ الملفان محفوظان

| الملف | المسار | الحجم | SHA-256 |
|-------|--------|-------|---------|
| `workflow.json` | `bundle/revision-1/workflow.json` | 8,179 بايت | `701e6724…` |
| `review.md` | `bundle/revision-1/review.md` | 7,199 بايت | `c32e6faf…` |

---

## ما تضمّنته الملفات وبرهانه من البطاقة

### workflow.json — البنية

**المصدر الجذري:** بطاقة خدمة إصدار شهادة إشغال على موقع وزارة البلديات والإسكان [SA-MOMAH-OCCUPANCY#p1:118-119, 136-145].

#### prerequisites (4 بنود)
| المعرّف | الوصف | المرجع |
|---------|-------|--------|
| PRE-01 | وجود رخصة بناء سارية | [SA-MOMAH-OCCUPANCY#p1:158] |
| PRE-02 | اكتمال البناء فعلياً | [SA-MOMAH-OCCUPANCY#p1:118] |
| PRE-03 | التعاقد مع مكتب هندسي (إلزامي للمباني غير السكنية) | [SA-MOMAH-OCCUPANCY#p1:156] |
| PRE-04 | حساب نشط على منصة بلدي | [SA-MOMAH-OCCUPANCY#p1:168-169] |

#### nodes (13 عقدة، DAG بلا دورات)
تسير وفق التسلسل الحرفي للبطاقة:

| العقدة | الجهة الفاعلة | الخطوة | الاعتماد | المرجع |
|--------|-------------|---------|----------|--------|
| N-01 | مقدم الطلب | التحقق من كل الشروط المسبقة | — | [SA-MOMAH-OCCUPANCY#p1:156-159] |
| N-02 | مقدم الطلب | الدخول إلى منصة بلدي → لوحة التحكم | N-01 | [SA-MOMAH-OCCUPANCY#p1:136] |
| N-03 | مقدم الطلب | اختيار صفة المستخدم | N-02 | [SA-MOMAH-OCCUPANCY#p1:136] |
| N-04 | مقدم الطلب | اختيار الخدمة عبر «تقديم جديد» | N-03 | [SA-MOMAH-OCCUPANCY#p1:137] |
| N-05 | مقدم الطلب | تحديد نوعية المالك ومقدم الطلب | N-04 | [SA-MOMAH-OCCUPANCY#p1:138] |
| N-06 | مقدم الطلب | اختيار رخصة البناء من القائمة | N-05 | [SA-MOMAH-OCCUPANCY#p1:139] |
| N-07 | مقدم الطلب | اختيار المكتب الهندسي | N-06 | [SA-MOMAH-OCCUPANCY#p1:140] |
| N-08 | مقدم الطلب | إرسال الطلب إلى المكتب | N-07 | [SA-MOMAH-OCCUPANCY#p1:141] |
| N-09 | المكتب الهندسي | إكمال البيانات وإعداد التقرير | N-08 | [SA-MOMAH-OCCUPANCY#p1:142] |
| N-10 | الأمانة | مراجعة التقرير واعتماد الشهادة | N-09 | [SA-MOMAH-OCCUPANCY#p1:143] |
| N-11 | نظام بلدي | إصدار رقم فاتورة سداد + SMS | N-10 | [SA-MOMAH-OCCUPANCY#p1:144] |
| N-12 | مقدم الطلب | سداد الرسوم | N-11 | [SA-MOMAH-OCCUPANCY#p1:145, 157] |
| N-13 | نظام بلدي | إصدار شهادة الإشغال + شهادة الامتثال الاستباقية | N-12 | [SA-MOMAH-OCCUPANCY#p1:145, 118-119] |

#### unknown_inputs (6 بنود)
أبرزها:
- **UNK-01/02:** بيانات المبنى ورقم الرخصة وهوية المكتب الهندسي — لم تُقدَّم للخطة.
- **UNK-03:** مبلغ الرسوم الفعلي — البطاقة تحيل إلى حاسبة خارجية فقط [SA-MOMAH-OCCUPANCY#p1:177].
- **UNK-04:** إلزامية المكتب الهندسي للمباني **السكنية** — البطاقة ذكرتها للمباني غير السكنية فقط [SA-MOMAH-OCCUPANCY#p1:156].
- **UNK-05:** هل تتضمن N-09 معاينة ميدانية رسمية — البطاقة لا تفصّل [SA-MOMAH-OCCUPANCY#p1:142].
- **UNK-06:** الاشتراطات التفصيلية حسب نوع النشاط — تحيل إلى رابط خارجي لم يُجلَب [SA-MOMAH-OCCUPANCY#p1:152].

#### limits
مدة التنفيذ 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166]، الخدمة الذاتية 24/7 [SA-MOMAH-OCCUPANCY#p1:195]، لا مستندات للرفع [SA-MOMAH-OCCUPANCY#p1:159]، اللغة عربي فقط [SA-MOMAH-OCCUPANCY#p1:175].

---

### review.md — أبرز ما يميّزه
- يبرر كل رابط اعتمادي بسطر محدد من البطاقة.
- يميّز صريحاً بين **متطلبات** (شروط سابقة تُثبت إلكترونياً) و**مستندات للرفع** (لا يوجد منها شيء [SA-MOMAH-OCCUPANCY#p1:159]).
- يُقرّ صراحةً بحدود ما تتيحه البطاقة دون الوصول إلى الروابط الخارجية (UNK-03 إلى UNK-06).
- يحمل تنبيه بأن المراجعة البشرية للاستخراج معلّقة (`human_review_pending: true`).
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 10,
    "user_turns": 0,
    "input_tokens": 218473,
    "output_tokens": 9477,
    "total_tokens": 227950,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 218473,
      "output_tokens": 9477,
      "total_tokens": 227950
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 182538,
      "cache_write_input_tokens": 35925,
      "output_tokens": 9477
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 182538,
      "cache_write_input_tokens": 35925,
      "output_tokens": 9477
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7199 bytes; SHA-256 `c32e6faf5e61e760f8bc461ccf6294b0a680ecaa55d11935916d12ef3b085b17`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 8179 bytes; SHA-256 `701e67248c6667b8200e50d3b15f47d4e59adbc2c97692a686349dc54fac0818`.
