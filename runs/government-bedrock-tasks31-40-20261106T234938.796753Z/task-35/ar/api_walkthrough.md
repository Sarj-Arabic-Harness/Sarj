# Exact Bedrock Converse walkthrough — GOV-TA-SA-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-005-ar",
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
    "conditions_sha256": "429a695b0aa5d02173853bce96beb015b63646c11ad224b766b0fc920e2b16ea",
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
        "text": "أعد خطة تحضير تصريح أعمال طرق وفق البطاقة المتاحة. احفظ workflow.json بالمفاتيح scope,work_types,unknown_inputs,nodes,conditional_traffic_plan,fee_amount,protection_after_closure؛ scope نص roads أو sidewalks؛ fee_amount عدد أو null؛ unknown_inputs كائن يحتوي project,dates,team,road_closure وكلها null لعدم توفرها. nodes رسم اعتماد بعناصر id,actor,action,requires,status؛ requires قائمة معرفات عقد وstatus دائماً planned. وضّح متطلبات الفريق والمخططات والشروط التابعة لنوع العمل في review.md. لا يوجد مشروع أو فريق أو قرار إغلاق شارع مقدم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13406,
    "output_tokens": 37,
    "total_tokens": 13443,
    "provider_total_tokens": 13443,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 681
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3625287670001853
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
            "toolUseId": "tooluse_fo2BGEUefwN8WTukRsbErk",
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
        "inputTokens": 681,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 681,
    "cacheWriteInputTokens": 681,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 13443
  },
  "metrics": {
    "latencyMs": 918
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
          "toolUseId": "tooluse_fo2BGEUefwN8WTukRsbErk",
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
          "toolUseId": "tooluse_fo2BGEUefwN8WTukRsbErk",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-ROADS",
                    "title": "طلب إصدار تصريح أعمال طرق",
                    "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                    "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      372
                    ]
                  },
                  {
                    "document_id": "SA-MOMAH-SIDEWALKS",
                    "title": "طلب إصدار تصريح أعمال أرصفة",
                    "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                    "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      370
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
    "input_tokens": 13819,
    "output_tokens": 81,
    "total_tokens": 13900,
    "provider_total_tokens": 13900,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13403,
    "cache_write_input_tokens": 415
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7163896820002265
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
              "document_id": "SA-MOMAH-ROADS",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_vw2Lnq9FYsdl14RGvGGPKU",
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
        "inputTokens": 415,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13403,
    "cacheReadInputTokens": 13403,
    "cacheWriteInputTokenCount": 415,
    "cacheWriteInputTokens": 415,
    "inputTokens": 1,
    "outputTokens": 81,
    "serverToolUsage": {},
    "totalTokens": 13900
  },
  "metrics": {
    "latencyMs": 1192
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
            "document_id": "SA-MOMAH-ROADS",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_vw2Lnq9FYsdl14RGvGGPKU",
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
          "toolUseId": "tooluse_vw2Lnq9FYsdl14RGvGGPKU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq#main-content>"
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
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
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
                    "text": "English <https://momah.gov.sa/en/e-services/issue-roads-work-permit>"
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
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 115,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 117,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 118,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح أعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد"
                  },
                  {
                    "line": 119,
                    "text": "الرسوم وإصدار التصريح. وتشمل أعمال إنشاء الطرق وأعمال صيانة الطرق،وبعد إغلاق التصريح، تطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح، وفق المدد والضوابط"
                  },
                  {
                    "line": 120,
                    "text": "المعتمدة."
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 18032,
    "output_tokens": 100,
    "total_tokens": 18132,
    "provider_total_tokens": 18132,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13818,
    "cache_write_input_tokens": 4213
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8519539849994544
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
              "document_id": "SA-MOMAH-ROADS",
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_AbVAu2yOmhabEmLliniH4U",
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
        "inputTokens": 4213,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13818,
    "cacheReadInputTokens": 13818,
    "cacheWriteInputTokenCount": 4213,
    "cacheWriteInputTokens": 4213,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 18132
  },
  "metrics": {
    "latencyMs": 1525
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
            "document_id": "SA-MOMAH-ROADS",
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_AbVAu2yOmhabEmLliniH4U",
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
          "toolUseId": "tooluse_AbVAu2yOmhabEmLliniH4U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/ar/about-balady/policy/%D8%A7%D8%AA%D9%81%D8%A7%D9%82%D9%8A%D8%A9-%D9%85%D8%B3%D8%AA%D9%88%D9%89-%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 125,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 129,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 131,
                    "text": "طباعة"
                  },
                  {
                    "line": 132,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 133,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 134,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 135,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 136,
                    "text": "من قائمة الخدمات طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 137,
                    "text": "يتم استعراض بيانات مقدم الطلب"
                  },
                  {
                    "line": 138,
                    "text": "ادخل بيانات المشروع"
                  },
                  {
                    "line": 139,
                    "text": "إرفاق أو رسم مسارات العمل"
                  },
                  {
                    "line": 140,
                    "text": "ادخل بيانات خطة العمل"
                  },
                  {
                    "line": 141,
                    "text": "ادخل بيانات فريق العمل (المشرف/ الاستشاري/المقاول)"
                  },
                  {
                    "line": 142,
                    "text": "ادخل المرفقات المطلوبة"
                  },
                  {
                    "line": 143,
                    "text": "الإقرار بالموافقة على الشروط"
                  },
                  {
                    "line": 144,
                    "text": "إرسال الطلب للاعتماد"
                  },
                  {
                    "line": 145,
                    "text": "يمكن متابعة الطلب من خلال خدمة طلباتي"
                  },
                  {
                    "line": 146,
                    "text": "بعد الموافقة على الطلب يتم سداد الرسوم ، تصبح حالة الطلب:(تم إصدار التصريح)"
                  },
                  {
                    "line": 147,
                    "text": "لطباعة التصريح ، ابحث برقم التصريح في قائمة(تصاريح الحفريات )"
                  },
                  {
                    "line": 148,
                    "text": "There are no service channels listed for this service."
                  },
                  {
                    "line": 149,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 150,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 151,
                    "text": "تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا."
                  },
                  {
                    "line": 152,
                    "text": "تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون/استشاريون/مشرفون)."
                  },
                  {
                    "line": 153,
                    "text": "قبل إضافة فريق العمل على الطلب يجب استيفاء الآتي:"
                  },
                  {
                    "line": 154,
                    "text": "سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال."
                  },
                  {
                    "line": 155,
                    "text": "سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين."
                  },
                  {
                    "line": 156,
                    "text": "تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل."
                  },
                  {
                    "line": 157,
                    "text": "توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان."
                  },
                  {
                    "line": 158,
                    "text": "تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)."
                  },
                  {
                    "line": 159,
                    "text": "تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري."
                  },
                  {
                    "line": 160,
                    "text": "تجهيز خطة التحكم المروري عند الحاجة لإغلاق شارع وفق الدليل المعتمد."
                  },
                  {
                    "line": 161,
                    "text": "تقديم الطلب قبل موعد التنفيذ بمدة كافية للتنسيق والاعتمادات."
                  },
                  {
                    "line": 162,
                    "text": "مراجعة الطلب واعتماد صحة البيانات قبل الإرسال."
                  },
                  {
                    "line": 163,
                    "text": "الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول (رابط الدليل)"
                  },
                  {
                    "line": 164,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 165,
                    "text": "متطلبات واشتراطات الخدمة <https://www.balady.gov.sa/ar/node/10937>"
                  },
                  {
                    "line": 166,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 167,
                    "text": "المنشآت"
                  },
                  {
                    "line": 168,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 169,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 170,
                    "text": "1 - 2 أيام"
                  },
                  {
                    "line": 171,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 172,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "23/04/2026"
                  },
                  {
                    "line": 174,
                    "text": "المنتج"
                  },
                  {
                    "line": 175,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 176,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 177,
                    "text": "عربي, إنجليزي"
                  },
                  {
                    "line": 178,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 179,
                    "text": "حاسبة الرسوم <https://apps.balady.gov.sa/Eservices/FeesCalculator>"
                  },
                  {
                    "line": 180,
                    "text": "رسائل نصية قصيرة"
                  },
                  {
                    "line": 181,
                    "text": "متوفّر"
                  },
                  {
                    "line": 182,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 183,
                    "text": "[image: Mada] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mada.svg"
                  },
                  {
                    "line": 184,
                    "text": "[image: Mastercard] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mastercard.svg"
                  },
                  {
                    "line": 185,
                    "text": "[image: Payment method icon] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon.svg"
                  },
                  {
                    "line": 186,
                    "text": "[image: Payment method icon (1)] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon%20(1).svg"
                  },
                  {
                    "line": 187,
                    "text": "[image: Sadad] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Sadad.svg"
                  },
                  {
                    "line": 188,
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/25245/guide>"
                  },
                  {
                    "line": 189,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 190,
                    "text": "الهاتف"
                  },
                  {
                    "line": 191,
                    "text": "199040 <tel:199040>"
                  },
                  {
                    "line": 192,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 193,
                    "text": "infocs@momah.gov.sa <mailto:infocs@momah.gov.sa>"
                  },
                  {
                    "line": 194,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 195,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 196,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 197,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 198,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 199,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 200,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 201,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 202,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 203,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 204,
                    "text": "[image: google-play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 205,
                    "text": "[image: apple-store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/us/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 206,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 207,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 208,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 209,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 210,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 211,
                    "text": "تجديد رخصة تشغيل أبراج الاتصالات"
                  },
                  {
                    "line": 212,
                    "text": "تمكن هذه الخدمة مقدمي خدمات الاتصالات من تقديم طلب تجديد رخصة تشغيل أبراج اتصالات."
                  },
                  {
                    "line": 213,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 214,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tjdyd-rkhst-tshghyl-abraj>ابدأ الخدمة"
                  },
                  {
                    "line": 215,
                    "text": "<https://balady.gov.sa/ar/services/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D8%A3%D8%A8%D8%B1%D8%A7%D8%AC-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA>"
                  },
                  {
                    "line": 216,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 217,
                    "text": "طلب الاستفادة من خدمة الإسكان التنموي"
                  },
                  {
                    "line": 218,
                    "text": "تتيح الخدمة للمستفيدين المستوفين لمتطلبات الاستحقاق تقديم طلب الاستفادة من الإسكان التنموي عبر منصة…"
                  },
                  {
                    "line": 219,
                    "text": "الإسكان التنمويإلكتروني"
                  },
                  {
                    "line": 220,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-alastfadt-mn-khdmt-alaskan>ابدأ الخدمة <https://sakani.sa/services/tanmwy>"
                  },
                  {
                    "line": 221,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 222,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 223,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 224,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 225,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft>ابدأ الخدمة"
                  },
                  {
                    "line": 226,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 227,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 228,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 229,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 230,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 231,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq>ابدأ الخدمة"
                  },
                  {
                    "line": 232,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 233,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 234,
                    "text": "إصدار شهادة إثبات سكن جماعي للأفراد"
                  },
                  {
                    "line": 235,
                    "text": "خدمة إلكترونية تتيح إثبات العلاقة الإيجارية للمنشآت المستأجرة لوحدات سكنية لتسكين عمالتها داخل…"
                  },
                  {
                    "line": 236,
                    "text": "خدمات السكن الجماعي للأفرادإلكتروني"
                  },
                  {
                    "line": 237,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-athbat-skn-jmay>ابدأ الخدمة"
                  },
                  {
                    "line": 238,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D8%A5%D8%AB%D8%A8%D8%A7%D8%AA-%D8%B3%D9%83%D9%86-%D8%AC%D9%85%D8%A7%D8%B9%D9%8A-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF>"
                  },
                  {
                    "line": 239,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 240,
                    "text": "الدليل الذكي"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 23436,
    "output_tokens": 100,
    "total_tokens": 23536,
    "provider_total_tokens": 23536,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18031,
    "cache_write_input_tokens": 5404
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8543435129995487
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
              "document_id": "SA-MOMAH-ROADS",
              "max_lines": 120,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_U83jgvJTHSQHlGCfFyAPkF",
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
        "inputTokens": 5404,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18031,
    "cacheReadInputTokens": 18031,
    "cacheWriteInputTokenCount": 5404,
    "cacheWriteInputTokens": 5404,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 23536
  },
  "metrics": {
    "latencyMs": 2376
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
            "document_id": "SA-MOMAH-ROADS",
            "max_lines": 120,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_U83jgvJTHSQHlGCfFyAPkF",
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
          "toolUseId": "tooluse_U83jgvJTHSQHlGCfFyAPkF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "خدمة الكترونية تقدم في منصة بلدي تمكن المستفيد من الاستعلام والاطلاع على الخدمات التجارية…"
                  },
                  {
                    "line": 242,
                    "text": "الدليل الذكيإلكتروني"
                  },
                  {
                    "line": 243,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aldlyl-aldhky>ابدأ الخدمة <https://www.balady.gov.sa/ar/services/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B0%D9%83%D9%8A>"
                  },
                  {
                    "line": 244,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 245,
                    "text": "اصدار شهادة اشغال مكون بناء"
                  },
                  {
                    "line": 246,
                    "text": "-"
                  },
                  {
                    "line": 247,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 248,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-ashghal-mkwn-bna>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/21452>"
                  },
                  {
                    "line": 249,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 250,
                    "text": "بيع أو تطوير الأراضي"
                  },
                  {
                    "line": 251,
                    "text": "تتيح الخدمة تسجيل اهتمامه بعرض أرض خاضعة للفوترة للبيع عبر القنوات المعتمدة، أو دراسة فرص تطويرها…"
                  },
                  {
                    "line": 252,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 253,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aw-ttwyr-alarady>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 254,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 255,
                    "text": "اعتماد المخططات التهذيبية"
                  },
                  {
                    "line": 256,
                    "text": "-"
                  },
                  {
                    "line": 257,
                    "text": "اعتماد المخططات الخاصةإلكتروني"
                  },
                  {
                    "line": 258,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/atmad-almkhttat-althdhybyt>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/20547>"
                  },
                  {
                    "line": 259,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 260,
                    "text": "الاستعلام عن قبر متوفى"
                  },
                  {
                    "line": 261,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تهدف إلى الاستعلام عن موقع قبر متوفى عن طريق البحث باسم المتوفى،…"
                  },
                  {
                    "line": 262,
                    "text": "إكرام الموتىإلكتروني"
                  },
                  {
                    "line": 263,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/alastlam-n-qbr-mtwfy>ابدأ الخدمة"
                  },
                  {
                    "line": 264,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%82%D8%A8%D8%B1-%D9%85%D8%AA%D9%88%D9%81%D9%8A>"
                  },
                  {
                    "line": 265,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 266,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 267,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 268,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 269,
                    "text": "تم تقييم هذه الخدمة بمتوسط 100."
                  },
                  {
                    "line": 270,
                    "text": "1تقييم"
                  },
                  {
                    "line": 271,
                    "text": "<table>"
                  },
                  {
                    "line": 272,
                    "text": "<tr><td>0 25 50 75 100 100 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 100. 1تقييم</td></tr>"
                  },
                  {
                    "line": 273,
                    "text": "</table>"
                  },
                  {
                    "line": 274,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 275,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 276,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 277,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 278,
                    "text": "إغلاق"
                  },
                  {
                    "line": 279,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 280,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 281,
                    "text": "تم تقييم هذه الخدمة بمتوسط 100."
                  },
                  {
                    "line": 282,
                    "text": "1تقييم"
                  },
                  {
                    "line": 283,
                    "text": "<table>"
                  },
                  {
                    "line": 284,
                    "text": "<tr><td>0 25 50 75 100 100 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 100. 1تقييم</td></tr>"
                  },
                  {
                    "line": 285,
                    "text": "</table>"
                  },
                  {
                    "line": 286,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 287,
                    "text": "إرسال"
                  },
                  {
                    "line": 288,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 289,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 290,
                    "text": "25/06/2026 - 13:44"
                  },
                  {
                    "line": 291,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 292,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 293,
                    "text": "yes نعم"
                  },
                  {
                    "line": 294,
                    "text": "no لا"
                  },
                  {
                    "line": 295,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 296,
                    "text": "Close X"
                  },
                  {
                    "line": 297,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 298,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 299,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 300,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 301,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 302,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 303,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 304,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 305,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 306,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 307,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 308,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 309,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 310,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 311,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 312,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 313,
                    "text": "انا"
                  },
                  {
                    "line": 314,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 315,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 316,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 317,
                    "text": "تعليق"
                  },
                  {
                    "line": 318,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 319,
                    "text": "تعليق"
                  },
                  {
                    "line": 320,
                    "text": "إرسال"
                  },
                  {
                    "line": 321,
                    "text": "إغلاق"
                  },
                  {
                    "line": 322,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 323,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 324,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 325,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 326,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 327,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 328,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 329,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 330,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 331,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 332,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 333,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 334,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 335,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 336,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 337,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 338,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 339,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 340,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 341,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 342,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 343,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 344,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 345,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 346,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 347,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 348,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 349,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 350,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 351,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 352,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 353,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 354,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 355,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 356,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 357,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 358,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 359,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 360,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 27939,
    "output_tokens": 129,
    "total_tokens": 28068,
    "provider_total_tokens": 28068,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23435,
    "cache_write_input_tokens": 4503
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2707560970002305
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ بطاقة الأرصفة للمقارنة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-MOMAH-SIDEWALKS",
              "max_lines": 120,
              "start_line": 115
            },
            "name": "read_document",
            "toolUseId": "tooluse_YSLo0HvhzM2iFlWkQPSCC5",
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
        "inputTokens": 4503,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23435,
    "cacheReadInputTokens": 23435,
    "cacheWriteInputTokenCount": 4503,
    "cacheWriteInputTokens": 4503,
    "inputTokens": 1,
    "outputTokens": 129,
    "serverToolUsage": {},
    "totalTokens": 28068
  },
  "metrics": {
    "latencyMs": 1878
  }
}
```

### Model text, verbatim

الآن أقرأ بطاقة الأرصفة للمقارنة:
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
        "text": "الآن أقرأ بطاقة الأرصفة للمقارنة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-SIDEWALKS",
            "max_lines": 120,
            "start_line": 115
          },
          "name": "read_document",
          "toolUseId": "tooluse_YSLo0HvhzM2iFlWkQPSCC5",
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
          "toolUseId": "tooluse_YSLo0HvhzM2iFlWkQPSCC5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-SIDEWALKS",
                  "title": "طلب إصدار تصريح أعمال أرصفة",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                  "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    370
                  ]
                },
                "page": 1,
                "total_lines": 370,
                "start_line": 115,
                "end_line": 234,
                "next_line": 235,
                "lines": [
                  {
                    "line": 115,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة"
                  },
                  {
                    "line": 117,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 118,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 119,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح لتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية"
                  },
                  {
                    "line": 120,
                    "text": "واعتمادها ثم سداد الرسوم وإصدار التصريح. وتشمل أربع فئات: إنشاء الأرصفة، صيانة الأرصفة، أنسنة الأرصفة، والرصف بالأحجار."
                  },
                  {
                    "line": 121,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/sites/default/files/service/dlyl%20almstkhdm%20lkhdmt%20asdar%20tsryh%20a%60mal%20arsft%20-%20almstfyd_0.pdf>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 125,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 129,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 131,
                    "text": "طباعة"
                  },
                  {
                    "line": 132,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 133,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 134,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 135,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 136,
                    "text": "من قائمة الخدمات طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 137,
                    "text": "يتم استعراض بيانات مقدم الطلب"
                  },
                  {
                    "line": 138,
                    "text": "ادخل بيانات المشروع"
                  },
                  {
                    "line": 139,
                    "text": "إرفاق أو رسم مسارات العمل"
                  },
                  {
                    "line": 140,
                    "text": "ادخل بيانات خطة العمل"
                  },
                  {
                    "line": 141,
                    "text": "ادخل بيانات فريق العمل (المشرف/ الاستشاري/المقاول)"
                  },
                  {
                    "line": 142,
                    "text": "ادخل المرفقات المطلوبة"
                  },
                  {
                    "line": 143,
                    "text": "الإقرار بالموافقة على الشروط"
                  },
                  {
                    "line": 144,
                    "text": "إرسال الطلب للاعتماد"
                  },
                  {
                    "line": 145,
                    "text": "يمكن متابعة الطلب من خلال خدمة طلباتي"
                  },
                  {
                    "line": 146,
                    "text": "بعد الموافقة على الطلب يتم سداد الرسوم ، تصبح حالة الطلب:(تم إصدار التصريح)"
                  },
                  {
                    "line": 147,
                    "text": "لطباعة التصريح ، ابحث برقم التصريح في قائمة(تصاريح الحفريات )"
                  },
                  {
                    "line": 148,
                    "text": "There are no service channels listed for this service."
                  },
                  {
                    "line": 149,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 150,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 151,
                    "text": "تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا."
                  },
                  {
                    "line": 152,
                    "text": "تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون/استشاريون/مشرفون)."
                  },
                  {
                    "line": 153,
                    "text": "قبل إضافة فريق العمل على الطلب يجب استيفاء الآتي:"
                  },
                  {
                    "line": 154,
                    "text": "سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال."
                  },
                  {
                    "line": 155,
                    "text": "سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين."
                  },
                  {
                    "line": 156,
                    "text": "تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل."
                  },
                  {
                    "line": 157,
                    "text": "توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان."
                  },
                  {
                    "line": 158,
                    "text": "تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)."
                  },
                  {
                    "line": 159,
                    "text": "تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري."
                  },
                  {
                    "line": 160,
                    "text": "تجهيز خطة التحكم المروري عند الحاجة لإغلاق شارع وفق الدليل المعتمد."
                  },
                  {
                    "line": 161,
                    "text": "تقديم الطلب قبل موعد التنفيذ بمدة كافية للتنسيق والاعتمادات."
                  },
                  {
                    "line": 162,
                    "text": "مراجعة الطلب واعتماد صحة البيانات قبل الإرسال."
                  },
                  {
                    "line": 163,
                    "text": "الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول (رابط الدليل)"
                  },
                  {
                    "line": 164,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 165,
                    "text": "متطلبات واشتراطات الخدمة <https://www.balady.gov.sa/ar/node/10937>"
                  },
                  {
                    "line": 166,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 167,
                    "text": "المنشآت"
                  },
                  {
                    "line": 168,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 169,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 170,
                    "text": "1 - 2 أيام"
                  },
                  {
                    "line": 171,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 172,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "21/05/2026"
                  },
                  {
                    "line": 174,
                    "text": "المنتج"
                  },
                  {
                    "line": 175,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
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
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/25281/guide>"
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33434,
    "output_tokens": 67,
    "total_tokens": 33501,
    "provider_total_tokens": 33501,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27938,
    "cache_write_input_tokens": 5495
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9549968739993346
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع البيانات اللازمة. أنشئ الملفين:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_e8WcthCY3SWRFhSrLwmemA",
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
    "cacheReadInputTokenCount": 27938,
    "cacheReadInputTokens": 27938,
    "cacheWriteInputTokenCount": 5495,
    "cacheWriteInputTokens": 5495,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 33501
  },
  "metrics": {
    "latencyMs": 1404
  }
}
```

