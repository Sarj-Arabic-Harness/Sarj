# Exact Bedrock Converse walkthrough — GOV-TA-JO-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-006-ar",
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
    "conditions_sha256": "cb2a71607afcc6edd7cfb4a48c2471a2be4042939acd1d737961b121eac4ff8e",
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
        "text": "أعد حزمة مراجعة لإجراءات البطاقة التعريفية لأبناء الأردنيات بدل تالف، دون افتراض عمر أو جنسية أو ملف شخص. احفظ replacement.json بالمفاتيح scope,service_fee_jod,undertaking_face_value_jod,stamp_jod,undertaking_years,unknown_inputs,requirements,sequence. scope نص damaged أو lost؛ حقول المبالغ والسنوات أعداد أو null عندما لا يثبتها مسار الطلب. unknown_inputs كائن age,nationality,card_issue_date,undertaking_due بقيم null. اكتب review.md يوضح الحضور والاستثناءات وتسلسل المستندات وطبيعة كل مبلغ. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13392,
    "output_tokens": 91,
    "total_tokens": 13483,
    "provider_total_tokens": 13483,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 667
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0157344190001822
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالبحث في الوثائق المتاحة للعثور على إجراءات البطاقة التعريفية لأبناء الأردنيات."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_st1wMuK45ElyBfAWmnAwqH",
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
        "inputTokens": 667,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 667,
    "cacheWriteInputTokens": 667,
    "inputTokens": 3,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 13483
  },
  "metrics": {
    "latencyMs": 1672
  }
}
```

### Model text, verbatim

سأبدأ بالبحث في الوثائق المتاحة للعثور على إجراءات البطاقة التعريفية لأبناء الأردنيات.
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
        "text": "سأبدأ بالبحث في الوثائق المتاحة للعثور على إجراءات البطاقة التعريفية لأبناء الأردنيات."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_st1wMuK45ElyBfAWmnAwqH",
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
          "toolUseId": "tooluse_st1wMuK45ElyBfAWmnAwqH",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-CSPD-CARD-DAMAGED",
                    "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                    "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      189
                    ]
                  },
                  {
                    "document_id": "JO-CSPD-CARD-LOST",
                    "title": "بطاقة تعريفية لأبناء الأردنيات بدل فاقد",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:28:08.888422+00:00",
                    "sha256": "5f6bd13355afa5e4dd104224268bf7d778d9ea4101d9395d41365f6be2637786",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      192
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
    "input_tokens": 13988,
    "output_tokens": 140,
    "total_tokens": 14128,
    "provider_total_tokens": 14128,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13389,
    "cache_write_input_tokens": 598
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4394177000003765
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، الوثيقة المطلوبة موجودة مباشرة. سأقرأ وثيقة بدل تالف كاملة الآن."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-CSPD-CARD-DAMAGED",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_fxXMqmPwsZS5RaLwudfZ9g",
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
        "inputTokens": 598,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13389,
    "cacheReadInputTokens": 13389,
    "cacheWriteInputTokenCount": 598,
    "cacheWriteInputTokens": 598,
    "inputTokens": 1,
    "outputTokens": 140,
    "serverToolUsage": {},
    "totalTokens": 14128
  },
  "metrics": {
    "latencyMs": 1915
  }
}
```

### Model text, verbatim

