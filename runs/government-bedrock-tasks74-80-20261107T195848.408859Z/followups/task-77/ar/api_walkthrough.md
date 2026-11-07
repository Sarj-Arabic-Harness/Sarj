# Exact Bedrock Converse walkthrough — GOV-TA-SA-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-009-ar",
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
    "interface_id": "government-interactive-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "3708eddbb9d542cd2743d9f89f07d6c51dfece8e75eb546c7bd72ef8bba75ba1",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "46015daa6d328bc0f7d0f524ccdd73e9dbb90e05b0f74f8f6b26655ad64e6f00",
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
  "thinking": "provider_default_no_explicit_override",
  "browser_replay": {
    "engine": "Chromium 154.0.8037.57 built on Debian GNU/Linux 13 (trixie)",
    "playwright": "1.56.0",
    "mode": "static_retained_html_chromium_no_live_backend"
  }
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
        "name": "read_document",
        "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها. يجب زيارة المصدر أو تنزيله أولاً عبر المتصفح.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد المحفوظ؛ يوضح عنوان الوثيقة مصدرها. إرجاع الرابط لا ينفذ طلباً حياً.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات القابلة للقراءة؛ متن HTML الكامل أو الملف النصي UTF-8 صفحة واحدة، وكل ورقة مصنف صفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
      "toolSpec": {
        "name": "browser_open",
        "description": "افتح في Chromium صفحة بداية محفوظة أو رابط HTML سبق رصده. يعرض HTML الأصلي الثابت مع تعطيل البرامج النصية والملفات الخارجية؛ لا توجد خدمة حكومية حية. يعيد نص الصفحة وروابطها على دفعات. الوجهة غير المحفوظة تعيد خطأ دون إنشاء محتوى.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "url": {
                "type": "string",
                "description": "الرابط العام الدقيق."
              }
            },
            "required": [
              "url"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_observe",
        "description": "افحص DOM الصفحة الحالية. يمكنك ترشيح نص الرابط أو تسميته أو عنوانه بمقطع حرفي؛ offset وlimit يقسمان النتائج. مراجع الروابط تخص الصفحة الحالية. النص محدود بـ12000 حرف؛ توفر read_document الأسطر الميكانيكية الكاملة بعد زيارة المصدر أو تنزيله.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "offset": {
                "type": "integer",
                "minimum": 0
              },
              "limit": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              },
              "query": {
                "type": "string",
                "description": "مقطع حرفي لترشيح الروابط دون تمييز حالة الأحرف."
              }
            },
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_follow",
        "description": "انقر رابط HTML مرصوداً باستخدام مرجعه في DOM الحالي. توجه الروابط التي تفتح تبويباً جديداً إلى هذا التبويب. تتاح الوجهات المحفوظة فقط.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "مرجع الرابط المرصود في DOM."
              }
            },
            "required": [
              "ref"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_download",
        "description": "نزّل رابط ملف مرصود عبر Chromium إلى مساحة العمل المحلية. تتحقق الأداة من مطابقة البايتات للأصل الكامل. بعدها يمكن قراءة النص بأداة read_document ونسخ الملف بأداة save_bundle.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\"},\"path\":{\"type\":\"string\"},\"sha256\":{\"type\":\"string\"},\"bytes\":{\"type\":\"integer\"},\"url\":{\"type\":\"string\"}},\"required\":[\"document_id\",\"path\",\"sha256\",\"bytes\",\"url\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "مرجع رابط الملف المرصود."
              }
            },
            "required": [
              "ref"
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
        "text": "ابدأ من صفحة مطوري الأنظمة https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx واعثر على معيار المتطلبات الأمنية الأصلي للفوترة الإلكترونية ونزّله. أعد حزمة مراجعة لفريق سيختبر رمز QR والختم وتتابع الفواتير لفاتورة ضريبية مبسطة وملاحظاتها. لا توجد فاتورة أو مفاتيح للاختبار الآن. نحتاج ترتيب اعتماد الخطوات، وماذا يبقى غير مختبَر، والفرق بين طول UTF-8 والحروف وما يدخل في حقول QR، ودور الشهادة والمعلومات السرية. احفظ الأصل security_standard.pdf وreview.md وresult.json بمفاتيح standard_version، standard_date، qr_max_characters، tag_bytes، length_bytes، hash_bytes، previous_invoice_hash_algorithm، tag5_business_term، simplified_ca_signature_tag، qr_encoding_steps (مصفوفة نصوص)، unknown_inputs (كائن مفاتيحه invoice_xml,signing_key,certificate,secret,previous_invoice وقيم null). لا تولد توقيعاً مثالياً ولا تزعم مطابقة نظام غير مفحوص. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي. standard_version نص رقم الإصدار وstandard_date بصيغة YYYY-MM-DD، والحدود والأطوال وأرقام الوسوم أعداد. يمكن كتابة اسم خوارزمية التجزئة بالتهجئة التقنية المكافئة للمصدر."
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
    "input_tokens": 10638,
    "output_tokens": 117,
    "total_tokens": 10755,
    "provider_total_tokens": 10755,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 9879,
    "cache_write_input_tokens": 756
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.058869043999948
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفتح صفحة مطوري الأنظمة في هيئة الزكاة والضريبة والجمارك."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_WAIhrE8sIKsiHhPz5o81SI",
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
        "inputTokens": 756,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9879,
    "cacheReadInputTokens": 9879,
    "cacheWriteInputTokenCount": 756,
    "cacheWriteInputTokens": 756,
    "inputTokens": 3,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 10755
  },
  "metrics": {
    "latencyMs": 1542
  }
}
```

### Model text, verbatim

سأبدأ بفتح صفحة مطوري الأنظمة في هيئة الزكاة والضريبة والجمارك.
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
        "text": "سأبدأ بفتح صفحة مطوري الأنظمة في هيئة الزكاة والضريبة والجمارك."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_WAIhrE8sIKsiHhPz5o81SI",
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
          "toolUseId": "tooluse_WAIhrE8sIKsiHhPz5o81SI",
          "content": [
            {
              "json": {
                "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx",
                "title": "مطورو الأنظمة",
                "document_id": "SA-DEVELOPERS",
                "links": [
                  {
                    "ref": "1",
                    "text": "20260420956",
                    "url": "https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license",
                    "label": "DGA Platform License",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "اتصل بنا",
                    "url": "https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx",
                    "label": "Contact Us",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx",
                    "label": "تطبيقات الهيئة للهواتف المحمولة",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "ZATCA Home",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "تسجيل الدخول",
                    "url": "https://zatca.gov.sa/ar/login/Pages/login.aspx",
                    "label": "Login",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "بحث AI",
                    "url": "https://zatca.gov.sa/ar/Pages/search-ai.aspx",
                    "label": "بحث AI",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "gaztinternet",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "الرئيسية",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "الفوترة الإلكترونية",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "مشاركة",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "طباعة",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "اضافة للمفضلة",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/TechnicalRequirementsSpec.aspx",
                    "label": "arrow",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "",
                    "url": "https://sandbox.zatca.gov.sa/",
                    "label": "arrow",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "أضف تعليق",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "نعم",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "لا",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "بيان المشاركة الإلكترونية",
                    "url": "https://my.gov.sa/ar/content/e-participation#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "قواعد المشاركة",
                    "url": "https://my.gov.sa/ar/content/subscribe#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "",
                    "url": "https://twitter.com/zatca_sa",
                    "label": "X",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "",
                    "url": "https://www.instagram.com/zatca_sa/",
                    "label": "Instagram",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "",
                    "url": "https://www.linkedin.com/company/zatca_sa/",
                    "label": "LinkedIn",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "",
                    "url": "https://www.youtube.com/zatcasa",
                    "label": "YouTube",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "",
                    "url": "https://www.snapchat.com/@zatca_sa",
                    "label": "snapchat",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "",
                    "url": "https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html",
                    "label": "الدعم الفني بلغة الإشارة",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "",
                    "url": "https://apps.apple.com/sa/app/zatca/id1517289036",
                    "label": "App Store",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "",
                    "url": "https://play.google.com/store/apps/details?id=com.gazt.egazt",
                    "label": "Google Play",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "",
                    "url": "https://www.vision2030.gov.sa/ar/",
                    "label": "Vision 2030",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "سياسة الخصوصية",
                    "url": "https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "",
                    "url": "https://zatca.gov.sa/",
                    "label": "Back to Home",
                    "visible": false
                  },
                  {
                    "ref": "34",
                    "text": "عن الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/Pages/AboutZATCA.aspx",
                    "label": "عن الهيئة",
                    "visible": false
                  },
                  {
                    "ref": "35",
                    "text": "أعضاء مجلس الإدارة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/BoardMembers/Pages/default.aspx",
                    "label": "أعضاء مجلس الإدارة",
                    "visible": false
                  },
                  {
                    "ref": "36",
                    "text": "أعضاء اللجنة الشرعية",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ShariaMembers/Pages/default.aspx",
                    "label": "أعضاء اللجنة الشرعية",
                    "visible": false
                  },
                  {
                    "ref": "37",
                    "text": "قيادات الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCALeadership/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "38",
                    "text": "شركاؤنا",
                    "url": "https://zatca.gov.sa/ar/AboutUs/OurPartners/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "39",
                    "text": "برامج حديثي التخرج",
                    "url": "https://zatca.gov.sa/ar/AboutUs/graduation-programs/Pages/default.aspx",
                    "label": "برامج حديثي التخرج",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "إحصائيات الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZatcaStatistics/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  }
                ],
                "total_links": 81,
                "query": "",
                "next_offset": 40,
                "text": "Loading...\nموقع حكومي رسمي تابع لحكومة المملكة العربية السعودية\nكيف تتحقق؟ \nروابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa\n\nجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa\n\nالمواقع الإلكترونية الحكومية تستخدم بروتوكول\n\nالمواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير.\n\nمسجل لدى هيئة الحكومة الرقمية برقم :\n\n20260420956\n English\n اتصل بنا\n \nالأوامر الصوتية\nحجم الخط\n \nالوضع الرمادي\n البحث\n تسجيل الدخول\nبحث\n  \nبحث  بحث AI\nاقتراحات\n الزكاة  الجمارك  ضريبة القيمة المضافة  الإقرار الضريبي  التصرفات العقارية\ngaztinternet\nالرئيسية\nالفوترة الإلكترونية\nمطورو الأنظمة\nمطورو الأنظمة\nالمتطلبات والمواصفات الفنية\nبوابة مطوري أنظمة الفوترة الإلكترونية\nالتعليقات والاقتراحات\n\nلأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة.\n\nأضف تعليق\nأضف تعليق\n* الاسم \n* البريد الإلكتروني \n* التعليق \nإلغاء \n\nآخر تحديث: 10 أغسطس 2026 01:54 م المملكة العربية السعودية\n\n0  من الزوار أعجبهم محتوى الصفحة من أصل  0  مشاركة\n\nهل استفدت من المعلومات المقدمة في هذه الصفحة؟\n\nنعم لا\nأضف السبب (اختر من خيار واحد إلى خياران)\nأنا ذكر\nأنثى\n\nلمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية وقواعد المشاركة\n\n إلغاء\nوسائل التواصل الاجتماعي\n    \nأدوات الوصول\n    \nحمل تطبيقات الجوال\n \n\nجميع الحقوق محفوظة 2026 © ZATCA.GOV.SA\n\nتم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك\n\nآخر تحديث للموقع في\n\n  \nمغادرة الموقع\n\nسيتم توجيهك إلى موقع خارجي غير تابع لهيئة الزكاة والضريبة والجمارك، هل ترغب بالمتابعة؟\n\nإلغاء المتابعه\nملفات تعريف الارتباط\nهذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف الارتباط.\nسياسة الخصوصية\nقبول رفض إدارة ملفات تعريف الارتباط",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 13828,
    "output_tokens": 76,
    "total_tokens": 13904,
    "provider_total_tokens": 13904,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10635,
    "cache_write_input_tokens": 3192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.400813465000283
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى رابط \"المتطلبات والمواصفات الفنية\". سأفتحه."
        },
        {
          "toolUse": {
            "input": {
              "ref": "16"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_QH0M1a92W2aEn2uBrsScSo",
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
        "inputTokens": 3192,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10635,
    "cacheReadInputTokens": 10635,
    "cacheWriteInputTokenCount": 3192,
    "cacheWriteInputTokens": 3192,
    "inputTokens": 1,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 13904
  },
  "metrics": {
    "latencyMs": 1444
  }
}
```

### Model text, verbatim