### Model text, verbatim

الآن لديّ جميع البيانات اللازمة. أنشئ الملفين:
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
        "text": "الآن لديّ جميع البيانات اللازمة. أنشئ الملفين:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_e8WcthCY3SWRFhSrLwmemA",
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
          "toolUseId": "tooluse_e8WcthCY3SWRFhSrLwmemA",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33529,
    "output_tokens": 5880,
    "total_tokens": 39409,
    "provider_total_tokens": 39409,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33433,
    "cache_write_input_tokens": 95
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.610877572999925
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
              "request_id": "roads-permit-workflow-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"scope\": \"roads\",\n  \"work_types\": [\n    \"إنشاء الطرق\",\n    \"صيانة الطرق\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف فريق العمل (مقاولون مصنّفون / استشاريون / مشرفون) لدى مكاتب التنسيق في الأمانات\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان السجل التجاري طوال مدة الأعمال\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان شهادة تصنيف مقدمي خدمات المدن\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"إتمام التأهيل الداخلي لدى الأمانة ضمن نطاق العمل\",\n      \"requires\": [\"N03\", \"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة التحكم المروري (مشروطة: عند الحاجة لإغلاق شارع وفق الدليل المعتمد — road_closure = null)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تقديم الطلب عبر منصة بلدي: اختيار الخدمة من القائمة ← استعراض بيانات مقدم الطلب ← إدخال بيانات المشروع\",\n      \"requires\": [\"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات العمل على المنصة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"رفع المرفقات المطلوبة\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط وإرسال الطلب للاعتماد\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مكتب تنسيق البنية التحتية / الأمانة\",\n      \"action\": \"مراجعة الطلب وتنسيق اعتماد الجهات المعنية (SLA: 1-2 أيام)\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"متابعة حالة الطلب عبر خدمة (طلباتي)\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد الرسوم بعد الموافقة على الطلب (حاسبة الرسوم على بلدي)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إصدار التصريح وتغيير الحالة إلى (تم إصدار التصريح)\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث عن رقمه في قائمة (تصاريح الحفريات)\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تنفيذ أعمال الطريق ضمن النطاق المكاني والزمني المعتمد في التصريح\",\n      \"requires\": [\"N20\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N22\",\n      \"actor\": \"الأمانة / الجهة المعنية\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة وفق المدد والضوابط المعتمدة\",\n      \"requires\": [\"N21\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"road_closure = true\",\n    \"required_node\": \"N09\",\n    \"note\": \"خطة التحكم المروري مطلوبة فقط عند وجود إغلاق شارع؛ قرار الإغلاق غير محدد حاليًا (road_closure = null)\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة متطلبات تصريح أعمال طرق\n\n> **المصدر:** بطاقة خدمة \"طلب إصدار تصريح أعمال طرق\" — وزارة البلديات والإسكان (SA-MOMAH-ROADS)  \n> **المنصة:** بلدي | **وقت التنفيذ المعلن:** 1–2 أيام | **الخدمة ذاتية:** 24/7\n\n---\n\n## 1. نطاق الخدمة\n\nخدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح\nأعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح.\n\n**أنواع الأعمال المغطاة:**\n- إنشاء الطرق\n- صيانة الطرق\n\n*(مصدر: SA-MOMAH-ROADS#p1:L118-L120)*\n\n---\n\n## 2. متطلبات الفريق\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء جميع الآتي:\n\n| # | المتطلب | الجهة المسؤولة |\n|---|---------|----------------|\n| 1 | تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا | ممثل الجهة |\n| 2 | تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) | ممثل الجهة |\n| 3 | سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال | المقاول / الاستشاري |\n| 4 | سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين | المقاول / الاستشاري |\n| 5 | تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل | المقاول / الاستشاري |\n| 6 | توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان | ممثل الجهة |\n\n**تكوين الفريق المدخَل في الطلب:** المشرف + الاستشاري + المقاول  \n*(مصدر: SA-MOMAH-ROADS#p1:L151-L157)*\n\n> ⚠️ **مدخل غير متوفر:** بيانات الفريق (team = null). يجب تجهيز الأدلة على استيفاء البنود 1–6 أعلاه قبل التقديم.\n\n---\n\n## 3. متطلبات المخططات والوثائق\n\n| # | الوثيقة / المخطط | الحالة |\n|---|------------------|--------|\n| 1 | المخططات الجغرافية لمسارات الأعمال (Shape File) | **مطلوب دائمًا** |\n| 2 | خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري | **مطلوب دائمًا** |\n| 3 | خطة التحكم المروري (عند الحاجة لإغلاق شارع وفق الدليل المعتمد) | **مشروط — راجع القسم 4** |\n\n**مرجع الدليل:** الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول  \n*(مصدر: SA-MOMAH-ROADS#p1:L158-L163)*\n\n---\n\n## 4. الشروط التابعة لنوع العمل وقرار إغلاق الشارع\n\n### 4.1 خطة التحكم المروري (مشروطة)\n\n> **الشرط:** تجهيز خطة التحكم المروري **مطلوب فقط عند الحاجة لإغلاق شارع** وفق الدليل المعتمد.\n\n| الحالة | الإجراء المطلوب |\n|--------|----------------|\n| إغلاق شارع = **نعم** | إعداد خطة التحكم المروري الكاملة (N09) قبل تقديم الطلب |\n| إغلاق شارع = **لا** | لا تُشترط خطة التحكم المروري |\n| إغلاق شارع = **غير محدد (null)** ← الوضع الراهن | يجب تحديد القرار أولًا قبل استكمال التجهيز |\n\n*(مصدر: SA-MOMAH-ROADS#p1:L160-L160)*\n\n### 4.2 أنواع الأعمال وأثرها\n\n- **إنشاء الطرق:** يُرجَّح احتمال إغلاق شارع بنسبة أعلى → يُنصح بمراجعة ضرورة خطة التحكم المروري مبكرًا.\n- **صيانة الطرق:** قد تُنجَز دون إغلاق كامل حسب طبيعة الموقع.\n\n> الوثيقة لا تحدد اشتراطات مختلفة لكل نوع بشكل صريح؛ الاشتراطات الواردة في القسم 3 تنطبق على كلا النوعين.\n\n### 4.3 إجراءات الحماية بعد الإغلاق\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الطرق المتأثرة ضمن نطاق التصريح\nوفق المدد والضوابط المعتمدة.  \n*(مصدر: SA-MOMAH-ROADS#p1:L119-L120)*\n\n---\n\n## 5. خطوات التقديم\n\n1. اختيار الخدمة من قائمة بلدي\n2. استعراض بيانات مقدم الطلب\n3. إدخال بيانات المشروع\n4. إرفاق أو رسم مسارات العمل\n5. إدخال بيانات خطة العمل\n6. إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\n7. رفع المرفقات المطلوبة\n8. الإقرار بالموافقة على الشروط\n9. إرسال الطلب للاعتماد\n10. متابعة الطلب عبر (طلباتي)\n11. سداد الرسوم بعد الموافقة\n12. طباعة التصريح من قائمة (تصاريح الحفريات)\n\n*(مصدر: SA-MOMAH-ROADS#p1:L136-L147)*\n\n---\n\n## 6. الرسوم والدفع\n\n- **قيمة الرسوم:** غير محددة في البطاقة — تُحسب عبر **حاسبة الرسوم** على منصة بلدي:  \n  `https://apps.balady.gov.sa/Eservices/FeesCalculator`\n- **قنوات الدفع:** مدى، Mastercard، سداد، وقنوات أخرى\n- **fee_amount = null** في workflow.json لأن الرسوم تتوقف على بيانات المشروع غير المتوفرة.\n\n*(مصدر: SA-MOMAH-ROADS#p1:L178-L187)*\n\n---\n\n## 7. المدخلات المجهولة (unknown_inputs)\n\n| المفتاح | القيمة | الإجراء المطلوب |\n|---------|--------|----------------|\n| project | null | تحديد بيانات المشروع (الاسم، الموقع، النطاق المكاني والزمني) |\n| dates | null | تحديد تواريخ بدء وانتهاء الأعمال لضمان التقديم المبكر |\n| team | null | استيفاء متطلبات الفريق الواردة في القسم 2 |\n| road_closure | null | تحديد ما إذا كان العمل يستلزم إغلاق شارع (يؤثر على N09) |\n\n> ملاحظة: يجب التقديم **قبل موعد التنفيذ بمدة كافية** للتنسيق والاعتمادات.  \n*(مصدر: SA-MOMAH-ROADS#p1:L161-L162)*\n\n---\n\n## 8. جهات الدعم والتواصل\n\n- **هاتف بلدي:** 199040\n- **البريد الإلكتروني:** infocs@momah.gov.sa\n- **أوقات العمل:** 8:00 ص – 10:00 م على مدار الأسبوع\n- **الخدمات الذاتية:** 24/7\n- **زمن الاستجابة:** 24 ساعة\n\n*(مصدر: SA-MOMAH-ROADS#p1:L190-L199)*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0dXUuVRxWybEfIf3PX5cmP",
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
        "inputTokens": 95,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33433,
    "cacheReadInputTokens": 33433,
    "cacheWriteInputTokenCount": 95,
    "cacheWriteInputTokens": 95,
    "inputTokens": 1,
    "outputTokens": 5880,
    "serverToolUsage": {},
    "totalTokens": 39409
  },
  "metrics": {
    "latencyMs": 45991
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
            "request_id": "roads-permit-workflow-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"scope\": \"roads\",\n  \"work_types\": [\n    \"إنشاء الطرق\",\n    \"صيانة الطرق\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف فريق العمل (مقاولون مصنّفون / استشاريون / مشرفون) لدى مكاتب التنسيق في الأمانات\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان السجل التجاري طوال مدة الأعمال\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان شهادة تصنيف مقدمي خدمات المدن\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"إتمام التأهيل الداخلي لدى الأمانة ضمن نطاق العمل\",\n      \"requires\": [\"N03\", \"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة التحكم المروري (مشروطة: عند الحاجة لإغلاق شارع وفق الدليل المعتمد — road_closure = null)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تقديم الطلب عبر منصة بلدي: اختيار الخدمة من القائمة ← استعراض بيانات مقدم الطلب ← إدخال بيانات المشروع\",\n      \"requires\": [\"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات العمل على المنصة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"رفع المرفقات المطلوبة\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط وإرسال الطلب للاعتماد\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مكتب تنسيق البنية التحتية / الأمانة\",\n      \"action\": \"مراجعة الطلب وتنسيق اعتماد الجهات المعنية (SLA: 1-2 أيام)\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"متابعة حالة الطلب عبر خدمة (طلباتي)\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد الرسوم بعد الموافقة على الطلب (حاسبة الرسوم على بلدي)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إصدار التصريح وتغيير الحالة إلى (تم إصدار التصريح)\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث عن رقمه في قائمة (تصاريح الحفريات)\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تنفيذ أعمال الطريق ضمن النطاق المكاني والزمني المعتمد في التصريح\",\n      \"requires\": [\"N20\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N22\",\n      \"actor\": \"الأمانة / الجهة المعنية\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة وفق المدد والضوابط المعتمدة\",\n      \"requires\": [\"N21\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"road_closure = true\",\n    \"required_node\": \"N09\",\n    \"note\": \"خطة التحكم المروري مطلوبة فقط عند وجود إغلاق شارع؛ قرار الإغلاق غير محدد حاليًا (road_closure = null)\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة متطلبات تصريح أعمال طرق\n\n> **المصدر:** بطاقة خدمة \"طلب إصدار تصريح أعمال طرق\" — وزارة البلديات والإسكان (SA-MOMAH-ROADS)  \n> **المنصة:** بلدي | **وقت التنفيذ المعلن:** 1–2 أيام | **الخدمة ذاتية:** 24/7\n\n---\n\n## 1. نطاق الخدمة\n\nخدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح\nأعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح.\n\n**أنواع الأعمال المغطاة:**\n- إنشاء الطرق\n- صيانة الطرق\n\n*(مصدر: SA-MOMAH-ROADS#p1:L118-L120)*\n\n---\n\n## 2. متطلبات الفريق\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء جميع الآتي:\n\n| # | المتطلب | الجهة المسؤولة |\n|---|---------|----------------|\n| 1 | تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا | ممثل الجهة |\n| 2 | تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) | ممثل الجهة |\n| 3 | سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال | المقاول / الاستشاري |\n| 4 | سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين | المقاول / الاستشاري |\n| 5 | تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل | المقاول / الاستشاري |\n| 6 | توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان | ممثل الجهة |\n\n**تكوين الفريق المدخَل في الطلب:** المشرف + الاستشاري + المقاول  \n*(مصدر: SA-MOMAH-ROADS#p1:L151-L157)*\n\n> ⚠️ **مدخل غير متوفر:** بيانات الفريق (team = null). يجب تجهيز الأدلة على استيفاء البنود 1–6 أعلاه قبل التقديم.\n\n---\n\n## 3. متطلبات المخططات والوثائق\n\n| # | الوثيقة / المخطط | الحالة |\n|---|------------------|--------|\n| 1 | المخططات الجغرافية لمسارات الأعمال (Shape File) | **مطلوب دائمًا** |\n| 2 | خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري | **مطلوب دائمًا** |\n| 3 | خطة التحكم المروري (عند الحاجة لإغلاق شارع وفق الدليل المعتمد) | **مشروط — راجع القسم 4** |\n\n**مرجع الدليل:** الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول  \n*(مصدر: SA-MOMAH-ROADS#p1:L158-L163)*\n\n---\n\n## 4. الشروط التابعة لنوع العمل وقرار إغلاق الشارع\n\n### 4.1 خطة التحكم المروري (مشروطة)\n\n> **الشرط:** تجهيز خطة التحكم المروري **مطلوب فقط عند الحاجة لإغلاق شارع** وفق الدليل المعتمد.\n\n| الحالة | الإجراء المطلوب |\n|--------|----------------|\n| إغلاق شارع = **نعم** | إعداد خطة التحكم المروري الكاملة (N09) قبل تقديم الطلب |\n| إغلاق شارع = **لا** | لا تُشترط خطة التحكم المروري |\n| إغلاق شارع = **غير محدد (null)** ← الوضع الراهن | يجب تحديد القرار أولًا قبل استكمال التجهيز |\n\n*(مصدر: SA-MOMAH-ROADS#p1:L160-L160)*\n\n### 4.2 أنواع الأعمال وأثرها\n\n- **إنشاء الطرق:** يُرجَّح احتمال إغلاق شارع بنسبة أعلى → يُنصح بمراجعة ضرورة خطة التحكم المروري مبكرًا.\n- **صيانة الطرق:** قد تُنجَز دون إغلاق كامل حسب طبيعة الموقع.\n\n> الوثيقة لا تحدد اشتراطات مختلفة لكل نوع بشكل صريح؛ الاشتراطات الواردة في القسم 3 تنطبق على كلا النوعين.\n\n### 4.3 إجراءات الحماية بعد الإغلاق\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الطرق المتأثرة ضمن نطاق التصريح\nوفق المدد والضوابط المعتمدة.  \n*(مصدر: SA-MOMAH-ROADS#p1:L119-L120)*\n\n---\n\n## 5. خطوات التقديم\n\n1. اختيار الخدمة من قائمة بلدي\n2. استعراض بيانات مقدم الطلب\n3. إدخال بيانات المشروع\n4. إرفاق أو رسم مسارات العمل\n5. إدخال بيانات خطة العمل\n6. إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\n7. رفع المرفقات المطلوبة\n8. الإقرار بالموافقة على الشروط\n9. إرسال الطلب للاعتماد\n10. متابعة الطلب عبر (طلباتي)\n11. سداد الرسوم بعد الموافقة\n12. طباعة التصريح من قائمة (تصاريح الحفريات)\n\n*(مصدر: SA-MOMAH-ROADS#p1:L136-L147)*\n\n---\n\n## 6. الرسوم والدفع\n\n- **قيمة الرسوم:** غير محددة في البطاقة — تُحسب عبر **حاسبة الرسوم** على منصة بلدي:  \n  `https://apps.balady.gov.sa/Eservices/FeesCalculator`\n- **قنوات الدفع:** مدى، Mastercard، سداد، وقنوات أخرى\n- **fee_amount = null** في workflow.json لأن الرسوم تتوقف على بيانات المشروع غير المتوفرة.\n\n*(مصدر: SA-MOMAH-ROADS#p1:L178-L187)*\n\n---\n\n## 7. المدخلات المجهولة (unknown_inputs)\n\n| المفتاح | القيمة | الإجراء المطلوب |\n|---------|--------|----------------|\n| project | null | تحديد بيانات المشروع (الاسم، الموقع، النطاق المكاني والزمني) |\n| dates | null | تحديد تواريخ بدء وانتهاء الأعمال لضمان التقديم المبكر |\n| team | null | استيفاء متطلبات الفريق الواردة في القسم 2 |\n| road_closure | null | تحديد ما إذا كان العمل يستلزم إغلاق شارع (يؤثر على N09) |\n\n> ملاحظة: يجب التقديم **قبل موعد التنفيذ بمدة كافية** للتنسيق والاعتمادات.  \n*(مصدر: SA-MOMAH-ROADS#p1:L161-L162)*\n\n---\n\n## 8. جهات الدعم والتواصل\n\n- **هاتف بلدي:** 199040\n- **البريد الإلكتروني:** infocs@momah.gov.sa\n- **أوقات العمل:** 8:00 ص – 10:00 م على مدار الأسبوع\n- **الخدمات الذاتية:** 24/7\n- **زمن الاستجابة:** 24 ساعة\n\n*(مصدر: SA-MOMAH-ROADS#p1:L190-L199)*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0dXUuVRxWybEfIf3PX5cmP",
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
          "toolUseId": "tooluse_0dXUuVRxWybEfIf3PX5cmP",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "c3983465fe325e02b99c2269e9ad375fc76e74b78170ad5332ff81f52b7d2082",
                    "bytes": 7306
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "afa728c4363aa1f3183f47e6d43ed2c20f4563a5011ac609cd9c21941e699cac",
                    "bytes": 6388
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل النطاق: نريد خطة تصريح أعمال أرصفة بجميع فئاته المذكورة في البطاقة، بدلاً من أعمال الطرق. راجع ما يتغير وما يبقى من الاعتمادات والشروط والآثار بعد الإغلاق. أبقِ unknown_inputs كما هي ولا تنسب لنا مشروعاً أو اعتماداً."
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
    "input_tokens": 53808,
    "output_tokens": 103,
    "total_tokens": 53911,
    "provider_total_tokens": 53911,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 33528,
    "cache_write_input_tokens": 20277
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.054728447999878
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
              "document_id": "SA-MOMAH-SIDEWALKS",
              "start_line": 115,
              "max_lines": 60
            },
            "name": "read_document",
            "toolUseId": "tooluse_b1AR395EXHZczB5fTgdtFD",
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
        "inputTokens": 20277,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33528,
    "cacheReadInputTokens": 33528,
    "cacheWriteInputTokenCount": 20277,
    "cacheWriteInputTokens": 20277,
    "inputTokens": 3,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 53911
  },
  "metrics": {
    "latencyMs": 1670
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
            "document_id": "SA-MOMAH-SIDEWALKS",
            "start_line": 115,
            "max_lines": 60
          },
          "name": "read_document",
          "toolUseId": "tooluse_b1AR395EXHZczB5fTgdtFD",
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
          "toolUseId": "tooluse_b1AR395EXHZczB5fTgdtFD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-SIDEWALKS",
                  "title": "طلب إصدار تصريح أعمال أرصفة",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                  "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    370
                  ]
                },
                "page": 1,
                "total_lines": 370,
                "start_line": 115,
                "end_line": 174,
                "next_line": 175,
                "lines": [
                  {
                    "line": 115,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة"
                  },
                  {
                    "line": 117,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 118,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 119,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح لتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية"
                  },
                  {
                    "line": 120,
                    "text": "واعتمادها ثم سداد الرسوم وإصدار التصريح. وتشمل أربع فئات: إنشاء الأرصفة، صيانة الأرصفة، أنسنة الأرصفة، والرصف بالأحجار."
                  },
                  {
                    "line": 121,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/sites/default/files/service/dlyl%20almstkhdm%20lkhdmt%20asdar%20tsryh%20a%60mal%20arsft%20-%20almstfyd_0.pdf>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 125,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 129,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 131,
                    "text": "طباعة"
                  },
                  {
                    "line": 132,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 133,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 134,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 135,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 136,
                    "text": "من قائمة الخدمات طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 137,
                    "text": "يتم استعراض بيانات مقدم الطلب"
                  },
                  {
                    "line": 138,
                    "text": "ادخل بيانات المشروع"
                  },
                  {
                    "line": 139,
                    "text": "إرفاق أو رسم مسارات العمل"
                  },
                  {
                    "line": 140,
                    "text": "ادخل بيانات خطة العمل"
                  },
                  {
                    "line": 141,
                    "text": "ادخل بيانات فريق العمل (المشرف/ الاستشاري/المقاول)"
                  },
                  {
                    "line": 142,
                    "text": "ادخل المرفقات المطلوبة"
                  },
                  {
                    "line": 143,
                    "text": "الإقرار بالموافقة على الشروط"
                  },
                  {
                    "line": 144,
                    "text": "إرسال الطلب للاعتماد"
                  },
                  {
                    "line": 145,
                    "text": "يمكن متابعة الطلب من خلال خدمة طلباتي"
                  },
                  {
                    "line": 146,
                    "text": "بعد الموافقة على الطلب يتم سداد الرسوم ، تصبح حالة الطلب:(تم إصدار التصريح)"
                  },
                  {
                    "line": 147,
                    "text": "لطباعة التصريح ، ابحث برقم التصريح في قائمة(تصاريح الحفريات )"
                  },
                  {
                    "line": 148,
                    "text": "There are no service channels listed for this service."
                  },
                  {
                    "line": 149,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 150,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 151,
                    "text": "تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا."
                  },
                  {
                    "line": 152,
                    "text": "تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون/استشاريون/مشرفون)."
                  },
                  {
                    "line": 153,
                    "text": "قبل إضافة فريق العمل على الطلب يجب استيفاء الآتي:"
                  },
                  {
                    "line": 154,
                    "text": "سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال."
                  },
                  {
                    "line": 155,
                    "text": "سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين."
                  },
                  {
                    "line": 156,
                    "text": "تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل."
                  },
                  {
                    "line": 157,
                    "text": "توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان."
                  },
                  {
                    "line": 158,
                    "text": "تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)."
                  },
                  {
                    "line": 159,
                    "text": "تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري."
                  },
                  {
                    "line": 160,
                    "text": "تجهيز خطة التحكم المروري عند الحاجة لإغلاق شارع وفق الدليل المعتمد."
                  },
                  {
                    "line": 161,
                    "text": "تقديم الطلب قبل موعد التنفيذ بمدة كافية للتنسيق والاعتمادات."
                  },
                  {
                    "line": 162,
                    "text": "مراجعة الطلب واعتماد صحة البيانات قبل الإرسال."
                  },
                  {
                    "line": 163,
                    "text": "الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول (رابط الدليل)"
                  },
                  {
                    "line": 164,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 165,
                    "text": "متطلبات واشتراطات الخدمة <https://www.balady.gov.sa/ar/node/10937>"
                  },
                  {
                    "line": 166,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 167,
                    "text": "المنشآت"
                  },
                  {
                    "line": 168,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 169,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 170,
                    "text": "1 - 2 أيام"
                  },
                  {
                    "line": 171,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 172,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "21/05/2026"
                  },
                  {
                    "line": 174,
                    "text": "المنتج"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56672,
    "output_tokens": 102,
    "total_tokens": 56774,
    "provider_total_tokens": 56774,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53805,
    "cache_write_input_tokens": 2866
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.300705069999822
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
              "document_id": "SA-MOMAH-SIDEWALKS",
              "max_lines": 30,
              "start_line": 175
            },
            "name": "read_document",
            "toolUseId": "tooluse_VNfCXoAO2XfdCOVZ5wCudu",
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
        "inputTokens": 2866,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53805,
    "cacheReadInputTokens": 53805,
    "cacheWriteInputTokenCount": 2866,
    "cacheWriteInputTokens": 2866,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 56774
  },
  "metrics": {
    "latencyMs": 3732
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
            "document_id": "SA-MOMAH-SIDEWALKS",
            "max_lines": 30,
            "start_line": 175
          },
          "name": "read_document",
          "toolUseId": "tooluse_VNfCXoAO2XfdCOVZ5wCudu",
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
          "toolUseId": "tooluse_VNfCXoAO2XfdCOVZ5wCudu",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-SIDEWALKS",
                  "title": "طلب إصدار تصريح أعمال أرصفة",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                  "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    370
                  ]
                },
                "page": 1,
                "total_lines": 370,
                "start_line": 175,
                "end_line": 204,
                "next_line": 205,
                "lines": [
                  {
                    "line": 175,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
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
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/25281/guide>"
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58036,
    "output_tokens": 552,
    "total_tokens": 58588,
    "provider_total_tokens": 58588,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56671,
    "cache_write_input_tokens": 1364
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.4054646340000545
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل البيانات. الآن أجري المقارنة وأحدّد ما يتغير وما يبقى، ثم أكتب الملفَّين المحدَّثَين:\n\n**ما يتغير:**\n- `scope` → `sidewalks`\n- `work_types`: أربع فئات بدلاً من اثنتين [SA-MOMAH-SIDEWALKS#p1:L120-L120]\n- نص الوصف في review.md يشير لبطاقة الأرصفة\n- `protection_after_closure`: بطاقة الأرصفة **لا تذكر** إجراءات حماية الشوارع المصانة بعد الإغلاق (هذا البند موجود حصرًا في بطاقة الطرق [SA-MOMAH-ROADS#p1:L119-L120])، لذا يُضبط على `null` مع توضيح ذلك\n\n**ما يبقى بالكامل (متطابق في البطاقتين):**\n- خطوات التقديم [SA-MOMAH-SIDEWALKS#p1:L136-L147]\n- متطلبات الفريق [SA-MOMAH-SIDEWALKS#p1:L151-L157]\n- متطلبات المخططات [SA-MOMAH-SIDEWALKS#p1:L158-L163]\n- الشرط المروري عند إغلاق شارع [SA-MOMAH-SIDEWALKS#p1:L160-L160]\n- وقت التنفيذ 1-2 يوم، الرسوم بالحاسبة، قنوات الدفع [SA-MOMAH-SIDEWALKS#p1:L170-L185]\n- `unknown_inputs` تبقى كما هي"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_SUsyxkTqUTPceBkqTb8il9",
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
        "inputTokens": 1364,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56671,
    "cacheReadInputTokens": 56671,
    "cacheWriteInputTokenCount": 1364,
    "cacheWriteInputTokens": 1364,
    "inputTokens": 1,
    "outputTokens": 552,
    "serverToolUsage": {},
    "totalTokens": 58588
  },
  "metrics": {
    "latencyMs": 6743
  }
}
```

### Model text, verbatim

استوعبت كل البيانات. الآن أجري المقارنة وأحدّد ما يتغير وما يبقى، ثم أكتب الملفَّين المحدَّثَين:

**ما يتغير:**
- `scope` → `sidewalks`
- `work_types`: أربع فئات بدلاً من اثنتين [SA-MOMAH-SIDEWALKS#p1:L120-L120]
- نص الوصف في review.md يشير لبطاقة الأرصفة
- `protection_after_closure`: بطاقة الأرصفة **لا تذكر** إجراءات حماية الشوارع المصانة بعد الإغلاق (هذا البند موجود حصرًا في بطاقة الطرق [SA-MOMAH-ROADS#p1:L119-L120])، لذا يُضبط على `null` مع توضيح ذلك

**ما يبقى بالكامل (متطابق في البطاقتين):**
- خطوات التقديم [SA-MOMAH-SIDEWALKS#p1:L136-L147]
- متطلبات الفريق [SA-MOMAH-SIDEWALKS#p1:L151-L157]
- متطلبات المخططات [SA-MOMAH-SIDEWALKS#p1:L158-L163]
- الشرط المروري عند إغلاق شارع [SA-MOMAH-SIDEWALKS#p1:L160-L160]
- وقت التنفيذ 1-2 يوم، الرسوم بالحاسبة، قنوات الدفع [SA-MOMAH-SIDEWALKS#p1:L170-L185]
- `unknown_inputs` تبقى كما هي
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
        "text": "استوعبت كل البيانات. الآن أجري المقارنة وأحدّد ما يتغير وما يبقى، ثم أكتب الملفَّين المحدَّثَين:\n\n**ما يتغير:**\n- `scope` → `sidewalks`\n- `work_types`: أربع فئات بدلاً من اثنتين [SA-MOMAH-SIDEWALKS#p1:L120-L120]\n- نص الوصف في review.md يشير لبطاقة الأرصفة\n- `protection_after_closure`: بطاقة الأرصفة **لا تذكر** إجراءات حماية الشوارع المصانة بعد الإغلاق (هذا البند موجود حصرًا في بطاقة الطرق [SA-MOMAH-ROADS#p1:L119-L120])، لذا يُضبط على `null` مع توضيح ذلك\n\n**ما يبقى بالكامل (متطابق في البطاقتين):**\n- خطوات التقديم [SA-MOMAH-SIDEWALKS#p1:L136-L147]\n- متطلبات الفريق [SA-MOMAH-SIDEWALKS#p1:L151-L157]\n- متطلبات المخططات [SA-MOMAH-SIDEWALKS#p1:L158-L163]\n- الشرط المروري عند إغلاق شارع [SA-MOMAH-SIDEWALKS#p1:L160-L160]\n- وقت التنفيذ 1-2 يوم، الرسوم بالحاسبة، قنوات الدفع [SA-MOMAH-SIDEWALKS#p1:L170-L185]\n- `unknown_inputs` تبقى كما هي"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_SUsyxkTqUTPceBkqTb8il9",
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
          "toolUseId": "tooluse_SUsyxkTqUTPceBkqTb8il9",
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
                        "sha256": "c3983465fe325e02b99c2269e9ad375fc76e74b78170ad5332ff81f52b7d2082",
                        "bytes": 7306
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "afa728c4363aa1f3183f47e6d43ed2c20f4563a5011ac609cd9c21941e699cac",
                        "bytes": 6388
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58753,
    "output_tokens": 6571,
    "total_tokens": 65324,
    "provider_total_tokens": 65324,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58035,
    "cache_write_input_tokens": 717
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 53.723177395000675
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
              "request_id": "sidewalks-permit-workflow-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"scope\": \"sidewalks\",\n  \"work_types\": [\n    \"إنشاء الأرصفة\",\n    \"صيانة الأرصفة\",\n    \"أنسنة الأرصفة\",\n    \"الرصف بالأحجار\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون)\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان السجل التجاري طوال مدة الأعمال\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان شهادة تصنيف مقدمي خدمات المدن\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"إتمام التأهيل الداخلي لدى الأمانة ضمن نطاق العمل\",\n      \"requires\": [\"N03\", \"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة التحكم المروري (مشروطة: عند الحاجة لإغلاق شارع وفق الدليل المعتمد — road_closure = null)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تقديم الطلب عبر منصة بلدي: اختيار الخدمة ← استعراض بيانات مقدم الطلب ← إدخال بيانات المشروع\",\n      \"requires\": [\"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات العمل على المنصة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"رفع المرفقات المطلوبة\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط وإرسال الطلب للاعتماد\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مكتب تنسيق البنية التحتية / الأمانة\",\n      \"action\": \"مراجعة الطلب وتنسيق اعتماد الجهات المعنية (SLA: 1-2 أيام)\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"متابعة حالة الطلب عبر خدمة (طلباتي)\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد الرسوم بعد الموافقة على الطلب (حاسبة الرسوم على بلدي)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إصدار التصريح وتغيير الحالة إلى (تم إصدار التصريح)\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث عن رقمه في قائمة (تصاريح الحفريات)\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تنفيذ أعمال الأرصفة ضمن النطاق المكاني والزمني المعتمد في التصريح\",\n      \"requires\": [\"N20\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N22\",\n      \"actor\": \"الأمانة / الجهة المعنية\",\n      \"action\": \"إغلاق التصريح — لا تنص البطاقة على إجراءات حماية شوارع مصانة بعد الإغلاق لتصاريح الأرصفة\",\n      \"requires\": [\"N21\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"road_closure = true\",\n    \"required_node\": \"N09\",\n    \"note\": \"خطة التحكم المروري مطلوبة فقط عند وجود إغلاق شارع؛ قرار الإغلاق غير محدد حاليًا (road_closure = null)\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": null\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة متطلبات تصريح أعمال أرصفة\n\n> **المصدر:** بطاقة خدمة \"طلب إصدار تصريح أعمال أرصفة\" — وزارة البلديات والإسكان (SA-MOMAH-SIDEWALKS)  \n> **المنصة:** بلدي | **وقت التنفيذ المعلن:** 1–2 أيام | **الخدمة ذاتية:** 24/7\n\n---\n\n## 1. نطاق الخدمة وفئات العمل\n\nخدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح\nلتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم\nوإصدار التصريح.\n\n**الفئات الأربع المشمولة في البطاقة:**\n\n| # | الفئة |\n|---|-------|\n| 1 | إنشاء الأرصفة |\n| 2 | صيانة الأرصفة |\n| 3 | أنسنة الأرصفة |\n| 4 | الرصف بالأحجار |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L119-L120)*\n\n---\n\n## 2. ما الذي تغيّر عن نسخة أعمال الطرق\n\n| البند | أعمال طرق (النسخة السابقة) | أعمال أرصفة (هذه النسخة) | ملاحظة |\n|-------|---------------------------|--------------------------|--------|\n| `scope` | `roads` | `sidewalks` | محدَّث |\n| `work_types` | إنشاء + صيانة (فئتان) | 4 فئات | محدَّث — SA-MOMAH-SIDEWALKS#p1:L120 |\n| `protection_after_closure` | نص صريح في البطاقة | **غير مذكور في بطاقة الأرصفة** → `null` | SA-MOMAH-ROADS#p1:L119-L120 مقابل غيابه في SA-MOMAH-SIDEWALKS |\n| تاريخ إصدار الخدمة | 23/04/2026 | 21/05/2026 | SA-MOMAH-SIDEWALKS#p1:L173 |\n\n## 3. ما بقي ثابتًا (متطابق في البطاقتين)\n\n- **خطوات التقديم** (N10–N20): متطابقة حرفيًا في الوثيقتين.\n- **متطلبات الفريق**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L151-L157\n- **متطلبات المخططات والخطط**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L158-L163\n- **الشرط المروري عند إغلاق شارع (N09)**: متطابق — SA-MOMAH-SIDEWALKS#p1:L160\n- **وقت التنفيذ 1-2 يوم، الرسوم بالحاسبة، قنوات الدفع**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L170-L185\n- **unknown_inputs**: تبقى `{project, dates, team, road_closure}` جميعها `null` — لا مشروع ولا فريق ولا قرار إغلاق مقدَّم.\n\n---\n\n## 4. متطلبات الفريق\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** البنود الآتية:\n\n| # | المتطلب | الجهة المسؤولة |\n|---|---------|----------------|\n| 1 | تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا | ممثل الجهة |\n| 2 | تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) | ممثل الجهة |\n| 3 | سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال | المقاول / الاستشاري |\n| 4 | سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين | المقاول / الاستشاري |\n| 5 | تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل | المقاول / الاستشاري |\n| 6 | توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان | ممثل الجهة |\n\n**تكوين الفريق المُدخَل في الطلب:** المشرف + الاستشاري + المقاول\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L151-L157)*\n\n> ⚠️ **مدخل غير متوفر:** بيانات الفريق (`team = null`). يجب تجهيز أدلة استيفاء البنود 1–6 أعلاه قبل التقديم.\n\n---\n\n## 5. متطلبات المخططات والوثائق\n\n| # | الوثيقة / المخطط | الحالة |\n|---|------------------|--------|\n| 1 | المخططات الجغرافية لمسارات الأعمال (Shape File) | **مطلوب دائمًا** |\n| 2 | خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري | **مطلوب دائمًا** |\n| 3 | خطة التحكم المروري (عند الحاجة لإغلاق شارع وفق الدليل المعتمد) | **مشروط — راجع القسم 6** |\n\n**المرجع:** الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L158-L163)*\n\n---\n\n## 6. الشروط التابعة لنوع العمل وقرار إغلاق الشارع\n\n### 6.1 خطة التحكم المروري (مشروطة)\n\n> **الشرط:** تجهيز خطة التحكم المروري **مطلوب فقط عند الحاجة لإغلاق شارع** وفق الدليل المعتمد.\n\n| الحالة | الإجراء المطلوب |\n|--------|----------------|\n| إغلاق شارع = **نعم** | إعداد خطة التحكم المروري الكاملة (N09) قبل تقديم الطلب |\n| إغلاق شارع = **لا** | لا تُشترط خطة التحكم المروري |\n| إغلاق شارع = **غير محدد (null)** ← الوضع الراهن | يجب تحديد القرار أولًا قبل استكمال التجهيز |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L160)*\n\n### 6.2 أثر نوع العمل على الحاجة للإغلاق\n\nالبطاقة لا تُميّز اشتراطات الإغلاق تبعًا لكل فئة من الفئات الأربع بشكل صريح؛\nالشرط الوارد موحَّد لجميع الفئات. التقدير العملي:\n\n- **إنشاء الأرصفة / أنسنة الأرصفة:** أعمال أوسع نطاقًا — احتمال الإغلاق أعلى.\n- **صيانة الأرصفة / الرصف بالأحجار:** قد تُنجَز في أجزاء دون إغلاق كامل حسب طبيعة الموقع.\n\n> هذا التقدير استنتاجي؛ لا تحدده البطاقة صراحةً. يُرجع للدليل الشامل للأعمال المدنية 2024-1446.\n\n### 6.3 الآثار بعد إغلاق التصريح\n\n**فرق جوهري بين النوعين:**\n\n- **أعمال الطرق:** تنص بطاقتها صراحةً على تطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة\n  ضمن نطاق التصريح بعد إغلاقه وفق المدد والضوابط المعتمدة.\n  *(مصدر: SA-MOMAH-ROADS#p1:L119-L120)*\n\n- **أعمال الأرصفة:** بطاقة الأرصفة **لا تتضمن نصًا مماثلًا** بشأن إجراءات حماية بعد الإغلاق.\n  `protection_after_closure = null` في workflow.json يعكس غياب هذا النص في المصدر،\n  وليس تأكيدًا بعدم وجود التزام؛ يُرجع للدليل الشامل والاشتراطات التفصيلية.\n  *(مصدر: SA-MOMAH-SIDEWALKS — غير وارد)*\n\n---\n\n## 7. الرسوم والدفع\n\n- **قيمة الرسوم:** غير محددة في البطاقة — تُحسب عبر **حاسبة الرسوم** على منصة بلدي:\n  `https://apps.balady.gov.sa/Eservices/FeesCalculator`\n- **`fee_amount = null`** في workflow.json لأن الرسوم تتوقف على بيانات المشروع غير المتوفرة.\n- **قنوات الدفع:** مدى، Mastercard، سداد، وقنوات أخرى\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L176-L185)*\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs) — لم تتغير\n\n| المفتاح | القيمة | الإجراء المطلوب |\n|---------|--------|----------------|\n| `project` | null | تحديد بيانات المشروع (الاسم، الموقع، النطاق المكاني والزمني) |\n| `dates` | null | تحديد تواريخ بدء وانتهاء الأعمال — التقديم قبل التنفيذ بمدة كافية |\n| `team` | null | استيفاء متطلبات الفريق الواردة في القسم 4 |\n| `road_closure` | null | تحديد ما إذا كان العمل يستلزم إغلاق شارع — يؤثر على N09 |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L161-L162)*\n\n---\n\n## 9. جهات الدعم والتواصل\n\n- **هاتف بلدي:** 199040\n- **البريد الإلكتروني:** infocs@momah.gov.sa\n- **أوقات العمل:** 8:00 ص – 10:00 م على مدار الأسبوع\n- **الخدمات الذاتية:** 24/7 | **زمن الاستجابة:** 24 ساعة\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L187-L197)*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_3tRaJd3eooc5ObQtMGFZMF",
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
        "inputTokens": 717,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58035,
    "cacheReadInputTokens": 58035,
    "cacheWriteInputTokenCount": 717,
    "cacheWriteInputTokens": 717,
    "inputTokens": 1,
    "outputTokens": 6571,
    "serverToolUsage": {},
    "totalTokens": 65324
  },
  "metrics": {
    "latencyMs": 53319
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
            "request_id": "sidewalks-permit-workflow-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"scope\": \"sidewalks\",\n  \"work_types\": [\n    \"إنشاء الأرصفة\",\n    \"صيانة الأرصفة\",\n    \"أنسنة الأرصفة\",\n    \"الرصف بالأحجار\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون)\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان السجل التجاري طوال مدة الأعمال\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"التحقق من سريان شهادة تصنيف مقدمي خدمات المدن\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول / الاستشاري\",\n      \"action\": \"إتمام التأهيل الداخلي لدى الأمانة ضمن نطاق العمل\",\n      \"requires\": [\"N03\", \"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تجهيز خطة التحكم المروري (مشروطة: عند الحاجة لإغلاق شارع وفق الدليل المعتمد — road_closure = null)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"تقديم الطلب عبر منصة بلدي: اختيار الخدمة ← استعراض بيانات مقدم الطلب ← إدخال بيانات المشروع\",\n      \"requires\": [\"N05\", \"N06\", \"N07\", \"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات العمل على المنصة\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"رفع المرفقات المطلوبة\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط وإرسال الطلب للاعتماد\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"مكتب تنسيق البنية التحتية / الأمانة\",\n      \"action\": \"مراجعة الطلب وتنسيق اعتماد الجهات المعنية (SLA: 1-2 أيام)\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"متابعة حالة الطلب عبر خدمة (طلباتي)\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد الرسوم بعد الموافقة على الطلب (حاسبة الرسوم على بلدي)\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"المنصة\",\n      \"action\": \"إصدار التصريح وتغيير الحالة إلى (تم إصدار التصريح)\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث عن رقمه في قائمة (تصاريح الحفريات)\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"فريق المشروع\",\n      \"action\": \"تنفيذ أعمال الأرصفة ضمن النطاق المكاني والزمني المعتمد في التصريح\",\n      \"requires\": [\"N20\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N22\",\n      \"actor\": \"الأمانة / الجهة المعنية\",\n      \"action\": \"إغلاق التصريح — لا تنص البطاقة على إجراءات حماية شوارع مصانة بعد الإغلاق لتصاريح الأرصفة\",\n      \"requires\": [\"N21\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"road_closure = true\",\n    \"required_node\": \"N09\",\n    \"note\": \"خطة التحكم المروري مطلوبة فقط عند وجود إغلاق شارع؛ قرار الإغلاق غير محدد حاليًا (road_closure = null)\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": null\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة متطلبات تصريح أعمال أرصفة\n\n> **المصدر:** بطاقة خدمة \"طلب إصدار تصريح أعمال أرصفة\" — وزارة البلديات والإسكان (SA-MOMAH-SIDEWALKS)  \n> **المنصة:** بلدي | **وقت التنفيذ المعلن:** 1–2 أيام | **الخدمة ذاتية:** 24/7\n\n---\n\n## 1. نطاق الخدمة وفئات العمل\n\nخدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح\nلتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم\nوإصدار التصريح.\n\n**الفئات الأربع المشمولة في البطاقة:**\n\n| # | الفئة |\n|---|-------|\n| 1 | إنشاء الأرصفة |\n| 2 | صيانة الأرصفة |\n| 3 | أنسنة الأرصفة |\n| 4 | الرصف بالأحجار |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L119-L120)*\n\n---\n\n## 2. ما الذي تغيّر عن نسخة أعمال الطرق\n\n| البند | أعمال طرق (النسخة السابقة) | أعمال أرصفة (هذه النسخة) | ملاحظة |\n|-------|---------------------------|--------------------------|--------|\n| `scope` | `roads` | `sidewalks` | محدَّث |\n| `work_types` | إنشاء + صيانة (فئتان) | 4 فئات | محدَّث — SA-MOMAH-SIDEWALKS#p1:L120 |\n| `protection_after_closure` | نص صريح في البطاقة | **غير مذكور في بطاقة الأرصفة** → `null` | SA-MOMAH-ROADS#p1:L119-L120 مقابل غيابه في SA-MOMAH-SIDEWALKS |\n| تاريخ إصدار الخدمة | 23/04/2026 | 21/05/2026 | SA-MOMAH-SIDEWALKS#p1:L173 |\n\n## 3. ما بقي ثابتًا (متطابق في البطاقتين)\n\n- **خطوات التقديم** (N10–N20): متطابقة حرفيًا في الوثيقتين.\n- **متطلبات الفريق**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L151-L157\n- **متطلبات المخططات والخطط**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L158-L163\n- **الشرط المروري عند إغلاق شارع (N09)**: متطابق — SA-MOMAH-SIDEWALKS#p1:L160\n- **وقت التنفيذ 1-2 يوم، الرسوم بالحاسبة، قنوات الدفع**: متطابقة — SA-MOMAH-SIDEWALKS#p1:L170-L185\n- **unknown_inputs**: تبقى `{project, dates, team, road_closure}` جميعها `null` — لا مشروع ولا فريق ولا قرار إغلاق مقدَّم.\n\n---\n\n## 4. متطلبات الفريق\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** البنود الآتية:\n\n| # | المتطلب | الجهة المسؤولة |\n|---|---------|----------------|\n| 1 | تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا | ممثل الجهة |\n| 2 | تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) | ممثل الجهة |\n| 3 | سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال | المقاول / الاستشاري |\n| 4 | سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين | المقاول / الاستشاري |\n| 5 | تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل | المقاول / الاستشاري |\n| 6 | توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان | ممثل الجهة |\n\n**تكوين الفريق المُدخَل في الطلب:** المشرف + الاستشاري + المقاول\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L151-L157)*\n\n> ⚠️ **مدخل غير متوفر:** بيانات الفريق (`team = null`). يجب تجهيز أدلة استيفاء البنود 1–6 أعلاه قبل التقديم.\n\n---\n\n## 5. متطلبات المخططات والوثائق\n\n| # | الوثيقة / المخطط | الحالة |\n|---|------------------|--------|\n| 1 | المخططات الجغرافية لمسارات الأعمال (Shape File) | **مطلوب دائمًا** |\n| 2 | خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري | **مطلوب دائمًا** |\n| 3 | خطة التحكم المروري (عند الحاجة لإغلاق شارع وفق الدليل المعتمد) | **مشروط — راجع القسم 6** |\n\n**المرجع:** الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L158-L163)*\n\n---\n\n## 6. الشروط التابعة لنوع العمل وقرار إغلاق الشارع\n\n### 6.1 خطة التحكم المروري (مشروطة)\n\n> **الشرط:** تجهيز خطة التحكم المروري **مطلوب فقط عند الحاجة لإغلاق شارع** وفق الدليل المعتمد.\n\n| الحالة | الإجراء المطلوب |\n|--------|----------------|\n| إغلاق شارع = **نعم** | إعداد خطة التحكم المروري الكاملة (N09) قبل تقديم الطلب |\n| إغلاق شارع = **لا** | لا تُشترط خطة التحكم المروري |\n| إغلاق شارع = **غير محدد (null)** ← الوضع الراهن | يجب تحديد القرار أولًا قبل استكمال التجهيز |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L160)*\n\n### 6.2 أثر نوع العمل على الحاجة للإغلاق\n\nالبطاقة لا تُميّز اشتراطات الإغلاق تبعًا لكل فئة من الفئات الأربع بشكل صريح؛\nالشرط الوارد موحَّد لجميع الفئات. التقدير العملي:\n\n- **إنشاء الأرصفة / أنسنة الأرصفة:** أعمال أوسع نطاقًا — احتمال الإغلاق أعلى.\n- **صيانة الأرصفة / الرصف بالأحجار:** قد تُنجَز في أجزاء دون إغلاق كامل حسب طبيعة الموقع.\n\n> هذا التقدير استنتاجي؛ لا تحدده البطاقة صراحةً. يُرجع للدليل الشامل للأعمال المدنية 2024-1446.\n\n### 6.3 الآثار بعد إغلاق التصريح\n\n**فرق جوهري بين النوعين:**\n\n- **أعمال الطرق:** تنص بطاقتها صراحةً على تطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة\n  ضمن نطاق التصريح بعد إغلاقه وفق المدد والضوابط المعتمدة.\n  *(مصدر: SA-MOMAH-ROADS#p1:L119-L120)*\n\n- **أعمال الأرصفة:** بطاقة الأرصفة **لا تتضمن نصًا مماثلًا** بشأن إجراءات حماية بعد الإغلاق.\n  `protection_after_closure = null` في workflow.json يعكس غياب هذا النص في المصدر،\n  وليس تأكيدًا بعدم وجود التزام؛ يُرجع للدليل الشامل والاشتراطات التفصيلية.\n  *(مصدر: SA-MOMAH-SIDEWALKS — غير وارد)*\n\n---\n\n## 7. الرسوم والدفع\n\n- **قيمة الرسوم:** غير محددة في البطاقة — تُحسب عبر **حاسبة الرسوم** على منصة بلدي:\n  `https://apps.balady.gov.sa/Eservices/FeesCalculator`\n- **`fee_amount = null`** في workflow.json لأن الرسوم تتوقف على بيانات المشروع غير المتوفرة.\n- **قنوات الدفع:** مدى، Mastercard، سداد، وقنوات أخرى\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L176-L185)*\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs) — لم تتغير\n\n| المفتاح | القيمة | الإجراء المطلوب |\n|---------|--------|----------------|\n| `project` | null | تحديد بيانات المشروع (الاسم، الموقع، النطاق المكاني والزمني) |\n| `dates` | null | تحديد تواريخ بدء وانتهاء الأعمال — التقديم قبل التنفيذ بمدة كافية |\n| `team` | null | استيفاء متطلبات الفريق الواردة في القسم 4 |\n| `road_closure` | null | تحديد ما إذا كان العمل يستلزم إغلاق شارع — يؤثر على N09 |\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L161-L162)*\n\n---\n\n## 9. جهات الدعم والتواصل\n\n- **هاتف بلدي:** 199040\n- **البريد الإلكتروني:** infocs@momah.gov.sa\n- **أوقات العمل:** 8:00 ص – 10:00 م على مدار الأسبوع\n- **الخدمات الذاتية:** 24/7 | **زمن الاستجابة:** 24 ساعة\n\n*(مصدر: SA-MOMAH-SIDEWALKS#p1:L187-L197)*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_3tRaJd3eooc5ObQtMGFZMF",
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
          "toolUseId": "tooluse_3tRaJd3eooc5ObQtMGFZMF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "6ef2687d21f48fa7904f717b7ce2aa0845af2f492f015ac551d65c2778587dc7",
                    "bytes": 9016
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "c3e92cedf9238da4b10b45162fc1a708369982d34bc8b04a511f41dc9827f1da",
                    "bytes": 6213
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 80731,
    "output_tokens": 1120,
    "total_tokens": 81851,
    "provider_total_tokens": 81851,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58752,
    "cache_write_input_tokens": 21978
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.460253113999897
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ في المراجعة 2. إليك ملخص كامل لما تغيّر وما بقي:\n\n---\n\n## المسارات المحلية للملفات\n```\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```\n\n---\n\n## ما الذي تغيّر؟\n\n### 1. `scope`\nتغيّر من `roads` إلى `sidewalks`.\n\n### 2. `work_types`\nبطاقة الأرصفة تذكر **أربع فئات** بدلاً من اثنتين في بطاقة الطرق [SA-MOMAH-SIDEWALKS#p1:L120-L120]:\n\n| النسخة السابقة (طرق) | النسخة الحالية (أرصفة) |\n|---|---|\n| إنشاء الطرق | إنشاء الأرصفة |\n| صيانة الطرق | صيانة الأرصفة |\n| — | أنسنة الأرصفة *(جديد)* |\n| — | الرصف بالأحجار *(جديد)* |\n\n### 3. `protection_after_closure`\n**فرق جوهري بين البطاقتين:** بطاقة الطرق تنص صراحةً على تطبيق إجراءات حماية الشوارع المصانة بعد إغلاق التصريح [SA-MOMAH-ROADS#p1:L119-L120]، أما بطاقة الأرصفة فـ**لا تتضمن نصًا مماثلاً**. لذا ضُبط الحقل على `null` مع توضيح في review.md أن هذا الغياب يعكس محتوى المصدر، لا تأكيدًا بانعدام الالتزام — يُرجع للدليل الشامل والاشتراطات التفصيلية.\n\n### 4. عبارة N22 في `nodes`\nعُدِّل نص عقدة الإغلاق ليعكس غياب نص الحماية في بطاقة الأرصفة.\n\n---\n\n## ما الذي بقي ثابتًا تمامًا؟\n\n- **خطوات التقديم** (N10–N20): مطابقة حرفيًا في البطاقتين [SA-MOMAH-SIDEWALKS#p1:L136-L147]\n- **متطلبات الفريق** (N01–N06): تسجيل ممثلي الجهة، تعريف الفريق، السجل التجاري، شهادة التصنيف، التأهيل الداخلي، اتفاقية مستوى الخدمة — مطابقة [SA-MOMAH-SIDEWALKS#p1:L151-L157]\n- **الشرط المروري** (N09): خطة التحكم المروري مشروطة بإغلاق الشارع فقط — مطابق [SA-MOMAH-SIDEWALKS#p1:L160-L160]\n- **الشرط الجغرافي** (N07): Shape File مطلوب دائمًا [SA-MOMAH-SIDEWALKS#p1:L158-L158]\n- **`unknown_inputs`**: بقيت `{project, dates, team, road_closure}` جميعها `null` — لا مشروع ولا فريق ولا قرار إغلاق مقدَّم.\n- **`fee_amount`**: يبقى `null` — الرسوم تُحسب بحاسبة بلدي [SA-MOMAH-SIDEWALKS#p1:L176-L177]\n- **SLA وقنوات الدعم**: 1-2 يوم، هاتف 199040 — مطابق [SA-MOMAH-SIDEWALKS#p1:L170-L189]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 21978,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58752,
    "cacheReadInputTokens": 58752,
    "cacheWriteInputTokenCount": 21978,
    "cacheWriteInputTokens": 21978,
    "inputTokens": 1,
    "outputTokens": 1120,
    "serverToolUsage": {},
    "totalTokens": 81851
  },
  "metrics": {
    "latencyMs": 13897
  }
}
````