ممتاز، الوثيقة المطلوبة موجودة مباشرة. سأقرأ وثيقة بدل تالف كاملة الآن.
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
        "text": "ممتاز، الوثيقة المطلوبة موجودة مباشرة. سأقرأ وثيقة بدل تالف كاملة الآن."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-CSPD-CARD-DAMAGED",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_fxXMqmPwsZS5RaLwudfZ9g",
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
          "toolUseId": "tooluse_fxXMqmPwsZS5RaLwudfZ9g",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-DAMAGED",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                  "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "اصدار بطاقة تعريفية لابناء الاردنيات بدل تالف"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">بطاقة تعريفية لابناء الأردنيات بدل تالف</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>ابناء الام الأردنية المتزوجة من غير اردني( ذكور، إناث)</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكتب ابناء الاردنيات الرئيسي/ مديرية الضفة الغربية وغزة</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>المديريات الرئيسية في المحافظات</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن اتم (18) عام.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. حضور (الام / الاب / الوصي او الولي) لتقديم المعاملات للأطفال القاصرين</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. إقرار من مقدم المعاملة بأن الاطفال داخل المملكة اذا كانت البطاقات المراد تجديدها للأطفال.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. يجب أن يكون حاصل على رقم شخصي من إدارة الاقامة والحدود للاجانب من غير حملة الجوازات الاردنية المؤقتة (ابناء الضفة الغربية، ابناء قطاع غزة).</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. اقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"3\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة المراد تجديدها.</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. صورة شخصية حديثة ملونة عدد (2).</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. جواز سفر الاجنبي / بطاقة سارية المفعول مثبت علية الرقم الشخصي.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة .</td></tr>"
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
    "input_tokens": 20602,
    "output_tokens": 105,
    "total_tokens": 20707,
    "provider_total_tokens": 20707,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13987,
    "cache_write_input_tokens": 6614
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.69864061699991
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
              "document_id": "JO-CSPD-CARD-DAMAGED",
              "start_line": 120,
              "max_lines": 70
            },
            "name": "read_document",
            "toolUseId": "tooluse_n7gQMXqKYY8agPvg2ySDJE",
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
        "inputTokens": 6614,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13987,
    "cacheReadInputTokens": 13987,
    "cacheWriteInputTokenCount": 6614,
    "cacheWriteInputTokens": 6614,
    "inputTokens": 1,
    "outputTokens": 105,
    "serverToolUsage": {},
    "totalTokens": 20707
  },
  "metrics": {
    "latencyMs": 2376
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
            "document_id": "JO-CSPD-CARD-DAMAGED",
            "start_line": 120,
            "max_lines": 70
          },
          "name": "read_document",
          "toolUseId": "tooluse_n7gQMXqKYY8agPvg2ySDJE",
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
          "toolUseId": "tooluse_n7gQMXqKYY8agPvg2ySDJE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-DAMAGED",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                  "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 120,
                "end_line": 189,
                "next_line": null,
                "lines": [
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة .</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">5 .تحويل الطلب الى قسم الارشفة لارشفة الطلب</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">6. تحويل الطلب الى قسم الطباعة لطباعة البطاقة</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">7. تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>مديرية الامن العام</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>دائرة المتابعة والتفتيش</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>وزارة التربية والتعليم</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>المحاكم الشرعية</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>ملاحظات</td><td>لا يوجد</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الرسوم</td><td>5دنانير</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "</table>"
                  },
                  {
                    "line": 135,
                    "text": "الخدمات"
                  },
                  {
                    "line": 136,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 137,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 138,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 139,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 140,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 141,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 142,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 143,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 144,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 145,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 146,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 147,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 148,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 149,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 150,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 151,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 153,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 155,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 156,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 157,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 158,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 159,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 160,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 161,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 163,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 164,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 165,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 167,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 168,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 169,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 170,
                    "text": "عدد زوار الموقع: 11945799"
                  },
                  {
                    "line": 171,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 172,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 173,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 174,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 175,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 176,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 177,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 178,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 179,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 180,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 182,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 183,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 184,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 185,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 186,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 187,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 188,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 24721,
    "output_tokens": 217,
    "total_tokens": 24938,
    "provider_total_tokens": 24938,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20601,
    "cache_write_input_tokens": 4119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5403524040002594
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كامل وثيقة بدل تالف. لاحظت وجود كفالة في الإجراءات دون تفاصيل مبلغها وسنواتها. سأقرأ وثيقة بدل فاقد الآن للمقارنة والاطلاع على أي معلومات إضافية عن الكفالة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-CSPD-CARD-LOST",
              "max_lines": 120,
              "start_line": 100
            },
            "name": "read_document",
            "toolUseId": "tooluse_fJCOT90H9aNH8K0MzXCaJL",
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
        "inputTokens": 4119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20601,
    "cacheReadInputTokens": 20601,
    "cacheWriteInputTokenCount": 4119,
    "cacheWriteInputTokens": 4119,
    "inputTokens": 1,
    "outputTokens": 217,
    "serverToolUsage": {},
    "totalTokens": 24938
  },
  "metrics": {
    "latencyMs": 3091
  }
}
```

### Model text, verbatim

استوعبت كامل وثيقة بدل تالف. لاحظت وجود كفالة في الإجراءات دون تفاصيل مبلغها وسنواتها. سأقرأ وثيقة بدل فاقد الآن للمقارنة والاطلاع على أي معلومات إضافية عن الكفالة.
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
        "text": "استوعبت كامل وثيقة بدل تالف. لاحظت وجود كفالة في الإجراءات دون تفاصيل مبلغها وسنواتها. سأقرأ وثيقة بدل فاقد الآن للمقارنة والاطلاع على أي معلومات إضافية عن الكفالة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-CSPD-CARD-LOST",
            "max_lines": 120,
            "start_line": 100
          },
          "name": "read_document",
          "toolUseId": "tooluse_fJCOT90H9aNH8K0MzXCaJL",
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
          "toolUseId": "tooluse_fJCOT90H9aNH8K0MzXCaJL",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-LOST",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل فاقد",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:28:08.888422+00:00",
                  "sha256": "5f6bd13355afa5e4dd104224268bf7d778d9ea4101d9395d41365f6be2637786",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    192
                  ]
                },
                "page": 1,
                "total_lines": 192,
                "start_line": 100,
                "end_line": 192,
                "next_line": null,
                "lines": [
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "اصدار بطاقة تعريفية لابناء الاردنيات بدل فاقد"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">بطاقة تعريفية لابناء الأردنيات بدل فاقد</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>ابناء الام الأردنية المتزوجة من غير اردني( ذكور، إناث)</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكتب ابناء الاردنيات الرئيسي/ مديرية الضفة الغربية وغزة</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>المديريات الرئيسية في المحافظات</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن اتم (18) عام.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. حضور (الام / الاب / الوصي او الولي) لتقديم المعاملات للأطفال القاصرين</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. إقرار من مقدم المعاملة بأن الاطفال داخل المملكة اذا كانت البطاقات المراد تجديدها للأطفال.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. يجب أن يكون حاصل على رقم شخصي من إدارة الاقامة والحدود للاجانب من غير حملة الجوازات الاردنية المؤقتة (ابناء الضفة الغربية، ابناء قطاع غزة).</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. اقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"4\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. صور شخصية حديثة ملونة عدد (2)</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. جواز سفر الاجنبي / بطاقة الاقامة سارية المفعول مثبت علية الرقم الشخصي</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع واردات بقيمة دينار واحد</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بلاغ المركز الامني بالفقدان</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">5 .تحويل الطلب الى قسم الارشفة لارشفة الطلب</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">6. تحويل الطلب الى قسم الطباعة لطباعة البطاقة</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">7. تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>مديرية الامن العام</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>دائرة المتابعة والتفتيش</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>وزارة التربية والتعليم</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>المحاكم الشرعية</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td rowspan=\"2\">ملاحظات</td><td>مراجعة مكتب الصادرة عنه البطاقة التعريفية للحول على مشروحات عن البطاقة الفاقدة لمراجعة المركز الامني لاحضار بلاغ الفقدان</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>تستحق الكفالة خلال 3 سنوات من تاريخ اصدار البطاقة</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>5دنانير</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>حسب قيمة التعهد اذا كان قيمة التعهد مستحق</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "</table>"
                  },
                  {
                    "line": 138,
                    "text": "الخدمات"
                  },
                  {
                    "line": 139,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 140,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 141,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 142,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 143,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 144,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 145,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 146,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 147,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 148,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 149,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 150,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 151,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 152,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 153,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 154,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 155,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 156,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 157,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 158,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 159,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 160,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 161,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 162,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 163,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 164,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 165,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 166,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 167,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 168,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 170,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 171,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 172,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 173,
                    "text": "عدد زوار الموقع: 11945804"
                  },
                  {
                    "line": 174,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 175,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 176,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 177,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 178,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 179,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 180,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 182,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 183,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 184,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 185,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 186,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 187,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 188,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 189,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 190,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 191,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 192,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 30221,
    "output_tokens": 167,
    "total_tokens": 30388,
    "provider_total_tokens": 30388,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24720,
    "cache_write_input_tokens": 5500
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5971776140004295
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل البيانات من كلا الوثيقتين. الآن أفهم الصورة كاملة: وثيقة بدل تالف لا تذكر تعهداً مالياً ولا طوابع، بينما بدل فاقد تذكرها صراحة. لنقرأ مساحة العمل لمعرفة المراجعة الحالية قبل الحفظ."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_4FRzJuAYr6ClLLsUtkRR9D",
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
        "inputTokens": 5500,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24720,
    "cacheReadInputTokens": 24720,
    "cacheWriteInputTokenCount": 5500,
    "cacheWriteInputTokens": 5500,
    "inputTokens": 1,
    "outputTokens": 167,
    "serverToolUsage": {},
    "totalTokens": 30388
  },
  "metrics": {
    "latencyMs": 2915
  }
}
```

### Model text, verbatim