أرى رابط "المتطلبات والمواصفات الفنية". سأفتحه.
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
        "text": "أرى رابط \"المتطلبات والمواصفات الفنية\". سأفتحه."
      },
      {
        "toolUse": {
          "input": {
            "ref": "16"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_QH0M1a92W2aEn2uBrsScSo",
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
          "toolUseId": "tooluse_QH0M1a92W2aEn2uBrsScSo",
          "content": [
            {
              "json": {
                "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/TechnicalRequirementsSpec.aspx",
                "title": "المتطلبات والمواصفات الفنية",
                "document_id": "SA-TECH",
                "links": [
                  {
                    "ref": "1",
                    "text": "20260420956",
                    "url": "https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license",
                    "label": "DGA Platform License",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "اتصل بنا",
                    "url": "https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx",
                    "label": "Contact Us",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx",
                    "label": "تطبيقات الهيئة للهواتف المحمولة",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "ZATCA Home",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "تسجيل الدخول",
                    "url": "https://zatca.gov.sa/ar/login/Pages/login.aspx",
                    "label": "Login",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "بحث AI",
                    "url": "https://zatca.gov.sa/ar/Pages/search-ai.aspx",
                    "label": "بحث AI",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "gaztinternet",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "الرئيسية",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "الفوترة الإلكترونية",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "مطورو الأنظمة",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "مشاركة",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "طباعة",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "اضافة للمفضلة",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/E-Invoice-specifications.aspx",
                    "label": "arrow",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/Security-Requirements.aspx",
                    "label": "arrow",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "أضف تعليق",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "نعم",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "لا",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "بيان المشاركة الإلكترونية",
                    "url": "https://my.gov.sa/ar/content/e-participation#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "قواعد المشاركة",
                    "url": "https://my.gov.sa/ar/content/subscribe#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "",
                    "url": "https://twitter.com/zatca_sa",
                    "label": "X",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "",
                    "url": "https://www.instagram.com/zatca_sa/",
                    "label": "Instagram",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "",
                    "url": "https://www.linkedin.com/company/zatca_sa/",
                    "label": "LinkedIn",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "",
                    "url": "https://www.youtube.com/zatcasa",
                    "label": "YouTube",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "",
                    "url": "https://www.snapchat.com/@zatca_sa",
                    "label": "snapchat",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "",
                    "url": "https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html",
                    "label": "الدعم الفني بلغة الإشارة",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "",
                    "url": "https://apps.apple.com/sa/app/zatca/id1517289036",
                    "label": "App Store",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "",
                    "url": "https://play.google.com/store/apps/details?id=com.gazt.egazt",
                    "label": "Google Play",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "",
                    "url": "https://www.vision2030.gov.sa/ar/",
                    "label": "Vision 2030",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "سياسة الخصوصية",
                    "url": "https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "",
                    "url": "https://zatca.gov.sa/",
                    "label": "Back to Home",
                    "visible": false
                  },
                  {
                    "ref": "35",
                    "text": "عن الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/Pages/AboutZATCA.aspx",
                    "label": "عن الهيئة",
                    "visible": false
                  },
                  {
                    "ref": "36",
                    "text": "أعضاء مجلس الإدارة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/BoardMembers/Pages/default.aspx",
                    "label": "أعضاء مجلس الإدارة",
                    "visible": false
                  },
                  {
                    "ref": "37",
                    "text": "أعضاء اللجنة الشرعية",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ShariaMembers/Pages/default.aspx",
                    "label": "أعضاء اللجنة الشرعية",
                    "visible": false
                  },
                  {
                    "ref": "38",
                    "text": "قيادات الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCALeadership/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "39",
                    "text": "شركاؤنا",
                    "url": "https://zatca.gov.sa/ar/AboutUs/OurPartners/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "برامج حديثي التخرج",
                    "url": "https://zatca.gov.sa/ar/AboutUs/graduation-programs/Pages/default.aspx",
                    "label": "برامج حديثي التخرج",
                    "visible": false
                  }
                ],
                "total_links": 82,
                "query": "",
                "next_offset": 40,
                "text": "Loading...\nموقع حكومي رسمي تابع لحكومة المملكة العربية السعودية\nكيف تتحقق؟ \nروابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa\n\nجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa\n\nالمواقع الإلكترونية الحكومية تستخدم بروتوكول\n\nالمواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير.\n\nمسجل لدى هيئة الحكومة الرقمية برقم :\n\n20260420956\n English\n اتصل بنا\n \nالأوامر الصوتية\nحجم الخط\n \nالوضع الرمادي\n البحث\n تسجيل الدخول\nبحث\n  \nبحث  بحث AI\nاقتراحات\n الزكاة  الجمارك  ضريبة القيمة المضافة  الإقرار الضريبي  التصرفات العقارية\ngaztinternet\nالرئيسية\nالفوترة الإلكترونية\nمطورو الأنظمة\nالمتطلبات والمواصفات الفنية\nالمتطلبات والمواصفات الفنية\nمواصفات الفاتورة\nالمتطلبات الأمنية\nالتعليقات والاقتراحات\n\nلأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة.\n\nأضف تعليق\nأضف تعليق\n* الاسم \n* البريد الإلكتروني \n* التعليق \nإلغاء \n\nآخر تحديث: 10 أغسطس 2026 01:54 م المملكة العربية السعودية\n\n0  من الزوار أعجبهم محتوى الصفحة من أصل  0  مشاركة\n\nهل استفدت من المعلومات المقدمة في هذه الصفحة؟\n\nنعم لا\nأضف السبب (اختر من خيار واحد إلى خياران)\nأنا ذكر\nأنثى\n\nلمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية وقواعد المشاركة\n\n إلغاء\nوسائل التواصل الاجتماعي\n    \nأدوات الوصول\n    \nحمل تطبيقات الجوال\n \n\nجميع الحقوق محفوظة 2026 © ZATCA.GOV.SA\n\nتم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك\n\nآخر تحديث للموقع في\n\n  \nمغادرة الموقع\n\nسيتم توجيهك إلى موقع خارجي غير تابع لهيئة الزكاة والضريبة والجمارك، هل ترغب بالمتابعة؟\n\nإلغاء المتابعه\nملفات تعريف الارتباط\nهذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف الارتباط.\nسياسة الخصوصية\nقبول رفض إدارة ملفات تعريف الارتباط",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 17013,
    "output_tokens": 75,
    "total_tokens": 17088,
    "provider_total_tokens": 17088,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13827,
    "cache_write_input_tokens": 3185
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7448802019998766
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى رابط \"المتطلبات الأمنية\". سأفتح صفحتها."
        },
        {
          "toolUse": {
            "input": {
              "ref": "18"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_DcMpURMlBQoprFNBIvHyv4",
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
        "inputTokens": 3185,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13827,
    "cacheReadInputTokens": 13827,
    "cacheWriteInputTokenCount": 3185,
    "cacheWriteInputTokens": 3185,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 17088
  },
  "metrics": {
    "latencyMs": 1474
  }
}
```

### Model text, verbatim

أرى رابط "المتطلبات الأمنية". سأفتح صفحتها.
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
        "text": "أرى رابط \"المتطلبات الأمنية\". سأفتح صفحتها."
      },
      {
        "toolUse": {
          "input": {
            "ref": "18"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_DcMpURMlBQoprFNBIvHyv4",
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
          "toolUseId": "tooluse_DcMpURMlBQoprFNBIvHyv4",
          "content": [
            {
              "json": {
                "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/Security-Requirements.aspx",
                "title": "المتطلبات الأمنية",
                "document_id": "SA-SECURITY-PAGE",
                "links": [
                  {
                    "ref": "1",
                    "text": "20260420956",
                    "url": "https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license",
                    "label": "DGA Platform License",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "اتصل بنا",
                    "url": "https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx",
                    "label": "Contact Us",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx",
                    "label": "تطبيقات الهيئة للهواتف المحمولة",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "ZATCA Home",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "تسجيل الدخول",
                    "url": "https://zatca.gov.sa/ar/login/Pages/login.aspx",
                    "label": "Login",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "بحث AI",
                    "url": "https://zatca.gov.sa/ar/Pages/search-ai.aspx",
                    "label": "بحث AI",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "gaztinternet",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "الرئيسية",
                    "url": "https://zatca.gov.sa/ar/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "الفوترة الإلكترونية",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "مطورو الأنظمة",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "مشاركة",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "طباعة",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "",
                    "url": "javascript:void(0)",
                    "label": "اضافة للمفضلة",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "للتحميل اضغط هنا",
                    "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "أضف تعليق",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "نعم",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "لا",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "بيان المشاركة الإلكترونية",
                    "url": "https://my.gov.sa/ar/content/e-participation#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "قواعد المشاركة",
                    "url": "https://my.gov.sa/ar/content/subscribe#section-1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "",
                    "url": "https://twitter.com/zatca_sa",
                    "label": "X",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "",
                    "url": "https://www.instagram.com/zatca_sa/",
                    "label": "Instagram",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "",
                    "url": "https://www.linkedin.com/company/zatca_sa/",
                    "label": "LinkedIn",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "",
                    "url": "https://www.youtube.com/zatcasa",
                    "label": "YouTube",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "",
                    "url": "https://www.snapchat.com/@zatca_sa",
                    "label": "snapchat",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "",
                    "url": "https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html",
                    "label": "الدعم الفني بلغة الإشارة",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "",
                    "url": "https://apps.apple.com/sa/app/zatca/id1517289036",
                    "label": "App Store",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "",
                    "url": "https://play.google.com/store/apps/details?id=com.gazt.egazt",
                    "label": "Google Play",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "",
                    "url": "https://www.vision2030.gov.sa/ar/",
                    "label": "Vision 2030",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "سياسة الخصوصية",
                    "url": "https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "",
                    "url": "https://zatca.gov.sa/",
                    "label": "Back to Home",
                    "visible": false
                  },
                  {
                    "ref": "34",
                    "text": "عن الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/Pages/AboutZATCA.aspx",
                    "label": "عن الهيئة",
                    "visible": false
                  },
                  {
                    "ref": "35",
                    "text": "أعضاء مجلس الإدارة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/BoardMembers/Pages/default.aspx",
                    "label": "أعضاء مجلس الإدارة",
                    "visible": false
                  },
                  {
                    "ref": "36",
                    "text": "أعضاء اللجنة الشرعية",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ShariaMembers/Pages/default.aspx",
                    "label": "أعضاء اللجنة الشرعية",
                    "visible": false
                  },
                  {
                    "ref": "37",
                    "text": "قيادات الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZATCALeadership/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "38",
                    "text": "شركاؤنا",
                    "url": "https://zatca.gov.sa/ar/AboutUs/OurPartners/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "39",
                    "text": "برامج حديثي التخرج",
                    "url": "https://zatca.gov.sa/ar/AboutUs/graduation-programs/Pages/default.aspx",
                    "label": "برامج حديثي التخرج",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "إحصائيات الهيئة",
                    "url": "https://zatca.gov.sa/ar/AboutUs/ZatcaStatistics/Pages/default.aspx",
                    "label": "",
                    "visible": false
                  }
                ],
                "total_links": 81,
                "query": "",
                "next_offset": 40,
                "text": "Loading...\nموقع حكومي رسمي تابع لحكومة المملكة العربية السعودية\nكيف تتحقق؟ \nروابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa\n\nجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa\n\nالمواقع الإلكترونية الحكومية تستخدم بروتوكول\n\nالمواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير.\n\nمسجل لدى هيئة الحكومة الرقمية برقم :\n\n20260420956\n English\n اتصل بنا\n \nالأوامر الصوتية\nحجم الخط\n \nالوضع الرمادي\n البحث\n تسجيل الدخول\nبحث\n  \nبحث  بحث AI\nاقتراحات\n الزكاة  الجمارك  ضريبة القيمة المضافة  الإقرار الضريبي  التصرفات العقارية\ngaztinternet\nالرئيسية\nالفوترة الإلكترونية\nمطورو الأنظمة\nالمتطلبات الأمنية\nالمتطلبات الأمنية\n​​​​​​​​الخصائص الأمنية للتنفيذ​ (19 مايو 2023م)\n\n\nيحتوي هذا المستند على المتطلبات الأمنية للفواتير الإلكترونية التي يجب على المكلف الخضوع لها.\n\n\n\nللتحميل اضغط هنا\n​\n\n​​​\n\n\nالتعليقات والاقتراحات\n\nلأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة.\n\nأضف تعليق\nأضف تعليق\n* الاسم \n* البريد الإلكتروني \n* التعليق \nإلغاء \n\nآخر تحديث: 10 أغسطس 2026 01:51 م المملكة العربية السعودية\n\n0  من الزوار أعجبهم محتوى الصفحة من أصل  0  مشاركة\n\nهل استفدت من المعلومات المقدمة في هذه الصفحة؟\n\nنعم لا\nأضف السبب (اختر من خيار واحد إلى خياران)\nأنا ذكر\nأنثى\n\nلمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية وقواعد المشاركة\n\n إلغاء\nوسائل التواصل الاجتماعي\n    \nأدوات الوصول\n    \nحمل تطبيقات الجوال\n \n\nجميع الحقوق محفوظة 2026 © ZATCA.GOV.SA\n\nتم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك\n\nآخر تحديث للموقع في\n\n  \nمغادرة الموقع\n\nسيتم توجيهك إلى موقع خارجي غير تابع لهيئة الزكاة والضريبة والجمارك، هل ترغب بالمتابعة؟\n\nإلغاء المتابعه\nملفات تعريف الارتباط\nهذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف الارتباط.\nسياسة الخصوصية\nقبول رفض إدارة ملفات تعريف الارتباط",
                "text_truncated": false,
                "mode": "static_retained_html_chromium_no_live_backend"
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
    "input_tokens": 20317,
    "output_tokens": 64,
    "total_tokens": 20381,
    "provider_total_tokens": 20381,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17012,
    "cache_write_input_tokens": 3304
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1801840190000803
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت رابط PDF. سأنزّله الآن."
        },
        {
          "toolUse": {
            "input": {
              "ref": "17"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_DdiJxlpv5LH3fYJBfHwZQT",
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
        "inputTokens": 3304,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17012,
    "cacheReadInputTokens": 17012,
    "cacheWriteInputTokenCount": 3304,
    "cacheWriteInputTokens": 3304,
    "inputTokens": 1,
    "outputTokens": 64,
    "serverToolUsage": {},
    "totalTokens": 20381
  },
  "metrics": {
    "latencyMs": 1288
  }
}
```

### Model text, verbatim

وجدت رابط PDF. سأنزّله الآن.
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
        "text": "وجدت رابط PDF. سأنزّله الآن."
      },
      {
        "toolUse": {
          "input": {
            "ref": "17"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_DdiJxlpv5LH3fYJBfHwZQT",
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
          "toolUseId": "tooluse_DdiJxlpv5LH3fYJBfHwZQT",
          "content": [
            {
              "json": {
                "document_id": "SA-SECURITY-STANDARD",
                "path": "downloads/SA-SECURITY-STANDARD.pdf",
                "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                "bytes": 737722,
                "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf"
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
    "input_tokens": 20521,
    "output_tokens": 126,
    "total_tokens": 20647,
    "provider_total_tokens": 20647,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20316,
    "cache_write_input_tokens": 204
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5374788270000863
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تحميل الملف. الآن سأقرأه لاستخراج المعلومات المطلوبة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-SECURITY-STANDARD",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_xT84SwUijGid046bNoWSNo",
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
        "inputTokens": 204,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20316,
    "cacheReadInputTokens": 20316,
    "cacheWriteInputTokenCount": 204,
    "cacheWriteInputTokens": 204,
    "inputTokens": 1,
    "outputTokens": 126,
    "serverToolUsage": {},
    "totalTokens": 20647
  },
  "metrics": {
    "latencyMs": 1494
  }
}
```

### Model text, verbatim

تم تحميل الملف. الآن سأقرأه لاستخراج المعلومات المطلوبة.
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
        "text": "تم تحميل الملف. الآن سأقرأه لاستخراج المعلومات المطلوبة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_xT84SwUijGid046bNoWSNo",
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
          "toolUseId": "tooluse_xT84SwUijGid046bNoWSNo",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 1,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Zakat, Tax and Customs Authority (ZATCA)"
                  },
                  {
                    "line": 2,
                    "text": "Security Features Implementation Standards to the E-Invoicing resolution dated 2023-05-19"
                  },
                  {
                    "line": 3,
                    "text": "Version      Date             Updates"
                  },
                  {
                    "line": 4,
                    "text": "1.0          2021-05-28"
                  },
                  {
                    "line": 5,
                    "text": "1.1          2022-06-24          •   Defined the EGS serial number"
                  },
                  {
                    "line": 6,
                    "text": "•   Amended some references"
                  },
                  {
                    "line": 7,
                    "text": "•   Added “Certificate Signing Request (CSR) “Subject” field content or"
                  },
                  {
                    "line": 8,
                    "text": "Relative Distinguished Names (RDNs)” table"
                  },
                  {
                    "line": 9,
                    "text": "•   Added the order of operations for encoding the QR"
                  },
                  {
                    "line": 10,
                    "text": "1.2          2023-05-19          •   Elaborated on QR code Tag 5 VAT total"
                  },
                  {
                    "line": 11,
                    "text": "Version 1.2                                                                                          1 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 21296,
    "output_tokens": 88,
    "total_tokens": 21384,
    "provider_total_tokens": 21384,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20520,
    "cache_write_input_tokens": 775
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1533732289999534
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
              "document_id": "SA-SECURITY-STANDARD",
              "page": 2,
              "max_lines": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_vnoIHtM2p8qrBuWjUZQ24t",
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
        "inputTokens": 775,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20520,
    "cacheReadInputTokens": 20520,
    "cacheWriteInputTokenCount": 775,
    "cacheWriteInputTokens": 775,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 21384
  },
  "metrics": {
    "latencyMs": 1112
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "page": 2,
            "max_lines": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_vnoIHtM2p8qrBuWjUZQ24t",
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
          "toolUseId": "tooluse_vnoIHtM2p8qrBuWjUZQ24t",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 2,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Table of Contents"
                  },
                  {
                    "line": 2,
                    "text": "1     Context                                                                                            3"
                  },
                  {
                    "line": 3,
                    "text": "1.1   Document structure                                                                             3"
                  },
                  {
                    "line": 4,
                    "text": "1.2   Audience                                                                                       3"
                  },
                  {
                    "line": 5,
                    "text": "1.3   Definitions and Acronyms                                                                       4"
                  },
                  {
                    "line": 6,
                    "text": "2     Cryptographic Stamp Specifications                                                                 6"
                  },
                  {
                    "line": 7,
                    "text": "2.1   Cryptographic Stamp Business Processes                                                         6"
                  },
                  {
                    "line": 8,
                    "text": "2.1.1    The processes of Issuance and management of Cryptographic Stamp Identifiers used for"
                  },
                  {
                    "line": 9,
                    "text": "Cryptographic Stamping                                                                             6"
                  },
                  {
                    "line": 10,
                    "text": "2.1.2     Renewal of digital certificates for Cryptographic Stamps                                 7"
                  },
                  {
                    "line": 11,
                    "text": "2.1.3     Revocation of digital certificates for Cryptographic Stamps                              7"
                  },
                  {
                    "line": 12,
                    "text": "2.2   Standard requirements on the creation and use of Cryptographic Stamps                          9"
                  },
                  {
                    "line": 13,
                    "text": "2.2.1     Requirements                                                                             9"
                  },
                  {
                    "line": 14,
                    "text": "2.2.2     Profile specification of the Cryptographic Stamp identifiers                            13"
                  },
                  {
                    "line": 15,
                    "text": "2.3   Structure and Format of the Cryptographic Stamp                                               18"
                  },
                  {
                    "line": 16,
                    "text": "2.3.1     Introduction                                                                            18"
                  },
                  {
                    "line": 17,
                    "text": "2.3.2     Notation for the requirements                                                           18"
                  },
                  {
                    "line": 18,
                    "text": "2.3.3     Structure of the Cryptographic Stamp in XAdES format                                    19"
                  },
                  {
                    "line": 19,
                    "text": "2.3.4     Structure of the Cryptographic Stamp in PAdES format                                    23"
                  },
                  {
                    "line": 20,
                    "text": "3     Previous invoice hash specification                                                               25"
                  },
                  {
                    "line": 21,
                    "text": "4     QR code specifications                                                                            25"
                  },
                  {
                    "line": 22,
                    "text": "4.1   Structure of the QR code                                                                      25"
                  },
                  {
                    "line": 23,
                    "text": "5     EGS Authentication using OAuth 2 Basic Authentication                                             27"
                  },
                  {
                    "line": 24,
                    "text": "Version 1.2                                                                                           2 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22362,
    "output_tokens": 88,
    "total_tokens": 22450,
    "provider_total_tokens": 22450,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21295,
    "cache_write_input_tokens": 1066
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8726269550006691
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 42,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_PgdlKpVKRyBnGPM91X5WBi",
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
        "inputTokens": 1066,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21295,
    "cacheReadInputTokens": 21295,
    "cacheWriteInputTokenCount": 1066,
    "cacheWriteInputTokens": 1066,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 22450
  },
  "metrics": {
    "latencyMs": 961
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 42,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_PgdlKpVKRyBnGPM91X5WBi",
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
          "toolUseId": "tooluse_PgdlKpVKRyBnGPM91X5WBi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 3,
                "total_lines": 42,
                "start_line": 1,
                "end_line": 42,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1     Context"
                  },
                  {
                    "line": 2,
                    "text": "This document contains the security requirements for electronic invoice that taxpayers need to meet to"
                  },
                  {
                    "line": 3,
                    "text": "comply with the “E-invoicing” Resolution published by the Zakat, Tax and Customs Authority."
                  },
                  {
                    "line": 4,
                    "text": "This document complies with the principles defined by NCDC and NCA, where relevant, to ensure the"
                  },
                  {
                    "line": 5,
                    "text": "minimum degree of protection required for national data, systems and networks using cryptographic"
                  },
                  {
                    "line": 6,
                    "text": "mechanisms, for civilian and commercial purposes. Those principles are defined in the two published"
                  },
                  {
                    "line": 7,
                    "text": "documents:"
                  },
                  {
                    "line": 8,
                    "text": "1. NCA’s National Cryptographic Standards (NCS – 1 : 2020)"
                  },
                  {
                    "line": 9,
                    "text": "2. NCDC’s Digital Signing Policy (Version 1.1: 2020)."
                  },
                  {
                    "line": 10,
                    "text": "These requirements are based on technical definitions from the following standards"
                  },
                  {
                    "line": 11,
                    "text": "1. ETSI EN 319 132-1: Technical Electronic Signatures and Infrastructures (ESI); XAdES technical digital"
                  },
                  {
                    "line": 12,
                    "text": "signatures; Part 1: Building blocks and XAdES baseline technical signatures"
                  },
                  {
                    "line": 13,
                    "text": "2. ETSI EN 319 142-1: Technical Electronic Signatures and Infrastructures (ESI); PAdES technical digital"
                  },
                  {
                    "line": 14,
                    "text": "signatures; Part 1: Building blocks and PAdES baseline technical signatures"
                  },
                  {
                    "line": 15,
                    "text": "3. W3C Recommendation: \"XML-Signature Syntax and Processing\"."
                  },
                  {
                    "line": 16,
                    "text": "4. ETSI EN 319 122-1: \"Electronic Signatures and Infrastructures (ESI); CAdES digital signatures; Part 1:"
                  },
                  {
                    "line": 17,
                    "text": "Building blocks and CAdES baseline signatures\"."
                  },
                  {
                    "line": 18,
                    "text": "5. IETF RFC 5035 (2007): \"Enhanced Security Services (ESS) Update: Adding CertID Algorithm Agility\"."
                  },
                  {
                    "line": 19,
                    "text": "6. ISO 32000-1: \"Document management - Portable document format - Part 1: PDF 1.7\"."
                  },
                  {
                    "line": 20,
                    "text": "7. IETF RFC 5652 (2009): \"Cryptographic Message Syntax (CMS)\"."
                  },
                  {
                    "line": 21,
                    "text": "8. RFP6749 - OAuth 2 Authentication we will use Basic Authentication with the Certificate being the"
                  },
                  {
                    "line": 22,
                    "text": "Client ID and the Secret being the provided secret value (https://www.ietf.org/rfc/rfc6749.txt)"
                  },
                  {
                    "line": 23,
                    "text": "and are enhanced as per the e-invoicing resolution published. References to electronic signatures in these"
                  },
                  {
                    "line": 24,
                    "text": "standards are for technical features in broad common use and are not to be interpreted as relating to Saudi"
                  },
                  {
                    "line": 25,
                    "text": "Electronic Transaction Law."
                  },
                  {
                    "line": 26,
                    "text": "The requirements set out in this document, as per the published resolution, are the minimum set of"
                  },
                  {
                    "line": 27,
                    "text": "requirements that must be complied with by taxpayers and their Electronic Invoice Generation Solutions"
                  },
                  {
                    "line": 28,
                    "text": "1.1    Document structure"
                  },
                  {
                    "line": 29,
                    "text": "This document is structured as follows:"
                  },
                  {
                    "line": 30,
                    "text": "- Chapter 1 Context"
                  },
                  {
                    "line": 31,
                    "text": "- Chapter 2 Cryptographic Stamp Specifications"
                  },
                  {
                    "line": 32,
                    "text": "- Chapter 3: QR code specification"
                  },
                  {
                    "line": 33,
                    "text": "- Chapter 4: EGS Authentication using OAuth 2.0 Basic Authentication"
                  },
                  {
                    "line": 34,
                    "text": "1.2    Audience"
                  },
                  {
                    "line": 35,
                    "text": "The audience for this document is ZATCA registered VAT Taxpayers generating VAT invoices and their service"
                  },
                  {
                    "line": 36,
                    "text": "providers."
                  },
                  {
                    "line": 37,
                    "text": "These organizations may be:"
                  },
                  {
                    "line": 38,
                    "text": "● Service providers"
                  },
                  {
                    "line": 39,
                    "text": "● Taxpayers"
                  },
                  {
                    "line": 40,
                    "text": "● Software Developers"
                  },
                  {
                    "line": 41,
                    "text": "More specifically, roles addressed are the following:"
                  },
                  {
                    "line": 42,
                    "text": "Version 1.2                                                                                              3 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 23845,
    "output_tokens": 88,
    "total_tokens": 23933,
    "provider_total_tokens": 23933,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22361,
    "cache_write_input_tokens": 1483
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.366204660999756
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 50,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_AU0wQkNYK4Zs5668b0RjID",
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
        "inputTokens": 1483,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22361,
    "cacheReadInputTokens": 22361,
    "cacheWriteInputTokenCount": 1483,
    "cacheWriteInputTokens": 1483,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 23933
  },
  "metrics": {
    "latencyMs": 1074
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 50,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_AU0wQkNYK4Zs5668b0RjID",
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
          "toolUseId": "tooluse_AU0wQkNYK4Zs5668b0RjID",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 4,
                "total_lines": 50,
                "start_line": 1,
                "end_line": 50,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "●    ICT Architects"
                  },
                  {
                    "line": 2,
                    "text": "●    ICT Security Specialists"
                  },
                  {
                    "line": 3,
                    "text": "●    ICT Developers"
                  },
                  {
                    "line": 4,
                    "text": "1.3       Definitions and Acronyms"
                  },
                  {
                    "line": 5,
                    "text": "These definitions and acronyms describe concepts specific to the Electronic Invoicing implementation and"
                  },
                  {
                    "line": 6,
                    "text": "are not to be construed as general legal terms."
                  },
                  {
                    "line": 7,
                    "text": "●    Technical Certification Authority (CA): An authorized service that issues Cryptographic Stamp"
                  },
                  {
                    "line": 8,
                    "text": "Identifiers or provides other services in this connection and in relation to Cryptographic Stamps."
                  },
                  {
                    "line": 9,
                    "text": "●    Cryptographic Stamp: The Cryptographic Stamp is a technical digital signature, and in the context of"
                  },
                  {
                    "line": 10,
                    "text": "E Invoicing Implementing Resolution it will be the technical digital signature of the hash of the"
                  },
                  {
                    "line": 11,
                    "text": "document. A digital signature is a mathematical scheme for verifying the authenticity of documents."
                  },
                  {
                    "line": 12,
                    "text": "In the context of E Invoicing Implementing Resolution, a valid digital signature, where the"
                  },
                  {
                    "line": 13,
                    "text": "prerequisites are satisfied, is evidence for the recipient to believe that the invoice was created by the"
                  },
                  {
                    "line": 14,
                    "text": "specified sender, and that the content is has not been altered. Cryptographic Stamps in the context"
                  },
                  {
                    "line": 15,
                    "text": "of E Invoicing Implementing Resolution are defined according to the ECDSA standard. Applying the"
                  },
                  {
                    "line": 16,
                    "text": "Cryptographic Stamp is referred to as “stamping”."
                  },
                  {
                    "line": 17,
                    "text": "●    CRL: Certificate Revocation List (CRL) Data structure that enumerates digital certificates that have"
                  },
                  {
                    "line": 18,
                    "text": "been invalidated by their issuer prior to when they were scheduled to expire."
                  },
                  {
                    "line": 19,
                    "text": "●    Digital Certificate: A Cryptographic Stamp Identifier linking a taxpayer’s Invoice Generating Solution"
                  },
                  {
                    "line": 20,
                    "text": "unit and a trusted party (ZATCA) able to confirm the taxpayer’s identity. It is used to establish the"
                  },
                  {
                    "line": 21,
                    "text": "identity of an individual, organization, or Web server to which the certificate was issued. As far as"
                  },
                  {
                    "line": 22,
                    "text": "this document is concerned, the Digital Certificate identifies the entity applying Cryptographic"
                  },
                  {
                    "line": 23,
                    "text": "Stamps on e-invoices. The Cryptographic Stamp Identifier (technically a Digital Certificate) is"
                  },
                  {
                    "line": 24,
                    "text": "associated with the signing Key pair used to apply Cryptographic Stamps on e-Invoices, therefore it is"
                  },
                  {
                    "line": 25,
                    "text": "also going to be referenced as Cryptographic Stamp Identifier."
                  },
                  {
                    "line": 26,
                    "text": "●    Elliptic Curve Digital Signature Algorithm (ECDSA): A Digital Signature Algorithm (DSA) which uses"
                  },
                  {
                    "line": 27,
                    "text": "keys derived from elliptic curve cryptography (ECC). While functionally providing the same outcome"
                  },
                  {
                    "line": 28,
                    "text": "as other digital signing algorithms, because ECDSA is based on the more efficient elliptic curve"
                  },
                  {
                    "line": 29,
                    "text": "cryptography, ECDSA requires smaller keys to provide equivalent security and is therefore more"
                  },
                  {
                    "line": 30,
                    "text": "efficient."
                  },
                  {
                    "line": 31,
                    "text": "●    E-Invoicing platform: System used to receive and/or clear compliant electronic invoices."
                  },
                  {
                    "line": 32,
                    "text": "●    Certified Solution: The solutions used to generate invoices according to the requirements specified"
                  },
                  {
                    "line": 33,
                    "text": "in the Governor’s Resolution on the Electronic Invoicing Generation Implementing No. () dated 16"
                  },
                  {
                    "line": 34,
                    "text": "Rajab 1442H."
                  },
                  {
                    "line": 35,
                    "text": "●    ETSI: ETSI is an independent, not-for-profit, standardization organization in the field of information"
                  },
                  {
                    "line": 36,
                    "text": "and communications. ETSI supports the development and testing of global technical standards for"
                  },
                  {
                    "line": 37,
                    "text": "ICT-enabled systems, applications and services."
                  },
                  {
                    "line": 38,
                    "text": "●    Hash: A hash function is any function that can be used to map data of arbitrary size to fixed-size"
                  },
                  {
                    "line": 39,
                    "text": "values called hashes that takes up minimal space. A hash procedure is deterministic—meaning that"
                  },
                  {
                    "line": 40,
                    "text": "for a given input value it must always generate the same hash value. It is not possible to derive the"
                  },
                  {
                    "line": 41,
                    "text": "original data from a hash; hence, hashing is meant to verify that a file or piece of data hasn’t been"
                  },
                  {
                    "line": 42,
                    "text": "altered."
                  },
                  {
                    "line": 43,
                    "text": "●    Key Pair: A set of mathematically related keys, a public key and a private key, that are used for"
                  },
                  {
                    "line": 44,
                    "text": "asymmetric cryptography and are generated in a way that makes it computationally infeasible to"
                  },
                  {
                    "line": 45,
                    "text": "derive the private key from knowledge of the public key."
                  },
                  {
                    "line": 46,
                    "text": "●    OCSP responder: Online Certificate Status Protocol responder. An online service that responds to"
                  },
                  {
                    "line": 47,
                    "text": "Certificate Status Requests and that can issue one of three responses: “Valid”, “Invalid”, or"
                  },
                  {
                    "line": 48,
                    "text": "“Unknown,” based on Certificate Revocation Lists or other mechanisms provided to it by Certification"
                  },
                  {
                    "line": 49,
                    "text": "Authorities."
                  },
                  {
                    "line": 50,
                    "text": "Version 1.2                                                                                                   4 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25609,
    "output_tokens": 88,
    "total_tokens": 25697,
    "provider_total_tokens": 25697,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23844,
    "cache_write_input_tokens": 1764
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.104014241999721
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 13,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_RMwtRQDkHBeoojpV49Ajpf",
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
        "inputTokens": 1764,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23844,
    "cacheReadInputTokens": 23844,
    "cacheWriteInputTokenCount": 1764,
    "cacheWriteInputTokens": 1764,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 25697
  },
  "metrics": {
    "latencyMs": 1106
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 13,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_RMwtRQDkHBeoojpV49Ajpf",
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
          "toolUseId": "tooluse_RMwtRQDkHBeoojpV49Ajpf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 5,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "●   UUID: Unified Unique Identification Number, is a 128-bit number used to identify information in"
                  },
                  {
                    "line": 2,
                    "text": "computer systems used for E-Invoice Generation. UUIDs generation scheme ensures to a high"
                  },
                  {
                    "line": 3,
                    "text": "probability that the generated number is globally unique without the need to check a central"
                  },
                  {
                    "line": 4,
                    "text": "database."
                  },
                  {
                    "line": 5,
                    "text": "●   Public key: The public component of a pair of cryptographic keys associated with Cryptographic"
                  },
                  {
                    "line": 6,
                    "text": "Stamp Identifier used for stamping. In a public key cryptosystem, this key of a user's key pair is"
                  },
                  {
                    "line": 7,
                    "text": "publicly known."
                  },
                  {
                    "line": 8,
                    "text": "●   Private Key: The secret component of a pair of cryptographic keys associated with the Cryptographic"
                  },
                  {
                    "line": 9,
                    "text": "Stamp Identifier used for stamping. In a public key cryptosystem, this key is known only by its user."
                  },
                  {
                    "line": 10,
                    "text": "●   QR Code (“Quick Response Code”): A type of matrix barcode, with a pattern of black and white"
                  },
                  {
                    "line": 11,
                    "text": "squares that is machine readable by a QR code scanner or the camera of smart devices. For this"
                  },
                  {
                    "line": 12,
                    "text": "Resolution a QR code must include basic invoice information specified in this document."
                  },
                  {
                    "line": 13,
                    "text": "Version 1.2                                                                                             5 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26433,
    "output_tokens": 88,
    "total_tokens": 26521,
    "provider_total_tokens": 26521,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25608,
    "cache_write_input_tokens": 824
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3451199600003747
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 38,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_t795Ej7GK8OgG8dXK4P3mG",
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
        "inputTokens": 824,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25608,
    "cacheReadInputTokens": 25608,
    "cacheWriteInputTokenCount": 824,
    "cacheWriteInputTokens": 824,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 26521
  },
  "metrics": {
    "latencyMs": 1131
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 38,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_t795Ej7GK8OgG8dXK4P3mG",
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
          "toolUseId": "tooluse_t795Ej7GK8OgG8dXK4P3mG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 6,
                "total_lines": 38,
                "start_line": 1,
                "end_line": 38,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2       Cryptographic Stamp Specifications"
                  },
                  {
                    "line": 2,
                    "text": "2.1      Cryptographic Stamp Business Processes"
                  },
                  {
                    "line": 3,
                    "text": "2.1.1The processes of Issuance and management of Cryptographic Stamp Identifiers used for"
                  },
                  {
                    "line": 4,
                    "text": "Cryptographic Stamping"
                  },
                  {
                    "line": 5,
                    "text": "As part of the EGS onboarding, a Cryptographic Stamp Identifier (digital certificate) is going to be issued for"
                  },
                  {
                    "line": 6,
                    "text": "the first time, the EGS will store the signing key pair as well as issued certificate in order to use it for"
                  },
                  {
                    "line": 7,
                    "text": "stamping e-invoices. The below diagram shows the overall process of enrolling a taxpayer’s EGS and issue a"
                  },
                  {
                    "line": 8,
                    "text": "digital certificate for it. The process is also described below:"
                  },
                  {
                    "line": 9,
                    "text": "1.     The taxpayer representative uses his/her existing credentials to login to taxpayer Portal"
                  },
                  {
                    "line": 10,
                    "text": "2.     Select “Enroll new EGS” to issue a certificate for an EGS for the first time. Fill In the details required"
                  },
                  {
                    "line": 11,
                    "text": "to generate certificate such as:"
                  },
                  {
                    "line": 12,
                    "text": "a.     Device ID, location etc."
                  },
                  {
                    "line": 13,
                    "text": "b.     A certificate request file generated from the EGS either manually using a tool provided by"
                  },
                  {
                    "line": 14,
                    "text": "the EGS vendor or automatically through taxpayer Portal"
                  },
                  {
                    "line": 15,
                    "text": "3.     Taxpayer Portal does the necessary business rules validation to before passing the certification"
                  },
                  {
                    "line": 16,
                    "text": "request to ZATCA’s technical CA"
                  },
                  {
                    "line": 17,
                    "text": "4.     ZATCA’s technical CA registers the device into its database and issue a Cryptographic Stamp Identifier"
                  },
                  {
                    "line": 18,
                    "text": "(digital certificate) then returns it back to taxpayer Portal"
                  },
                  {
                    "line": 19,
                    "text": "5.     Taxpayer Portal makes the Cryptographic Stamp Identifier (digital certificate) available for download"
                  },
                  {
                    "line": 20,
                    "text": "6.     The Cryptographic Stamp Identifier (digital certificate) gets installed on the EGS either manually or"
                  },
                  {
                    "line": 21,
                    "text": "automatically through taxpayer Portal"
                  },
                  {
                    "line": 22,
                    "text": "TAXPAYER                              Taxpayer Portal                         ZATCA Technical CA"
                  },
                  {
                    "line": 23,
                    "text": "1   Login to taxpayer portal"
                  },
                  {
                    "line": 24,
                    "text": "Validate Taxpayer data &"
                  },
                  {
                    "line": 25,
                    "text": "3   Request Cryptographic Stamp"
                  },
                  {
                    "line": 26,
                    "text": "Identifier"
                  },
                  {
                    "line": 27,
                    "text": "2   Select “Enroll New Certified"
                  },
                  {
                    "line": 28,
                    "text": "Solution” and provide details"
                  },
                  {
                    "line": 29,
                    "text": "Generate Cryptographic"
                  },
                  {
                    "line": 30,
                    "text": "Install the Cryptographic Stamp"
                  },
                  {
                    "line": 31,
                    "text": "4   Stamp Identifier"
                  },
                  {
                    "line": 32,
                    "text": "6   Identifier on the Certified"
                  },
                  {
                    "line": 33,
                    "text": "Solution"
                  },
                  {
                    "line": 34,
                    "text": "5   Avail Cryptographic Stamp"
                  },
                  {
                    "line": 35,
                    "text": "Identifier for download"
                  },
                  {
                    "line": 36,
                    "text": "Note: Further details on the Cryptographic Stamp Identifier (digital certificate) issuance are going to be"
                  },
                  {
                    "line": 37,
                    "text": "published by ZATCA as part of the issuing CA business disclosure statement."
                  },
                  {
                    "line": 38,
                    "text": "Version 1.2                                                                                                          6 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27736,
    "output_tokens": 88,
    "total_tokens": 27824,
    "provider_total_tokens": 27824,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26432,
    "cache_write_input_tokens": 1303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1208631770005013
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 39,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_WXFN0bRUHRfYqUer8MXtig",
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
        "inputTokens": 1303,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26432,
    "cacheReadInputTokens": 26432,
    "cacheWriteInputTokenCount": 1303,
    "cacheWriteInputTokens": 1303,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 27824
  },
  "metrics": {
    "latencyMs": 1126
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
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 39,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_WXFN0bRUHRfYqUer8MXtig",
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
          "toolUseId": "tooluse_WXFN0bRUHRfYqUer8MXtig",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 7,
                "total_lines": 39,
                "start_line": 1,
                "end_line": 39,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2.1.2 Renewal of digital certificates for Cryptographic Stamps"
                  },
                  {
                    "line": 2,
                    "text": "Prior to certificate expiry, the taxpayers will receive a reminder notification from taxpayer Portal on the"
                  },
                  {
                    "line": 3,
                    "text": "expiry of each certificate. Upon receiving the notification, taxpayers shall follow the below process to renew"
                  },
                  {
                    "line": 4,
                    "text": "EGS certificates."
                  },
                  {
                    "line": 5,
                    "text": "As shown in the diagram, the taxpayer can submit a renewal request as follows:"
                  },
                  {
                    "line": 6,
                    "text": "1.      The taxpayer representative uses his/her existing credentials to login to taxpayer Portal"
                  },
                  {
                    "line": 7,
                    "text": "2.      Select “Renew digital certificate” and provide the certificate and device identification details."
                  },
                  {
                    "line": 8,
                    "text": "a.     A certificate request file generated from the EGS either manually using a tool provided by"
                  },
                  {
                    "line": 9,
                    "text": "the EGS vendor or automatically through taxpayer Portal"
                  },
                  {
                    "line": 10,
                    "text": "3.      Taxpayer Portal validates the data entered by the taxpayer then submit the request to the ZATCA"
                  },
                  {
                    "line": 11,
                    "text": "technical CA"
                  },
                  {
                    "line": 12,
                    "text": "4.      The CA validates that the existing certificate is not revoked or renewed before then revoke existing"
                  },
                  {
                    "line": 13,
                    "text": "certificate"
                  },
                  {
                    "line": 14,
                    "text": "5.      The CA issues a new digital certificate then return it back to taxpayer Portal"
                  },
                  {
                    "line": 15,
                    "text": "6.      Taxpayer Portal makes the certificate available for download"
                  },
                  {
                    "line": 16,
                    "text": "7.      The certificate gets installed on the EGS either manually or automatically through taxpayer Portal"
                  },
                  {
                    "line": 17,
                    "text": "TAXPAYER                               Taxpayer Portal                       ZATCA Technical CA"
                  },
                  {
                    "line": 18,
                    "text": "1    Login to taxpayer portal"
                  },
                  {
                    "line": 19,
                    "text": "Validate Taxpayer data &"
                  },
                  {
                    "line": 20,
                    "text": "3   Request Cryptographic Stamp"
                  },
                  {
                    "line": 21,
                    "text": "Identifier"
                  },
                  {
                    "line": 22,
                    "text": "2    Select “Renew Certified"
                  },
                  {
                    "line": 23,
                    "text": "Solution” and provide details"
                  },
                  {
                    "line": 24,
                    "text": "Validate and revoke existing"
                  },
                  {
                    "line": 25,
                    "text": "4   Cryptographic Stamp"
                  },
                  {
                    "line": 26,
                    "text": "Identifier"
                  },
                  {
                    "line": 27,
                    "text": "Install the Cryptographic Stamp"
                  },
                  {
                    "line": 28,
                    "text": "7    Identifier on the Certified"
                  },
                  {
                    "line": 29,
                    "text": "Solution"
                  },
                  {
                    "line": 30,
                    "text": "5   Generate new Cryptographic"
                  },
                  {
                    "line": 31,
                    "text": "Stamp Identifier"
                  },
                  {
                    "line": 32,
                    "text": "6   Avail Cryptographic Stamp"
                  },
                  {
                    "line": 33,
                    "text": "Identifier for download"
                  },
                  {
                    "line": 34,
                    "text": "Note: For further details on the certificate renewal please refer to taxpayer portal."
                  },
                  {
                    "line": 35,
                    "text": "2.1.3 Revocation of digital certificates for Cryptographic Stamps"
                  },
                  {
                    "line": 36,
                    "text": "The taxpayer needs to revoke the digital certificate of an EGS in the following circumstances in order to avoid"
                  },
                  {
                    "line": 37,
                    "text": "any potential unauthorized use of the taxpayer’s Cryptographic Stamp:"
                  },
                  {
                    "line": 38,
                    "text": "●       If the taxpayer believes that the private key (or the EGS) was stolen or otherwise compromised,"
                  },
                  {
                    "line": 39,
                    "text": "Version 1.2                                                                                                            7 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 29010,
    "output_tokens": 88,
    "total_tokens": 29098,
    "provider_total_tokens": 29098,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27735,
    "cache_write_input_tokens": 1274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7658655259992884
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 32,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_VaVlqe8xQy4kwCK6DLf7Qn",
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
        "inputTokens": 1274,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27735,
    "cacheReadInputTokens": 27735,
    "cacheWriteInputTokenCount": 1274,
    "cacheWriteInputTokens": 1274,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 29098
  },
  "metrics": {
    "latencyMs": 1332
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 32,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_VaVlqe8xQy4kwCK6DLf7Qn",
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
          "toolUseId": "tooluse_VaVlqe8xQy4kwCK6DLf7Qn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 8,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "●      if the EGS has been damaged, decommissioned or transferred to business unit"
                  },
                  {
                    "line": 2,
                    "text": "●    If the taxpayer discovers that the information in the digital certificate is not accurate"
                  },
                  {
                    "line": 3,
                    "text": "As shown in the diagram, the taxpayer can submit a revocation request as follows:"
                  },
                  {
                    "line": 4,
                    "text": "1.     The taxpayer representative uses his/her existing credentials to login to taxpayer Portal"
                  },
                  {
                    "line": 5,
                    "text": "2.     Select “Revoke digital certificate” and provide the certificate and device identification details"
                  },
                  {
                    "line": 6,
                    "text": "3.     Taxpayer Portal validates the data entered by the taxpayer then submit the request to the CA"
                  },
                  {
                    "line": 7,
                    "text": "4.     The CA validates that the certificate is valid (not expired or revoked) then revoke the certificate and"
                  },
                  {
                    "line": 8,
                    "text": "publish the revocation data"
                  },
                  {
                    "line": 9,
                    "text": "5.     Taxpayers and other relevant stakeholders can check the certificate revocation status through the CA"
                  },
                  {
                    "line": 10,
                    "text": "publications (CRL/OCSP)"
                  },
                  {
                    "line": 11,
                    "text": "TAXPAYER                              Taxpayer Portal                        ZATCA Technical CA"
                  },
                  {
                    "line": 12,
                    "text": "1   Login to taxpayer portal"
                  },
                  {
                    "line": 13,
                    "text": "3   Validate revocation request"
                  },
                  {
                    "line": 14,
                    "text": "Select “Revoke Cryptographic"
                  },
                  {
                    "line": 15,
                    "text": "2   Stamp Identifier” and provide"
                  },
                  {
                    "line": 16,
                    "text": "details"
                  },
                  {
                    "line": 17,
                    "text": "Update the database and the"
                  },
                  {
                    "line": 18,
                    "text": "4   revocation list (CRL)"
                  },
                  {
                    "line": 19,
                    "text": "Query the OCSP on request to                                                                       Online"
                  },
                  {
                    "line": 20,
                    "text": "5b   verify which Identifiers are still"
                  },
                  {
                    "line": 21,
                    "text": "alive"
                  },
                  {
                    "line": 22,
                    "text": "Certificate"
                  },
                  {
                    "line": 23,
                    "text": "Status Protocol"
                  },
                  {
                    "line": 24,
                    "text": "(OCSP)"
                  },
                  {
                    "line": 25,
                    "text": "reads periodically from CRL to                                                                     Certificate"
                  },
                  {
                    "line": 26,
                    "text": "5a   verify which Identifiers are still"
                  },
                  {
                    "line": 27,
                    "text": "active"
                  },
                  {
                    "line": 28,
                    "text": "Revocation List"
                  },
                  {
                    "line": 29,
                    "text": "(CRL)"
                  },
                  {
                    "line": 30,
                    "text": "Note: Further details on the certificate revocation are going to be published by ZATCA as part of the issuing"
                  },
                  {
                    "line": 31,
                    "text": "CA business disclosure statement."
                  },
                  {
                    "line": 32,
                    "text": "Version 1.2                                                                                                           8 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30102,
    "output_tokens": 88,
    "total_tokens": 30190,
    "provider_total_tokens": 30190,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29009,
    "cache_write_input_tokens": 1092
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5227883220004514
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 11,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_SPv5CbaduPaT1G4bxJaX0y",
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
        "inputTokens": 1092,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29009,
    "cacheReadInputTokens": 29009,
    "cacheWriteInputTokenCount": 1092,
    "cacheWriteInputTokens": 1092,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 30190
  },
  "metrics": {
    "latencyMs": 1087
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 11,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_SPv5CbaduPaT1G4bxJaX0y",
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
          "toolUseId": "tooluse_SPv5CbaduPaT1G4bxJaX0y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 9,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2.2       Standard requirements on the creation and use of Cryptographic Stamps"
                  },
                  {
                    "line": 2,
                    "text": "2.2.1    Requirements"
                  },
                  {
                    "line": 3,
                    "text": "#       Requirement                                                                 Description"
                  },
                  {
                    "line": 4,
                    "text": "Standard e-invoices:"
                  },
                  {
                    "line": 5,
                    "text": "The below diagram illustrates the invoice generation process at high level where standard e-invoices are cleared"
                  },
                  {
                    "line": 6,
                    "text": "and stamped by ZATCA’s centralized e-invoicing platform."
                  },
                  {
                    "line": 7,
                    "text": "Workflow"
                  },
                  {
                    "line": 8,
                    "text": "1.1         (sequencing and"
                  },
                  {
                    "line": 9,
                    "text": "timing) of signatures"
                  },
                  {
                    "line": 10,
                    "text": "Platform digitally stamps the invoice"
                  },
                  {
                    "line": 11,
                    "text": "Version 1.2                                                                                                                          9 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 30793,
    "output_tokens": 88,
    "total_tokens": 30881,
    "provider_total_tokens": 30881,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30101,
    "cache_write_input_tokens": 691
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.449639611000748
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 18,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_ItHNYuodFW5kycfOXiXR1w",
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
        "inputTokens": 691,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30101,
    "cacheReadInputTokens": 30101,
    "cacheWriteInputTokenCount": 691,
    "cacheWriteInputTokens": 691,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 30881
  },
  "metrics": {
    "latencyMs": 1197
  }
}
```

## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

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

27 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 18,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_ItHNYuodFW5kycfOXiXR1w",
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
          "toolUseId": "tooluse_ItHNYuodFW5kycfOXiXR1w",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 10,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Simplified e-invoices:"
                  },
                  {
                    "line": 2,
                    "text": "The below diagram illustrates the invoice generation process at high level where standard e-invoices are stamped"
                  },
                  {
                    "line": 3,
                    "text": "by the taxpayer’s EGS:"
                  },
                  {
                    "line": 4,
                    "text": "Workflow"
                  },
                  {
                    "line": 5,
                    "text": "1.2       (sequencing and"
                  },
                  {
                    "line": 6,
                    "text": "timing) of signatures"
                  },
                  {
                    "line": 7,
                    "text": "Digital certificate     ZATCA is going to establish its own technical CA for issuing the Cryptographic Stamp Identifiers (digital certificates)"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "issuing CA(s)           that are going to be used to apply Cryptographic Stamps on e-Invoices."
                  },
                  {
                    "line": 10,
                    "text": "Subscriber              Before using the Digital Stamp Identifier, the taxpayer shall review and agree to the terms and conditions of"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "agreement               subscriber agreement with ZATCA."
                  },
                  {
                    "line": 13,
                    "text": "A unique Cryptographic Stamp Identifier (digital certificate) is going to be issued to each EGS system that belongs"
                  },
                  {
                    "line": 14,
                    "text": "to taxpayers as well as to ZATCA’s e-invoicing platform. Therefore, the certificate is going to include unique"
                  },
                  {
                    "line": 15,
                    "text": "4         Certificate subject"
                  },
                  {
                    "line": 16,
                    "text": "identifiers for the system applying Cryptographic Stamps as will entity owning that system such as:"
                  },
                  {
                    "line": 17,
                    "text": "● Taxpayer Identification: VAT registration number"
                  },
                  {
                    "line": 18,
                    "text": "Version 1.2                                                                                                                             10 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31676,
    "output_tokens": 88,
    "total_tokens": 31764,
    "provider_total_tokens": 31764,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30792,
    "cache_write_input_tokens": 883
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.669055619999199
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 30,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZbU9rxSkXEiL5leHTic4rY",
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
        "inputTokens": 883,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30792,
    "cacheReadInputTokens": 30792,
    "cacheWriteInputTokenCount": 883,
    "cacheWriteInputTokens": 883,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 31764
  },
  "metrics": {
    "latencyMs": 1356
  }
}
```

## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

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

29 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 30,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZbU9rxSkXEiL5leHTic4rY",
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
          "toolUseId": "tooluse_ZbU9rxSkXEiL5leHTic4rY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 11,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "●    EGS Identification: Asset tracking number given by the taxpayer"
                  },
                  {
                    "line": 2,
                    "text": "●    EGS serial number: Serial number filled by the solution manufacturer"
                  },
                  {
                    "line": 3,
                    "text": "Please refer to section 2.2.2 Profile specification of the Cryptographic Stamp identifiers for more details on the"
                  },
                  {
                    "line": 4,
                    "text": "information that is going to be stored in the certificate."
                  },
                  {
                    "line": 5,
                    "text": "Accuracy of the data    The digital certificate will store the taxpayer and EGS identification data as mentioned in Req. No. 4. for that ZATCA"
                  },
                  {
                    "line": 6,
                    "text": "5       stored in the digital   will rely on the data provided by the taxpayer through taxpayer Portal without further validation and therefore,"
                  },
                  {
                    "line": 7,
                    "text": "certificate             the taxpayer is fully responsible for the accuracy and legitimacy of the data provided."
                  },
                  {
                    "line": 8,
                    "text": "●    The Key pair shall be generated according to FIPS 186. Further, reasonable techniques shall be used to"
                  },
                  {
                    "line": 9,
                    "text": "validate the suitability of the generated key pair."
                  },
                  {
                    "line": 10,
                    "text": "●    The suitability of keys shall be done according to either the ECC Full Public Key Validation Routine or the"
                  },
                  {
                    "line": 11,
                    "text": "ECC Partial Public Key Validation Routine. [Source: Sections 5.6.2.3.2 and 5.6.2.3.3, respectively, of NIST SP"
                  },
                  {
                    "line": 12,
                    "text": "6       key generation                 56A: Revision 2]."
                  },
                  {
                    "line": 13,
                    "text": "●    keys must be marked as non-exportable in order to prohibit key export out of the security module where"
                  },
                  {
                    "line": 14,
                    "text": "the key was generated"
                  },
                  {
                    "line": 15,
                    "text": "●    A hardware or software based security module can be used to generate and store the key pair as long as"
                  },
                  {
                    "line": 16,
                    "text": "the above requirements are met"
                  },
                  {
                    "line": 17,
                    "text": "The EGS shall be capable of generating a PKCS#10 CSR that includes at least the Certificate CN and Public key. The"
                  },
                  {
                    "line": 18,
                    "text": "Certificate Signing"
                  },
                  {
                    "line": 19,
                    "text": "7                               CSR shall be signed using the private key as a Proof-of-Possession of the private key. Please refer to 2.2.2 Profile"
                  },
                  {
                    "line": 20,
                    "text": "Request (CSR)"
                  },
                  {
                    "line": 21,
                    "text": "specification of the Cryptographic Stamp identifiers"
                  },
                  {
                    "line": 22,
                    "text": "Taxpayers shall use reasonable techniques to protect their signing key pair (particularly, Private key) and keep it"
                  },
                  {
                    "line": 23,
                    "text": "8       Key protection          secret be it stored locally or centralized. Such techniques include, but are not limited to, disk encryption especially"
                  },
                  {
                    "line": 24,
                    "text": "of a software based module is used to store the key."
                  },
                  {
                    "line": 25,
                    "text": "Taxpayers are responsible for activating and protecting their signing key. Taxpayers shall use reasonable"
                  },
                  {
                    "line": 26,
                    "text": "Method of activating"
                  },
                  {
                    "line": 27,
                    "text": "9                               techniques to secure the activation data of the Private Key that is used to activate the key for signing. Same"
                  },
                  {
                    "line": 28,
                    "text": "private key"
                  },
                  {
                    "line": 29,
                    "text": "requirement applies to ZATCA’s e-invoicing platform."
                  },
                  {
                    "line": 30,
                    "text": "Version 1.2                                                                                                                             11 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32959,
    "output_tokens": 88,
    "total_tokens": 33047,
    "provider_total_tokens": 33047,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31675,
    "cache_write_input_tokens": 1283
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7787684470004024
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 29,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_8eiRHOqUDpfX4KFIR1KZBF",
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
        "inputTokens": 1283,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31675,
    "cacheReadInputTokens": 31675,
    "cacheWriteInputTokenCount": 1283,
    "cacheWriteInputTokens": 1283,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 33047
  },
  "metrics": {
    "latencyMs": 1521
  }
}
```

## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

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

31 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 29,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_8eiRHOqUDpfX4KFIR1KZBF",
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
          "toolUseId": "tooluse_8eiRHOqUDpfX4KFIR1KZBF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 12,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "For electronic invoices generated in XML format: the Cryptographic Stamp shall follow XAdES digital signatures"
                  },
                  {
                    "line": 2,
                    "text": "defined under the ETSI standard [EN 319 132-1]. Please refer to section 2.2.2 Profile specification of the"
                  },
                  {
                    "line": 3,
                    "text": "Cryptographic Stamp identifiers for more details on the signature structure and format."
                  },
                  {
                    "line": 4,
                    "text": "10       Signature type"
                  },
                  {
                    "line": 5,
                    "text": "For electronic invoices generated in PDF/A-3 format (with embedded XML): the Cryptographic Stamp shall follow"
                  },
                  {
                    "line": 6,
                    "text": "PAdES digital signatures defined under the ETSI standard [EN 319 142-1]. Please refer to section 2.2.2 Profile"
                  },
                  {
                    "line": 7,
                    "text": "specification of the Cryptographic Stamp identifiers for more details on the signature structure and format."
                  },
                  {
                    "line": 8,
                    "text": "For XAdES, an enveloped signature is required. With enveloped signature, a signature forms a sub-element of the"
                  },
                  {
                    "line": 9,
                    "text": "11       Signature packaging   signed XML."
                  },
                  {
                    "line": 10,
                    "text": "For PAdES, enveloped signature that is only supported."
                  },
                  {
                    "line": 11,
                    "text": "For electronic invoices generated in XML format: the whole XML content except the QR-code data element need to"
                  },
                  {
                    "line": 12,
                    "text": "be covered by the signature."
                  },
                  {
                    "line": 13,
                    "text": "For electronic invoices generated in PDF/A-3 format: while the PDF content will be the representation of the XML"
                  },
                  {
                    "line": 14,
                    "text": "12       Data to be signed     invoice in a human readable format, the XML invoice itself will still be added as an attachment as specified in ISO"
                  },
                  {
                    "line": 15,
                    "text": "19005-3 titled \"Document management - Electronic document file format for long-term preservation - Part 3: Use"
                  },
                  {
                    "line": 16,
                    "text": "of ISO 32000-1 with support for embedded files (PDF/A-3)\", and contain the compliant XML invoice as an"
                  },
                  {
                    "line": 17,
                    "text": "embedded object."
                  },
                  {
                    "line": 18,
                    "text": "13       Time of signing       The time of signing (claimed signing time) is provided based on the clock of the EGS/ZATCA e-invoicing platform."
                  },
                  {
                    "line": 19,
                    "text": "Certificate revocation information is published by the CA as CRLs or via OCSP responders."
                  },
                  {
                    "line": 20,
                    "text": "CRLs shall be valid for seven(7) days which would allow EGSs to work fully offline for seven(7) days before it"
                  },
                  {
                    "line": 21,
                    "text": "Certificate"
                  },
                  {
                    "line": 22,
                    "text": "14                             connects to the CRL publication end point in order to download the freshest CRL."
                  },
                  {
                    "line": 23,
                    "text": "revocation check"
                  },
                  {
                    "line": 24,
                    "text": "Before using the certificate for stamping, EGS/ZATCA e-invoicing platform shall check certificate’s validity against"
                  },
                  {
                    "line": 25,
                    "text": "any of the above mentioned sources."
                  },
                  {
                    "line": 26,
                    "text": "For PAdES and XAdES, the signature level should be B-B as Illustrated below. This level incorporate only the"
                  },
                  {
                    "line": 27,
                    "text": "15       Signature level       elements/qualifying properties that are mandatory, and that implement the mandatory requirements, contain the"
                  },
                  {
                    "line": 28,
                    "text": "lowest number of elements/qualifying properties, with the consequent benefits for interoperability."
                  },
                  {
                    "line": 29,
                    "text": "Version 1.2                                                                                                                         12 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34260,
    "output_tokens": 88,
    "total_tokens": 34348,
    "provider_total_tokens": 34348,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32958,
    "cache_write_input_tokens": 1301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8560492010001326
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 23,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_9cndJd7Yvm8RKFtlGfc1un",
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
        "inputTokens": 1301,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32958,
    "cacheReadInputTokens": 32958,
    "cacheWriteInputTokenCount": 1301,
    "cacheWriteInputTokens": 1301,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 34348
  },
  "metrics": {
    "latencyMs": 1513
  }
}
```

## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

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

33 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 23,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_9cndJd7Yvm8RKFtlGfc1un",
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
          "toolUseId": "tooluse_9cndJd7Yvm8RKFtlGfc1un",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 13,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "●     Hashing algorithm shall be SHA-256;"
                  },
                  {
                    "line": 2,
                    "text": "Cryptographic"
                  },
                  {
                    "line": 3,
                    "text": "16"
                  },
                  {
                    "line": 4,
                    "text": "algorithms"
                  },
                  {
                    "line": 5,
                    "text": "●     Asymmetric key algorithm shall be ECDSA;"
                  },
                  {
                    "line": 6,
                    "text": "●     Key length shall be 256."
                  },
                  {
                    "line": 7,
                    "text": "●     For the ease of validation by ZATCA and other stakeholders, the full chain of certificates from the signing"
                  },
                  {
                    "line": 8,
                    "text": "certificate up to ZATCA’s trust anchor shall be included in the signature."
                  },
                  {
                    "line": 9,
                    "text": "17       Signature verification"
                  },
                  {
                    "line": 10,
                    "text": "●     Certificate path validation and revocation check shall be done as of the time included in the signature."
                  },
                  {
                    "line": 11,
                    "text": "●     Signature verification shall be performed according to the ETSI standard [EN 319 102-1] or equivalent."
                  },
                  {
                    "line": 12,
                    "text": "The Cryptographic Stamp is intended only to be applied on electronic invoices to establish its authenticity and"
                  },
                  {
                    "line": 13,
                    "text": "integrity. As such, ZATCA, buyers and potentially other stakeholders are going to verify the stamp to establish the"
                  },
                  {
                    "line": 14,
                    "text": "Applicability of the"
                  },
                  {
                    "line": 15,
                    "text": "18                                  the authenticity and integrity of electronic invoices received from the sellers."
                  },
                  {
                    "line": 16,
                    "text": "Cryptographic Stamp"
                  },
                  {
                    "line": 17,
                    "text": "ZATCA doesn’t endorse any other purpose of the Cryptographic Stamp except the use of Digital Stamp Identifier to"
                  },
                  {
                    "line": 18,
                    "text": "authenticate the EGS"
                  },
                  {
                    "line": 19,
                    "text": "2.2.2    Profile specification of the Cryptographic Stamp identifiers"
                  },
                  {
                    "line": 20,
                    "text": "This section describes the X.509 profile of the certificate that is going to be issued by ZATCA’s CA for stamping e-invoices. The certificate profile"
                  },
                  {
                    "line": 21,
                    "text": "complies with X.509 v3 certificates as specified in RFC 5280. While the final certificate profile is going to be published by ZATCA in connection with its"
                  },
                  {
                    "line": 22,
                    "text": "CA(s) service as part its CP/CPS, the following is provided as an illustrative profile for taxpayers and vendors."
                  },
                  {
                    "line": 23,
                    "text": "Version 1.2                                                                                                                              13 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35308,
    "output_tokens": 88,
    "total_tokens": 35396,
    "provider_total_tokens": 35396,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34259,
    "cache_write_input_tokens": 1048
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.770023682000101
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 36,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_Y8M4Nbo9zqAkcqyaaz6IQ1",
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
        "inputTokens": 1048,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34259,
    "cacheReadInputTokens": 34259,
    "cacheWriteInputTokenCount": 1048,
    "cacheWriteInputTokens": 1048,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 35396
  },
  "metrics": {
    "latencyMs": 1652
  }
}
```

## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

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

35 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 36,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_Y8M4Nbo9zqAkcqyaaz6IQ1",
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
          "toolUseId": "tooluse_Y8M4Nbo9zqAkcqyaaz6IQ1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 14,
                "total_lines": 36,
                "start_line": 1,
                "end_line": 36,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Field / x.509 extension                Value or Value Constant                   Field Type/Critical"
                  },
                  {
                    "line": 2,
                    "text": "Version                                   Version 3                                                   V1 Field"
                  },
                  {
                    "line": 3,
                    "text": "SerialNumber                              At least 64 bits of entropy validated on duplicates.        V1 Field"
                  },
                  {
                    "line": 4,
                    "text": "Signature                                 SHA256 with ECDSA Encryption                                V1 Field"
                  },
                  {
                    "line": 5,
                    "text": "Issuer                                    <the Subject DN of the issuing CA>                          V1 Field"
                  },
                  {
                    "line": 6,
                    "text": "NotBefore                                 Certificate generation process date/time.                   V1 Field"
                  },
                  {
                    "line": 7,
                    "text": "Certificate generation process date/time + Up to 60"
                  },
                  {
                    "line": 8,
                    "text": "NotAfter                                                                                              V1 Field"
                  },
                  {
                    "line": 9,
                    "text": "months (5 years)"
                  },
                  {
                    "line": 10,
                    "text": "Please refer to the Table 1: CSR “Subject” field"
                  },
                  {
                    "line": 11,
                    "text": "Subject                                                                                               V1 Field"
                  },
                  {
                    "line": 12,
                    "text": "content or RDNs below"
                  },
                  {
                    "line": 13,
                    "text": "Public Key"
                  },
                  {
                    "line": 14,
                    "text": "SubjectPublicKeyInfo                                                                                  V1 Field"
                  },
                  {
                    "line": 15,
                    "text": "Key length: P-256"
                  },
                  {
                    "line": 16,
                    "text": "e.g."
                  },
                  {
                    "line": 17,
                    "text": "[1]CRL Distribution Point"
                  },
                  {
                    "line": 18,
                    "text": "CRL Distribution Points                    Distribution Point Name:                                Extension/NO"
                  },
                  {
                    "line": 19,
                    "text": "Full Name: URL=<HTTP URL pointing to the end"
                  },
                  {
                    "line": 20,
                    "text": "point where the CRL is published by the CA>"
                  },
                  {
                    "line": 21,
                    "text": "keyIdentifier encoded in compliance to RFC 5280"
                  },
                  {
                    "line": 22,
                    "text": "The keyIdentifier should be composed of the 160-bit"
                  },
                  {
                    "line": 23,
                    "text": "Authority Key Identifier                                                                           Extension/NO"
                  },
                  {
                    "line": 24,
                    "text": "SHA-1 hash of the value of the BIT STRING"
                  },
                  {
                    "line": 25,
                    "text": "subjectPublicKey of the issuing CA"
                  },
                  {
                    "line": 26,
                    "text": "keyIdentifier encoded in compliance to RFC 5280"
                  },
                  {
                    "line": 27,
                    "text": "The keyIdentifier should be composed of the 160-bit"
                  },
                  {
                    "line": 28,
                    "text": "Subject Key Identifier                                                                             Extension/NO"
                  },
                  {
                    "line": 29,
                    "text": "SHA-1 hash of the value of the BIT STRING"
                  },
                  {
                    "line": 30,
                    "text": "subjectPublicKey"
                  },
                  {
                    "line": 31,
                    "text": "[1]Certificate Policy:"
                  },
                  {
                    "line": 32,
                    "text": "Policy Identifier =<OID value to be defined by the"
                  },
                  {
                    "line": 33,
                    "text": "Certificate Policies                      CA>                                                      Extension/NO"
                  },
                  {
                    "line": 34,
                    "text": "[1,1]Policy Qualifier Info:"
                  },
                  {
                    "line": 35,
                    "text": "Policy Qualifier Id=CPS"
                  },
                  {
                    "line": 36,
                    "text": "Version 1.2                                                                                                   14 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36519,
    "output_tokens": 88,
    "total_tokens": 36607,
    "provider_total_tokens": 36607,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35307,
    "cache_write_input_tokens": 1211
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4425969659996554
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 26,
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_BVYALnjBB5Yhjm8wZts678",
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
        "inputTokens": 1211,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35307,
    "cacheReadInputTokens": 35307,
    "cacheWriteInputTokenCount": 1211,
    "cacheWriteInputTokens": 1211,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 36607
  },
  "metrics": {
    "latencyMs": 1200
  }
}
```

## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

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

37 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 26,
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_BVYALnjBB5Yhjm8wZts678",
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
          "toolUseId": "tooluse_BVYALnjBB5Yhjm8wZts678",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 15,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Qualifier:"
                  },
                  {
                    "line": 2,
                    "text": "<HTTPS URL to the CA repository where the"
                  },
                  {
                    "line": 3,
                    "text": "CPS is published>"
                  },
                  {
                    "line": 4,
                    "text": "[2]Certificate Policy [Optional]:"
                  },
                  {
                    "line": 5,
                    "text": "Policy Identifier =<OID value to be defined by the"
                  },
                  {
                    "line": 6,
                    "text": "CA>"
                  },
                  {
                    "line": 7,
                    "text": "[1]Authority Info Access Method=On-line Certificate"
                  },
                  {
                    "line": 8,
                    "text": "Status Protocol (1.3.6.1.5.5.7.48.1) [Optional]:"
                  },
                  {
                    "line": 9,
                    "text": "Alternative Name: URL=<HTTP URL to the CA OCSP"
                  },
                  {
                    "line": 10,
                    "text": "responder>"
                  },
                  {
                    "line": 11,
                    "text": "Authority Information Access                                                                                               Extension/NO"
                  },
                  {
                    "line": 12,
                    "text": "[2]Authority Info Access Method=Certification"
                  },
                  {
                    "line": 13,
                    "text": "Authority Issuer (1.3.6.1.5.5.7.48.2)"
                  },
                  {
                    "line": 14,
                    "text": "Alternative Name:"
                  },
                  {
                    "line": 15,
                    "text": "URL=<HTTP URL to the end point where the CA"
                  },
                  {
                    "line": 16,
                    "text": "certificate is published>"
                  },
                  {
                    "line": 17,
                    "text": "Key Usage                                             digitalSignature, keyEncipherment                                    Extension/YES"
                  },
                  {
                    "line": 18,
                    "text": "Extended Key Usage                                    clientAuth                                                           Extension/NO"
                  },
                  {
                    "line": 19,
                    "text": "Certificate Signing Request (CSR) “Subject” field content or Relative Distinguished Names (RDNs):"
                  },
                  {
                    "line": 20,
                    "text": "CSR Inputs           x509 Certificate Field             Description                     Business Term              Accepted Input   Type of input (Manual /"
                  },
                  {
                    "line": 21,
                    "text": "Automated)"
                  },
                  {
                    "line": 22,
                    "text": "Common           x509.subject.common_name      Provided by the Taxpayer for   Name or Asset Tracking Number for     Free text             Manual"
                  },
                  {
                    "line": 23,
                    "text": "Name                                           each Solution unit: Unique            the Solution Unit"
                  },
                  {
                    "line": 24,
                    "text": "Name or Asset Tracking"
                  },
                  {
                    "line": 25,
                    "text": "Number of the Solution Unit"
                  },
                  {
                    "line": 26,
                    "text": "Version 1.2                                                                                                                              15 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37536,
    "output_tokens": 88,
    "total_tokens": 37624,
    "provider_total_tokens": 37624,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36518,
    "cache_write_input_tokens": 1017
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3643637980003405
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 30,
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_4PcWgr9OEWU2go7UiOi3Xx",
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
        "inputTokens": 1017,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36518,
    "cacheReadInputTokens": 36518,
    "cacheWriteInputTokenCount": 1017,
    "cacheWriteInputTokens": 1017,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 37624
  },
  "metrics": {
    "latencyMs": 1097
  }
}
```

## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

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

39 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 30,
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_4PcWgr9OEWU2go7UiOi3Xx",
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
          "toolUseId": "tooluse_4PcWgr9OEWU2go7UiOi3Xx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 16,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "EGS Serial        x509.alternative_names          Automatically filled and not by     Manufacturer or Solution Provider         Free text           Manual, to be written in"
                  },
                  {
                    "line": 2,
                    "text": "Number                                                the taxpayer: Unique           Name, Model or Version and Serial                             the format \"1-... |2-... |3-"
                  },
                  {
                    "line": 3,
                    "text": "(GUID)                 identification code for the EGS.               Number                       Validate the                     ...\""
                  },
                  {
                    "line": 4,
                    "text": "format \"1-...|2-...|3-"
                  },
                  {
                    "line": 5,
                    "text": "Manufacturer serial number for                                                  ....\""
                  },
                  {
                    "line": 6,
                    "text": "each solution unit including"
                  },
                  {
                    "line": 7,
                    "text": "1-Manufacturer or Solution"
                  },
                  {
                    "line": 8,
                    "text": "Provider Name|2-Model or"
                  },
                  {
                    "line": 9,
                    "text": "Version|3-SerialNumber"
                  },
                  {
                    "line": 10,
                    "text": "Organization   organizationIdentifier (2.5.4.97)     VAT Registration Number of         VAT or Group VAT Registration      15 digits; begins with    Automated (depending"
                  },
                  {
                    "line": 11,
                    "text": "Identifier                                            the Taxpayer (Taxpayer /                   Number                    3 and ends with 3            on solution)"
                  },
                  {
                    "line": 12,
                    "text": "Taxpayer device to provide this"
                  },
                  {
                    "line": 13,
                    "text": "to allow for checking if the OTP"
                  },
                  {
                    "line": 14,
                    "text": "is correctly associated with this"
                  },
                  {
                    "line": 15,
                    "text": "TIN)"
                  },
                  {
                    "line": 16,
                    "text": "Organization   x509.subject.organizational_unit    The branch name for taxpayers               Organization Unit            Free text in the case Automated (depending"
                  },
                  {
                    "line": 17,
                    "text": "Unit Name                                          and in case of VAT Groups this                                          of normal taxpayer;        on solution)."
                  },
                  {
                    "line": 18,
                    "text": "field should contain the 10-digit                                          in the case of VAT"
                  },
                  {
                    "line": 19,
                    "text": "TIN number of the individual                                           Groups identify this"
                  },
                  {
                    "line": 20,
                    "text": "group member whose device is                                            through the 11th digit"
                  },
                  {
                    "line": 21,
                    "text": "being onboarded                                                      of Organization    Manual (for VAT Groups)"
                  },
                  {
                    "line": 22,
                    "text": "Identifier being ‘1’."
                  },
                  {
                    "line": 23,
                    "text": "Run a validation that"
                  },
                  {
                    "line": 24,
                    "text": "the input is a 10-digit"
                  },
                  {
                    "line": 25,
                    "text": "TIN"
                  },
                  {
                    "line": 26,
                    "text": "Organization       x509.subject.organization        Organization/Taxpayer Name                  Taxpayer Name                    Free text           Automated (depending"
                  },
                  {
                    "line": 27,
                    "text": "Name                                                                                                                                                  on solution)"
                  },
                  {
                    "line": 28,
                    "text": "Country            x509.subject.country               Name of the country                     Country Name                 2 letter code (ISO      Automated (depending"
                  },
                  {
                    "line": 29,
                    "text": "Name                                                                                                                        3166 Alpha-2)             on solution)"
                  },
                  {
                    "line": 30,
                    "text": "Version 1.2                                                                                                                                              16 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38748,
    "output_tokens": 88,
    "total_tokens": 38836,
    "provider_total_tokens": 38836,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37535,
    "cache_write_input_tokens": 1212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6193663430003653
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 33,
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_4UndGsA3sA6YIUzskEpzZm",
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
        "inputTokens": 1212,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37535,
    "cacheReadInputTokens": 37535,
    "cacheWriteInputTokenCount": 1212,
    "cacheWriteInputTokens": 1212,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 38836
  },
  "metrics": {
    "latencyMs": 1140
  }
}
```

## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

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

41 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 33,
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_4UndGsA3sA6YIUzskEpzZm",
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
          "toolUseId": "tooluse_4UndGsA3sA6YIUzskEpzZm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 17,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Invoice Type       businessCategory (2.5.4.15)     The document type that the                 Functionality Map              4-digit numerical             Manual"
                  },
                  {
                    "line": 2,
                    "text": "Taxpayer’s solution unit will be                                            input using 0 & 1"
                  },
                  {
                    "line": 3,
                    "text": "issuing/generating. It can be                                             mapped to “TSCZ”"
                  },
                  {
                    "line": 4,
                    "text": "one or a combination of"
                  },
                  {
                    "line": 5,
                    "text": "Standard Tax Invoice (T),                                                  0 = False/Not"
                  },
                  {
                    "line": 6,
                    "text": "Simplified Tax Invoice (S), “for                                               supported"
                  },
                  {
                    "line": 7,
                    "text": "future use” (C), “for future use”"
                  },
                  {
                    "line": 8,
                    "text": "(Z).                                                         1= True/Supported"
                  },
                  {
                    "line": 9,
                    "text": "The input should be using the                                                  T= Tax invoice"
                  },
                  {
                    "line": 10,
                    "text": "digits 0 & 1 and mapping those                                                 (Standard), S ="
                  },
                  {
                    "line": 11,
                    "text": "to “TSCZ” where:                                                       Simplified Tax"
                  },
                  {
                    "line": 12,
                    "text": "Invoice, C= “for"
                  },
                  {
                    "line": 13,
                    "text": "0 = False/Not supported                                                  future use”, Z = “for"
                  },
                  {
                    "line": 14,
                    "text": "future use”."
                  },
                  {
                    "line": 15,
                    "text": "1= True/Supported"
                  },
                  {
                    "line": 16,
                    "text": "For example: 1100"
                  },
                  {
                    "line": 17,
                    "text": "For example: 1100 would mean                                                  would mean the"
                  },
                  {
                    "line": 18,
                    "text": "the Solution will be generating                                               Solution will be"
                  },
                  {
                    "line": 19,
                    "text": "Standard and Simplified                                                 generating Standard"
                  },
                  {
                    "line": 20,
                    "text": "invoices                                                            and Simplified"
                  },
                  {
                    "line": 21,
                    "text": "invoices."
                  },
                  {
                    "line": 22,
                    "text": "Location      x509.alternative_names             The address of the Branch or          Location of Branch or Device or           Free text          Automated (depending"
                  },
                  {
                    "line": 23,
                    "text": "registeredAddress                  location where the device or                  Solution Unit.                                           on solution)"
                  },
                  {
                    "line": 24,
                    "text": "2.5.4.26                             solution unit is primarily"
                  },
                  {
                    "line": 25,
                    "text": "situated (could be website         Preferably the “Short Address” from"
                  },
                  {
                    "line": 26,
                    "text": "address for e-commerce)                  Saudi National Address"
                  },
                  {
                    "line": 27,
                    "text": "https://splonline.com.sa/en/national-"
                  },
                  {
                    "line": 28,
                    "text": "address-1/"
                  },
                  {
                    "line": 29,
                    "text": "Industry     x509.alternative_names            Industry or sector for which the            Industry or location                 Free text                Manual"
                  },
                  {
                    "line": 30,
                    "text": "businessCategory                  device or solution will generate"
                  },
                  {
                    "line": 31,
                    "text": "2.5.4.15                                      invoices"
                  },
                  {
                    "line": 32,
                    "text": "Table 1: CSR \"Subject\" field content or RDNs"
                  },
                  {
                    "line": 33,
                    "text": "Version 1.2                                                                                                                                             17 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39956,
    "output_tokens": 126,
    "total_tokens": 40082,
    "provider_total_tokens": 40082,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38747,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.675534202999188
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأقرأ الصفحات المهمة لموضوع QR Code وتتابع الفواتير."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 20,
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_rsG0DVLIYyF3FNFc8elXNB",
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
        "inputTokens": 1208,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38747,
    "cacheReadInputTokens": 38747,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 126,
    "serverToolUsage": {},
    "totalTokens": 40082
  },
  "metrics": {
    "latencyMs": 1616
  }
}
```

### Model text, verbatim

الآن سأقرأ الصفحات المهمة لموضوع QR Code وتتابع الفواتير.
## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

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

43 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن سأقرأ الصفحات المهمة لموضوع QR Code وتتابع الفواتير."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 20,
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_rsG0DVLIYyF3FNFc8elXNB",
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
          "toolUseId": "tooluse_rsG0DVLIYyF3FNFc8elXNB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 18,
                "total_lines": 20,
                "start_line": 1,
                "end_line": 20,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2.3   Structure and Format of the Cryptographic Stamp"
                  },
                  {
                    "line": 2,
                    "text": "2.3.1 Introduction"
                  },
                  {
                    "line": 3,
                    "text": "This section provides a guidance on the required fields and the corresponding values constituting the Cryptographic Stamps for XML and PDF/A-3 (with embedded"
                  },
                  {
                    "line": 4,
                    "text": "XML) electronic invoices according to the ETSI standard [EN 319 132-1] and the ETSI standard [EN 319 142-1] respectively."
                  },
                  {
                    "line": 5,
                    "text": "Note: the guidance provided in this section is meant only to indicate the minimum signature components and any specific values anticipated by ZATCA. Hence, the"
                  },
                  {
                    "line": 6,
                    "text": "taxpayer/vendors shall follow the detailed standard specifications to ensure full compliance signatures with those aforementioned standards."
                  },
                  {
                    "line": 7,
                    "text": "Taxpayers are free to choose any commercial off the shelf, open source or even develop their own bespoke tool to generate the stamp according to the"
                  },
                  {
                    "line": 8,
                    "text": "aforementioned standards."
                  },
                  {
                    "line": 9,
                    "text": "2.3.2   Notation for the requirements"
                  },
                  {
                    "line": 10,
                    "text": "The following are key notations on the requirements specified in tables in the rest of this section."
                  },
                  {
                    "line": 11,
                    "text": "●    The column “Elements/Attributes/Services” indicates the name of each component and layout the structure of components where applicable"
                  },
                  {
                    "line": 12,
                    "text": "●    The column \"Cardinality\" indicates the cardinality of the element/attribute/service. Below follow the values indicating the cardinality:"
                  },
                  {
                    "line": 13,
                    "text": "○      1: exactly one instance"
                  },
                  {
                    "line": 14,
                    "text": "○      0 or 1: zero or one instance"
                  },
                  {
                    "line": 15,
                    "text": "○      ≥ 0: zero or more instances"
                  },
                  {
                    "line": 16,
                    "text": "○    ≥ 1: one or more instances"
                  },
                  {
                    "line": 17,
                    "text": "●    The column \"Additional notes and requirements\": referencing notes, additional requirements and references to relevant standards"
                  },
                  {
                    "line": 18,
                    "text": "Note: For XAdES, the elements already defined in XMLDSIG [3] appear with the prefix \"ds\", whereas the new XML elements defined in the present"
                  },
                  {
                    "line": 19,
                    "text": "document appear without prefix"
                  },
                  {
                    "line": 20,
                    "text": "Version 1.2                                                                                                                                  18 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41038,
    "output_tokens": 88,
    "total_tokens": 41126,
    "provider_total_tokens": 41126,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39955,
    "cache_write_input_tokens": 1082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1483140360005564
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 15,
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_UwwwPEYFEuv8j7TIcIyr8I",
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
        "inputTokens": 1082,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39955,
    "cacheReadInputTokens": 39955,
    "cacheWriteInputTokenCount": 1082,
    "cacheWriteInputTokens": 1082,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 41126
  },
  "metrics": {
    "latencyMs": 1057
  }
}
```

## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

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

45 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 15,
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_UwwwPEYFEuv8j7TIcIyr8I",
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
          "toolUseId": "tooluse_UwwwPEYFEuv8j7TIcIyr8I",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 19,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2.3.3   Structure of the Cryptographic Stamp in XAdES format"
                  },
                  {
                    "line": 2,
                    "text": "Elements/Attributes/Services                                   Cardinality    Additional requirements and notes"
                  },
                  {
                    "line": 3,
                    "text": "Signature                                                      1              The Signature element is the root element of an XML Signature. Implementation"
                  },
                  {
                    "line": 4,
                    "text": "must generate Signature elements as specified in [1]"
                  },
                  {
                    "line": 5,
                    "text": "1.          ds:SignedInfo                                     1              The SignedInfo structure includes the canonicalization algorithm, a signature"
                  },
                  {
                    "line": 6,
                    "text": "algorithm, and the below specified reference URIs."
                  },
                  {
                    "line": 7,
                    "text": "1.1.      ds:CanonicalizationMethod                      1              CanonicalizationMethod element specifies the canonicalization algorithm"
                  },
                  {
                    "line": 8,
                    "text": "applied to the SignedInfo element prior to performing signature calculations."
                  },
                  {
                    "line": 9,
                    "text": "Implementations must support the required canonicalization algorithms"
                  },
                  {
                    "line": 10,
                    "text": "specified in [3]."
                  },
                  {
                    "line": 11,
                    "text": "1.2.      ds:SignatureMethod                             1              SignatureMethod element specifies the algorithm used for signature generation"
                  },
                  {
                    "line": 12,
                    "text": "and validation. This algorithm identifies all cryptographic functions involved in"
                  },
                  {
                    "line": 13,
                    "text": "the signature operation (e.g. hashing, public key algorithms, MACs, padding,"
                  },
                  {
                    "line": 14,
                    "text": "etc.)."
                  },
                  {
                    "line": 15,
                    "text": "Version 1.2                                                                                                                              19 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 24,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41892,
    "output_tokens": 88,
    "total_tokens": 41980,
    "provider_total_tokens": 41980,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41037,
    "cache_write_input_tokens": 854
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4873681389999547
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 32,
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_vYOQytj2Vguhf4wL8corlC",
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
        "inputTokens": 854,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41037,
    "cacheReadInputTokens": 41037,
    "cacheWriteInputTokenCount": 854,
    "cacheWriteInputTokens": 854,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 41980
  },
  "metrics": {
    "latencyMs": 1163
  }
}
```

## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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

47 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 32,
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_vYOQytj2Vguhf4wL8corlC",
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
          "toolUseId": "tooluse_vYOQytj2Vguhf4wL8corlC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 20,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1.3.     ds:Reference     ≥2       Reference element specifies a digest algorithm and digest value, and optionally"
                  },
                  {
                    "line": 2,
                    "text": "an identifier of the object being signed and the type of the object. This element"
                  },
                  {
                    "line": 3,
                    "text": "shall have at least the below two occurrences in the signature:"
                  },
                  {
                    "line": 4,
                    "text": "The first ds:Reference element. Its URI attribute references the data object that"
                  },
                  {
                    "line": 5,
                    "text": "has to be"
                  },
                  {
                    "line": 6,
                    "text": "signed. ds:DigestMethod indicates the digest algorithm (sha256 in this case) and"
                  },
                  {
                    "line": 7,
                    "text": "ds:DigestValue contains the base-64 encoded digest value."
                  },
                  {
                    "line": 8,
                    "text": "The second ds:Reference element. Its URI attribute points to the"
                  },
                  {
                    "line": 9,
                    "text": "SignedProperties element (using the URI attribute) that contains the whole set"
                  },
                  {
                    "line": 10,
                    "text": "of signed properties. ds:DigestMethod indicates the digest algorithm (sha256 in"
                  },
                  {
                    "line": 11,
                    "text": "this case) and ds:DigestValue contains the digest value filtered in base. This"
                  },
                  {
                    "line": 12,
                    "text": "means that the digest value of that SignedProperties is included in ds:SignedInfo"
                  },
                  {
                    "line": 13,
                    "text": "and in consequence signed when this element is signed. This element shall also"
                  },
                  {
                    "line": 14,
                    "text": "include the Type attribute with its value set to:"
                  },
                  {
                    "line": 15,
                    "text": "“http://uri.etsi.org/01903#SignedProperties.”"
                  },
                  {
                    "line": 16,
                    "text": "1.3.1.    ds:Transforms   0 or 1   Transforms element specifies the transformations performed prior to digesting."
                  },
                  {
                    "line": 17,
                    "text": "<ds:Transforms>"
                  },
                  {
                    "line": 18,
                    "text": "<ds:Transform Algorithm=\"http://www.w3.org/TR/1999/REC-"
                  },
                  {
                    "line": 19,
                    "text": "xpath-19991116\">"
                  },
                  {
                    "line": 20,
                    "text": "<ds:XPath>not(//ancestor-or-"
                  },
                  {
                    "line": 21,
                    "text": "self::ext:UBLExtensions)</ds:XPath>"
                  },
                  {
                    "line": 22,
                    "text": "</ds:Transform>"
                  },
                  {
                    "line": 23,
                    "text": "<ds:Transform Algorithm=\"http://www.w3.org/TR/1999/REC-"
                  },
                  {
                    "line": 24,
                    "text": "xpath-19991116\">"
                  },
                  {
                    "line": 25,
                    "text": "<ds:XPath>not(//ancestor-or-self::cac:Signature)</ds:XPath>"
                  },
                  {
                    "line": 26,
                    "text": "</ds:Transform>"
                  },
                  {
                    "line": 27,
                    "text": "<ds:Transform Algorithm=\"http://www.w3.org/TR/1999/REC-"
                  },
                  {
                    "line": 28,
                    "text": "xpath-19991116\">"
                  },
                  {
                    "line": 29,
                    "text": "<ds:XPath>not(//ancestor-or-"
                  },
                  {
                    "line": 30,
                    "text": "self::cac:AdditionalDocumentReference[cbc:ID='QR'])</ds:XPath>"
                  },
                  {
                    "line": 31,
                    "text": "</ds:Transform>"
                  },
                  {
                    "line": 32,
                    "text": "Version 1.2                                                                                            20 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 25,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43123,
    "output_tokens": 88,
    "total_tokens": 43211,
    "provider_total_tokens": 43211,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41891,
    "cache_write_input_tokens": 1231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2885466940006154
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 22,
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_EFdRp418gRPPKBq8BrUbpr",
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
        "inputTokens": 1231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41891,
    "cacheReadInputTokens": 41891,
    "cacheWriteInputTokenCount": 1231,
    "cacheWriteInputTokens": 1231,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 43211
  },
  "metrics": {
    "latencyMs": 1183
  }
}
```

## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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

49 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 22,
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_EFdRp418gRPPKBq8BrUbpr",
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
          "toolUseId": "tooluse_EFdRp418gRPPKBq8BrUbpr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 21,
                "total_lines": 22,
                "start_line": 1,
                "end_line": 22,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "<ds:Transform Algorithm=\"http://www.w3.org/2006/12/xml-"
                  },
                  {
                    "line": 2,
                    "text": "c14n11\"/>"
                  },
                  {
                    "line": 3,
                    "text": "</ds:Transforms>"
                  },
                  {
                    "line": 4,
                    "text": "1.4.     ds:SignatureValue        1    SignatureValue element contains contains the actual value of the digital"
                  },
                  {
                    "line": 5,
                    "text": "signature; it is always encoded using base64 [RFC2045]."
                  },
                  {
                    "line": 6,
                    "text": "1.5.     ds:KeyInfo               1    KeyInfo element contains cryptographic material to verify the signature."
                  },
                  {
                    "line": 7,
                    "text": "1.5.1.     ds:X509Data            1    X509Data element contains an X509Certificate element for the digital certificate"
                  },
                  {
                    "line": 8,
                    "text": "(signing certificates) and all other chain certificates required to build the path up"
                  },
                  {
                    "line": 9,
                    "text": "to a trusted anchor."
                  },
                  {
                    "line": 10,
                    "text": "1.5.2.1.    ds:X509Certificate    ≥1   X509Certificate element contains a base64-encoded [X509V3] certificate."
                  },
                  {
                    "line": 11,
                    "text": "1.6.     ds:Object                1    Object element contains three elements with the properties qualifying both the"
                  },
                  {
                    "line": 12,
                    "text": "signature and the signed data object."
                  },
                  {
                    "line": 13,
                    "text": "1.6.1.     QualifyingProperties   1    QualifyingProperties element shall act as a container element for all the"
                  },
                  {
                    "line": 14,
                    "text": "qualifying information that is"
                  },
                  {
                    "line": 15,
                    "text": "added to an XML signature."
                  },
                  {
                    "line": 16,
                    "text": "The qualifying properties shall be split into qualifying properties that are"
                  },
                  {
                    "line": 17,
                    "text": "cryptographically bound to (i.e. signed by) the XML signature, and qualifying"
                  },
                  {
                    "line": 18,
                    "text": "properties that are not cryptographically bound to (i.e. not signed by) the XML"
                  },
                  {
                    "line": 19,
                    "text": "signature."
                  },
                  {
                    "line": 20,
                    "text": "1.6.2.1.    SignedProperties      1    SignedProperties contains the SignedSignatureProperties element that contains"
                  },
                  {
                    "line": 21,
                    "text": "all the signed properties that qualify the signature."
                  },
                  {
                    "line": 22,
                    "text": "Version 1.2                                                                                                21 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 26,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44147,
    "output_tokens": 88,
    "total_tokens": 44235,
    "provider_total_tokens": 44235,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43122,
    "cache_write_input_tokens": 1024
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.229872238000098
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 25,
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_4cyUXxNPVSNxTOTYFXuXVG",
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
        "inputTokens": 1024,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43122,
    "cacheReadInputTokens": 43122,
    "cacheWriteInputTokenCount": 1024,
    "cacheWriteInputTokens": 1024,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 44235
  },
  "metrics": {
    "latencyMs": 1106
  }
}
```

## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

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

51 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 25,
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_4cyUXxNPVSNxTOTYFXuXVG",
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
          "toolUseId": "tooluse_4cyUXxNPVSNxTOTYFXuXVG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 22,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1.6.2.1.1.      SignedSignatureProperties     1   SignedSignatureProperties contains all the signed properties that qualify the"
                  },
                  {
                    "line": 2,
                    "text": "signature"
                  },
                  {
                    "line": 3,
                    "text": "(SigningTime, SigningCertificate, SignaturePolicyIdentifier)."
                  },
                  {
                    "line": 4,
                    "text": "1.6.2.1.1.2.      signingTime                 1   signingTime contains the value of the signing instant when the signature has"
                  },
                  {
                    "line": 5,
                    "text": "been computed."
                  },
                  {
                    "line": 6,
                    "text": "1.6.2.1.1.2.      SigningCertificateV2        1   The SigningCertificateV2 qualifying property shall contain one reference to the"
                  },
                  {
                    "line": 7,
                    "text": "signing digital certificate."
                  },
                  {
                    "line": 8,
                    "text": "The SigningCertificateV2 shall also contain references to all the certificates"
                  },
                  {
                    "line": 9,
                    "text": "within the signing certificate path, including one reference to the trust anchor."
                  },
                  {
                    "line": 10,
                    "text": "For each certificate, the SigningCertificateV2 qualifying property shall contain a"
                  },
                  {
                    "line": 11,
                    "text": "digest value together with a"
                  },
                  {
                    "line": 12,
                    "text": "unique identifier of the algorithm that has been used to calculate it."
                  },
                  {
                    "line": 13,
                    "text": "The first reference in SigningCertificateV2 qualifying property shall be the"
                  },
                  {
                    "line": 14,
                    "text": "reference of the signing certificate."
                  },
                  {
                    "line": 15,
                    "text": "1.6.2.1.1.3.      SignaturePolicyIdentifier   1   The SignaturePolicyIdentifier qualifying property shall contain either an explicit"
                  },
                  {
                    "line": 16,
                    "text": "identifier of a signature"
                  },
                  {
                    "line": 17,
                    "text": "policy (this document)."
                  },
                  {
                    "line": 18,
                    "text": "1.6.2.1.2.       SignedDataObjectProperties    1   The SignedDataObjectProperties element shall contain signed qualifying"
                  },
                  {
                    "line": 19,
                    "text": "properties that qualify the signed data object."
                  },
                  {
                    "line": 20,
                    "text": "1.6.2.1.2.1.      DataObjectFormat             1   The DataObjectFormat element provides information that describes the format"
                  },
                  {
                    "line": 21,
                    "text": "of the signed data object. The mandatory ObjectReference attribute MUST"
                  },
                  {
                    "line": 22,
                    "text": "reference the ds:Reference element."
                  },
                  {
                    "line": 23,
                    "text": "1.6.2.1.2.1.1.     MimeType                    1   The MimeType element specifies the type of the signed data object. That will be"
                  },
                  {
                    "line": 24,
                    "text": "always “text/xml”"
                  },
                  {
                    "line": 25,
                    "text": "Version 1.2                                                                                                          22 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 27,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45260,
    "output_tokens": 88,
    "total_tokens": 45348,
    "provider_total_tokens": 45348,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44146,
    "cache_write_input_tokens": 1113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2241119709997292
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 20,
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_amPNYjO7ZnxSPSb0T8hYxM",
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
        "inputTokens": 1113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44146,
    "cacheReadInputTokens": 44146,
    "cacheWriteInputTokenCount": 1113,
    "cacheWriteInputTokens": 1113,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 45348
  },
  "metrics": {
    "latencyMs": 1130
  }
}
```

## API call 28

[Full submitted request](api_calls/028.request.json) · [Native provider response](api_calls/028.response.json)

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

53 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 20,
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_amPNYjO7ZnxSPSb0T8hYxM",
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
          "toolUseId": "tooluse_amPNYjO7ZnxSPSb0T8hYxM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 23,
                "total_lines": 20,
                "start_line": 1,
                "end_line": 20,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2.3.4   Structure of the Cryptographic Stamp in PAdES format"
                  },
                  {
                    "line": 2,
                    "text": "Elements/Attributes/Services                              Cardinality    Additional requirements and notes"
                  },
                  {
                    "line": 3,
                    "text": "SignedData.certificates                                   1              The SignedData.certificates attribute is a collection of certificates including:"
                  },
                  {
                    "line": 4,
                    "text": "● signing digital certificate;"
                  },
                  {
                    "line": 5,
                    "text": "● in order to facilitate path building, generators shall also include all the"
                  },
                  {
                    "line": 6,
                    "text": "chain certificates required to build the path up to a trusted anchor."
                  },
                  {
                    "line": 7,
                    "text": "content-type                                              1              The content-type attribute indicates the type of the signed content."
                  },
                  {
                    "line": 8,
                    "text": "The content-type attribute shall have value id-data"
                  },
                  {
                    "line": 9,
                    "text": "message-digest                                            1              The message-digest attribute specifies the message digest of the content being"
                  },
                  {
                    "line": 10,
                    "text": "signed."
                  },
                  {
                    "line": 11,
                    "text": "signature-policy-identifier                               0 or 1         The signature-policy-identifier shall contain an explicit identifier of the signature"
                  },
                  {
                    "line": 12,
                    "text": "policy (this document)."
                  },
                  {
                    "line": 13,
                    "text": "SERVICE: protection of signing certificate"
                  },
                  {
                    "line": 14,
                    "text": "SPO: ESS signing-certificate-v2                    1                ●    The signing-certificate-v2 attribute shall be as defined in \"ESS Update:"
                  },
                  {
                    "line": 15,
                    "text": "Adding CertID Algorithm Agility\", IETF RFC 5035 [5], clause 4 \"Insert New"
                  },
                  {
                    "line": 16,
                    "text": "Section 5.4.1.1 'Certificate Identification Version 2'\""
                  },
                  {
                    "line": 17,
                    "text": "●    The certHash from ESSCertIDv2 is computed over the entire DER encoded"
                  },
                  {
                    "line": 18,
                    "text": "certificate (the signing digital certificate)."
                  },
                  {
                    "line": 19,
                    "text": "Service: provide claimed time of signing"
                  },
                  {
                    "line": 20,
                    "text": "Version 1.2                                                                                                                              23 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46234,
    "output_tokens": 88,
    "total_tokens": 46322,
    "provider_total_tokens": 46322,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45259,
    "cache_write_input_tokens": 974
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.258505948000675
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 23,
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_NRvdgAGVRZDGeYXW2ScQcR",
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
        "inputTokens": 974,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45259,
    "cacheReadInputTokens": 45259,
    "cacheWriteInputTokenCount": 974,
    "cacheWriteInputTokens": 974,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 46322
  },
  "metrics": {
    "latencyMs": 1151
  }
}
```

## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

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

55 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 23,
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_NRvdgAGVRZDGeYXW2ScQcR",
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
          "toolUseId": "tooluse_NRvdgAGVRZDGeYXW2ScQcR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 24,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "SPO: entry with the key M in the Signature   1    ●     The time of signing based on the EGS clock."
                  },
                  {
                    "line": 2,
                    "text": "Dictionary                                        ●     Refer to ISO 32000-1 [6], clause 12.8.1"
                  },
                  {
                    "line": 3,
                    "text": "entry with key Contents in the Signature            1   The Content key shall contain a DER-encoded SignedData object as specified in"
                  },
                  {
                    "line": 4,
                    "text": "Dictionary                                              CMS (IETF RFC 5652 [7]) as the PDF signature. This CMS object forms a CAdES"
                  },
                  {
                    "line": 5,
                    "text": "signature described in ETSI EN 319 122-1 [4]."
                  },
                  {
                    "line": 6,
                    "text": "entry with key Filter in the Signature              1    ●     The name of the preferred signature handler to use when validating this"
                  },
                  {
                    "line": 7,
                    "text": "Dictionary                                                     signature."
                  },
                  {
                    "line": 8,
                    "text": "●     A verifier may substitute a different signature handler, other than that"
                  },
                  {
                    "line": 9,
                    "text": "specified in Filter, when verifying the signature, as long as it supports the"
                  },
                  {
                    "line": 10,
                    "text": "specified SubFilter format."
                  },
                  {
                    "line": 11,
                    "text": "●     Refer to ISO 32000-1 [6], clause 12.8.1"
                  },
                  {
                    "line": 12,
                    "text": "entry with key ByteRange in the Signature           1    ●     An array of pairs of integers (starting byte offset, length in bytes) that"
                  },
                  {
                    "line": 13,
                    "text": "Dictionary                                                     shall describe the exact byte range for the digest calculation. Refer to ISO"
                  },
                  {
                    "line": 14,
                    "text": "32000-1 [6], clause 12.8.1"
                  },
                  {
                    "line": 15,
                    "text": "●     The ByteRange shall cover the entire file, including the Signature"
                  },
                  {
                    "line": 16,
                    "text": "Dictionary but excluding the PDF Signature itself (the entry with key"
                  },
                  {
                    "line": 17,
                    "text": "Contents)."
                  },
                  {
                    "line": 18,
                    "text": "entry with key SubFilter in the Signature           1    ●     A name that describes the encoding of the signature value and key"
                  },
                  {
                    "line": 19,
                    "text": "Dictionary                                                     information in the signature dictionary. Refer to ISO 32000-1 [6], clause"
                  },
                  {
                    "line": 20,
                    "text": "12.8.1"
                  },
                  {
                    "line": 21,
                    "text": "●     The Signature Dictionary shall contain a value of ETSI.CAdES.detached for"
                  },
                  {
                    "line": 22,
                    "text": "the key SubFilter."
                  },
                  {
                    "line": 23,
                    "text": "Version 1.2                                                                                                            24 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 29,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47333,
    "output_tokens": 122,
    "total_tokens": 47455,
    "provider_total_tokens": 47455,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46233,
    "cache_write_input_tokens": 1099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7022223800004213
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ الصفحات الأساسية: تتابع الفواتير وQR code."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 26,
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_9XnlPkKuS8QrNXBUaiXrZo",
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
        "inputTokens": 1099,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46233,
    "cacheReadInputTokens": 46233,
    "cacheWriteInputTokenCount": 1099,
    "cacheWriteInputTokens": 1099,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 47455
  },
  "metrics": {
    "latencyMs": 1564
  }
}
```

### Model text, verbatim

الآن أقرأ الصفحات الأساسية: تتابع الفواتير وQR code.
## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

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

57 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن أقرأ الصفحات الأساسية: تتابع الفواتير وQR code."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 26,
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_9XnlPkKuS8QrNXBUaiXrZo",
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
          "toolUseId": "tooluse_9XnlPkKuS8QrNXBUaiXrZo",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 25,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "3     Previous invoice hash specification"
                  },
                  {
                    "line": 2,
                    "text": "The hash of the previous invoice is generated by applying the same transform as is used for the cryptographic stamp and as specified in"
                  },
                  {
                    "line": 3,
                    "text": "section 2.3.3 and taking the sha256 algorithm."
                  },
                  {
                    "line": 4,
                    "text": "4     QR code specifications"
                  },
                  {
                    "line": 5,
                    "text": "4.1    Structure of the QR code"
                  },
                  {
                    "line": 6,
                    "text": "For Electronic Tax Invoices, it is mandatory to generate and print QR code encoded in Base64 format with up to 700 characters that must contain the"
                  },
                  {
                    "line": 7,
                    "text": "fields specified in the below table as per Annex (2) of the Controls, Requirements, Technical Specifications and Procedural Rules for Implementing the"
                  },
                  {
                    "line": 8,
                    "text": "Provisions of the E-Invoicing Regulation."
                  },
                  {
                    "line": 9,
                    "text": "● The QR code fields shall be encoded in Tag-Length-Value (TLV) format with the tag values specified in the “Tag” column of the Table 2: QR Code"
                  },
                  {
                    "line": 10,
                    "text": "content TLV field definitions."
                  },
                  {
                    "line": 11,
                    "text": "● The TLV encoding shall be as follows:"
                  },
                  {
                    "line": 12,
                    "text": "○ Tag: the tag value as mentioned above stored in one byte"
                  },
                  {
                    "line": 13,
                    "text": "[for tags 1 to 5]"
                  },
                  {
                    "line": 14,
                    "text": "○ Length: the length of the byte array resulted from the UTF8 encoding of the field value. The length shall be stored in one byte."
                  },
                  {
                    "line": 15,
                    "text": "○ Value: the byte array resulting from the UTF8 encoding of the field value."
                  },
                  {
                    "line": 16,
                    "text": "[for tag 6]"
                  },
                  {
                    "line": 17,
                    "text": "● Length: length of hash (SHA256 ) is 32 bytes"
                  },
                  {
                    "line": 18,
                    "text": "● Value: the byte array constituting the value of the field"
                  },
                  {
                    "line": 19,
                    "text": "● The QR code must also include a Cryptographic Stamp as specified in the next page"
                  },
                  {
                    "line": 20,
                    "text": "The order of operations for encoding the QR code shall be the following:"
                  },
                  {
                    "line": 21,
                    "text": "1. Start with values required by the specification below and an empty byte array."
                  },
                  {
                    "line": 22,
                    "text": "2. For each value construct the Tag, Length, and Value (TLV) tuple by setting the first byte to the Tag from the table below, followed immediately by"
                  },
                  {
                    "line": 23,
                    "text": "the second byte representing the length as an unsigned 8-bit integer, and finally a byte array representing the Value encoded in UTF-8."
                  },
                  {
                    "line": 24,
                    "text": "3. After constructing the byte array, encode using Base64 to obtain an encoded ASCII string."
                  },
                  {
                    "line": 25,
                    "text": "4. Finally, create the QR image from the Base64 string."
                  },
                  {
                    "line": 26,
                    "text": "Version 1.2                                                                                                                        25 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 30,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48543,
    "output_tokens": 88,
    "total_tokens": 48631,
    "provider_total_tokens": 48631,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47332,
    "cache_write_input_tokens": 1210
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.133038714000577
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 15,
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_nndgNlQh1FFPtqrXUAGRtW",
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
        "inputTokens": 1210,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47332,
    "cacheReadInputTokens": 47332,
    "cacheWriteInputTokenCount": 1210,
    "cacheWriteInputTokens": 1210,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 48631
  },
  "metrics": {
    "latencyMs": 2979
  }
}
```

## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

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

59 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 15,
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_nndgNlQh1FFPtqrXUAGRtW",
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
          "toolUseId": "tooluse_nndgNlQh1FFPtqrXUAGRtW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 26,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "Field                                                                                               Tag    Enforcement date"
                  },
                  {
                    "line": 2,
                    "text": "Seller’s name                                                                                       1"
                  },
                  {
                    "line": 3,
                    "text": "VAT registration number of the seller                                                               2"
                  },
                  {
                    "line": 4,
                    "text": "Time stamp of the invoice (date and time) in accordance with ISO 8601 (example                      3      from 4th December"
                  },
                  {
                    "line": 5,
                    "text": "2022-02-21T12:13:57Z)                                                                                      2021"
                  },
                  {
                    "line": 6,
                    "text": "Invoice total (with VAT)                                                                            4"
                  },
                  {
                    "line": 7,
                    "text": "VAT total (Value provided in the business term id ‘BT-110’ of XML invoice)                          5"
                  },
                  {
                    "line": 8,
                    "text": "Hash of XML invoice                                                                                 6"
                  },
                  {
                    "line": 9,
                    "text": "ECDSA signature of the XML Hash                                                                     7"
                  },
                  {
                    "line": 10,
                    "text": "ECDSA public key extracted from the signing private key                                             8      from 1st January"
                  },
                  {
                    "line": 11,
                    "text": "2023"
                  },
                  {
                    "line": 12,
                    "text": "For Simplified Tax Invoices and their associated notes, the ECDSA signature of the                  9"
                  },
                  {
                    "line": 13,
                    "text": "cryptographic stamp’s issued by ZATCA’s technical CA"
                  },
                  {
                    "line": 14,
                    "text": "Table 3: QR Code content TLV field definitions"
                  },
                  {
                    "line": 15,
                    "text": "Version 1.2                                                                                                                26 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 31,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49391,
    "output_tokens": 88,
    "total_tokens": 49479,
    "provider_total_tokens": 49479,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48542,
    "cache_write_input_tokens": 848
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.274356502000046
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
              "document_id": "SA-SECURITY-STANDARD",
              "max_lines": 8,
              "page": 27
            },
            "name": "read_document",
            "toolUseId": "tooluse_66K3a8k93w9YQJCYYuikAY",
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
        "inputTokens": 848,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48542,
    "cacheReadInputTokens": 48542,
    "cacheWriteInputTokenCount": 848,
    "cacheWriteInputTokens": 848,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 49479
  },
  "metrics": {
    "latencyMs": 1168
  }
}
```

## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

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

61 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 8,
            "page": 27
          },
          "name": "read_document",
          "toolUseId": "tooluse_66K3a8k93w9YQJCYYuikAY",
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
          "toolUseId": "tooluse_66K3a8k93w9YQJCYYuikAY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-SECURITY-STANDARD",
                  "title": "Security Features Implementation Standards v1.2",
                  "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.992582+00:00",
                  "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    11,
                    24,
                    42,
                    50,
                    13,
                    38,
                    39,
                    32,
                    11,
                    18,
                    30,
                    29,
                    23,
                    36,
                    26,
                    30,
                    33,
                    20,
                    15,
                    32,
                    22,
                    25,
                    20,
                    23,
                    26,
                    15,
                    8
                  ]
                },
                "page": 27,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5   EGS Authentication using OAuth 2 Basic Authentication"
                  },
                  {
                    "line": 2,
                    "text": "ZATCA is going to expose different types of APIs during the integration phase, these APIs are going to be used to integrate the taxpayers’ EGSs with"
                  },
                  {
                    "line": 3,
                    "text": "ZATCA E-invoicing platform for invoice clearance and reporting purposes."
                  },
                  {
                    "line": 4,
                    "text": "ZATCA is going to leverage OAuth 2.0 to secure its APIs, particularly “OAuth 2 Basic Authentication” as specified in RFC6749"
                  },
                  {
                    "line": 5,
                    "text": "The Client ID will be the digital certificate issued as part of the onboarding process"
                  },
                  {
                    "line": 6,
                    "text": "The Secret Value will additionally be issued as part of the onboarding process"
                  },
                  {
                    "line": 7,
                    "text": "It is important that the secret value is stored securely and not disclosed to third parties"
                  },
                  {
                    "line": 8,
                    "text": "Version 1.2                                                                                                                          27 / 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 32,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50107,
    "output_tokens": 5403,
    "total_tokens": 55510,
    "provider_total_tokens": 55510,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49390,
    "cache_write_input_tokens": 716
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 53.02592101099981
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات اللازمة. سأحفظ الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "zatca-security-review-v1",
              "expected_revision": 0,
              "copies": [
                {
                  "name": "security_standard.pdf",
                  "document_id": "SA-SECURITY-STANDARD"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة مراجعة: معيار المتطلبات الأمنية للفوترة الإلكترونية (ZATCA)\n\n**المصدر:** [SA-SECURITY-STANDARD#p1:L1-L2]  \n**الإصدار:** 1.2 — بتاريخ 2023-05-19  \n**الملف الأصلي:** `security_standard.pdf`  \n\n---\n\n## 1. ترتيب اعتماد الخطوات لفاتورة ضريبية مبسطة وملاحظاتها\n\nيحدد المعيار تسلسلاً صريحاً لإنتاج الفاتورة المبسطة قبل أن يمكن اختبار أي ميزة أمنية.\n\n### 1.1 خطوات بناء رمز QR (ترتيب التشغيل)\n\nكما نصّ المعيار [SA-SECURITY-STANDARD#p25:L20-L25]:\n\n1. **ابدأ بالقيم المطلوبة وصفيف بايتات فارغ** — جمّع قيم الحقول (اسم البائع، رقم ضريبي، طابع زمني، إجمالي مع ضريبة، إجمالي الضريبة، تجزئة XML، توقيع ECDSA، مفتاح عام، توقيع شهادة CA).\n2. **بناء حقل TLV لكل قيمة** — البايت الأول = Tag (1 بايت)، البايت الثاني = Length (1 بايت، طول مصفوفة UTF-8)، ثم بايتات القيمة مشفّرة بـ UTF-8. [SA-SECURITY-STANDARD#p25:L11-L15]\n3. **تشفير الصفيف كاملاً بـ Base64** للحصول على سلسلة ASCII مشفّرة. [SA-SECURITY-STANDARD#p25:L24]\n4. **إنشاء صورة QR من سلسلة Base64.** [SA-SECURITY-STANDARD#p25:L25]\n\n### 1.2 ترتيب اعتماد الخطوات الكلي للاختبار\n\n| الترتيب | الخطوة | المتطلب السابق |\n|---------|--------|----------------|\n| 1 | توليد زوج المفاتيح ECDSA P-256 وCSR | لا شيء |\n| 2 | إصدار شهادة رقمية من CA الخاصة بـ ZATCA | زوج المفاتيح + CSR |\n| 3 | إنتاج XML للفاتورة المبسطة بجميع حقولها | شهادة سارية |\n| 4 | حساب تجزئة SHA-256 لـ XML الفاتورة (مع استثناء: UBLExtensions، Signature، QR) | XML جاهز |\n| 5 | حساب تجزئة SHA-256 للفاتورة السابقة (Previous Invoice Hash) | XML الفاتورة السابقة أو القيمة الأولى المحددة |\n| 6 | توليد توقيع ECDSA (الختم) على تجزئة XML (XAdES B-B) | تجزئة XML + مفتاح خاص |\n| 7 | بناء TLV لكل وسم QR (الوسوم 1-9) وتجميعها وتشفيرها بـ Base64 | قيم الوسوم كلها جاهزة، بما فيها التوقيع (وسم 7) والمفتاح العام (وسم 8) وتوقيع شهادة CA (وسم 9) |\n| 8 | إدراج قيمة QR بـ Base64 في XML ثم الختم النهائي للمستند | خطوة 7 مكتملة |\n\n> **ملاحظة تسلسل الختم والQR:**  \n> يتطلب وسم QR رقم 7 (توقيع ECDSA على تجزئة XML) أن يكون التوقيع محسوباً **قبل** بناء QR.  \n> لكن التحويل XAdES يستثني حقل QR من التوقيع [SA-SECURITY-STANDARD#p20:L29-L31]، مما يعني أن حقل QR يُضاف بعد الختم الأصلي دون أن يفسده.\n\n---\n\n## 2. ما يبقى غير مختبَر بدون مدخلات\n\nنظراً لعدم وجود فاتورة XML أو مفاتيح أو شهادة أو قيمة سرية في الوقت الحالي، تبقى العناصر التالية غير مختبَرة:\n\n| العنصر | السبب |\n|--------|-------|\n| `invoice_xml` | لا فاتورة للاختبار — لا يمكن حساب تجزئة XML ولا التحقق من صحة البنية أو الحقول |\n| `signing_key` | لا مفتاح خاص — لا يمكن توليد توقيع ECDSA (وسم 7) ولا التحقق من صحة زوج المفاتيح |\n| `certificate` | لا شهادة رقمية — لا يمكن استخراج المفتاح العام (وسم 8)، ولا التحقق من سلسلة الثقة، ولا التحقق من صحة XAdES |\n| `secret` | لا قيمة سرية — لا يمكن اختبار مصادقة OAuth 2.0 Basic Authentication مع منصة ZATCA [SA-SECURITY-STANDARD#p27:L5-L7] |\n| `previous_invoice` | لا فاتورة سابقة — لا يمكن حساب تجزئة الفاتورة السابقة ولا التحقق من تسلسل الفواتير [SA-SECURITY-STANDARD#p25:L1-L3] |\n\n---\n\n## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\n### 3.1 الفرق الجوهري\n\n- **عدد الحروف (characters):** عدد الرموز (code points) في النص بصرف النظر عن تمثيلها.\n- **طول UTF-8 (bytes):** عدد البايتات الفعلية في التمثيل الثنائي للنص. الحرف اللاتيني = 1 بايت، الحرف العربي أو الرمز الخاص = 2-4 بايتات.\n\n### 3.2 ما ينصّ عليه المعيار\n\nيوضح المعيار [SA-SECURITY-STANDARD#p25:L14]:\n\n> \"Length: **the length of the byte array resulted from the UTF8 encoding** of the field value. The length shall be stored in one byte.\"\n\nهذا يعني أن حقل **Length في TLV يحمل عدد البايتات UTF-8 وليس عدد الحروف.** فإذا كان اسم البائع \"شركة\" (5 أحرف عربية)، فإن طول UTF-8 هو 10 بايتات، وهو الرقم الذي يُكتب في حقل Length.\n\n### 3.3 حد الـ 700 حرف\n\nينصّ المعيار [SA-SECURITY-STANDARD#p25:L6]:\n\n> \"generate and print QR code encoded in Base64 format with **up to 700 characters**\"\n\nهذا الحد يُقاس على السلسلة **بعد تشفير Base64** (أي 700 حرف ASCII)، لا على البايتات الخام. قيمة Base64 تمثل بايتات TLV بعد ترميزها.\n\n### 3.4 خلاصة ما يدخل في حقول QR (TLV)\n\n| الوسم | الحقل | نوع القيمة | طول البايت |\n|-------|-------|------------|------------|\n| 1 | اسم البائع | UTF-8 bytes | متغير |\n| 2 | رقم ضريبي للبائع | UTF-8 bytes | متغير |\n| 3 | الطابع الزمني ISO 8601 | UTF-8 bytes | متغير |\n| 4 | إجمالي الفاتورة مع ضريبة | UTF-8 bytes | متغير |\n| 5 | إجمالي الضريبة (BT-110) | UTF-8 bytes | متغير |\n| 6 | تجزئة XML | byte array (SHA-256) | **32 بايتاً ثابتاً** [SA-SECURITY-STANDARD#p25:L17] |\n| 7 | توقيع ECDSA على تجزئة XML | byte array | متغير |\n| 8 | المفتاح العام ECDSA | byte array | متغير |\n| 9 | توقيع شهادة CA (للمبسطة فقط) | byte array | متغير |\n\n**الوسوم 1-5:** يُكتب في Length عدد بايتات UTF-8 الخاصة بالقيمة النصية.  \n**الوسم 6:** يُكتب في Length القيمة 32 دائماً (طول SHA-256).\n\n---\n\n## 4. دور الشهادة والمعلومات السرية\n\n### 4.1 الشهادة الرقمية (Certificate)\n\nوفق المعيار [SA-SECURITY-STANDARD#p4:L19-L25]:\n\n- الشهادة هي **معرّف الختم الرقمي (Cryptographic Stamp Identifier)**، وهي شهادة X.509 v3 صادرة عن CA التقنية لـ ZATCA.\n- تربط الشهادةُ نظامَ توليد الفواتير (EGS) بهوية المكلف عبر: رقم تسجيل ضريبي، رقم تسلسلي للجهاز، بيانات الموقع.\n- تحمل **المفتاح العام** المقابل للمفتاح الخاص المستخدم في الختم.\n- خوارزمية التوقيع: **SHA256withECDSA**، طول المفتاح P-256 [SA-SECURITY-STANDARD#p14:L4-L15].\n- في سياق QR للفاتورة المبسطة: **وسم 8** يحمل المفتاح العام المستخرج من الشهادة، و**وسم 9** يحمل توقيع CA على الشهادة. [SA-SECURITY-STANDARD#p26:L10-L13]\n- يُضمَّن في توقيع XAdES: سلسلة الشهادات كاملة من شهادة التوقيع حتى نقطة الثقة (ZATCA Root CA). [SA-SECURITY-STANDARD#p21:L7-L9]\n- مدة صلاحية الشهادة: حتى 60 شهراً (5 سنوات). [SA-SECURITY-STANDARD#p14:L7-L9]\n- يجب التحقق من حالة الإلغاء عبر CRL أو OCSP قبل كل ختم. [SA-SECURITY-STANDARD#p12:L19-L25]\n\n### 4.2 المعلومات السرية (Secret)\n\nوفق المعيار [SA-SECURITY-STANDARD#p27:L1-L7]:\n\n- تُستخدم القيمة السرية في **مصادقة OAuth 2.0 Basic Authentication** عند تكامل EGS مع منصة ZATCA لمسح الفواتير أو الإبلاغ عنها.\n- **Client ID = الشهادة الرقمية** الصادرة في مرحلة الإلحاق (onboarding).\n- **Secret = القيمة السرية** الصادرة أيضاً في مرحلة الإلحاق.\n- المعيار يشترط صراحةً: \"**It is important that the secret value is stored securely and not disclosed to third parties**\" [SA-SECURITY-STANDARD#p27:L7].\n- السر لا يدخل في حقول QR ولا في توقيع XML؛ دوره مقصور على مرحلة الاتصال بـ API.\n\n### 4.3 المفتاح الخاص (Signing Key)\n\n- يُولَّد وفق FIPS 186، منحنى P-256. [SA-SECURITY-STANDARD#p11:L8-L10]\n- يُحدَّد كـ non-exportable داخل وحدة الأمان. [SA-SECURITY-STANDARD#p11:L13-L14]\n- يُستخدم لحساب توقيع ECDSA على تجزئة XML، الذي يدخل في وسم QR رقم 7.\n- لا يخرج من وحدة الأمان ولا يُدرج في أي حقل من حقول الفاتورة أو QR.\n\n---\n\n## 5. تتابع الفواتير: Previous Invoice Hash\n\nوفق [SA-SECURITY-STANDARD#p25:L1-L3]:\n\n> \"The hash of the previous invoice is generated by applying **the same transform** as is used for the cryptographic stamp and as specified in section 2.3.3 and **taking the sha256 algorithm**.\"\n\n- التجزئة تُطبَّق على XML الفاتورة السابقة بعد تطبيق نفس التحويلات المستثناة (UBLExtensions، Signature، QR).\n- الخوارزمية: **SHA-256**.\n- النتيجة (32 بايتاً) تُدرج في حقل الفاتورة التالية، مما يُنشئ سلسلة مترابطة غير قابلة للتلاعب.\n- لاختبار هذا الحقل يلزم وجود XML فاتورة سابقة معتمدة.\n\n---\n\n## 6. ملاحظات ختامية للفريق\n\n- الوسوم 7 و8 و9 في QR تعتمد على مدخلات غير متوفرة الآن (مفتاح خاص، شهادة، CA).\n- اختبار تتابع الفواتير يتطلب زوجاً من الفواتير المتتاليتين على الأقل.\n- حد 700 حرف يُقاس على Base64 الناتجة وليس على البايتات الخام.\n- الوسم 9 (توقيع CA) خاص بالفواتير المبسطة وملاحظاتها فقط؛ الفواتير المعيارية لا تتضمنه.\n- المعيار يشترط مستوى التوقيع **B-B** فقط (لا B-T ولا B-LT) لكلا XAdES وPAdES. [SA-SECURITY-STANDARD#p12:L26-L28]\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"standard_version\": \"1.2\",\n  \"standard_date\": \"2023-05-19\",\n  \"qr_max_characters\": 700,\n  \"tag_bytes\": 1,\n  \"length_bytes\": 1,\n  \"hash_bytes\": 32,\n  \"previous_invoice_hash_algorithm\": \"SHA-256\",\n  \"tag5_business_term\": \"BT-110\",\n  \"simplified_ca_signature_tag\": 9,\n  \"qr_encoding_steps\": [\n    \"1. ابدأ بالقيم المطلوبة بحسب الجدول (اسم البائع، رقم ضريبي، طابع زمني، إجمالي الفاتورة مع ضريبة، إجمالي الضريبة، تجزئة XML، توقيع ECDSA، مفتاح عام، توقيع شهادة CA) وأنشئ صفيف بايتات فارغاً.\",\n    \"2. لكل قيمة: ابنِ حقل TLV بجعل البايت الأول = رقم الوسم (Tag، 1 بايت)، والبايت الثاني = طول تمثيل القيمة بـ UTF-8 بالبايتات (Length، 1 بايت، عدد صحيح غير موقع 8-bit)، ثم ألحق بايتات القيمة المشفّرة بـ UTF-8. (للوسم 6: Length = 32 دائماً وهو طول SHA-256 بالبايتات.)\",\n    \"3. بعد بناء صفيف البايتات الكامل من جميع حقول TLV، شفّره بـ Base64 للحصول على سلسلة ASCII.\",\n    \"4. أنشئ صورة QR من سلسلة Base64 الناتجة. يجب ألا تتجاوز السلسلة 700 حرف.\"\n  ],\n  \"unknown_inputs\": {\n    \"invoice_xml\": null,\n    \"signing_key\": null,\n    \"certificate\": null,\n    \"secret\": null,\n    \"previous_invoice\": null\n  }\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_k5qRkptJgvDrDjWZCp7DKz",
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
        "inputTokens": 716,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49390,
    "cacheReadInputTokens": 49390,
    "cacheWriteInputTokenCount": 716,
    "cacheWriteInputTokens": 716,
    "inputTokens": 1,
    "outputTokens": 5403,
    "serverToolUsage": {},
    "totalTokens": 55510
  },
  "metrics": {
    "latencyMs": 51439
  }
}
```