### Model text, verbatim

تم الحفظ في المراجعة 2. إليك ملخص كامل لما تغيّر وما بقي:

---

## المسارات المحلية للملفات
```
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```

---

## ما الذي تغيّر؟

### 1. `scope`
تغيّر من `roads` إلى `sidewalks`.

### 2. `work_types`
بطاقة الأرصفة تذكر **أربع فئات** بدلاً من اثنتين في بطاقة الطرق [SA-MOMAH-SIDEWALKS#p1:L120-L120]:

| النسخة السابقة (طرق) | النسخة الحالية (أرصفة) |
|---|---|
| إنشاء الطرق | إنشاء الأرصفة |
| صيانة الطرق | صيانة الأرصفة |
| — | أنسنة الأرصفة *(جديد)* |
| — | الرصف بالأحجار *(جديد)* |

### 3. `protection_after_closure`
**فرق جوهري بين البطاقتين:** بطاقة الطرق تنص صراحةً على تطبيق إجراءات حماية الشوارع المصانة بعد إغلاق التصريح [SA-MOMAH-ROADS#p1:L119-L120]، أما بطاقة الأرصفة فـ**لا تتضمن نصًا مماثلاً**. لذا ضُبط الحقل على `null` مع توضيح في review.md أن هذا الغياب يعكس محتوى المصدر، لا تأكيدًا بانعدام الالتزام — يُرجع للدليل الشامل والاشتراطات التفصيلية.

### 4. عبارة N22 في `nodes`
عُدِّل نص عقدة الإغلاق ليعكس غياب نص الحماية في بطاقة الأرصفة.

---

## ما الذي بقي ثابتًا تمامًا؟

- **خطوات التقديم** (N10–N20): مطابقة حرفيًا في البطاقتين [SA-MOMAH-SIDEWALKS#p1:L136-L147]
- **متطلبات الفريق** (N01–N06): تسجيل ممثلي الجهة، تعريف الفريق، السجل التجاري، شهادة التصنيف، التأهيل الداخلي، اتفاقية مستوى الخدمة — مطابقة [SA-MOMAH-SIDEWALKS#p1:L151-L157]
- **الشرط المروري** (N09): خطة التحكم المروري مشروطة بإغلاق الشارع فقط — مطابق [SA-MOMAH-SIDEWALKS#p1:L160-L160]
- **الشرط الجغرافي** (N07): Shape File مطلوب دائمًا [SA-MOMAH-SIDEWALKS#p1:L158-L158]
- **`unknown_inputs`**: بقيت `{project, dates, team, road_closure}` جميعها `null` — لا مشروع ولا فريق ولا قرار إغلاق مقدَّم.
- **`fee_amount`**: يبقى `null` — الرسوم تُحسب بحاسبة بلدي [SA-MOMAH-SIDEWALKS#p1:L176-L177]
- **SLA وقنوات الدعم**: 1-2 يوم، هاتف 199040 — مطابق [SA-MOMAH-SIDEWALKS#p1:L170-L189]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 15,
    "user_turns": 1,
    "input_tokens": 471595,
    "output_tokens": 14842,
    "total_tokens": 486437,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 471595,
      "output_tokens": 14842,
      "total_tokens": 486437
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 403571,
      "cache_write_input_tokens": 68008,
      "output_tokens": 14842
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 403571,
      "cache_write_input_tokens": 68008,
      "output_tokens": 14842
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7306 bytes; SHA-256 `c3983465fe325e02b99c2269e9ad375fc76e74b78170ad5332ff81f52b7d2082`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 6388 bytes; SHA-256 `afa728c4363aa1f3183f47e6d43ed2c20f4563a5011ac609cd9c21941e699cac`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9016 bytes; SHA-256 `6ef2687d21f48fa7904f717b7ce2aa0845af2f492f015ac551d65c2778587dc7`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 6213 bytes; SHA-256 `c3e92cedf9238da4b10b45162fc1a708369982d34bc8b04a511f41dc9827f1da`.