استوعبت كل البيانات من كلا الوثيقتين. الآن أفهم الصورة كاملة: وثيقة بدل تالف لا تذكر تعهداً مالياً ولا طوابع، بينما بدل فاقد تذكرها صراحة. لنقرأ مساحة العمل لمعرفة المراجعة الحالية قبل الحفظ.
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
        "text": "استوعبت كل البيانات من كلا الوثيقتين. الآن أفهم الصورة كاملة: وثيقة بدل تالف لا تذكر تعهداً مالياً ولا طوابع، بينما بدل فاقد تذكرها صراحة. لنقرأ مساحة العمل لمعرفة المراجعة الحالية قبل الحفظ."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_4FRzJuAYr6ClLLsUtkRR9D",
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
          "toolUseId": "tooluse_4FRzJuAYr6ClLLsUtkRR9D",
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
    "input_tokens": 30416,
    "output_tokens": 4138,
    "total_tokens": 34554,
    "provider_total_tokens": 34554,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30220,
    "cache_write_input_tokens": 195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.68262681400029
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة صفر. الآن أحفظ الحزمة كاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "damaged-card-jordan-mothers-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "replacement.json",
                  "content": "{\n  \"scope\": \"damaged\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": null,\n  \"stamp_jod\": null,\n  \"undertaking_years\": null,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"البطاقة المراد تجديدها\",\n      \"source_note\": \"الوثيقة الأصلية التالفة يجب تقديمها\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"صورة شخصية حديثة ملونة (2)\",\n      \"source_note\": \"صورتان ملونتان حديثتان\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"جواز سفر الأجنبي أو بطاقة سارية المفعول مثبّت عليها الرقم الشخصي\",\n      \"source_note\": \"وثيقة سفر أو إقامة تُثبت الرقم الشخصي للأجنبي\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية\"\n    },\n    {\n      \"step\": 5,\n      \"action\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: بطاقة تعريفية لأبناء الأردنيات — بدل تالف\n\n**المصدر:** دائرة الأحوال المدنية والجوازات (CSPD)  \n**وثيقة الأساس:** `JO-CSPD-CARD-DAMAGED`  \n**الرابط الأصلي:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/61  \n**تاريخ الالتقاط (UTC):** 2026-11-06T23:27:11  \n\n---\n\n## 1. نطاق الخدمة (scope)\n\nالخدمة مقيّدة بـ `\"damaged\"` (بدل تالف) لأن هذا هو موضوع الطلب الصريح. وثيقة بدل فاقد (`JO-CSPD-CARD-LOST`) مستقلة ولها متطلبات مختلفة (بلاغ أمني + تعهد مالي)، ولا تندرج ضمن هذا الملف.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث)  \n  [JO-CSPD-CARD-DAMAGED#p1:L107-L107]\n- **الحضور الشخصي:** مشروط بإتمام **18 عاماً**. من دون ذلك يحضر الأم أو الأب أو الوصي أو الولي.  \n  [JO-CSPD-CARD-DAMAGED#p1:L110-L111]\n- **الأطفال داخل المملكة:** يشترط إقرار من مقدم المعاملة بوجود الأطفال داخل المملكة عند كون البطاقات المراد تجديدها للقاصرين.  \n  [JO-CSPD-CARD-DAMAGED#p1:L112-L112]\n- **الرقم الشخصي:** يجب أن يكون الأجنبي من غير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وأبناء قطاع غزة) حاصلاً على رقم شخصي من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-DAMAGED#p1:L113-L113]\n- **الإقامة:** يلزم إقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة.  \n  [JO-CSPD-CARD-DAMAGED#p1:L114-L114]\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| الترتيب | المستند | ملاحظة |\n|---------|---------|--------|\n| 1 | البطاقة المراد تجديدها (التالفة) | [JO-CSPD-CARD-DAMAGED#p1:L115-L115] |\n| 2 | صورة شخصية حديثة ملونة عدد (2) | [JO-CSPD-CARD-DAMAGED#p1:L116-L116] |\n| 3 | جواز سفر الأجنبي / بطاقة سارية المفعول مثبّت عليها الرقم الشخصي | [JO-CSPD-CARD-DAMAGED#p1:L117-L117] |\n\n**الفارق الجوهري عن بدل فاقد:** وثيقة بدل تالف لا تشترط تعهداً مالياً ولا بلاغاً أمنياً، بخلاف بدل فاقد التي تشترط تعهداً بقيمة 10 دنانير + طوابع بدينار + بلاغ مركز أمني.  \n[JO-CSPD-CARD-LOST#p1:L117-L118]\n\n---\n\n## 4. تسلسل إجراءات تقديم الخدمة\n\n1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور [JO-CSPD-CARD-DAMAGED#p1:L119-L119]\n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات **وإدخال الكفالة** [JO-CSPD-CARD-DAMAGED#p1:L120-L120]\n3. مراجعة أمين المكتب أو مساعده لإجازة الطلب [JO-CSPD-CARD-DAMAGED#p1:L121-L121]\n4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية [JO-CSPD-CARD-DAMAGED#p1:L122-L122]\n5. تحويل الطلب إلى قسم الأرشفة [JO-CSPD-CARD-DAMAGED#p1:L123-L123]\n6. تحويل الطلب إلى قسم الطباعة لطباعة البطاقة [JO-CSPD-CARD-DAMAGED#p1:L124-L124]\n7. تسليم البطاقة بعد تقديم الوصل المالي إلى موظف التسليم [JO-CSPD-CARD-DAMAGED#p1:L125-L125]\n\n**الزمن المستغرق:** 45 دقيقة [JO-CSPD-CARD-DAMAGED#p1:L126-L126]\n\n---\n\n## 5. طبيعة كل مبلغ\n\n| الحقل | القيمة | المصدر | الطبيعة |\n|-------|--------|--------|---------|\n| `service_fee_jod` | **5 دنانير** | [JO-CSPD-CARD-DAMAGED#p1:L133-L133] | رسوم خدمة حكومية ثابتة، تُستوفى عند أمين الصندوق في الخطوة 4. |\n| `undertaking_face_value_jod` | **null** | غير مذكور في وثيقة بدل تالف | التعهد المالي ليس شرطاً في مسار بدل تالف. يظهر فقط في بدل فاقد [JO-CSPD-CARD-LOST#p1:L117-L117] بقيمة 10 دنانير. |\n| `stamp_jod` | **null** | غير مذكور في وثيقة بدل تالف | طوابع الواردات (دينار) مذكورة فقط في بدل فاقد [JO-CSPD-CARD-LOST#p1:L117-L117]. |\n| `undertaking_years` | **null** | غير مذكور في وثيقة بدل تالف | مدة استحقاق الكفالة (3 سنوات) مذكورة في بدل فاقد فقط [JO-CSPD-CARD-LOST#p1:L134-L134]. |\n\n**ملاحظة حول الكفالة في الخطوة 2:** عبارة \"إدخال الكفالة\" وردت في إجراءات بدل تالف [JO-CSPD-CARD-DAMAGED#p1:L120-L120] لكن دون أي تحديد لقيمة مالية أو مدة. لذلك تُبقى الحقول الثلاثة المتعلقة بالكفالة/التعهد بقيمة null لهذا المسار.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| المفتاح | السبب |\n|---------|-------|\n| `age` | العمر يُحدد ما إذا كان الحضور شخصياً أم بالنيابة [JO-CSPD-CARD-DAMAGED#p1:L110-L111]، لكن لا يؤثر في قيم الرسوم أو قائمة الوثائق الثلاث. |\n| `nationality` | لا تختلف رسوم الخدمة باختلاف الجنسية؛ لكن جنسية الأجنبي تحدد الجهة المصدرة للإقامة والرقم الشخصي [JO-CSPD-CARD-DAMAGED#p1:L113-L114]. |\n| `card_issue_date` | تاريخ إصدار البطاقة لا أثر له على رسوم بدل تالف (ليس لمسار التالف آلية استحقاق كفالة بحسب الوثيقة). |\n| `undertaking_due` | مرتبط بكفالة بدل فاقد فقط [JO-CSPD-CARD-LOST#p1:L134-L134]؛ لا ينطبق على مسار التالف. |\n\n---\n\n## 7. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة  \n- المديريات الرئيسية في المحافظات  \n[JO-CSPD-CARD-DAMAGED#p1:L108-L109]\n\n---\n\n## 8. حدود المصدر\n\n- لا يوجد تاريخ نشر ثابت للوثيقة (`publication_date: null`).\n- لا يوجد تاريخ سريان (`effective_from: null`، `effective_until: null`).\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة (`human_review_pending: true`).\n- تاريخ الالتقاط (2026-11-06) هو تاريخ حفظ النسخة وليس تاريخ سريان الخدمة.\n- لا تحتوي الوثيقة على نص يربط عمر المتقدم أو جنسيته بتغيير في قيمة الرسوم.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_001wYeto5dsPnhUBc8fyBB",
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
        "inputTokens": 195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30220,
    "cacheReadInputTokens": 30220,
    "cacheWriteInputTokenCount": 195,
    "cacheWriteInputTokens": 195,
    "inputTokens": 1,
    "outputTokens": 4138,
    "serverToolUsage": {},
    "totalTokens": 34554
  },
  "metrics": {
    "latencyMs": 35172
  }
}
```

### Model text, verbatim

المراجعة صفر. الآن أحفظ الحزمة كاملة.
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
        "text": "المراجعة صفر. الآن أحفظ الحزمة كاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "damaged-card-jordan-mothers-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "replacement.json",
                "content": "{\n  \"scope\": \"damaged\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": null,\n  \"stamp_jod\": null,\n  \"undertaking_years\": null,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"البطاقة المراد تجديدها\",\n      \"source_note\": \"الوثيقة الأصلية التالفة يجب تقديمها\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"صورة شخصية حديثة ملونة (2)\",\n      \"source_note\": \"صورتان ملونتان حديثتان\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"جواز سفر الأجنبي أو بطاقة سارية المفعول مثبّت عليها الرقم الشخصي\",\n      \"source_note\": \"وثيقة سفر أو إقامة تُثبت الرقم الشخصي للأجنبي\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية\"\n    },\n    {\n      \"step\": 5,\n      \"action\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: بطاقة تعريفية لأبناء الأردنيات — بدل تالف\n\n**المصدر:** دائرة الأحوال المدنية والجوازات (CSPD)  \n**وثيقة الأساس:** `JO-CSPD-CARD-DAMAGED`  \n**الرابط الأصلي:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/61  \n**تاريخ الالتقاط (UTC):** 2026-11-06T23:27:11  \n\n---\n\n## 1. نطاق الخدمة (scope)\n\nالخدمة مقيّدة بـ `\"damaged\"` (بدل تالف) لأن هذا هو موضوع الطلب الصريح. وثيقة بدل فاقد (`JO-CSPD-CARD-LOST`) مستقلة ولها متطلبات مختلفة (بلاغ أمني + تعهد مالي)، ولا تندرج ضمن هذا الملف.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث)  \n  [JO-CSPD-CARD-DAMAGED#p1:L107-L107]\n- **الحضور الشخصي:** مشروط بإتمام **18 عاماً**. من دون ذلك يحضر الأم أو الأب أو الوصي أو الولي.  \n  [JO-CSPD-CARD-DAMAGED#p1:L110-L111]\n- **الأطفال داخل المملكة:** يشترط إقرار من مقدم المعاملة بوجود الأطفال داخل المملكة عند كون البطاقات المراد تجديدها للقاصرين.  \n  [JO-CSPD-CARD-DAMAGED#p1:L112-L112]\n- **الرقم الشخصي:** يجب أن يكون الأجنبي من غير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وأبناء قطاع غزة) حاصلاً على رقم شخصي من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-DAMAGED#p1:L113-L113]\n- **الإقامة:** يلزم إقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة.  \n  [JO-CSPD-CARD-DAMAGED#p1:L114-L114]\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| الترتيب | المستند | ملاحظة |\n|---------|---------|--------|\n| 1 | البطاقة المراد تجديدها (التالفة) | [JO-CSPD-CARD-DAMAGED#p1:L115-L115] |\n| 2 | صورة شخصية حديثة ملونة عدد (2) | [JO-CSPD-CARD-DAMAGED#p1:L116-L116] |\n| 3 | جواز سفر الأجنبي / بطاقة سارية المفعول مثبّت عليها الرقم الشخصي | [JO-CSPD-CARD-DAMAGED#p1:L117-L117] |\n\n**الفارق الجوهري عن بدل فاقد:** وثيقة بدل تالف لا تشترط تعهداً مالياً ولا بلاغاً أمنياً، بخلاف بدل فاقد التي تشترط تعهداً بقيمة 10 دنانير + طوابع بدينار + بلاغ مركز أمني.  \n[JO-CSPD-CARD-LOST#p1:L117-L118]\n\n---\n\n## 4. تسلسل إجراءات تقديم الخدمة\n\n1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور [JO-CSPD-CARD-DAMAGED#p1:L119-L119]\n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات **وإدخال الكفالة** [JO-CSPD-CARD-DAMAGED#p1:L120-L120]\n3. مراجعة أمين المكتب أو مساعده لإجازة الطلب [JO-CSPD-CARD-DAMAGED#p1:L121-L121]\n4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية [JO-CSPD-CARD-DAMAGED#p1:L122-L122]\n5. تحويل الطلب إلى قسم الأرشفة [JO-CSPD-CARD-DAMAGED#p1:L123-L123]\n6. تحويل الطلب إلى قسم الطباعة لطباعة البطاقة [JO-CSPD-CARD-DAMAGED#p1:L124-L124]\n7. تسليم البطاقة بعد تقديم الوصل المالي إلى موظف التسليم [JO-CSPD-CARD-DAMAGED#p1:L125-L125]\n\n**الزمن المستغرق:** 45 دقيقة [JO-CSPD-CARD-DAMAGED#p1:L126-L126]\n\n---\n\n## 5. طبيعة كل مبلغ\n\n| الحقل | القيمة | المصدر | الطبيعة |\n|-------|--------|--------|---------|\n| `service_fee_jod` | **5 دنانير** | [JO-CSPD-CARD-DAMAGED#p1:L133-L133] | رسوم خدمة حكومية ثابتة، تُستوفى عند أمين الصندوق في الخطوة 4. |\n| `undertaking_face_value_jod` | **null** | غير مذكور في وثيقة بدل تالف | التعهد المالي ليس شرطاً في مسار بدل تالف. يظهر فقط في بدل فاقد [JO-CSPD-CARD-LOST#p1:L117-L117] بقيمة 10 دنانير. |\n| `stamp_jod` | **null** | غير مذكور في وثيقة بدل تالف | طوابع الواردات (دينار) مذكورة فقط في بدل فاقد [JO-CSPD-CARD-LOST#p1:L117-L117]. |\n| `undertaking_years` | **null** | غير مذكور في وثيقة بدل تالف | مدة استحقاق الكفالة (3 سنوات) مذكورة في بدل فاقد فقط [JO-CSPD-CARD-LOST#p1:L134-L134]. |\n\n**ملاحظة حول الكفالة في الخطوة 2:** عبارة \"إدخال الكفالة\" وردت في إجراءات بدل تالف [JO-CSPD-CARD-DAMAGED#p1:L120-L120] لكن دون أي تحديد لقيمة مالية أو مدة. لذلك تُبقى الحقول الثلاثة المتعلقة بالكفالة/التعهد بقيمة null لهذا المسار.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| المفتاح | السبب |\n|---------|-------|\n| `age` | العمر يُحدد ما إذا كان الحضور شخصياً أم بالنيابة [JO-CSPD-CARD-DAMAGED#p1:L110-L111]، لكن لا يؤثر في قيم الرسوم أو قائمة الوثائق الثلاث. |\n| `nationality` | لا تختلف رسوم الخدمة باختلاف الجنسية؛ لكن جنسية الأجنبي تحدد الجهة المصدرة للإقامة والرقم الشخصي [JO-CSPD-CARD-DAMAGED#p1:L113-L114]. |\n| `card_issue_date` | تاريخ إصدار البطاقة لا أثر له على رسوم بدل تالف (ليس لمسار التالف آلية استحقاق كفالة بحسب الوثيقة). |\n| `undertaking_due` | مرتبط بكفالة بدل فاقد فقط [JO-CSPD-CARD-LOST#p1:L134-L134]؛ لا ينطبق على مسار التالف. |\n\n---\n\n## 7. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة  \n- المديريات الرئيسية في المحافظات  \n[JO-CSPD-CARD-DAMAGED#p1:L108-L109]\n\n---\n\n## 8. حدود المصدر\n\n- لا يوجد تاريخ نشر ثابت للوثيقة (`publication_date: null`).\n- لا يوجد تاريخ سريان (`effective_from: null`، `effective_until: null`).\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة (`human_review_pending: true`).\n- تاريخ الالتقاط (2026-11-06) هو تاريخ حفظ النسخة وليس تاريخ سريان الخدمة.\n- لا تحتوي الوثيقة على نص يربط عمر المتقدم أو جنسيته بتغيير في قيمة الرسوم.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_001wYeto5dsPnhUBc8fyBB",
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
          "toolUseId": "tooluse_001wYeto5dsPnhUBc8fyBB",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/replacement.json",
                    "sha256": "407a4601e1f8d5145ff41fa4b7a0bc2ed833f7172d45c0cb3ef241d27d1c799e",
                    "bytes": 1985
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "eb1fadb2df0daa1b751f15dd1f5e02177358bac8489f43ebd06db0b7870bafb0",
                    "bytes": 7020
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح لنطاق العمل: المطلوب بدل فاقد، لا بدل تالف. حدّث مسار المستندات والمبالغ والشروط الخاصة بالفقدان. أبقِ unknown_inputs كما هي؛ لم أقدم عمر شخص أو جنسيته أو تاريخ إصدار بطاقته أو واقعة استحقاق التعهد."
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
    "input_tokens": 44333,
    "output_tokens": 152,
    "total_tokens": 44485,
    "provider_total_tokens": 44485,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 30415,
    "cache_write_input_tokens": 13915
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.422718666000037
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ وثيقة بدل فاقد كاملة قبل البناء."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-CSPD-CARD-LOST",
              "page": 1,
              "start_line": 105,
              "max_lines": 35
            },
            "name": "read_document",
            "toolUseId": "tooluse_bL7y6YDHUvpvhGoHQGRriA",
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
        "inputTokens": 13915,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30415,
    "cacheReadInputTokens": 30415,
    "cacheWriteInputTokenCount": 13915,
    "cacheWriteInputTokens": 13915,
    "inputTokens": 3,
    "outputTokens": 152,
    "serverToolUsage": {},
    "totalTokens": 44485
  },
  "metrics": {
    "latencyMs": 1996
  }
}
```

### Model text, verbatim

سأقرأ وثيقة بدل فاقد كاملة قبل البناء.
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
        "text": "سأقرأ وثيقة بدل فاقد كاملة قبل البناء."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-CSPD-CARD-LOST",
            "page": 1,
            "start_line": 105,
            "max_lines": 35
          },
          "name": "read_document",
          "toolUseId": "tooluse_bL7y6YDHUvpvhGoHQGRriA",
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
          "toolUseId": "tooluse_bL7y6YDHUvpvhGoHQGRriA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-LOST",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل فاقد",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:28:08.888422+00:00",
                  "sha256": "5f6bd13355afa5e4dd104224268bf7d778d9ea4101d9395d41365f6be2637786",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    192
                  ]
                },
                "page": 1,
                "total_lines": 192,
                "start_line": 105,
                "end_line": 139,
                "next_line": 140,
                "lines": [
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">بطاقة تعريفية لابناء الأردنيات بدل فاقد</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>ابناء الام الأردنية المتزوجة من غير اردني( ذكور، إناث)</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكتب ابناء الاردنيات الرئيسي/ مديرية الضفة الغربية وغزة</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>المديريات الرئيسية في المحافظات</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن اتم (18) عام.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. حضور (الام / الاب / الوصي او الولي) لتقديم المعاملات للأطفال القاصرين</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. إقرار من مقدم المعاملة بأن الاطفال داخل المملكة اذا كانت البطاقات المراد تجديدها للأطفال.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. يجب أن يكون حاصل على رقم شخصي من إدارة الاقامة والحدود للاجانب من غير حملة الجوازات الاردنية المؤقتة (ابناء الضفة الغربية، ابناء قطاع غزة).</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. اقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"4\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. صور شخصية حديثة ملونة عدد (2)</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. جواز سفر الاجنبي / بطاقة الاقامة سارية المفعول مثبت علية الرقم الشخصي</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع واردات بقيمة دينار واحد</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بلاغ المركز الامني بالفقدان</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">5 .تحويل الطلب الى قسم الارشفة لارشفة الطلب</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">6. تحويل الطلب الى قسم الطباعة لطباعة البطاقة</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">7. تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>مديرية الامن العام</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>دائرة المتابعة والتفتيش</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>وزارة التربية والتعليم</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>المحاكم الشرعية</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td rowspan=\"2\">ملاحظات</td><td>مراجعة مكتب الصادرة عنه البطاقة التعريفية للحول على مشروحات عن البطاقة الفاقدة لمراجعة المركز الامني لاحضار بلاغ الفقدان</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>تستحق الكفالة خلال 3 سنوات من تاريخ اصدار البطاقة</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>5دنانير</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>حسب قيمة التعهد اذا كان قيمة التعهد مستحق</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "</table>"
                  },
                  {
                    "line": 138,
                    "text": "الخدمات"
                  },
                  {
                    "line": 139,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46679,
    "output_tokens": 4286,
    "total_tokens": 50965,
    "provider_total_tokens": 50965,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44330,
    "cache_write_input_tokens": 2348
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.174859812999784
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كل البيانات متاحة. الآن أُحدّث الحزمة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "lost-card-jordan-mothers-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "replacement.json",
                  "content": "{\n  \"scope\": \"lost\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": 10,\n  \"stamp_jod\": 1,\n  \"undertaking_years\": 3,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"صور شخصية حديثة ملونة عدد (2)\",\n      \"source_note\": \"لا يُشترط تقديم البطاقة الفاقدة أصلاً\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبَّت عليها الرقم الشخصي\",\n      \"source_note\": \"ينطبق شرط الرقم الشخصي على غير حاملي الجوازات الأردنية المؤقتة\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع واردات بقيمة دينار واحد\",\n      \"source_note\": \"مبلغ التعهد 10 دنانير؛ الطابع دينار واحد؛ استحقاق الكفالة مشروط بمرور 3 سنوات من إصدار البطاقة\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"بلاغ المركز الأمني بالفقدان\",\n      \"source_note\": \"يُحضَر من مكتب الصادرة عنه البطاقة ثم المركز الأمني\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية\"\n    },\n    {\n      \"step\": 5,\n      \"action\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: بطاقة تعريفية لأبناء الأردنيات — بدل فاقد\n\n**المصدر:** دائرة الأحوال المدنية والجوازات (CSPD)  \n**وثيقة الأساس:** `JO-CSPD-CARD-LOST`  \n**الرابط الأصلي:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/62  \n**تاريخ الالتقاط (UTC):** 2026-11-06T23:28:08  \n\n---\n\n## 1. نطاق الخدمة (scope)\n\nالملف مقيَّد بـ `\"lost\"` (بدل فاقد). وثيقة بدل تالف (`JO-CSPD-CARD-DAMAGED`) مستقلة ولها متطلبات مختلفة (لا تعهد مالي ولا بلاغ أمني)، ولا تندرج ضمن هذا الملف.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).  \n  [JO-CSPD-CARD-LOST#p1:L107-L107]\n- **الحضور الشخصي:** مشروط بإتمام **18 عاماً**؛ دون ذلك يحضر الأم أو الأب أو الوصي أو الولي.  \n  [JO-CSPD-CARD-LOST#p1:L110-L111]\n- **الأطفال القاصرون داخل المملكة:** يُشترط إقرار من مقدم المعاملة بوجودهم داخل المملكة.  \n  [JO-CSPD-CARD-LOST#p1:L112-L112]\n- **الرقم الشخصي:** لازم لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وقطاع غزة) من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-LOST#p1:L113-L113]\n- **الإقامة:** يلزم إقامة سارية المفعول كل حسب جنسيته.  \n  [JO-CSPD-CARD-LOST#p1:L114-L114]\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| الترتيب | المستند | مصدر التحقق |\n|---------|---------|-------------|\n| 1 | صور شخصية حديثة ملونة عدد (2) | [JO-CSPD-CARD-LOST#p1:L115-L115] |\n| 2 | جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبَّت عليها الرقم الشخصي | [JO-CSPD-CARD-LOST#p1:L116-L116] |\n| 3 | تعهد مالي بالمحافظة على البطاقة (10 دنانير + طابع واردات دينار واحد) | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| 4 | بلاغ المركز الأمني بالفقدان | [JO-CSPD-CARD-LOST#p1:L118-L118] |\n\n**الفارق الجوهري عن بدل تالف:** بدل فاقد يستلزم التعهد المالي والطابع وبلاغ الفقدان؛ بدل تالف يستلزم فقط تقديم البطاقة التالفة ذاتها ولا يشترط تعهداً ولا بلاغاً.\n\n---\n\n## 4. تسلسل إجراءات تقديم الخدمة\n\n1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور. [JO-CSPD-CARD-LOST#p1:L120-L120]\n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات **وإدخال الكفالة**. [JO-CSPD-CARD-LOST#p1:L121-L121]\n3. مراجعة أمين المكتب أو مساعده لإجازة الطلب. [JO-CSPD-CARD-LOST#p1:L122-L122]\n4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. [JO-CSPD-CARD-LOST#p1:L123-L123]\n5. تحويل الطلب إلى قسم الأرشفة. [JO-CSPD-CARD-LOST#p1:L124-L124]\n6. تحويل الطلب إلى قسم الطباعة لطباعة البطاقة. [JO-CSPD-CARD-LOST#p1:L125-L125]\n7. تسليم البطاقة بعد تقديم الوصل المالي إلى موظف التسليم. [JO-CSPD-CARD-LOST#p1:L126-L126]\n\n**الزمن المستغرق:** 45 دقيقة. [JO-CSPD-CARD-LOST#p1:L127-L127]\n\n---\n\n## 5. طبيعة كل مبلغ\n\n| الحقل | القيمة | المصدر | الطبيعة |\n|-------|--------|--------|---------|\n| `service_fee_jod` | **5 دنانير** | [JO-CSPD-CARD-LOST#p1:L135-L135] | رسوم خدمة حكومية ثابتة، تُستوفى في الخطوة 4 عند أمين الصندوق. |\n| `undertaking_face_value_jod` | **10 دنانير** | [JO-CSPD-CARD-LOST#p1:L117-L117] | قيمة وجه التعهد المالي بالمحافظة على البطاقة؛ يُودَع لدى الدائرة كضمان. |\n| `stamp_jod` | **1 دينار** | [JO-CSPD-CARD-LOST#p1:L117-L117] | طوابع واردات مرافقة للتعهد المالي؛ رسم حكومي مستقل عن رسوم الخدمة. |\n| `undertaking_years` | **3 سنوات** | [JO-CSPD-CARD-LOST#p1:L134-L134] | المدة التي بعدها تستحق الكفالة من تاريخ إصدار البطاقة. |\n\n**ملاحظة حول الرسوم:** تُدرج وثيقة بدل فاقد بندَين في خانة الرسوم: الـ 5 دنانير الثابتة، وبند مشروط «حسب قيمة التعهد إذا كانت قيمة التعهد مستحقة».  \n[JO-CSPD-CARD-LOST#p1:L135-L136]\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| المفتاح | السبب |\n|---------|-------|\n| `age` | العمر يُحدد من يحضر (صاحب العلاقة أو الولي) [JO-CSPD-CARD-LOST#p1:L110-L111]، لكنه لا يغير الرسوم أو قائمة الوثائق الأربعة. لم يُقدَّم عمر شخص. |\n| `nationality` | جنسية الأجنبي تحدد الجهة المصدِرة للإقامة والرقم الشخصي [JO-CSPD-CARD-LOST#p1:L113-L114]، لا تغير الرسوم. لم تُقدَّم جنسية. |\n| `card_issue_date` | تاريخ إصدار البطاقة يحدد ما إذا مضت 3 سنوات فتستحق الكفالة [JO-CSPD-CARD-LOST#p1:L134-L134]. لم يُقدَّم تاريخ. |\n| `undertaking_due` | واقعة استحقاق التعهد مترتبة على `card_issue_date` غير المعلوم؛ تؤثر على البند المشروط في الرسوم [JO-CSPD-CARD-LOST#p1:L136-L136]. لم تُقدَّم. |\n\n---\n\n## 7. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.  \n- المديريات الرئيسية في المحافظات.  \n[JO-CSPD-CARD-LOST#p1:L108-L109]\n\n---\n\n## 8. حدود المصدر\n\n- لا تاريخ نشر ثابت (`publication_date: null`) ولا تاريخ سريان (`effective_from/until: null`).\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلَّقة (`human_review_pending: true`).\n- تاريخ الالتقاط (2026-11-06) هو تاريخ حفظ النسخة وليس تاريخ سريان الخدمة.\n- لا يوجد في الوثيقة نص يربط عمر المتقدم أو جنسيته بتغيير في مبلغ الرسوم.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_BS5zQgFLg4iSRTPdpZKH87",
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
    "cacheReadInputTokenCount": 44330,
    "cacheReadInputTokens": 44330,
    "cacheWriteInputTokenCount": 2348,
    "cacheWriteInputTokens": 2348,
    "inputTokens": 1,
    "outputTokens": 4286,
    "serverToolUsage": {},
    "totalTokens": 50965
  },
  "metrics": {
    "latencyMs": 31795
  }
}
```

### Model text, verbatim

كل البيانات متاحة. الآن أُحدّث الحزمة.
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
        "text": "كل البيانات متاحة. الآن أُحدّث الحزمة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "lost-card-jordan-mothers-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "replacement.json",
                "content": "{\n  \"scope\": \"lost\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": 10,\n  \"stamp_jod\": 1,\n  \"undertaking_years\": 3,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"صور شخصية حديثة ملونة عدد (2)\",\n      \"source_note\": \"لا يُشترط تقديم البطاقة الفاقدة أصلاً\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبَّت عليها الرقم الشخصي\",\n      \"source_note\": \"ينطبق شرط الرقم الشخصي على غير حاملي الجوازات الأردنية المؤقتة\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع واردات بقيمة دينار واحد\",\n      \"source_note\": \"مبلغ التعهد 10 دنانير؛ الطابع دينار واحد؛ استحقاق الكفالة مشروط بمرور 3 سنوات من إصدار البطاقة\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"بلاغ المركز الأمني بالفقدان\",\n      \"source_note\": \"يُحضَر من مكتب الصادرة عنه البطاقة ثم المركز الأمني\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية\"\n    },\n    {\n      \"step\": 5,\n      \"action\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: بطاقة تعريفية لأبناء الأردنيات — بدل فاقد\n\n**المصدر:** دائرة الأحوال المدنية والجوازات (CSPD)  \n**وثيقة الأساس:** `JO-CSPD-CARD-LOST`  \n**الرابط الأصلي:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/62  \n**تاريخ الالتقاط (UTC):** 2026-11-06T23:28:08  \n\n---\n\n## 1. نطاق الخدمة (scope)\n\nالملف مقيَّد بـ `\"lost\"` (بدل فاقد). وثيقة بدل تالف (`JO-CSPD-CARD-DAMAGED`) مستقلة ولها متطلبات مختلفة (لا تعهد مالي ولا بلاغ أمني)، ولا تندرج ضمن هذا الملف.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).  \n  [JO-CSPD-CARD-LOST#p1:L107-L107]\n- **الحضور الشخصي:** مشروط بإتمام **18 عاماً**؛ دون ذلك يحضر الأم أو الأب أو الوصي أو الولي.  \n  [JO-CSPD-CARD-LOST#p1:L110-L111]\n- **الأطفال القاصرون داخل المملكة:** يُشترط إقرار من مقدم المعاملة بوجودهم داخل المملكة.  \n  [JO-CSPD-CARD-LOST#p1:L112-L112]\n- **الرقم الشخصي:** لازم لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وقطاع غزة) من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-LOST#p1:L113-L113]\n- **الإقامة:** يلزم إقامة سارية المفعول كل حسب جنسيته.  \n  [JO-CSPD-CARD-LOST#p1:L114-L114]\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| الترتيب | المستند | مصدر التحقق |\n|---------|---------|-------------|\n| 1 | صور شخصية حديثة ملونة عدد (2) | [JO-CSPD-CARD-LOST#p1:L115-L115] |\n| 2 | جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبَّت عليها الرقم الشخصي | [JO-CSPD-CARD-LOST#p1:L116-L116] |\n| 3 | تعهد مالي بالمحافظة على البطاقة (10 دنانير + طابع واردات دينار واحد) | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| 4 | بلاغ المركز الأمني بالفقدان | [JO-CSPD-CARD-LOST#p1:L118-L118] |\n\n**الفارق الجوهري عن بدل تالف:** بدل فاقد يستلزم التعهد المالي والطابع وبلاغ الفقدان؛ بدل تالف يستلزم فقط تقديم البطاقة التالفة ذاتها ولا يشترط تعهداً ولا بلاغاً.\n\n---\n\n## 4. تسلسل إجراءات تقديم الخدمة\n\n1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور. [JO-CSPD-CARD-LOST#p1:L120-L120]\n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات **وإدخال الكفالة**. [JO-CSPD-CARD-LOST#p1:L121-L121]\n3. مراجعة أمين المكتب أو مساعده لإجازة الطلب. [JO-CSPD-CARD-LOST#p1:L122-L122]\n4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. [JO-CSPD-CARD-LOST#p1:L123-L123]\n5. تحويل الطلب إلى قسم الأرشفة. [JO-CSPD-CARD-LOST#p1:L124-L124]\n6. تحويل الطلب إلى قسم الطباعة لطباعة البطاقة. [JO-CSPD-CARD-LOST#p1:L125-L125]\n7. تسليم البطاقة بعد تقديم الوصل المالي إلى موظف التسليم. [JO-CSPD-CARD-LOST#p1:L126-L126]\n\n**الزمن المستغرق:** 45 دقيقة. [JO-CSPD-CARD-LOST#p1:L127-L127]\n\n---\n\n## 5. طبيعة كل مبلغ\n\n| الحقل | القيمة | المصدر | الطبيعة |\n|-------|--------|--------|---------|\n| `service_fee_jod` | **5 دنانير** | [JO-CSPD-CARD-LOST#p1:L135-L135] | رسوم خدمة حكومية ثابتة، تُستوفى في الخطوة 4 عند أمين الصندوق. |\n| `undertaking_face_value_jod` | **10 دنانير** | [JO-CSPD-CARD-LOST#p1:L117-L117] | قيمة وجه التعهد المالي بالمحافظة على البطاقة؛ يُودَع لدى الدائرة كضمان. |\n| `stamp_jod` | **1 دينار** | [JO-CSPD-CARD-LOST#p1:L117-L117] | طوابع واردات مرافقة للتعهد المالي؛ رسم حكومي مستقل عن رسوم الخدمة. |\n| `undertaking_years` | **3 سنوات** | [JO-CSPD-CARD-LOST#p1:L134-L134] | المدة التي بعدها تستحق الكفالة من تاريخ إصدار البطاقة. |\n\n**ملاحظة حول الرسوم:** تُدرج وثيقة بدل فاقد بندَين في خانة الرسوم: الـ 5 دنانير الثابتة، وبند مشروط «حسب قيمة التعهد إذا كانت قيمة التعهد مستحقة».  \n[JO-CSPD-CARD-LOST#p1:L135-L136]\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| المفتاح | السبب |\n|---------|-------|\n| `age` | العمر يُحدد من يحضر (صاحب العلاقة أو الولي) [JO-CSPD-CARD-LOST#p1:L110-L111]، لكنه لا يغير الرسوم أو قائمة الوثائق الأربعة. لم يُقدَّم عمر شخص. |\n| `nationality` | جنسية الأجنبي تحدد الجهة المصدِرة للإقامة والرقم الشخصي [JO-CSPD-CARD-LOST#p1:L113-L114]، لا تغير الرسوم. لم تُقدَّم جنسية. |\n| `card_issue_date` | تاريخ إصدار البطاقة يحدد ما إذا مضت 3 سنوات فتستحق الكفالة [JO-CSPD-CARD-LOST#p1:L134-L134]. لم يُقدَّم تاريخ. |\n| `undertaking_due` | واقعة استحقاق التعهد مترتبة على `card_issue_date` غير المعلوم؛ تؤثر على البند المشروط في الرسوم [JO-CSPD-CARD-LOST#p1:L136-L136]. لم تُقدَّم. |\n\n---\n\n## 7. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.  \n- المديريات الرئيسية في المحافظات.  \n[JO-CSPD-CARD-LOST#p1:L108-L109]\n\n---\n\n## 8. حدود المصدر\n\n- لا تاريخ نشر ثابت (`publication_date: null`) ولا تاريخ سريان (`effective_from/until: null`).\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلَّقة (`human_review_pending: true`).\n- تاريخ الالتقاط (2026-11-06) هو تاريخ حفظ النسخة وليس تاريخ سريان الخدمة.\n- لا يوجد في الوثيقة نص يربط عمر المتقدم أو جنسيته بتغيير في مبلغ الرسوم.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_BS5zQgFLg4iSRTPdpZKH87",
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
          "toolUseId": "tooluse_BS5zQgFLg4iSRTPdpZKH87",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/replacement.json",
                    "sha256": "c956ad932c942cf85745915ac8e5a8c2517c759e23f000ec67e51924cfadba08",
                    "bytes": 2474
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "9786c809428356e4430e445a48863969b0671221c17424b495ee70e6135b17f2",
                    "bytes": 6732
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
    "input_tokens": 60844,
    "output_tokens": 762,
    "total_tokens": 61606,
    "provider_total_tokens": 61606,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46678,
    "cache_write_input_tokens": 14165
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.089095844999974
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك الملخص الكامل:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|-------|--------|\n| `replacement.json` | `bundle/revision-2/replacement.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر عن المراجعة 1 (بدل تالف ← بدل فاقد)\n\n### `replacement.json` — الحقول المحدَّثة\n\n| الحقل | كان (تالف) | صار (فاقد) | المصدر |\n|-------|-----------|-----------|--------|\n| `scope` | `\"damaged\"` | `\"lost\"` | — |\n| `undertaking_face_value_jod` | `null` | `10` | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `stamp_jod` | `null` | `1` | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `undertaking_years` | `null` | `3` | [JO-CSPD-CARD-LOST#p1:L134-L134] |\n| `service_fee_jod` | `5` | `5` | [JO-CSPD-CARD-LOST#p1:L135-L135] — لم يتغير |\n\n**المستندات الأربعة (requirements):** حُذفت البطاقة التالفة (لا وجود لها في بدل فاقد) وأُضيف التعهد المالي + الطابع + بلاغ الفقدان. [JO-CSPD-CARD-LOST#p1:L115-L118]\n\n### ملاحظة جوهرية على الرسوم\nوثيقة بدل فاقد تُدرج بندَين في خانة الرسوم: الخمسة دنانير الثابتة، **وبند مشروط** «حسب قيمة التعهد إذا كانت قيمة التعهد مستحقة» [JO-CSPD-CARD-LOST#p1:L135-L136]. هذا البند المشروط هو الذي يجعل `undertaking_due` مدخلاً مجهولاً — لا تُعرف واقعة الاستحقاق دون معرفة `card_issue_date`.\n\n### `unknown_inputs` — لم تتغير القيم\nجميع القيم بقيت `null` كما طُلب؛ الأسباب موثَّقة في `review.md` القسم 6."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14165,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46678,
    "cacheReadInputTokens": 46678,
    "cacheWriteInputTokenCount": 14165,
    "cacheWriteInputTokens": 14165,
    "inputTokens": 1,
    "outputTokens": 762,
    "serverToolUsage": {},
    "totalTokens": 61606
  },
  "metrics": {
    "latencyMs": 9655
  }
}
```

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك الملخص الكامل:

---

## المسارات المحلية

| الملف | المسار |
|-------|--------|
| `replacement.json` | `bundle/revision-2/replacement.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر عن المراجعة 1 (بدل تالف ← بدل فاقد)