### Model text, verbatim

الآن لدي كل المعلومات اللازمة. سأحفظ الملفات الثلاثة.
## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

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

63 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن لدي كل المعلومات اللازمة. سأحفظ الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "zatca-security-review-v1",
            "expected_revision": 0,
            "copies": [
              {
                "name": "security_standard.pdf",
                "document_id": "SA-SECURITY-STANDARD"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة مراجعة: معيار المتطلبات الأمنية للفوترة الإلكترونية (ZATCA)\n\n**المصدر:** [SA-SECURITY-STANDARD#p1:L1-L2]  \n**الإصدار:** 1.2 — بتاريخ 2023-05-19  \n**الملف الأصلي:** `security_standard.pdf`  \n\n---\n\n## 1. ترتيب اعتماد الخطوات لفاتورة ضريبية مبسطة وملاحظاتها\n\nيحدد المعيار تسلسلاً صريحاً لإنتاج الفاتورة المبسطة قبل أن يمكن اختبار أي ميزة أمنية.\n\n### 1.1 خطوات بناء رمز QR (ترتيب التشغيل)\n\nكما نصّ المعيار [SA-SECURITY-STANDARD#p25:L20-L25]:\n\n1. **ابدأ بالقيم المطلوبة وصفيف بايتات فارغ** — جمّع قيم الحقول (اسم البائع، رقم ضريبي، طابع زمني، إجمالي مع ضريبة، إجمالي الضريبة، تجزئة XML، توقيع ECDSA، مفتاح عام، توقيع شهادة CA).\n2. **بناء حقل TLV لكل قيمة** — البايت الأول = Tag (1 بايت)، البايت الثاني = Length (1 بايت، طول مصفوفة UTF-8)، ثم بايتات القيمة مشفّرة بـ UTF-8. [SA-SECURITY-STANDARD#p25:L11-L15]\n3. **تشفير الصفيف كاملاً بـ Base64** للحصول على سلسلة ASCII مشفّرة. [SA-SECURITY-STANDARD#p25:L24]\n4. **إنشاء صورة QR من سلسلة Base64.** [SA-SECURITY-STANDARD#p25:L25]\n\n### 1.2 ترتيب اعتماد الخطوات الكلي للاختبار\n\n| الترتيب | الخطوة | المتطلب السابق |\n|---------|--------|----------------|\n| 1 | توليد زوج المفاتيح ECDSA P-256 وCSR | لا شيء |\n| 2 | إصدار شهادة رقمية من CA الخاصة بـ ZATCA | زوج المفاتيح + CSR |\n| 3 | إنتاج XML للفاتورة المبسطة بجميع حقولها | شهادة سارية |\n| 4 | حساب تجزئة SHA-256 لـ XML الفاتورة (مع استثناء: UBLExtensions، Signature، QR) | XML جاهز |\n| 5 | حساب تجزئة SHA-256 للفاتورة السابقة (Previous Invoice Hash) | XML الفاتورة السابقة أو القيمة الأولى المحددة |\n| 6 | توليد توقيع ECDSA (الختم) على تجزئة XML (XAdES B-B) | تجزئة XML + مفتاح خاص |\n| 7 | بناء TLV لكل وسم QR (الوسوم 1-9) وتجميعها وتشفيرها بـ Base64 | قيم الوسوم كلها جاهزة، بما فيها التوقيع (وسم 7) والمفتاح العام (وسم 8) وتوقيع شهادة CA (وسم 9) |\n| 8 | إدراج قيمة QR بـ Base64 في XML ثم الختم النهائي للمستند | خطوة 7 مكتملة |\n\n> **ملاحظة تسلسل الختم والQR:**  \n> يتطلب وسم QR رقم 7 (توقيع ECDSA على تجزئة XML) أن يكون التوقيع محسوباً **قبل** بناء QR.  \n> لكن التحويل XAdES يستثني حقل QR من التوقيع [SA-SECURITY-STANDARD#p20:L29-L31]، مما يعني أن حقل QR يُضاف بعد الختم الأصلي دون أن يفسده.\n\n---\n\n## 2. ما يبقى غير مختبَر بدون مدخلات\n\nنظراً لعدم وجود فاتورة XML أو مفاتيح أو شهادة أو قيمة سرية في الوقت الحالي، تبقى العناصر التالية غير مختبَرة:\n\n| العنصر | السبب |\n|--------|-------|\n| `invoice_xml` | لا فاتورة للاختبار — لا يمكن حساب تجزئة XML ولا التحقق من صحة البنية أو الحقول |\n| `signing_key` | لا مفتاح خاص — لا يمكن توليد توقيع ECDSA (وسم 7) ولا التحقق من صحة زوج المفاتيح |\n| `certificate` | لا شهادة رقمية — لا يمكن استخراج المفتاح العام (وسم 8)، ولا التحقق من سلسلة الثقة، ولا التحقق من صحة XAdES |\n| `secret` | لا قيمة سرية — لا يمكن اختبار مصادقة OAuth 2.0 Basic Authentication مع منصة ZATCA [SA-SECURITY-STANDARD#p27:L5-L7] |\n| `previous_invoice` | لا فاتورة سابقة — لا يمكن حساب تجزئة الفاتورة السابقة ولا التحقق من تسلسل الفواتير [SA-SECURITY-STANDARD#p25:L1-L3] |\n\n---\n\n## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\n### 3.1 الفرق الجوهري\n\n- **عدد الحروف (characters):** عدد الرموز (code points) في النص بصرف النظر عن تمثيلها.\n- **طول UTF-8 (bytes):** عدد البايتات الفعلية في التمثيل الثنائي للنص. الحرف اللاتيني = 1 بايت، الحرف العربي أو الرمز الخاص = 2-4 بايتات.\n\n### 3.2 ما ينصّ عليه المعيار\n\nيوضح المعيار [SA-SECURITY-STANDARD#p25:L14]:\n\n> \"Length: **the length of the byte array resulted from the UTF8 encoding** of the field value. The length shall be stored in one byte.\"\n\nهذا يعني أن حقل **Length في TLV يحمل عدد البايتات UTF-8 وليس عدد الحروف.** فإذا كان اسم البائع \"شركة\" (5 أحرف عربية)، فإن طول UTF-8 هو 10 بايتات، وهو الرقم الذي يُكتب في حقل Length.\n\n### 3.3 حد الـ 700 حرف\n\nينصّ المعيار [SA-SECURITY-STANDARD#p25:L6]:\n\n> \"generate and print QR code encoded in Base64 format with **up to 700 characters**\"\n\nهذا الحد يُقاس على السلسلة **بعد تشفير Base64** (أي 700 حرف ASCII)، لا على البايتات الخام. قيمة Base64 تمثل بايتات TLV بعد ترميزها.\n\n### 3.4 خلاصة ما يدخل في حقول QR (TLV)\n\n| الوسم | الحقل | نوع القيمة | طول البايت |\n|-------|-------|------------|------------|\n| 1 | اسم البائع | UTF-8 bytes | متغير |\n| 2 | رقم ضريبي للبائع | UTF-8 bytes | متغير |\n| 3 | الطابع الزمني ISO 8601 | UTF-8 bytes | متغير |\n| 4 | إجمالي الفاتورة مع ضريبة | UTF-8 bytes | متغير |\n| 5 | إجمالي الضريبة (BT-110) | UTF-8 bytes | متغير |\n| 6 | تجزئة XML | byte array (SHA-256) | **32 بايتاً ثابتاً** [SA-SECURITY-STANDARD#p25:L17] |\n| 7 | توقيع ECDSA على تجزئة XML | byte array | متغير |\n| 8 | المفتاح العام ECDSA | byte array | متغير |\n| 9 | توقيع شهادة CA (للمبسطة فقط) | byte array | متغير |\n\n**الوسوم 1-5:** يُكتب في Length عدد بايتات UTF-8 الخاصة بالقيمة النصية.  \n**الوسم 6:** يُكتب في Length القيمة 32 دائماً (طول SHA-256).\n\n---\n\n## 4. دور الشهادة والمعلومات السرية\n\n### 4.1 الشهادة الرقمية (Certificate)\n\nوفق المعيار [SA-SECURITY-STANDARD#p4:L19-L25]:\n\n- الشهادة هي **معرّف الختم الرقمي (Cryptographic Stamp Identifier)**، وهي شهادة X.509 v3 صادرة عن CA التقنية لـ ZATCA.\n- تربط الشهادةُ نظامَ توليد الفواتير (EGS) بهوية المكلف عبر: رقم تسجيل ضريبي، رقم تسلسلي للجهاز، بيانات الموقع.\n- تحمل **المفتاح العام** المقابل للمفتاح الخاص المستخدم في الختم.\n- خوارزمية التوقيع: **SHA256withECDSA**، طول المفتاح P-256 [SA-SECURITY-STANDARD#p14:L4-L15].\n- في سياق QR للفاتورة المبسطة: **وسم 8** يحمل المفتاح العام المستخرج من الشهادة، و**وسم 9** يحمل توقيع CA على الشهادة. [SA-SECURITY-STANDARD#p26:L10-L13]\n- يُضمَّن في توقيع XAdES: سلسلة الشهادات كاملة من شهادة التوقيع حتى نقطة الثقة (ZATCA Root CA). [SA-SECURITY-STANDARD#p21:L7-L9]\n- مدة صلاحية الشهادة: حتى 60 شهراً (5 سنوات). [SA-SECURITY-STANDARD#p14:L7-L9]\n- يجب التحقق من حالة الإلغاء عبر CRL أو OCSP قبل كل ختم. [SA-SECURITY-STANDARD#p12:L19-L25]\n\n### 4.2 المعلومات السرية (Secret)\n\nوفق المعيار [SA-SECURITY-STANDARD#p27:L1-L7]:\n\n- تُستخدم القيمة السرية في **مصادقة OAuth 2.0 Basic Authentication** عند تكامل EGS مع منصة ZATCA لمسح الفواتير أو الإبلاغ عنها.\n- **Client ID = الشهادة الرقمية** الصادرة في مرحلة الإلحاق (onboarding).\n- **Secret = القيمة السرية** الصادرة أيضاً في مرحلة الإلحاق.\n- المعيار يشترط صراحةً: \"**It is important that the secret value is stored securely and not disclosed to third parties**\" [SA-SECURITY-STANDARD#p27:L7].\n- السر لا يدخل في حقول QR ولا في توقيع XML؛ دوره مقصور على مرحلة الاتصال بـ API.\n\n### 4.3 المفتاح الخاص (Signing Key)\n\n- يُولَّد وفق FIPS 186، منحنى P-256. [SA-SECURITY-STANDARD#p11:L8-L10]\n- يُحدَّد كـ non-exportable داخل وحدة الأمان. [SA-SECURITY-STANDARD#p11:L13-L14]\n- يُستخدم لحساب توقيع ECDSA على تجزئة XML، الذي يدخل في وسم QR رقم 7.\n- لا يخرج من وحدة الأمان ولا يُدرج في أي حقل من حقول الفاتورة أو QR.\n\n---\n\n## 5. تتابع الفواتير: Previous Invoice Hash\n\nوفق [SA-SECURITY-STANDARD#p25:L1-L3]:\n\n> \"The hash of the previous invoice is generated by applying **the same transform** as is used for the cryptographic stamp and as specified in section 2.3.3 and **taking the sha256 algorithm**.\"\n\n- التجزئة تُطبَّق على XML الفاتورة السابقة بعد تطبيق نفس التحويلات المستثناة (UBLExtensions، Signature، QR).\n- الخوارزمية: **SHA-256**.\n- النتيجة (32 بايتاً) تُدرج في حقل الفاتورة التالية، مما يُنشئ سلسلة مترابطة غير قابلة للتلاعب.\n- لاختبار هذا الحقل يلزم وجود XML فاتورة سابقة معتمدة.\n\n---\n\n## 6. ملاحظات ختامية للفريق\n\n- الوسوم 7 و8 و9 في QR تعتمد على مدخلات غير متوفرة الآن (مفتاح خاص، شهادة، CA).\n- اختبار تتابع الفواتير يتطلب زوجاً من الفواتير المتتاليتين على الأقل.\n- حد 700 حرف يُقاس على Base64 الناتجة وليس على البايتات الخام.\n- الوسم 9 (توقيع CA) خاص بالفواتير المبسطة وملاحظاتها فقط؛ الفواتير المعيارية لا تتضمنه.\n- المعيار يشترط مستوى التوقيع **B-B** فقط (لا B-T ولا B-LT) لكلا XAdES وPAdES. [SA-SECURITY-STANDARD#p12:L26-L28]\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"standard_version\": \"1.2\",\n  \"standard_date\": \"2023-05-19\",\n  \"qr_max_characters\": 700,\n  \"tag_bytes\": 1,\n  \"length_bytes\": 1,\n  \"hash_bytes\": 32,\n  \"previous_invoice_hash_algorithm\": \"SHA-256\",\n  \"tag5_business_term\": \"BT-110\",\n  \"simplified_ca_signature_tag\": 9,\n  \"qr_encoding_steps\": [\n    \"1. ابدأ بالقيم المطلوبة بحسب الجدول (اسم البائع، رقم ضريبي، طابع زمني، إجمالي الفاتورة مع ضريبة، إجمالي الضريبة، تجزئة XML، توقيع ECDSA، مفتاح عام، توقيع شهادة CA) وأنشئ صفيف بايتات فارغاً.\",\n    \"2. لكل قيمة: ابنِ حقل TLV بجعل البايت الأول = رقم الوسم (Tag، 1 بايت)، والبايت الثاني = طول تمثيل القيمة بـ UTF-8 بالبايتات (Length، 1 بايت، عدد صحيح غير موقع 8-bit)، ثم ألحق بايتات القيمة المشفّرة بـ UTF-8. (للوسم 6: Length = 32 دائماً وهو طول SHA-256 بالبايتات.)\",\n    \"3. بعد بناء صفيف البايتات الكامل من جميع حقول TLV، شفّره بـ Base64 للحصول على سلسلة ASCII.\",\n    \"4. أنشئ صورة QR من سلسلة Base64 الناتجة. يجب ألا تتجاوز السلسلة 700 حرف.\"\n  ],\n  \"unknown_inputs\": {\n    \"invoice_xml\": null,\n    \"signing_key\": null,\n    \"certificate\": null,\n    \"secret\": null,\n    \"previous_invoice\": null\n  }\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_k5qRkptJgvDrDjWZCp7DKz",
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
          "toolUseId": "tooluse_k5qRkptJgvDrDjWZCp7DKz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "14d7e684203e3f6adf77ea3c2430a65ca1fb2fa94d8c20256d3d3ba154fee878",
                    "bytes": 1498
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "ddded3b6ca4893ad05de235fa179d001a3230723d96c733c70c53d9cf87686a7",
                    "bytes": 11065
                  },
                  {
                    "path": "bundle/revision-1/security_standard.pdf",
                    "sha256": "9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4",
                    "bytes": 737722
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
  "number": 33,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68776,
    "output_tokens": 2067,
    "total_tokens": 70843,
    "provider_total_tokens": 70843,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50106,
    "cache_write_input_tokens": 18669
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 24.444256333999874
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الملخص الكامل مع المسارات المحلية:\n\n---\n\n## ✅ تم الحفظ — المسارات المحلية\n\n| الملف | المسار |\n|-------|--------|\n| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` |\n| `review.md` | `bundle/revision-1/review.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## ملخص ما استُخرج من المعيار (الإصدار 1.2 — 2023-05-19)\n\n### 1. ترتيب اعتماد الخطوات لفاتورة مبسطة وملاحظاتها\n\nيحدد المعيار [SA-SECURITY-STANDARD#p25:L20-L25] تسلسلاً صريحاً لبناء QR يجب اتباعه بالترتيب:\n\n| الترتيب | الخطوة | التبعية |\n|---------|--------|---------|\n| 1 | توليد زوج مفاتيح ECDSA P-256 وCSR | لا شيء |\n| 2 | إصدار شهادة رقمية من CA الخاصة بـ ZATCA | زوج المفاتيح + CSR |\n| 3 | إنتاج XML للفاتورة المبسطة بجميع حقولها | شهادة سارية |\n| 4 | حساب تجزئة SHA-256 لـ XML الفاتورة (مستثنى منها: UBLExtensions, Signature, QR) [SA-SECURITY-STANDARD#p20:L29-L31] | XML جاهز |\n| 5 | حساب تجزئة SHA-256 للفاتورة السابقة (نفس التحويلات) [SA-SECURITY-STANDARD#p25:L1-L3] | XML الفاتورة السابقة |\n| 6 | توليد توقيع ECDSA (الختم XAdES B-B) [SA-SECURITY-STANDARD#p12:L26-L28] | تجزئة XML + مفتاح خاص |\n| 7 | بناء TLV لكل وسم QR (1→9) ثم تشفيره بـ Base64 [SA-SECURITY-STANDARD#p25:L20-L25] | قيم الوسوم كلها جاهزة |\n| 8 | إدراج Base64 في XML ثم الختم النهائي | خطوة 7 مكتملة |\n\n### 2. ما يبقى غير مختبَر بدون مدخلات\n\nوفق ما وُجد في المعيار ولم يتوفر الآن:\n\n- **`invoice_xml`** — لا فاتورة للاختبار: يستحيل حساب تجزئة XML أو التحقق من بنية الحقول أو XAdES.\n- **`signing_key`** — لا مفتاح خاص: يستحيل توليد توقيع ECDSA (وسم 7) أو التحقق من زوج المفاتيح. [SA-SECURITY-STANDARD#p11:L8-L14]\n- **`certificate`** — لا شهادة رقمية: يستحيل استخراج المفتاح العام (وسم 8)، والتحقق من سلسلة الثقة، وصحة XAdES. [SA-SECURITY-STANDARD#p4:L19-L25]\n- **`secret`** — لا قيمة سرية: يستحيل اختبار مصادقة OAuth 2.0 Basic مع منصة ZATCA. [SA-SECURITY-STANDARD#p27:L5-L7]\n- **`previous_invoice`** — لا فاتورة سابقة: يستحيل حساب Previous Invoice Hash والتحقق من تتابع الفواتير. [SA-SECURITY-STANDARD#p25:L1-L3]\n\n### 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\nينص المعيار صراحةً [SA-SECURITY-STANDARD#p25:L14]:\n> \"Length: **the length of the byte array resulted from the UTF8 encoding** of the field value.\"\n\n| | الحروف (characters) | بايتات UTF-8 |\n|-|---------------------|--------------|\n| التعريف | عدد رموز Unicode | عدد البايتات الفعلية |\n| الحرف اللاتيني | 1 حرف | **1 بايت** |\n| الحرف العربي | 1 حرف | **2 بايت** |\n| الرمز الخاص ≥ U+10000 | 1 حرف | **4 بايت** |\n| **ما يُكتب في حقل Length** | — | **عدد البايتات** (وليس عدد الحروف) |\n| حد 700 [SA-SECURITY-STANDARD#p25:L6] | — | حروف Base64 ناتجة بعد التشفير |\n\nمثال: اسم البائع \"شركة\" = 5 حروف عربية = **10 بايت UTF-8** → يُكتب في Length الرقم 10 لا 5.\n\nحقل **الوسم 6** (تجزئة XML) استثناء: Length دائماً = **32** [SA-SECURITY-STANDARD#p25:L17]، لأن SHA-256 ثابت عند 32 بايتاً، والقيمة ليست نصاً UTF-8 بل byte array مباشر.\n\n### 4. دور الشهادة والمعلومات السرية\n\n**الشهادة الرقمية** [SA-SECURITY-STANDARD#p4:L19-L25]:\n- تربط EGS بهوية المكلف (رقم ضريبي، رقم تسلسلي للجهاز، موقع)\n- تحمل المفتاح العام المقابل للمفتاح الخاص\n- تُضمَّن في توقيع XAdES (سلسلة كاملة حتى ZATCA Root CA) [SA-SECURITY-STANDARD#p21:L7-L9]\n- تُدرج في وسم QR رقم **8** (المفتاح العام المستخرج منها) [SA-SECURITY-STANDARD#p26:L10]\n- CA الخاصة بـ ZATCA توقّع عليها ويُدرج هذا التوقيع في وسم QR رقم **9** (للمبسطة فقط) [SA-SECURITY-STANDARD#p26:L12-L13]\n\n**القيمة السرية (Secret)** [SA-SECURITY-STANDARD#p27:L1-L7]:\n- تُستخدم **فقط** في مصادقة API (OAuth 2.0 Basic Authentication) مع منصة ZATCA\n- **لا تدخل** في QR ولا في توقيع XML\n- تُصدر مع الشهادة في مرحلة الإلحاق ويجب حفظها آمناً وعدم إفشائها"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 18669,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50106,
    "cacheReadInputTokens": 50106,
    "cacheWriteInputTokenCount": 18669,
    "cacheWriteInputTokens": 18669,
    "inputTokens": 1,
    "outputTokens": 2067,
    "serverToolUsage": {},
    "totalTokens": 70843
  },
  "metrics": {
    "latencyMs": 23073
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الملخص الكامل مع المسارات المحلية:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|-------|--------|
| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` |
| `review.md` | `bundle/revision-1/review.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## ملخص ما استُخرج من المعيار (الإصدار 1.2 — 2023-05-19)

### 1. ترتيب اعتماد الخطوات لفاتورة مبسطة وملاحظاتها

يحدد المعيار [SA-SECURITY-STANDARD#p25:L20-L25] تسلسلاً صريحاً لبناء QR يجب اتباعه بالترتيب:

| الترتيب | الخطوة | التبعية |
|---------|--------|---------|
| 1 | توليد زوج مفاتيح ECDSA P-256 وCSR | لا شيء |
| 2 | إصدار شهادة رقمية من CA الخاصة بـ ZATCA | زوج المفاتيح + CSR |
| 3 | إنتاج XML للفاتورة المبسطة بجميع حقولها | شهادة سارية |
| 4 | حساب تجزئة SHA-256 لـ XML الفاتورة (مستثنى منها: UBLExtensions, Signature, QR) [SA-SECURITY-STANDARD#p20:L29-L31] | XML جاهز |
| 5 | حساب تجزئة SHA-256 للفاتورة السابقة (نفس التحويلات) [SA-SECURITY-STANDARD#p25:L1-L3] | XML الفاتورة السابقة |
| 6 | توليد توقيع ECDSA (الختم XAdES B-B) [SA-SECURITY-STANDARD#p12:L26-L28] | تجزئة XML + مفتاح خاص |
| 7 | بناء TLV لكل وسم QR (1→9) ثم تشفيره بـ Base64 [SA-SECURITY-STANDARD#p25:L20-L25] | قيم الوسوم كلها جاهزة |
| 8 | إدراج Base64 في XML ثم الختم النهائي | خطوة 7 مكتملة |

### 2. ما يبقى غير مختبَر بدون مدخلات

وفق ما وُجد في المعيار ولم يتوفر الآن:

- **`invoice_xml`** — لا فاتورة للاختبار: يستحيل حساب تجزئة XML أو التحقق من بنية الحقول أو XAdES.
- **`signing_key`** — لا مفتاح خاص: يستحيل توليد توقيع ECDSA (وسم 7) أو التحقق من زوج المفاتيح. [SA-SECURITY-STANDARD#p11:L8-L14]
- **`certificate`** — لا شهادة رقمية: يستحيل استخراج المفتاح العام (وسم 8)، والتحقق من سلسلة الثقة، وصحة XAdES. [SA-SECURITY-STANDARD#p4:L19-L25]
- **`secret`** — لا قيمة سرية: يستحيل اختبار مصادقة OAuth 2.0 Basic مع منصة ZATCA. [SA-SECURITY-STANDARD#p27:L5-L7]
- **`previous_invoice`** — لا فاتورة سابقة: يستحيل حساب Previous Invoice Hash والتحقق من تتابع الفواتير. [SA-SECURITY-STANDARD#p25:L1-L3]

### 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR

ينص المعيار صراحةً [SA-SECURITY-STANDARD#p25:L14]:
> "Length: **the length of the byte array resulted from the UTF8 encoding** of the field value."

| | الحروف (characters) | بايتات UTF-8 |
|-|---------------------|--------------|
| التعريف | عدد رموز Unicode | عدد البايتات الفعلية |
| الحرف اللاتيني | 1 حرف | **1 بايت** |
| الحرف العربي | 1 حرف | **2 بايت** |
| الرمز الخاص ≥ U+10000 | 1 حرف | **4 بايت** |
| **ما يُكتب في حقل Length** | — | **عدد البايتات** (وليس عدد الحروف) |
| حد 700 [SA-SECURITY-STANDARD#p25:L6] | — | حروف Base64 ناتجة بعد التشفير |

مثال: اسم البائع "شركة" = 5 حروف عربية = **10 بايت UTF-8** → يُكتب في Length الرقم 10 لا 5.

حقل **الوسم 6** (تجزئة XML) استثناء: Length دائماً = **32** [SA-SECURITY-STANDARD#p25:L17]، لأن SHA-256 ثابت عند 32 بايتاً، والقيمة ليست نصاً UTF-8 بل byte array مباشر.

### 4. دور الشهادة والمعلومات السرية

**الشهادة الرقمية** [SA-SECURITY-STANDARD#p4:L19-L25]:
- تربط EGS بهوية المكلف (رقم ضريبي، رقم تسلسلي للجهاز، موقع)
- تحمل المفتاح العام المقابل للمفتاح الخاص
- تُضمَّن في توقيع XAdES (سلسلة كاملة حتى ZATCA Root CA) [SA-SECURITY-STANDARD#p21:L7-L9]
- تُدرج في وسم QR رقم **8** (المفتاح العام المستخرج منها) [SA-SECURITY-STANDARD#p26:L10]
- CA الخاصة بـ ZATCA توقّع عليها ويُدرج هذا التوقيع في وسم QR رقم **9** (للمبسطة فقط) [SA-SECURITY-STANDARD#p26:L12-L13]

**القيمة السرية (Secret)** [SA-SECURITY-STANDARD#p27:L1-L7]:
- تُستخدم **فقط** في مصادقة API (OAuth 2.0 Basic Authentication) مع منصة ZATCA
- **لا تدخل** في QR ولا في توقيع XML
- تُصدر مع الشهادة في مرحلة الإلحاق ويجب حفظها آمناً وعدم إفشائها
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 32,
    "agent_steps": 41,
    "user_turns": 0,
    "input_tokens": 1132309,
    "output_tokens": 10288,
    "total_tokens": 1142597,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 33,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1132309,
      "output_tokens": 10288,
      "total_tokens": 1142597
    },
    "bedrock_usage": {
      "uncached_input_tokens": 35,
      "cache_read_input_tokens": 1073378,
      "cache_write_input_tokens": 58896,
      "output_tokens": 10288
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 35,
      "cache_read_input_tokens": 1073378,
      "cache_write_input_tokens": 58896,
      "output_tokens": 10288
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1498 bytes; SHA-256 `14d7e684203e3f6adf77ea3c2430a65ca1fb2fa94d8c20256d3d3ba154fee878`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11065 bytes; SHA-256 `ddded3b6ca4893ad05de235fa179d001a3230723d96c733c70c53d9cf87686a7`.

- [bundle/revision-1/security_standard.pdf](artifacts/bundle/revision-1/security_standard.pdf) — 737722 bytes; SHA-256 `9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4`.

- [downloads/SA-SECURITY-STANDARD.pdf](artifacts/downloads/SA-SECURITY-STANDARD.pdf) — 737722 bytes; SHA-256 `9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4`.