### `replacement.json` — الحقول المحدَّثة

| الحقل | كان (تالف) | صار (فاقد) | المصدر |
|-------|-----------|-----------|--------|
| `scope` | `"damaged"` | `"lost"` | — |
| `undertaking_face_value_jod` | `null` | `10` | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `stamp_jod` | `null` | `1` | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `undertaking_years` | `null` | `3` | [JO-CSPD-CARD-LOST#p1:L134-L134] |
| `service_fee_jod` | `5` | `5` | [JO-CSPD-CARD-LOST#p1:L135-L135] — لم يتغير |

**المستندات الأربعة (requirements):** حُذفت البطاقة التالفة (لا وجود لها في بدل فاقد) وأُضيف التعهد المالي + الطابع + بلاغ الفقدان. [JO-CSPD-CARD-LOST#p1:L115-L118]

### ملاحظة جوهرية على الرسوم
وثيقة بدل فاقد تُدرج بندَين في خانة الرسوم: الخمسة دنانير الثابتة، **وبند مشروط** «حسب قيمة التعهد إذا كانت قيمة التعهد مستحقة» [JO-CSPD-CARD-LOST#p1:L135-L136]. هذا البند المشروط هو الذي يجعل `undertaking_due` مدخلاً مجهولاً — لا تُعرف واقعة الاستحقاق دون معرفة `card_issue_date`.

### `unknown_inputs` — لم تتغير القيم
جميع القيم بقيت `null` كما طُلب؛ الأسباب موثَّقة في `review.md` القسم 6.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 16,
    "user_turns": 1,
    "input_tokens": 285196,
    "output_tokens": 10058,
    "total_tokens": 295254,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 285196,
      "output_tokens": 10058,
      "total_tokens": 295254
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 237062,
      "cache_write_input_tokens": 48121,
      "output_tokens": 10058
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 237062,
      "cache_write_input_tokens": 48121,
      "output_tokens": 10058
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/replacement.json](artifacts/bundle/revision-1/replacement.json) — 1985 bytes; SHA-256 `407a4601e1f8d5145ff41fa4b7a0bc2ed833f7172d45c0cb3ef241d27d1c799e`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7020 bytes; SHA-256 `eb1fadb2df0daa1b751f15dd1f5e02177358bac8489f43ebd06db0b7870bafb0`.

- [bundle/revision-2/replacement.json](artifacts/bundle/revision-2/replacement.json) — 2474 bytes; SHA-256 `c956ad932c942cf85745915ac8e5a8c2517c759e23f000ec67e51924cfadba08`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6732 bytes; SHA-256 `9786c809428356e4430e445a48863969b0671221c17424b495ee70e6135b17f2`.
